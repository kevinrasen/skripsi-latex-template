"""Build the thesis with the same command on macOS, Windows, and Linux."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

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
    # VS Code launched from Finder may not inherit Homebrew's PATH.
    for directory in ('/opt/homebrew/bin', '/usr/local/bin', '/Library/TeX/texbin'):
        candidate = Path(directory) / name
        if candidate.is_file():
            return str(candidate)
    # Portable Windows setup: tools/tectonic.exe, no PATH change needed.
    local = ROOT / 'tools' / (name + ('.exe' if os.name == 'nt' else ''))
    return str(local) if local.is_file() else None

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--doctor', action='store_true')
    args = parser.parse_args()
    if sys.version_info < (3, 10):
        parser.error('Gunakan Python 3.10 atau lebih baru.')
    compiler = find_tool('tectonic')
    if args.doctor:
        print('Python:', sys.version.split()[0])
        for name in ('tectonic', 'pandoc', 'git'):
            print(f'{name}: {find_tool(name) or "BELUM TERPASANG"}')
        print('Font Times New Roman diperiksa saat build. Tidak ada font pengganti otomatis.')
        return 0 if compiler else 1
    if not compiler:
        parser.error('Tectonic belum ditemukan. macOS: brew install tectonic. Windows: baca docs/WINDOWS.md.')
    (ROOT / 'build').mkdir(exist_ok=True)
    command = [compiler, '--synctex', '--keep-logs', '--keep-intermediates', '--outdir', 'build', 'laporan.tex']
    result = subprocess.run(command, cwd=ROOT)
    if result.returncode:
        print('Build gagal; PDF lama (jika ada) bukan hasil revisi terbaru.', file=sys.stderr)
    else:
        print('PDF:', ROOT / 'build/laporan.pdf')
    return result.returncode

if __name__ == '__main__':
    raise SystemExit(main())
