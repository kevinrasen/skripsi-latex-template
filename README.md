# Template skripsi LaTeX UPNVJ — impor draft & live preview

Template berbahasa Indonesia untuk mahasiswa UPN “Veteran” Jakarta yang ingin menulis skripsi di LaTeX melalui VS Code, dari nol atau dari draft yang sudah ada. Tersedia panduan untuk macOS dan Windows.

**Ini template komunitas, bukan template resmi universitas.** Profil format mengikuti naskah kerja yang dikembangkan dengan acuan UPNVJ. Periksa kesesuaiannya dengan pedoman program studi dan arahan pembimbing Anda.

## Mulai cepat

Yang diperlukan: VS Code, LaTeX, dan font Times New Roman. AI agent (Codex, Claude Code, atau sejenisnya) bersifat opsional, tetapi memudahkan. **Python dan Pandoc hanya diperlukan untuk mengimpor draft Word.**

1. Klik **Use this template → Create a new repository**. Pilih **Private** bila naskah atau data penelitian belum boleh dibagikan. Clone repository Anda, atau unduh lewat **Code → Download ZIP** bila tidak memakai Git.
2. Pasang salah satu LaTeX bila belum ada. Rinciannya di **[Panduan Windows](docs/WINDOWS.md)** dan **[Panduan macOS](docs/MACOS.md)**.
3. Buka **folder proyek** di VS Code, lalu pasang ekstensi **LaTeX Workshop** yang direkomendasikan.
4. Buka `laporan.tex`. Tekan `Ctrl+Shift+P` (Mac: `Cmd+Shift+P`), pilih **LaTeX Workshop: Build with recipe**, lalu pilih sesuai LaTeX Anda. Pilihan terakhir dipakai lagi setiap berkas disimpan.

   | LaTeX yang terpasang | Recipe |
   | --- | --- |
   | TeX Live atau MacTeX | 1. TeX Live / MacTeX |
   | MiKTeX | 2. MiKTeX |
   | Tectonic (di PATH) | 3. Tectonic |
   | Tectonic di folder `tools/`, atau ragu, dan ada Python | 4. Python, pilih otomatis |

5. Pilih **LaTeX Workshop: View LaTeX PDF file**. Hasilnya berada di `build/laporan.pdf`.
6. Isi `src/identitas.tex`, lalu mulai menulis di `bab/`.

## Mulai dengan AI agent

Buka folder proyek, lalu kirim prompt ini ke agent:

> Baca dan jalankan prompts/00-mulai-dari-nol.md.

Agent akan memeriksa perangkat, menanyakan identitas Anda, membuat PDF pertama, lalu melanjutkan ke draft atau Bab I. Aturan kerjanya ada di `AGENTS.md`; `CLAUDE.md` mengarahkan Claude Code ke berkas yang sama.

## Sudah punya draft?

Impor memerlukan Python 3.10+ dan [Pandoc](https://pandoc.org/installing.html). Salin draft ke `inbox/` atau lampirkan draft melalui agent dan minta disimpan ke folder tersebut. Kemudian kirim prompt berikut:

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
- Times New Roman 12 pt, isi 1,5 spasi, awal paragraf segaris dengan teks judul subbab, jarak setelah paragraf 6 pt.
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

GitHub Actions menguji importer serta build dengan Tectonic (macOS) dan TeX Live (Windows dan macOS). MiKTeX belum diuji otomatis. Sumber dan script berlisensi MIT. Atribusi template asal **2black0 (2025)** dipertahankan di [NOTICE.md](NOTICE.md) dan [licenses/UPSTREAM-MIT.txt](licenses/UPSTREAM-MIT.txt). Font, merek, dan materi skripsi pengguna memiliki hak/lisensi masing-masing. Data penelitian pribadi dari proyek pembuat tidak termasuk paket ini.
