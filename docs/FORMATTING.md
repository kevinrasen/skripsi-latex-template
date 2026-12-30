# Aturan format

Profil aktif berada di `format/upnvj.tex`. Nilainya disalin dari konfigurasi naskah kerja lalu dipisahkan dari materi penelitian. Template komunitas ini perlu dicocokkan kembali dengan pedoman resmi institusi pengguna.

| Elemen | Aturan |
| --- | --- |
| Kertas | A4, satu sisi |
| Margin portrait | kiri 4 cm; kanan/atas/bawah 3 cm |
| Font | Times New Roman 12 pt |
| Isi | 1,5 spasi, indentasi baris pertama 1,27 cm, setelah paragraf 6 pt |
| Heading | 12 pt bold; sebelum 12 pt, sesudah 6 pt untuk subbab |
| Level | section 0 cm, subsection 1 cm, subsubsection 2 cm |
| Footer | nomor halaman tengah; cover tanpa nomor |
| Penomoran | bab Arab; gambar/tabel per bab; bagian awal Romawi kecil |
| Caption | 12 pt, spasi tunggal, tengah; tabel di atas, gambar di bawah |
| Tabel | lebar mengikuti isi, tanpa pemenggalan kata otomatis |
| Pustaka manual | spasi tunggal, hanging indent 0,75 cm, setelah entri 6 pt |

## Heading dan isi bertingkat

```tex
\section{Judul Section}
Paragraf level utama.
\begin{thesisscope}{1cm}
\subsection{Judul Subsection}
Paragraf dan elemen lain mengikuti indentasi satu sentimeter.
\begin{thesisscope}{2cm}
\subsubsection{Judul Subsubsection}
Paragraf level dua sentimeter.
\end{thesisscope}
\end{thesisscope}
```

Parameter scope adalah indentasi absolut, bukan tambahan. Tutup scope sebelum berpindah ke section/chapter berikutnya. Jangan menambahkan `\hspace` pada setiap paragraf.

## Bahasa Inggris dan penomoran

Gunakan `\emph{use case}` pada istilah Inggris; kata Indonesia tetap tegak. Nama produk, nama orang, singkatan, dan identifier kode tidak diperlakukan otomatis sebagai istilah Inggris. Identifier kode dapat memakai `\texttt{...}`.

```tex
\caption{\emph{Activity Diagram} Pengelolaan Data}
\label{fig:aktivitas-data}
```

Rujuk `Gambar~\ref{fig:aktivitas-data}`; jangan mengetik nomor gambar secara manual. Judul narasi campuran tidak dimiringkan seluruhnya.

## Tabel dan gambar

Panggil `\ThesisTableSetup` dalam grup sebelum tabel. Rumus lebar kolom harus memperhitungkan `\tabcolsep` dan garis. Gunakan `longtable` untuk tabel panjang; ulangi header dengan `\endfirsthead`/`\endhead` bila diperlukan. Contoh tabel bergaris ada di Bab II, tanpa garis di Bab III.

```tex
\begin{thesisfigure}
\includegraphics[width=\linewidth,height=0.65\textheight,keepaspectratio]{gambar/alur.pdf}
\caption{Alur Penelitian}\label{fig:alur}
\end{thesisfigure}
```

Untuk diagram lebar gunakan `landscape` dari pdflscape. Penomoran halaman landscape sudah diatur profil. Gunakan label sumber gambar yang benar; jangan menulis “dokumentasi penulis” jika aset berasal dari publikasi lain. `\ThesisFigureSource{...}` tersedia bila sumber perlu dicantumkan.

`\ThesisProcedureStep{Judul langkah.}{Uraian.}` digunakan dalam `enumerate` untuk menjaga judul dan uraian singkat bersama. Hindari uraian satu butir yang lebih panjang dari satu halaman.

## Referensi

Default memakai `src/pustaka.tex` agar materi hasil impor dapat ditinjau tanpa mengasumsikan gaya sitasi kampus. Masukkan referensi asli, bukan placeholder. Untuk BibTeX, isi `referensi/pustaka.bib`, gunakan `\citep{key}`/`\citet{key}`, lalu ganti blok `\chapter*{DAFTAR PUSTAKA}` beserta `thesisbibliography` di `laporan.tex` dengan:

```tex
\renewcommand{\bibname}{DAFTAR PUSTAKA}
\bibliographystyle{apalike}
\bibliography{referensi/pustaka}
```

Sesuaikan gaya dan entri daftar isi dengan pedoman kampus. Penggunaan BibTeX perlu pemeriksaan layout tersendiri; profil pustaka manual tidak otomatis berlaku pada `thebibliography`.
