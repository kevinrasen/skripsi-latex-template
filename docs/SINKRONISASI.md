# Impor, sinkronisasi, dan rollback

## 1. Simpan sumber

Salin draft ke `inbox/draft.docx`. Folder ini diabaikan Git. Lampiran dalam percakapan Codex belum tentu berada di folder proyek; minta agen menyalinnya sebelum menjalankan impor.

```sh
python3 scripts/sync.py import "inbox/draft.docx"
```

Hasilnya berupa `staging/<session>/` berisi salinan sumber, hash SHA-256, `document.json`, `draft.md`, `draft.tex`, media, `manifest.json`, `REVIEW.md`, dan folder `proposal/`. Tidak ada bab aktif yang ditimpa. Untuk Markdown gunakan `.md`; TXT dibaca sebagai Markdown sederhana. Gambar eksternal tidak diunduh otomatis. Simpan gambar lokal dengan path relatif terlebih dahulu.

Pandoc mengubah struktur dokumen, tetapi tidak menjamin semua unsur Word dapat dipertahankan. PDF/scan tidak diterima oleh command impor ini; mintalah DOCX sumber atau gunakan ekstraksi/OCR dengan tinjauan halaman. Gambar vektor EMF/WMF/SVG dari Word mungkin perlu diekspor ke PDF/PNG sebelum masuk naskah.

## 2. Susun proposal bersama Codex

Gunakan `prompts/01-impor-draft.md`. Petakan sumber ke Bab I–V berdasarkan isinya; jangan membagi bab hanya dari nomor halaman. Catat pemetaan dan bagian yang belum pasti di `staging/<session>/REVIEW.md`.

Susun **berkas lengkap** yang akan menggantikan berkas aktif, bukan potongan diff:

```text
staging/<session>/proposal/
  bab/bab1.tex
  bab/bab2.tex
  src/identitas.tex
  gambar/alur-penelitian.png
```

Masukkan hanya berkas yang perlu berubah. Tidak adanya suatu berkas di proposal tidak menghapusnya dari proyek. Jangan menaruh README atau catatan tinjauan di dalam `proposal/`, karena hanya isi naskah dan gambar yang diterima. Berkas format dan script dilindungi dari apply.

Media pada hasil impor masih menunjuk staging. Salin media yang digunakan ke `proposal/gambar/`, lalu ubah path LaTeX menjadi `gambar/<nama>`. Heading Word dan caption bernomor manual harus dinormalisasi ke `\chapter`, `\section`, `\caption`, `\label`, serta `\ref`. Tambahkan `thesisscope` sesuai level. Periksa sitasi dan pustaka; tidak ada pencarian atau pembuatan referensi otomatis.

## 3. Lihat perbedaan

```sh
python3 scripts/sync.py plan staging/<session>/proposal
```

Ganti `<session>` dengan nama folder yang dicetak importer. Perintah menghasilkan ID plan dan `.sync/plans/<id>/changes.diff`. Baca diff dan ringkasan sebelum menerapkan. Plan menyimpan versi sebelum/sesudah secara lokal; mengubah proposal sesudah plan dibuat tidak mengubah snapshot plan. Buat plan baru untuk proposal yang direvisi.

## 4. Terapkan dan periksa

```sh
python3 scripts/sync.py apply <id>
python3 scripts/build.py
```

Ganti `<id>` dengan ID plan yang dicetak. Jika isi aktif berubah sejak plan dibuat, seluruh apply ditolak. Gabungkan revisi terbaru ke proposal dan buat plan baru; jangan menghapus pemeriksaan hash. Jangan menyunting berkas yang sama bersamaan dengan apply.

Periksa PDF: margin, judul, paragraf, tabel, gambar, rumus, sitasi, daftar isi, dan nomor halaman. Jangan menganggap build berhasil sebagai bukti seluruh isi sudah tersinkron dengan benar.

## 5. Kembali ke versi sebelumnya

```sh
python3 scripts/sync.py rollback <id>
python3 scripts/build.py
```

Rollback mengembalikan berkas yang diubah plan tersebut dan menghapus aset baru dari plan itu. Jika ada edit manual setelah apply, rollback ditolak supaya edit tersebut tidak hilang. Simpan edit manual atau buat proposal pemulihan baru. Untuk beberapa apply berturut-turut, rollback dilakukan dari plan terakhir terlebih dahulu.

Snapshot `.sync/` tidak diunggah. Cadangkan folder proyek secara terpisah. Setelah hasil ditinjau, pengguna dapat commit/push naskah ke repository pribadinya. Template tidak melakukan commit atau push otomatis.

## Sinkronisasi draft berikutnya

Impor draft baru sebagai sesi baru. Bandingkan dengan sumber sesi sebelumnya dan LaTeX aktif, lalu susun proposal gabungan. Jangan mengganti seluruh bab hanya karena draft Word memiliki tanggal lebih baru. Jika kedua versi mengubah paragraf yang sama secara berbeda, tampilkan konflik isi kepada pengguna.

## Batas teknis

Proteksi hash mencegah overwrite terhadap versi aktif yang berubah setelah plan. Proteksi ini bukan merge semantik dan bukan transaksi filesystem yang tahan mati listrik. Pada kegagalan I/O normal, apply mencoba memulihkan berkas yang sudah diubah; snapshot tetap tersedia untuk pemulihan manual. Hindari apply bersamaan dan backup sebelum revisi besar.

Pandoc: [model konversi dan batasan representasi format](https://pandoc.org/MANUAL.html).
