# Catatan verifikasi

Versi awal: 30 Desember 2026.

- Template contoh dikompilasi dengan Tectonic: 16 halaman, tanpa overfull box atau referensi tak terdefinisi.
- Build dari salinan bersih dalam path ber-spasi berhasil; working directory di luar repository juga didukung oleh build script.
- Cover, tabel penelitian terdahulu, indentasi bertingkat, diagram, tabel tanpa garis, rumus, dan footer diperiksa melalui render PDF.
- Pengujian unit/integrasi mencakup DOCX/Markdown, Unicode, gambar dengan spasi, penolakan PDF, gambar eksternal dan traversal, perlindungan format, apply/rollback, konflik edit manual, snapshot berubah, serta kegagalan pencatatan status.
- Pada Windows: 14 pengujian, 13 lulus, 1 dilewati karena hak symlink tidak tersedia. GitHub Actions menguji ulang pada runner macOS.
- Tidak ada isi penelitian, wawancara, aset instansi, font, atau kredensial yang disalin dari proyek naskah pribadi. PDF contoh memakai identitas placeholder.

Peringatan underfull box pada placeholder/teks contoh dapat muncul karena kata tidak dipenggal otomatis. Pengguna tetap perlu memeriksa layout setelah mengganti isi. Dukungan macOS pada perangkat pengguna bergantung pada instalasi font dan tool yang dijelaskan di MACOS.md; hasil runner tidak mewakili seluruh konfigurasi Mac.

## Penyesuaian UPNVJ, 30 Desember 2026

Bagian ini menggantikan jumlah halaman dan pengujian versi awal di atas.

- Template contoh: 22 halaman, tanpa overfull box atau referensi tak terdefinisi, dibangun di Windows.
- Varian tanpa Daftar Simbol, dengan logo, dan dengan Tectonic dari `tools/`: 20 halaman, berhasil.
- 15 pengujian: 14 lulus, 1 dilewati karena hak symlink tidak tersedia.
- Perbaikan: teks setelah halaman landscape dan paragraf tepat sebelum tabel kini tetap 1,5 spasi.
- Belum diuji: build versi ini di macOS dan instalasi dari nol di komputer Windows lain.
