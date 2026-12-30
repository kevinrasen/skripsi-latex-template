"""Build the thesis with Tectonic or an installed TeX Live, MacTeX, or MiKTeX."""
import argparse
import glob
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
TEX_FLAGS = ['-synctex=1', '-interaction=nonstopmode', '-halt-on-error', '-file-line-error']

def tool_directories():
    yield ROOT / 'tools'  # Portable setup: tools/tectonic(.exe), no PATH change needed.
    if os.name == 'nt':
        yield from sorted(glob.glob('C:/texlive/*/bin/windows'), reverse=True)
        for variable, tail in (('LOCALAPPDATA', 'Programs/MiKTeX/miktex/bin/x64'), ('ProgramFiles', 'MiKTeX/miktex/bin/x64')):
            if os.environ.get(variable):
                yield Path(os.environ[variable]) / tail
    else:
        # VS Code launched from Finder may not inherit Homebrew's PATH.
        yield from ('/opt/homebrew/bin', '/usr/local/bin', '/Library/TeX/texbin')

def find_tool(name):
    override = os.environ.get(name.upper())
    if override:
        found = shutil.which(override)
        if found:
            return found
        if Path(override).is_file():
            return str(Path(override).resolve())
    found = shutil.which(name)
    if found:
        return found
    for directory in tool_directories():
        candidate = Path(directory) / (name + ('.exe' if os.name == 'nt' else ''))
        if candidate.is_file():
            return str(candidate)
    return None

def available_engines():
    engines = []
    if find_tool('tectonic'):
        engines.append('tectonic')
    # latexmk is a Perl script; MiKTeX ships it without Perl.
    if find_tool('latexmk') and find_tool('xelatex') and find_tool('perl'):
        engines.append('latexmk')
    if find_tool('xelatex'):
        engines.append('xelatex')
    return engines

def run(command):
    # latexmk starts xelatex itself, so its folder must be on PATH.
    environment = dict(os.environ)
    environment['PATH'] = str(Path(command[0]).parent) + os.pathsep + environment.get('PATH', '')
    return subprocess.run(command, cwd=ROOT, env=environment).returncode

def compile_with(engine):
    # XeLaTeX does not create the folder for \include auxiliary files.
    (ROOT / 'build/bab').mkdir(parents=True, exist_ok=True)
    if engine == 'tectonic':
        return run([find_tool('tectonic'), '--synctex', '--keep-logs', '--keep-intermediates', '--outdir', 'build', 'laporan.tex'])
    if engine == 'latexmk':
        return run([find_tool('latexmk'), '-xelatex', *TEX_FLAGS, '-outdir=build', 'laporan.tex'])
    xelatex = [find_tool('xelatex'), *TEX_FLAGS, '-output-directory=build', 'laporan.tex']
    code = run(xelatex)
    if code:
        return code
    if '\\bibdata' in (ROOT / 'build/laporan.aux').read_text(encoding='utf-8', errors='replace'):
        bibtex = find_tool('bibtex')
        code = run([bibtex, 'build/laporan']) if bibtex else 1
        if code:
            print('BibTeX gagal atau tidak ditemukan.', file=sys.stderr)
            return code
    # Repeat until the table of contents and references are stable.
    for _ in range(4):
        code = run(xelatex)
        log = (ROOT / 'build/laporan.log').read_text(encoding='utf-8', errors='replace')
        if code or not re.search(r'Rerun to get|Rerun LaTeX|Table widths have changed|\(re\)run', log):
            break
    return code

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--doctor', action='store_true', help='periksa perangkat tanpa build')
    parser.add_argument('--engine', choices=('auto', 'tectonic', 'latexmk', 'xelatex'), default='auto')
    args = parser.parse_args()
    if sys.version_info < (3, 10):
        parser.error('Gunakan Python 3.10 atau lebih baru.')
    engines = available_engines()
    if args.doctor:
        print('Python:', sys.version.split()[0])
        for name in ('tectonic', 'latexmk', 'perl', 'xelatex', 'pandoc', 'git'):
            print(f'{name}: {find_tool(name) or "tidak ada"}')
        print('Build memakai:', engines[0] if engines else 'BELUM ADA. Pasang salah satu: TeX Live, MacTeX, MiKTeX, atau Tectonic.')
        print('Pandoc hanya diperlukan untuk impor draft. Font Times New Roman diperiksa saat build.')
        return 0 if engines else 1
    if not engines:
        parser.error('LaTeX belum ditemukan. Pasang TeX Live, MacTeX, MiKTeX, atau Tectonic; baca docs/WINDOWS.md atau docs/MACOS.md.')
    engine = engines[0] if args.engine == 'auto' else args.engine
    if engine not in engines:
        parser.error(f'{engine} belum ditemukan.')
    code = compile_with(engine)
    if code:
        print('Build gagal; PDF lama (jika ada) bukan hasil revisi terbaru.', file=sys.stderr)
    else:
        print(f'PDF ({engine}):', ROOT / 'build/laporan.pdf')
    return code

if __name__ == '__main__':
    raise SystemExit(main())
