# Windows: instalasi dan live preview

## Persiapan

1. Pasang [VS Code](https://code.visualstudio.com/).
2. Pilih **salah satu** LaTeX. Bila sudah ada, lewati langkah ini.
   - **[TeX Live](https://www.tug.org/texlive/windows.html):** lengkap, tetapi unduhannya besar. Pakai recipe 1. Pada instalasi yang tidak penuh, tambahkan dukungan bahasa Indonesia: `tlmgr install babel-indonesian`.
   - **[MiKTeX](https://miktex.org/download):** izinkan pemasangan paket otomatis (*install missing packages on-the-fly*). Pakai recipe 2.
   - **[Tectonic](https://tectonic-typesetting.github.io/latest.html):** paling ringan. Ekstrak `tectonic.exe` ke folder `tools/` di proyek lalu pakai recipe 4 (memerlukan Python), atau tambahkan ke PATH dan pakai recipe 3.
3. Pastikan **Times New Roman** (Regular, Bold, Italic, Bold Italic) ada di Settings > Personalization > Fonts.
4. Hanya untuk impor draft Word: pasang [Python](https://www.python.org/downloads/) 3.10 atau lebih baru, lalu Pandoc:

   ```powershell
   winget install --source winget --exact --id JohnMacFarlane.Pandoc
   ```

Tutup dan buka ulang VS Code setelah memasang perangkat. Bila Python tersedia, `python scripts/build.py --doctor` menunjukkan perangkat yang terdeteksi.

## VS Code

Pasang ekstensi **LaTeX Workshop** yang direkomendasikan. Buka `laporan.tex`, tekan `Ctrl+Shift+P`, pilih **LaTeX Workshop: Build with recipe**, lalu pilih recipe sesuai langkah 2. Pilihan ini diingat. Build pertama dapat lebih lama dan membutuhkan internet pada MiKTeX dan Tectonic.

Recipe 4 memanggil `python3`. Bila perintah itu tidak dikenali atau membuka Microsoft Store, ganti `"command": "python3"` menjadi `"command": "python"` di `.vscode/settings.json`.

Tekan `Ctrl+Shift+P`, pilih **LaTeX Workshop: View LaTeX PDF file**, lalu letakkan tab PDF di sebelah editor. PDF diperbarui setelah berkas `.tex` disimpan dan build selesai.

## Jika build tidak berjalan

- **`latexmk` gagal karena Perl tidak ada (MiKTeX):** pakai recipe 2.
- **Berkas `.sty` tidak ditemukan:** pasang paketnya lewat MiKTeX Console atau `tlmgr install <paket>`.
- **Tectonic belum ditemukan:** pastikan letaknya tepat di `tools\tectonic.exe`, bukan di subfolder hasil ekstrak.
- **Pandoc belum ditemukan:** buka ulang terminal dan VS Code setelah instalasi.
- **`Fontconfig error: Cannot load default config file`:** pesan ini dapat diabaikan bila build tetap menghasilkan PDF.
- **PDF tidak dapat ditulis:** tutup PDF di Adobe Reader atau aplikasi lain yang mengunci berkas.
- **PDF tidak berubah:** baca Output → LaTeX Workshop dan `build\laporan.log`.

Pada panduan lain, ganti `python3` menjadi `python` bila perintah tersebut yang tersedia di komputer Anda.

Sumber: [instalasi Tectonic](https://tectonic-typesetting.github.io/book/latest/installation/) dan [instalasi Pandoc](https://pandoc.org/installing.html).
