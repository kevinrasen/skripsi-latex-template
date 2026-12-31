# Catatan verifikasi

Versi template: commit `439591c`, 30 Desember 2026. Hasil lengkap: [GitHub Actions](https://github.com/kevinrasen/skripsi-latex-template/actions/runs/52735558586).

| Perangkat | Build PDF | Pengujian impor, apply, rollback |
| --- | --- | --- |
| macOS + Tectonic | Lulus | Lulus, termasuk impor DOCX dengan Pandoc |
| macOS + TeX Live | Lulus, dengan dan tanpa Python | Lulus; pengujian yang memerlukan Pandoc dilewati bila Pandoc tidak ada |
| Windows + TeX Live | Lulus, dengan dan tanpa Python | Lulus; pengujian yang memerlukan Pandoc dilewati bila Pandoc tidak ada |
| Windows + Tectonic | Lulus di komputer pembuat | Lulus, termasuk impor DOCX; satu pengujian symlink dilewati |
| MiKTeX | Belum diuji | Belum diuji |

- PDF contoh: 22 halaman, dibuat dengan Tectonic di Windows, tanpa overfull box atau referensi tak terdefinisi. Tampilannya diperiksa per halaman.
- Hasil build di macOS dan TeX Live diperiksa dari keberhasilan kompilasi, bukan dari tampilan setiap halaman.
- Ekstensi LaTeX Workshop di VS Code belum diuji otomatis; yang diuji adalah perintah yang setara.
- Contoh sitasi dan pustaka bersifat fiktif. Tidak ada isi penelitian, wawancara, font, logo, atau kredensial dari naskah pribadi pembuat.

Pengguna tetap perlu memeriksa layout setelah mengganti isi dan mencocokkannya dengan pedoman program studi.
