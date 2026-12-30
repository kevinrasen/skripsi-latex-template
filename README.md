# Template skripsi LaTeX UPNVJ — impor draft & live preview

Template berbahasa Indonesia untuk mahasiswa UPN “Veteran” Jakarta yang sudah memiliki draft dan ingin melanjutkan penulisannya di LaTeX melalui VS Code dan Codex. Tersedia panduan untuk macOS dan Windows.

**Ini template komunitas, bukan template resmi universitas.** Profil format mengikuti naskah kerja yang dikembangkan dengan acuan UPNVJ. Periksa kesesuaiannya dengan pedoman program studi dan arahan pembimbing Anda.

## Mulai di Windows

Ikuti **[Panduan Windows](docs/WINDOWS.md)**, lalu isi `src/identitas.tex`.

## Mulai di Mac

1. Klik **Use this template → Create a new repository**. Pilih **Private** jika akan menyimpan draft/data penelitian yang belum boleh dibagikan. Clone repository Anda, lalu buka foldernya di VS Code.
2. Pasang [Homebrew](https://brew.sh/) dan jalankan:

   ```sh
   brew install python tectonic pandoc
   ```

3. Pastikan **Times New Roman** tersedia di Font Book, termasuk Regular, Bold, Italic, dan Bold Italic. Gunakan sumber font yang berlisensi. Template tidak menyertakan atau mengganti font tersebut otomatis.
4. Pasang ekstensi **LaTeX Workshop** yang direkomendasikan VS Code. Di terminal folder proyek:

   ```sh
   python3 scripts/build.py --doctor
   python3 scripts/build.py
   ```

5. Buka `laporan.tex`. Dari Command Palette, pilih **LaTeX Workshop: View LaTeX PDF file**, lalu letakkan tab PDF di sebelah editor. Setiap penyimpanan `.tex` memicu build; preview diperbarui setelah build berhasil.

Hasil berada di `build/laporan.pdf`. Build pertama membutuhkan internet untuk paket TeX. Petunjuk instalasi, font, PATH, dan pemecahan masalah: **[Panduan macOS](docs/MACOS.md)**.

## Sudah punya draft? Mulai dari sini

Salin draft ke `inbox/` atau lampirkan draft melalui Codex dan minta disimpan ke folder tersebut. Kemudian kirim prompt berikut:

> Baca AGENTS.md dan docs/SINKRONISASI.md. Impor draft saya dari inbox/ ke staging menggunakan scripts/sync.py. Petakan seluruh bagian ke template LaTeX, pertahankan isi dan sumber aslinya, serta catat bagian yang belum dapat dipastikan. Buat proposal per bab, tampilkan ringkasan perubahan dan diff sebelum apply. Setelah saya menyetujui, terapkan melalui sync.py, compile, lalu periksa PDF. Jangan mengarang data atau referensi dan jangan mengubah format template.

**DOCX, Markdown, dan TXT** dapat dikonversi ke staging. **PDF/scan** dipakai sebagai referensi dan membutuhkan ekstraksi/OCR serta pemeriksaan tambahan; alat impor tidak menjanjikan konversi PDF sempurna.

Alur kerja:

```text
draft asli → impor ke staging → pemetaan bab + pemeriksaan isi
           → proposal → review diff → apply → compile → cek PDF
```

Impor menghasilkan teks dan media, bukan langsung mengganti seluruh skripsi. Codex/pengguna menyusun hasil konversi ke struktur bab. Tabel kompleks, rumus, sitasi, gambar, penomoran manual, dan heading Word harus diperiksa. Sinkronisasi berikutnya membandingkan draft baru dengan LaTeX aktif; perubahan manual dilindungi dengan hash dan snapshot rollback.

Langkah manual: **[Sinkronisasi & rollback](docs/SINKRONISASI.md)**. Prompt untuk setiap tahap tersedia di **[prompts/](prompts/)**.

## Berkas yang disunting

| Berkas/folder | Kegunaan |
| --- | --- |
| `src/identitas.tex` | Judul, nama, NIM, prodi, tahun; kampus dan FIK sudah terisi |
| `gambar/logo-upnvj.png` | Logo sampul; tambahkan sendiri dari sumber resmi |
| `src/simbol.tex` | Daftar Simbol; dapat dimatikan di `laporan.tex` |
| `bab/bab1.tex` … `bab/bab5.tex` | Isi penelitian |
| `src/abstrak.tex`, `src/lampiran.tex` | Abstrak dan lampiran |
| `src/pustaka.tex` | Daftar pustaka manual; opsi BibTeX dijelaskan dalam panduan |
| `gambar/` | Gambar yang sudah diperiksa untuk naskah |
| `format/` | Konfigurasi format; bukan tempat mengisi penelitian |
| `inbox/`, `staging/`, `.sync/` | Sumber impor, proposal, dan cadangan lokal; diabaikan Git |
| `AGENTS.md` | Aturan kerja untuk Codex/agen AI |

## Format yang disediakan

- A4, margin kiri 4 cm; kanan, atas, dan bawah 3 cm.
- Times New Roman 12 pt, isi 1,5 spasi, indentasi awal paragraf 1,27 cm, jarak setelah paragraf 6 pt.
- Judul bertingkat `1.1.`, `1.1.1.`, `1.1.1.1.`; isi level subbab mengikuti indentasi 0/1/2 cm.
- Bab Arab; daftar awal Romawi kecil; nomor halaman di tengah bawah.
- Gambar dan tabel bernomor per bab; caption menulis istilah Inggris dengan `\emph{...}`.
- Tabel tidak melampaui lebar isi; pemenggalan kata otomatis dinonaktifkan.
- Daftar Simbol UML (use case, activity, sequence, class).
- Contoh tabel penelitian terdahulu, tabel tanpa garis, tabel panjang, gambar bersumber, halaman landscape, rumus dengan keterangan, sitasi, pustaka, dan lampiran. Contoh sitasi dan pustaka bersifat fiktif; hapus sebelum naskah digunakan.

Lihat **[aturan dan contoh formatting](docs/FORMATTING.md)** dan **[contoh PDF](examples/template.pdf)**. Logo tidak disertakan. Halaman pengesahan, pernyataan keaslian, dan format institusi khusus harus disesuaikan sendiri dengan pedoman resmi.

## Batas sinkronisasi

Tidak ada sinkronisasi dua arah otomatis antara Word dan LaTeX. Tentukan draft sumber untuk setiap sesi revisi, tinjau usulan, lalu lanjutkan penyuntingan LaTeX sebagai sumber aktif. Perintah `plan` menyimpan snapshot; `apply` menolak jika berkas aktif berubah; `rollback` menolak jika akan menimpa revisi yang dibuat setelah apply. Mekanisme ini melindungi berkas, sedangkan kebenaran pemetaan isi tetap memerlukan tinjauan manusia.

Jangan menjalankan proses apply bersamaan dengan edit/save pada berkas yang sama. Simpan backup terpisah; `.sync/` bersifat lokal dan tidak ikut Git.

## Pengujian dan lisensi

```sh
python3 -m unittest discover -s tests -v
```

GitHub Actions menguji importer dan build pada macOS. Sumber dan script berlisensi MIT. Atribusi template asal **2black0 (2025)** dipertahankan di [NOTICE.md](NOTICE.md) dan [licenses/UPSTREAM-MIT.txt](licenses/UPSTREAM-MIT.txt). Font, merek, dan materi skripsi pengguna memiliki hak/lisensi masing-masing. Data penelitian pribadi dari proyek pembuat tidak termasuk paket ini.
