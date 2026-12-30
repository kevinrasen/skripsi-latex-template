"""Stage a draft, review a proposal, then apply or roll back content safely."""
import argparse
from datetime import datetime, timezone
import difflib
import hashlib
import json
from pathlib import Path, PureWindowsPath
import re
import shutil
import subprocess
import sys
import uuid
from urllib.parse import unquote
from build import ROOT, find_tool

def digest(data):
    return hashlib.sha256(data).hexdigest()

def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + '.' + uuid.uuid4().hex + '.tmp')
    try:
        temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)

def identifier():
    return datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ-') + uuid.uuid4().hex[:8]

def safe_path(root, relative):
    raw = str(relative)
    relative = Path(relative)
    if relative.is_absolute() or '..' in relative.parts or '\\' in raw or PureWindowsPath(raw).drive:
        raise ValueError(f'Path tidak diperbolehkan: {relative}')
    if root.is_symlink():
        raise ValueError('Root tidak boleh symlink.')
    root = root.resolve()
    target = root / relative
    for parent in (target, *target.parents):
        if parent == root:
            break
        if parent.is_symlink():
            raise ValueError(f'Symlink tidak diperbolehkan: {relative}')
    if not target.resolve().is_relative_to(root):
        raise ValueError(f'Path di luar proyek: {relative}')
    return target

def allowed(relative):
    text = Path(relative).as_posix()
    return bool(re.fullmatch(r'bab/bab[1-5]\.tex', text) or
                text in {'src/identitas.tex', 'src/abstrak.tex', 'src/pustaka.tex', 'src/lampiran.tex', 'src/simbol.tex', 'referensi/pustaka.bib'} or
                (text.startswith('gambar/') and Path(text).suffix.lower() in {'.png', '.jpg', '.jpeg', '.pdf'}))

def file_hash(path):
    return digest(path.read_bytes()) if path.is_file() else None

def import_draft(source, root=ROOT):
    source = Path(source).resolve(strict=True)
    extension = source.suffix.lower()
    readers = {'.docx': 'docx', '.md': 'markdown-raw_tex-raw_html', '.markdown': 'markdown-raw_tex-raw_html', '.txt': 'markdown-raw_tex-raw_html'}
    if extension not in readers:
        raise ValueError('Impor otomatis mendukung DOCX/MD/TXT. PDF/scan: ekstrak dan tinjau terlebih dahulu; tidak dikonversi diam-diam.')
    pandoc = find_tool('pandoc')
    if not pandoc:
        raise ValueError('Pandoc belum ditemukan. macOS: brew install pandoc.')
    session = identifier()
    out = safe_path(root, 'staging/' + session)
    out.mkdir(parents=True)
    original = out / ('source' + extension)
    shutil.copy2(source, original)
    manifest = {'session': session, 'source_name': source.name, 'source_sha256': file_hash(original), 'status': 'converting'}
    write_json(out / 'manifest.json', manifest)
    # Snapshot AST first, so we can reject external image reads before extraction.
    ast_file = out / 'document.json'
    subprocess.run([pandoc, '--sandbox', '--from', readers[extension], str(original), '--to', 'json', '--output', str(ast_file)], check=True, cwd=out)
    ast = json.loads(ast_file.read_text(encoding='utf-8'))
    counts = {'Header': 0, 'Table': 0, 'Image': 0, 'Math': 0, 'Cite': 0, 'Note': 0}
    headings = []
    def walk(node):
        if isinstance(node, dict):
            kind = node.get('t')
            if kind in counts:
                counts[kind] += 1
            if kind == 'Header':
                headings.append(node['c'])
            if kind == 'Image' and extension != '.docx':
                url = node['c'][-1][0]
                if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', url) or url.startswith('//'):
                    raise ValueError('Gambar eksternal tidak diambil otomatis. Simpan gambar lokal dan gunakan path relatif.')
                image = safe_path(source.parent, unquote(url)).resolve(strict=True)
                if image.suffix.lower() not in {'.png', '.jpg', '.jpeg', '.pdf', '.svg'}:
                    raise ValueError('Format gambar lokal belum didukung.')
                image_bytes = image.read_bytes()
                destination = Path('media') / (digest(image_bytes)[:16] + image.suffix.lower())
                (out / 'media').mkdir(exist_ok=True)
                (out / destination).write_bytes(image_bytes)
                node['c'][-1][0] = destination.as_posix()
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)
    walk(ast)
    # Pandoc extracts embedded DOCX media; paths remain local to this staging session.
    if extension == '.docx':
        subprocess.run([pandoc, '--sandbox', '--from', 'docx', str(original), '--to', 'json', '--extract-media=media', '--output', 'document.json'], cwd=out, check=True)
    else:
        write_json(ast_file, ast)
    for writer, filename in [('markdown', 'draft.md'), ('latex', 'draft.tex')]:
        subprocess.run([pandoc, '--sandbox', '--from', 'json', 'document.json', '--to', writer, '--wrap=none', '--top-level-division=chapter', '--output', filename], cwd=out, check=True)
    (out / 'proposal').mkdir()
    manifest.update(status='needs_review', inventory=counts, headings=headings)
    write_json(out / 'manifest.json', manifest)
    (out / 'REVIEW.md').write_text(
        '# Tinjauan impor\n\n'
        f'Sumber: {source.name}\n\n'
        f'Inventaris: {json.dumps(counts)}\n\n'
        '1. Bandingkan draft.md/draft.tex dengan sumber; periksa tabel, persamaan, sitasi, gambar, dan catatan kaki.\n'
        '2. Petakan BAB I–V dan bagian awal/akhir; jangan menganggap heading Word selalu benar.\n'
        '3. Susun berkas lengkap di proposal/bab/bab1.tex dst.; gunakan thesisscope untuk indentasi.\n'
        '4. Salin media terpakai ke proposal/gambar/<nama> dan ubah path LaTeX ke gambar/<nama>.\n'
        '5. Setiap ketidakpastian dicatat sebagai PERLU KONFIRMASI; jangan mengisi hasil/referensi palsu.\n'
        '6. Jalankan plan, baca diff, lalu apply. Sumber asli dan format/ tidak ditimpa.\n', encoding='utf-8')
    print('Impor siap ditinjau:', out)
    return out

def make_plan(proposal, root=ROOT):
    # The project may be opened through a linked folder (/var on macOS), so accept both spellings.
    spellings = (Path(root).absolute(), root.resolve())
    root = root.resolve()
    raw = Path(proposal).absolute()
    base = next((path for path in spellings if raw.is_relative_to(path)), None)
    if base is None:
        raise ValueError('Letakkan proposal di staging/ terlebih dahulu.')
    safe_path(root, raw.relative_to(base).as_posix())
    proposal = raw.resolve(strict=True)
    staging = (root / 'staging').resolve()
    if not proposal.is_relative_to(staging):
        raise ValueError('Letakkan proposal di staging/ terlebih dahulu.')
    entries = []
    for candidate in sorted(proposal.rglob('*')):
        if candidate.is_symlink():
            raise ValueError('Proposal tidak boleh berisi symlink.')
        if not candidate.is_file():
            continue
        relative = candidate.relative_to(proposal).as_posix()
        if not allowed(relative):
            raise ValueError(f'Proposal hanya boleh memuat isi naskah/gambar: {relative}')
        target = safe_path(root, relative)
        incoming = candidate.read_bytes()
        before = target.read_bytes() if target.exists() else None
        if before == incoming:
            continue
        entries.append((relative, before, incoming))
    if not entries:
        raise ValueError('Tidak ada perubahan dalam proposal.')
    plan_id = identifier()
    directory = safe_path(root, '.sync/plans/' + plan_id)
    directory.mkdir(parents=True)
    manifest = {'id': plan_id, 'state': 'planned', 'entries': []}
    diff = []
    for relative, before, incoming in entries:
        for folder, data in [('before', before), ('after', incoming)]:
            if data is not None:
                path = safe_path(directory / folder, relative)
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
        manifest['entries'].append({'path': relative, 'before': digest(before) if before is not None else None, 'after': digest(incoming)})
        if Path(relative).suffix in {'.tex', '.bib'}:
            diff.extend(difflib.unified_diff((before or b'').decode('utf-8-sig').splitlines(True), incoming.decode('utf-8-sig').splitlines(True), fromfile='aktif/' + relative, tofile='usulan/' + relative))
        else:
            diff.append(f'ASET {relative}: {len(incoming)} bytes\n')
    write_json(directory / 'manifest.json', manifest)
    (directory / 'changes.diff').write_text(''.join(diff), encoding='utf-8')
    print('Plan:', plan_id)
    print('Baca diff:', directory / 'changes.diff')
    return plan_id

def load_plan(plan_id, root):
    if not re.fullmatch(r'[0-9]{8}T[0-9]{6}Z-[a-f0-9]{8}', plan_id):
        raise ValueError('ID plan tidak valid.')
    directory = safe_path(root, '.sync/plans/' + plan_id)
    manifest = json.loads((directory / 'manifest.json').read_text(encoding='utf-8'))
    entries = manifest['entries']
    if len({e['path'] for e in entries}) != len(entries):
        raise ValueError('Path duplikat dalam manifest.')
    for entry in entries:
        if not allowed(entry['path']):
            raise ValueError('Manifest mencoba mengubah berkas di luar isi naskah.')
        safe_path(root, entry['path'])
        for folder, key in [('before', 'before'), ('after', 'after')]:
            blob = safe_path(directory / folder, entry['path'])
            if file_hash(blob) != entry[key]:
                raise ValueError('Snapshot plan berubah; buat plan baru.')
    return directory, manifest

def transition(plan_id, rollback=False, root=ROOT):
    root = root.resolve()
    directory, manifest = load_plan(plan_id, root)
    expected_state = 'applied' if rollback else 'planned'
    if manifest['state'] != expected_state:
        raise ValueError(f'Plan harus berstatus {expected_state}; kini {manifest["state"]}.')
    current, destination = ('after', 'before') if rollback else ('before', 'after')
    for entry in manifest['entries']:
        target = safe_path(root, entry['path'])
        if file_hash(target) != entry[current]:
            raise ValueError(f'Konflik edit manual: {entry["path"]}. Tidak ada berkas diterapkan; buat plan baru.')
    changed = []
    def install(entry, version):
        target = safe_path(root, entry['path'])
        blob = safe_path(directory / version, entry['path'])
        if entry[version] is None:
            target.unlink(missing_ok=True)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            temporary = target.with_name(target.name + '.' + uuid.uuid4().hex + '.tmp')
            try:
                temporary.write_bytes(blob.read_bytes())
                temporary.replace(target)
            finally:
                temporary.unlink(missing_ok=True)
    try:
        for entry in manifest['entries']:
            install(entry, destination)
            changed.append(entry)
        manifest['state'] = 'rolled_back' if rollback else 'applied'
        write_json(directory / 'manifest.json', manifest)
    except OSError:
        for entry in reversed(changed):
            install(entry, current)
        raise
    print(manifest['state'], plan_id, f'({len(changed)} berkas)')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('import').add_argument('source', type=Path)
    commands.add_parser('plan').add_argument('proposal', type=Path)
    for name in ('apply', 'rollback'):
        commands.add_parser(name).add_argument('plan_id')
    args = parser.parse_args()
    try:
        if args.command == 'import':
            import_draft(args.source)
        elif args.command == 'plan':
            make_plan(args.proposal)
        else:
            transition(args.plan_id, rollback=args.command == 'rollback')
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        print('Gagal:', exc, file=sys.stderr)
        return 1
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
