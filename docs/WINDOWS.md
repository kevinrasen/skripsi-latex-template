# Windows: instalasi dan live preview

## Persiapan

1. Pasang [VS Code](https://code.visualstudio.com/), [Git](https://git-scm.com/), dan [Python](https://www.python.org/downloads/) 3.10 atau lebih baru.
2. Unduh Tectonic dari [halaman rilis resmi](https://tectonic-typesetting.github.io/latest.html) (arsip untuk Windows), lalu ekstrak `tectonic.exe` ke folder `tools/` di dalam proyek. PATH tidak perlu diubah dan folder ini diabaikan Git.
3. Pasang Pandoc bila ingin mengimpor draft Word, lalu buka ulang terminal:

   ```powershell
   winget install --source winget --exact --id JohnMacFarlane.Pandoc
   ```

4. Pastikan **Times New Roman** (Regular, Bold, Italic, Bold Italic) ada di Settings > Personalization > Fonts.
5. Periksa perangkat dan lakukan build pertama dari terminal di folder proyek. Build pertama membutuhkan internet untuk mengunduh paket TeX.

   ```powershell
   python scripts/build.py --doctor
   python scripts/build.py
   ```

## VS Code

Pasang ekstensi **LaTeX Workshop** yang direkomendasikan. Konfigurasi bawaan memanggil `python3`. Jalankan `python3 --version` di terminal:

- Muncul nomor versi: tidak ada yang perlu diubah.
- Tidak dikenali atau membuka Microsoft Store: ganti `"command": "python3"` menjadi `"command": "python"` di `.vscode/settings.json`. Tugas di `.vscode/tasks.json` sudah memakai `python` di Windows.

Tekan `Ctrl+Shift+P`, pilih **LaTeX Workshop: View LaTeX PDF file**, lalu letakkan tab PDF di sebelah editor. PDF diperbarui setelah berkas `.tex` disimpan dan build selesai.

## Jika build tidak berjalan

- **Tectonic belum ditemukan:** pastikan letaknya tepat di `tools\tectonic.exe`, bukan di subfolder hasil ekstrak.
- **Pandoc belum ditemukan:** buka ulang terminal dan VS Code setelah instalasi.
- **`Fontconfig error: Cannot load default config file`:** pesan ini dapat diabaikan bila build tetap menghasilkan PDF.
- **PDF tidak dapat ditulis:** tutup PDF di Adobe Reader atau aplikasi lain yang mengunci berkas.
- **PDF tidak berubah:** baca Output → LaTeX Workshop dan `build\laporan.log`.

Pada panduan lain, ganti `python3` menjadi `python` bila perintah tersebut yang tersedia di komputer Anda.

Sumber: [instalasi Tectonic](https://tectonic-typesetting.github.io/book/latest/installation/) dan [instalasi Pandoc](https://pandoc.org/installing.html).
