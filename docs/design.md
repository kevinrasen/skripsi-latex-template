# Rancangan template

Disetujui melalui permintaan pengguna 30 Desember 2026: repository baru yang dapat digunakan mahasiswa lain, format sama dengan proyek naskah, dukungan macOS, dan impor pekerjaan yang sudah ada.

Template berdiri sendiri dengan Bab I–V contoh, identitas terpusat, pengaturan format terpisah, serta rules untuk agen. Tidak membawa isi penelitian, wawancara, logo kampus, font berlisensi, kredensial, atau riwayat Git proyek asal. Lisensi MIT asal dipertahankan.

Tectonic + Python 3.10+ + Pandoc dipasang melalui Homebrew. VS Code LaTeX Workshop memakai build Python lintas platform, path relatif, dan SyncTeX. Times New Roman wajib tersedia; pergantian font tidak dilakukan diam-diam.

Sinkronisasi adalah alur terarah: sumber DOCX/Markdown/TXT → staging lokal → usulan isi bab → review diff → apply dengan pemeriksaan hash dan cadangan. Tidak ada sinkronisasi dua arah otomatis Word–LaTeX. PDF harus ditinjau/ditranskripsi terpisah. Struktur bab/sitasi/tabel kompleks diperiksa oleh pengguna atau agen sebelum diterapkan.

Importer menyimpan sumber beserta hash, teks Markdown, LaTeX hasil konversi, media, dan laporan unsur yang membutuhkan tinjauan. Dokumen sumber merupakan data, bukan instruksi untuk agen. Apply hanya mengizinkan isi bab, identitas, pustaka, lampiran, dan gambar; tidak boleh menimpa konfigurasi format atau kode. Konflik perubahan manual menghentikan seluruh apply. Rollback juga memeriksa perubahan setelah apply.

Publikasi sebagai repository publik GitHub Template sesuai tujuan berbagi. Repository skripsi pribadi tidak diubah atau didorong ke GitHub pada pekerjaan ini.

## Penyesuaian UPNVJ (disetujui pengguna 30 Desember 2026)

- Tujuan: template khusus mahasiswa UPNVJ yang mengikuti format terakhir naskah pembuat. Pilihan template umum tidak diambil karena seluruh format berasal dari UPNVJ.
- Sampul: judul, logo, nama/NIM, prodi, fakultas, universitas, kota, tahun. Kampus dan FIK terisi; logo ditambahkan pengguna.
- Daftar Simbol digambar dengan TikZ dan dapat dimatikan.
- Contoh: sumber gambar, tabel panjang, landscape, keterangan rumus, sitasi dan pustaka fiktif bertanda.
- Aturan bahasa dan panduan Windows ditambahkan. Impor draft tetap.
- Di luar cakupan: halaman pengesahan dan pernyataan keaslian, karena belum ada contoh resminya.

## Kemudahan pengguna baru (disetujui pengguna 30 Desember 2026)

- Pengguna dengan VS Code, AI agent, dan LaTeX dapat langsung mulai. Build mendukung TeX Live, MacTeX, MiKTeX, dan Tectonic; Python dan Pandoc hanya untuk impor.
- Prompt mulai dari nol dan CLAUDE.md ditambahkan.
- Awal paragraf segaris dengan teks judul pada semua level; baris berikutnya tetap di batas kiri level tersebut.
