# macOS: instalasi dan live preview

## Persiapan

1. Instal VS Code dan Homebrew melalui situs resminya.
2. Ikuti petunjuk Homebrew untuk mengaktifkan `brew shellenv` di shell Anda. Homebrew memakai `/opt/homebrew` pada Apple Silicon dan `/usr/local` pada Intel.
3. Jalankan `brew install python tectonic pandoc`.
4. Pastikan `python3 --version` menunjukkan Python 3.10 atau lebih baru.
5. Pastikan Times New Roman Regular/Bold/Italic/Bold Italic aktif di Font Book. Jika font ada melalui instalasi Office atau koleksi font berlisensi, aktifkan untuk pengguna Anda. Jangan mengunduh font dari sumber tanpa izin atau mengunggah file font ke repository.

Font diperiksa oleh LaTeX ketika kompilasi dimulai. `--doctor` memeriksa keberadaan tool, bukan jaminan seluruh font telah tersedia. Jika `fc-list` tersedia, `fc-list : family | grep -i 'Times New Roman'` dapat membantu pemeriksaan.

## VS Code

Buka folder repository atau `skripsi.code-workspace`, lalu pasang **James-Yu.latex-workshop**. Gunakan Command Palette (`Cmd+Shift+P`):

1. **LaTeX Workshop: Build LaTeX project**.
2. **LaTeX Workshop: View LaTeX PDF file**.
3. Pindahkan tab PDF ke grup editor di sebelah kanan.

Simpan sumber `.tex` untuk memperbarui PDF. Preview LaTeX adalah hasil kompilasi; perubahan tidak tampil sebelum build selesai. SyncTeX diaktifkan untuk navigasi antara sumber dan PDF.

## Jika build tidak berjalan

- **`python3` tidak ditemukan:** buka VS Code dari terminal yang telah memuat PATH Homebrew (`code .`) atau pilih interpreter Python 3 yang benar pada `.vscode/settings.json` bagian tool `command` dan `.vscode/tasks.json`. Jalankan kembali `python3 scripts/build.py --doctor`.
- **Tectonic/Pandoc tidak ditemukan:** build/importer juga memeriksa `/opt/homebrew/bin` dan `/usr/local/bin`. Anda dapat menetapkan variabel `TECTONIC` atau `PANDOC` ke executable yang benar untuk terminal tersebut.
- **Times New Roman tidak ditemukan:** periksa/validasi font melalui Font Book, kemudian mulai ulang VS Code. Template sengaja menghentikan build agar font tidak berganti tanpa diketahui.
- **PDF tidak berubah:** baca panel Output → LaTeX Workshop dan `build/laporan.log`. PDF dari build sebelumnya mungkin masih terbuka ketika build baru gagal.
- **Tabel melewati margin atau referensi `??`:** periksa log, lebar kolom, pasangan `\label`/`\ref`, lalu compile ulang. Berhasil compile belum menjamin layout atau isi benar.
- **Git belum tersedia:** macOS biasanya menawarkan pemasangan Command Line Tools ketika menjalankan Git. Selesaikan instalasi tersebut.

## Windows/Linux

Python build dan sync tidak memakai path perangkat pembuat. Instal Python, Pandoc, Tectonic dan Times New Roman yang berlisensi. Pada Windows, jika perintah interpreter adalah `python`, ganti `python3` menjadi `python` pada konfigurasi VS Code; jalankan `python scripts/build.py`. Pengujian macOS di CI tidak membuktikan seluruh variasi mesin pengguna sudah tercakup.

## Sumber panduan

- [Homebrew Tectonic](https://formulae.brew.sh/formula/tectonic)
- [Homebrew Pandoc](https://formulae.brew.sh/formula/pandoc)
- [LaTeX Workshop: compile dan recipes](https://github.com/James-Yu/LaTeX-Workshop/wiki/Compile)
- [Apple: memasang dan memvalidasi font](https://support.apple.com/guide/font-book/install-and-validate-fonts-fntbk1000/mac)
