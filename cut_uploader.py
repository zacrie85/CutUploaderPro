# -*- coding: utf-8 -*-
"""
============================================================
  CUTUPLOADER PRO  v8.4.6  -  MACRO STUDIO EDITION
  (Tema MERAH-PUTIH MODERN + Sidebar Navigasi)
  Aplikasi desktop otomasi klik + uploader video batch
  khusus untuk situs CutMotions (Kwai)
------------------------------------------------------------
  DUA MODE DALAM SATU APLIKASI (pilih lewat MENU DI KIRI):

  1. STUDIO MAKRO  (BARU v5.0)
     Editor alur kerja bebas ala Jitbit Macro Recorder:
     - Bagian ATAS: semua jenis aksi jadi MENU tersendiri
       (+ Klik Titik, + Jeda, + Cari Gambar, + Ketik Teks,
        + Tekan Tombol, + Scroll, + Catatan, + Ulangi)
     - Bagian BAWAH: tabel ALUR KERJA kosong - susun urutan
       klik-per-klik sendiri satu per satu
     - Setiap langkah punya panel PROPERTI sendiri (posisi,
       jumlah klik, teks, jeda, gambar referensi, dll)
     - Langkah bisa DISALIN / DITEMPEL / DIHAPUS / DIURUTKAN
     - CARI GAMBAR: hasil pencarian bisa LANGSUNG DIKLIK atau
       hanya DIPINDAH kursor tanpa klik
     - Blok ULANGI-MULAI ... ULANGI-AKHIR untuk mengulang
       sepotong alur (mis. caption per baris video)
     - Placeholder teks: {caption} {video} {no} {jumlah}
     - Makro disimpan/muat ke file JSON + auto-save
     - v5.1: POTONG GAMBAR kini LANGSUNG DI LAYAR - layar
       dibekukan fullscreen, tinggal SERET kotak di area yang
       diinginkan (hanya area itu yang disimpan). Setiap
       potongan jadi file BARU, jadi CARI GAMBAR bisa dipakai
       berkali-kali dengan referensi berbeda-beda
     - v5.2: 2 MENU BARU - ISI TANGGAL-JAM (mengisi kolom
       tanggal-jam rilis, nilainya dari tab CutMotions atau
       ketik sendiri) dan ISI VIDEO & CAPTION (mengisi jumlah
       video, atau caption dasar + nama video yang diambil)
     - v5.3: CARI GAMBAR TANPA X,Y - gambar referensi dicari
       lalu LANGSUNG DIKLIK; daerah pencariannya diatur lewat
       AREA FOKUS yang dipilih dengan MENYERET kotak di layar
       (opsional - kosong = seluruh layar). Makro lama dengan
       titik acuan X,Y tetap jalan (otomatis jadi area)
     - v5.4: REKAM AKSI - rekam klik/ketikan/scroll LANGSUNG
       jadi langkah makro. Klik ● REKAM AKSI, jendela aplikasi
       tersembunyi, kerjakan aksimu di aplikasi lain (browser,
       form, dll) - SEMUA klik (klik dobel dikenali), huruf/
       angka yang diketik, tombol Enter/Tab/panah, dan gulungan
       mouse terekam otomatis jadi langkah + jeda antar langkah.
       Tekan F8 (atau ESC) untuk berhenti - hasil DITAMBAH di
       akhir alur kerja, tinggal disunting lalu JALANKAN (F6)
     - v5.6: TAMPILAN MODERN "DARK GLASS" - tema navy pekat
       dengan aksen neon dan tombol yang dirapi: MAKSIMAL 7
       TOMBOL per baris, sisanya berurutan di baris bawahnya
     - v5.7: PILIH BANYAK LANGKAH SEKALIGUS - tahan CTRL atau
       SHIFT saat mengklik baris di tabel (Ctrl+Klik = pilih
       tambah/kurang, Shift+Klik = pilih rentang, Ctrl+A = semua)
       lalu SALIN / TEMPEL / HAPUS / AKTIF-MATI berlaku untuk
       SEMUA langkah terpilih sekaligus. Desain makin modern:
       tombol KAPSUL membulat mengkilat, panel bersudut
       membulat, dan header gradien baru
     - v5.8: CARI GAMBAR BEBAS di ALUR CUTMOTIONS (A-J) - bisa
       ditambahkan BERAPAPUN kalinya (dulu sempat terasa
       "mentok 2x" karena nomor internal langkah menabrak
       setelah hapus langkah lalu aplikasi dibuka ulang;
       profil lama yang sudah rusak otomatis DISEMBUHKAN)
     - v5.9: ERROR "JUMLAH VIDEO dan WAKTU harus diisi angka"
       DIPERBAIKI - validasi kini PER KOLOM (pesan menunjuk
       kolom yang salah), koma diterima sebagai desimal
       (mis. 1,5), kolom kosong otomatis dipakai nilai
       standarnya. PLUS: langkah bawaan A-J kini BISA
       DIHAPUS (hilang dari tabel & dilewati saat jalan)
       dan bisa DIKEMBALIKAN lewat klik kanan tabel
     - v6.0: KETIK NAMA FILE DI DIALOG - nama video yang
       diupload PASTI SAMA dengan yang dipakai di caption
       (aplikasi mengetik "nama1.mp4" "nama2.mp4" ... di
       kotak 'Nama file' dialog pilih file; tidak lagi
       bergantung urutan tampil dialog atau riwayat)
     - v6.1: TANPA PILIH FOLDER - cukup PILIH VIDEO...
       (bisa banyak sekaligus, bahkan dari folder berbeda).
       Nama setiap video yang dipilih LANGSUNG TERSIMPAN di
       daftar, dipakai PERSIS untuk caption, lalu daftar itu
       OTOMATIS HILANG setelah caption selesai diproses.
       Karena nama yang diketik di dialog kini PATH LENGKAP,
       dialog boleh terbuka di folder mana pun - urutan
       pilih = urutan upload = urutan caption.
     - v6.2: KARTU VIDEO & CAPTION di STUDIO MAKRO - tab alur
       bebas kini punya kartunya sendiri (sama seperti punya
       alur CutMotions): PILIH VIDEO / TAMBAH VIDEO / HAPUS
       TERPILIH / KOSONGKAN + daftar nama bernomor, JUMLAH
       VIDEO otomatis, CAPTION DASAR + pratinjau, dan kolom
       TANGGAL & JAM RILIS. Langkah ISI TANGGAL-JAM & ISI
       VIDEO & CAPTION bisa mengambil nilainya dari kartu
       Studio ini (pilihan baru "Studio Makro (tab ini)")
       ATAU dari tab CutMotions ATAU tetap - lewat pilihan
       AMBIL DATA DARI: Otomatis / Studio / CutMotions.
       Data kartu ikut tersimpan di makro (auto-save +
       SIMPAN/BUKA MAKRO).
     - v6.3: BACA NAMA VIDEO DI LAYAR (OCR) - SOLUSI caption
       tidak sama dengan video: langkah ISI VIDEO & CAPTION
       bisa pilih ASAL NAMA VIDEO = 'Baca nama di layar (OCR)'.
       Aplikasi MEMBACA tulisan nama video baris yang sedang
       diedit langsung dari layar (user memilih areanya sekali
       dengan menyeret kotak; otomatis bergeser mengikuti
       baris), lalu caption diketik dari nama yang terbaca -
       URUTAN UPLOAD TIDAK BERPENGARUH lagi. Hasil baca yang
       salah sedikit otomatis dicocokkan ke nama video di
       daftar (koreksi AI). Ada tombol TES BACA NAMA untuk
       uji area tanpa jalan. Mesin OCR: RapidOCR (pip install
       rapidocr-onnxruntime) atau Tesseract; bila tidak ada,
       alur tetap jalan dengan cara urutan daftar.
     - v6.4: HASIL BACA OCR DIPOTONG SAMPAI EKSTENSI FILE -
       kalau area bacaan ikut membaca tulisan lain di sekitar
       nama (tanggal, ukuran file, tulisan UI, nama baris
       lain), yang dipakai HANYA bagian sampai ekstensi (.mp4 /
       .mkv / .ts / ...) - apa pun setelahnya otomatis dibuang,
       jadi nama yang masuk ke caption benar-benar bersih.
     - v6.5: PERBAIKAN MENGETIK - di SEMUA box isian (panel
       properti, kartu, WAKTU), kursor tidak lagi "keluar
       otomatis" setelah 1 huruf. Penyebab lama: setiap ketikan
       memperbarui tabel, dan pemulihan seleksi tabel memicu
       event yang MERENDER ULANG panel properti di tengah
       mengetik - box yang sedang dipakai ikut terhancurkan.
       Kini panel hanya dirender ulang bila baris terpilihnya
       benar-benar berubah, jadi mengetik panjang lancar.
     - v6.6: TAMPILAN BARU "MERAH-PUTIH MODERN" - aplikasi
       disegarkan total: tema terang PUTIH BERSIH dengan
       aksen MERAH, SIDEBAR NAVIGASI merah di kiri (logo,
       tombol halaman, chip versi & hint hotkey) menggantikan
       tab di atas, dan tata letak baru 2 KOLOM di kedua
       halaman: kartu pengaturan (VIDEO & CAPTION, WAKTU &
       UNGGAH) pindah ke kolom kiri yang rapi, sementara
       tabel langkah + panel PROPERTI makin lega di kanan.

  2. ALUR CUTMOTIONS (A-J)  -  seperti versi sebelumnya
     Alur otomatis uploader batch CutMotions:
       A  Klik tombol "Jadwal rilis / publikasi"
       B  Klik dropdown "NEGARA"
       C  Pilih negara - klik biasa ATAU pencarian gambar
       D  Klik kolom tanggal, lalu ketik tanggal-jam otomatis
       E  Klik "OKE"
       F  Klik "+ Tambah video" (dialog pilih file terbuka)
       G  Klik bebas berulang (0-500x) dan/atau scroll (0-50x)
       H  Klik video pertama + tahan SHIFT + panah bawah
          (v6.0: ATAU mengetik "nama1.mp4" "nama2.mp4" ...
          persis sesuai daftar caption di kotak 'Nama file';
          v6.1: nama diketik PATH LENGKAP - dialog boleh
          terbuka di folder mana pun)
       H2 Klik bebas (mis. tombol "Buka" pada dialog file)
       I  Caption per video: klik "Edit" -> ketik caption ->
          klik "Konfirmasi" (bergeser turun per baris)
       J  Klik "SUBMIT"
     Klik kanan langkah A-J = SALIN/TEMPEL jadi titik klik
     tambahan; cari gambar bisa diaktifkan di semua langkah.
     - v5.5: SEMUA MENU STUDIO MAKRO kini bisa dimasukkan ke
       alur CUTMOTIONS (A-J)! Tombol "+ TAMBAH LANGKAH" di
       toolbar tab ini (atau klik kanan tabel > Tambah langkah
       STUDIO) menyisipkan KLIK TITIK, JEDA, CARI GAMBAR, KETIK
       TEKS, ISI TANGGAL-JAM, ISI VIDEO & CAPTION, TEKAN TOMBOL,
       SCROLL, CATATAN, dan blok ULANGI-MULAI/AKHIR di posisi
       mana pun di antara langkah A-J. Langkah baru berkode "S"
       di tabel, disunting di panel PROPERTI (posisi, teks,
       gambar referensi, AREA FOKUS, dll), ikut tersimpan di
       profil, dan dijalankan TEPAT di posisinya dalam alur -
       termasuk di dalam fase caption per baris video (geser
       otomatis + placeholder {caption}/{video}/{no}/{jumlah}).
     - v5.6: REKAM AKSI kini juga ada di tab ini! Tombol
       '● REKAM AKSI' merekam klik/ketikan/scrollmu langsung
       jadi langkah di ALUR CUTMOTIONS (A-J) - hasil rekaman
       disisipkan TEPAT SETELAH langkah yang kamu pilih, bisa
       disunting di panel PROPERTI, dan ikut tersimpan di
       profil. Tampilan aplikasi juga kini pakai tema modern
       'DARK GLASS' dengan tombol rapi maksimal 7 per baris.
     - v5.7: PILIH BANYAK LANGKAH (Ctrl/Shift+Klik, Ctrl+A)
       untuk SALIN / TEMPEL / HAPUS massal; tombol kapsul
       membulat + panel bersudut membulat + header gradien.
     - v5.8: CARI GAMBAR bisa ditambah BERAPAPUN kalinya di
       alur ini (perbaikan langkah hilang setelah hapus +
       buka ulang aplikasi; profil lama otomatis disembuhkan).
     - v5.9: SEMUA langkah - termasuk bawaan A-J - bisa
       DIHAPUS manual (dilewati saat alur jalan) dan
       dikembalikan lagi lewat klik kanan tabel.
     - v6.0: KETIK NAMA FILE di dialog pilih file (checkbox
       di kartu VIDEO & CAPTION) - video yang diupload PASTI
       sama dengan nama di caption karena aplikasi mengetik
       nama-nama file dari daftarnya LANGSUNG; urutan tampil
       dialog (nama/tanggal) dan riwayat tidak berpengaruh.
     - v6.1: TIDAK PERLU PILIH FOLDER lagi - klik PILIH
       VIDEO... lalu pilih satu/banyak file video (boleh
       campur folder, boleh ditambah bertahap lewat TAMBAH
       VIDEO). Nama-namanya tersimpan di daftar kartu VIDEO
       & CAPTION, otomatis dipakai di caption PERSIS per
       baris, dan OTOMATIS DIHAPUS dari daftar begitu alur
       selesai (data tidak menumpuk). JUMLAH VIDEO ikut
       terisi sendiri sesuai banyaknya video dipilih.
     - v6.2: tab STUDIO MAKRO punya KARTU VIDEO & CAPTION
       sendiri (lihat daftar v6.2 di atas) - langkah tambahan
       ISI TANGGAL-JAM di alur ini bisa memilih sumber
       "Studio Makro (tab ini)" sehingga tanggal-jam bisa
       diatur terpisah dari kolom D tab ini.
     - v6.3: BACA NAMA VIDEO DI LAYAR (OCR) di fase caption
       (kartu VIDEO & CAPTION dan langkah ISI VIDEO & CAPTION
       gaya Studio) - sebelum mengetik caption tiap baris,
       aplikasi MEMBACA tulisan nama videonya di layar (AI/OCR)
       lalu mengetik caption dari nama itu. Baris (22) yang
       tadi kebagian caption (1) sekarang SELALU dapat caption
       nama dirinya sendiri, berapapun urutan uploadnya.
       TERSIMPAN di profil: centang BACA NAMA VIDEO DI LAYAR,
       AREA NAMA BARIS 1 (seret kotak di layar), tombol TES
       BACA NAMA untuk uji coba baca tanpa menjalankan alur.
     - v6.4: hasil baca OCR kini DIPOTONG SAMPAI EKSTENSI FILE
       (.mp4/.mkv/.ts/...) - tulisan lain yang ikut terbaca di
       sekitar nama (tanggal, ukuran, dsb) otomatis dibuang,
       nama yang masuk caption benar-benar bersih.
     - v6.5: PERBAIKAN MENGETIK - kursor tidak lagi keluar dari
       box setelah 1 huruf (panel properti tidak dirender ulang
       lagi di tengah mengetik; lihat daftar v6.5 di atas).
     - v6.6: desain & tata letak baru "MERAH-PUTIH MODERN":
       sidebar navigasi merah di kiri + kolom pengaturan kiri
       (VIDEO & CAPTION + WAKTU & UNGGAH) + area kerja tabel
       dan PROPERTI yang lebih luas di kanan. Semua fitur
       tetap ada di tempat logisnya; profil & makro lama
       tetap terbaca persis seperti sebelumnya.
     - v7.0: PANEL PROPERTI BISA DIGULIR - begitu isi form
       properti lebih tinggi dari panelnya, bilah gulir kecil
       OTOMATIS muncul di sisi kanan panel PROPERTI LANGKAH
       (persis seperti bilah gulir di aplikasi obrolan); bisa
       ditarik naik-turun, roda mouse ikut menggulir, dan
       bilah menghilang sendiri saat isinya muat. Tidak ada
       lagi bagian form properti yang terpotong.
     - v7.1: bilah gulir yang sama kini juga ada di box ALUR
       KERJA MAKRO (tab Studio): muncul otomatis di sisi kanan
       tabel begitu daftar langkah lebih tinggi dari box-nya,
       bisa ditarik naik-turun, dan hilang sendiri saat daftar
       muat. Roda mouse & tombol GULIR CEPAT tetap berfungsi.
     - v7.2: SCROLLBAR HORIZONTAL (geser ke kiri/ke kanan) di
       kedua tabel langkah & panel PROPERTI LANGKAH: kolom
       tabel yang terpotong di jendela sempit kini bisa
       digeser lewat bilah di bawah tabel (muncul-hilang
       sendiri), isi form properti yang lebih lebar dari
       panel bisa digeser lewat bilah di bawah panel, dan
       Shift+roda mouse menggeser panel ke samping.
     - v7.3: tiga peningkatan sekaligus:
       (1) URUTAN CAPTION bisa DIBALIK di kartu VIDEO &
           CAPTION (kedua tab): pilihan 'Caption - Video'
           (cara lama: #dangdut - melati) atau 'Video -
           Caption' (judul video di depan: melati -
           #dangdut, dipisah 1 spasi + tanda minus + 1
           spasi). Berlaku untuk caption daftar & hasil
           OCR baca nama di layar, ikut tersimpan di
           profil/makro, pratinjau langsung berubah.
       (2) CTRL+C / CTRL+V kini JALAN DI SEMUA TITIK
           aplikasi: di luar tabel = salin/tempel LANGKAH
           (tidak lagi hanya saat tabel aktif - dulu
           itulah sebabnya kadang terasa mati), di dalam
           kotak isian = salin/tempel teks seperti biasa;
           varian CapsLock/Shift (Ctrl+C besar) juga
           ditangkap. Ditambah UNDO: Ctrl+Z membatalkan
           operasi langkah terakhir (tempel/hapus/tambah/
           geser/buka/reset) di tab aktif, Ctrl+Y
           mengulanginya lagi; di kotak isian Ctrl+Z
           mengembalikan isi kotak saat terakhir
           difokuskan. Tersedia juga di menu klik kanan
           tabel & menubar menu Studio.
       (3) Menu BERKAS kini punya SIMPAN (Ctrl+S) -
           menyimpan tab aktif tanpa dialog ke file yang
           sama - dan SIMPAN SEBAGAI (Ctrl+Shift+S) -
           memilih file baru; Studio menyimpan makro,
           CutMotions menyimpan profil.
     - v7.4: pilihan BARU 'Nama video + caption dasar'
           di langkah VIDEO+CAPTION (panel PROPERTI
           LANGKAH, daftar 'YANG DIKETIK OTOMATIS'):
           judul video ditulis DI DEPAN, spasi - minus -
           spasi, lalu caption dasar (mis. 'melati -
           #dangdut'). Pelengkap 'Caption dasar + nama
           video' (#dangdut - melati) yang lama. Pilihan
           ini tetap judul di depan walau kartu VIDEO &
           CAPTION memakai urutan 'Caption - Video', ikut
           mode OCR baca nama di layar, dan tersimpan
           di profil/makro.
     - v7.5: PERBAIKAN BUG OCR - ekstensi file (.mp4)
           kini PASTI tidak ikut dituliskan. Dulu: bila
           OCR menempelkan karakter tepat setelah
           ekstensi (mis. 'melati.mp4.' dengan titik
           di akhir, 'melati.mp4!', 'melati .mp4'),
           pembersih lama tidak mengenalinya dan
           ekstensi ikut ke caption. Kini pembersihan
           pakai pola toleran (spasi/titik/tanda baca
           di sekitar ekstensi otomatis dibuang) +
           lapisan pemeriksa kedua di mesin & caption,
           berlaku di SEMUA jalur OCR (langkah VIDEO+
           CAPTION kedua tab, kartu BACA NAMA VIDEO DI
           LAYAR fase caption, tombol TES BACA NAMA).
           Pesan TES/status kini juga menampilkan nama
           video TANPA .mp4. Nama asli seperti
           'file.mp4x' / 'file.backup' tetap utuh.
     - v7.6: LAYOUT RAMPING (permintaan user, lihat 3 gambar
           referensi): (1) SIDEBAR MERAH KIRI DIHAPUS - konten
           memenuhi jendela; pindah halaman kini lewat MENUBAR,
           teks STUDIO MAKRO / ALUR CUTMOTIONS berada DI SEBELAH
           tombol Bantuan (tanda ● = halaman aktif, ○ = tidak).
           (2) STRIP SEMBUNYI/TAMPILKAN KOLOM KARTU - strip sempit
           dengan tombol panah kiri/kanan di tepi kiri area kerja
           (KEDUA tab): klik panah kiri = kolom kartu VIDEO &
           CAPTION dst melipat ke kiri (tersisa area tabel +
           PROPERTI saja persis pratinjau), klik panah kanan =
           kolom muncul lagi tepat di posisi semula. (3) JENDELA
           BISA DIKECILKAN MANUAL sampai ukuran paling kecil -
           batas minimum turun dari 1160x760 menjadi 220x140;
           kombinasi kolom tersembunyi + scrollbar v7.1/v7.2
           membuat tampilan mungil tetap terpakai.
           Profil/makro lama tetap terbaca persis seperti sebelumnya.
     - v7.6.1: SUSUNAN TOOLBAR RAPI - MAKSIMAL 5 TOMBOL PER
           BARIS di kartu toolbar tab STUDIO (permintaan user,
           gambar referensi). Toolbar tambah-langkah dulu
           7-5-2, kini 5-5-4: (JALANKAN, BERHENTI, REKAM
           AKSI, + KLIK, + JEDA | + CARI GAMBAR, + KETIK,
           + TANGGAL-JAM, + VIDEO+CAPTION, + TOMBOL | + SCROLL,
           + CATATAN, + ULANGI-MULAI, + ULANGI-AKHIR); toolbar
           sunting/file dulu 7-5, kini 5-5-2: (SALIN, TEMPEL,
           HAPUS, NAIK, TURUN | AKTIF/MATI, SIMPAN MAKRO,
           BUKA MAKRO, MAKRO BARU, TEMPLATE CUTMOTIONS |
           POTONG GAMBAR, TES CARI). Pemisah vertikal lama
           dibuang (pergantian baris sudah memisahkan
           kelompok); urutan & fungsi TIDAK berubah. Toolbar
           tab CutMotions sudah <= 5 per baris, tak disentuh.
           Selftest: 9 cek BARIS5_* baru di --selftest-tema
           (total 37) - semua True.
     - v7.7: STRIP SEMBUNYIKAN TOOLBAR SUNTING & FILE -
           strip tipis mendatar di bawah kartu toolbar
           SALIN..TES CARI (tab STUDIO) dengan tombol panah
           "\\u25b2" (permintaan user, gambar referensi).
           Klik = kartu toolbar melipat (pack_forget) dan
           area tabel jadi lebih lega; strip tetap ada &
           tombol berubah "\\u25bc"; klik lagi = toolbar
           muncul PERSIS di posisi semula (pack before=strip,
           pola sama dengan strip v7.6). Kartu lain, toolbar
           tab CutMotions dan seluruh fungsi tak berubah.
           Selftest: 3 cek baru TB2_STRIP_ADA/TB2_SEMBUNYI/
           TB2_KEMBALI di --selftest-tema (total 40) -
           semua True.
     - v7.8: OPSI CAPTION BARU 'Caption 1 + Nama video +
           Caption 2' di langkah ISI VIDEO & CAPTION (permintaan
           user). CAPTION 1 ditulis duluan - boleh memakai
           {angka} = angka di AKHIR nama video ('putri kerajaan
           (3)' -> '3'), {angka} boleh BEBERAPA KALI (semua
           diganti angka yang sama) - lalu NAMA VIDEO tanpa
           angka & tanda kurungnya, lalu CAPTION 2 (mis.
           hashtag). Contoh user: CAPTION 1 'EP {angka} |
           Episode {angka}' + video 'putri kerajaan (3)' +
           CAPTION 2 '#alamgaib #snackfamily #Drama' -> 'EP 3 |
           Episode 3 - putri kerajaan #alamgaib #snackfamily
           #Drama'. Aturan user: nama video dari antrean
           dipakai SEKALI untuk caption lalu dilepas (pola
           v6.1), ikut mode OCR baca nama di layar. Kolom baru
           CAPTION 1 & CAPTION 2 di panel PROPERTI LANGKAH
           (kedua tab), tersimpan di makro JSON. Helper baru:
           angka_akhir_video / nama_tanpa_angka_akhir /
           bangun_caption3. Selftest: 7 cek baru CAP3_* di
           --selftest-tema (total 47) - semua True.
     - v7.8.1: PERBAIKAN nama video & angka kosong pada opsi
           'Caption 1 + Nama video + Caption 2' (laporan user +
           rekaman layar: video dipilih MANUAL di dialog situs,
           kartu aplikasi kosong -> daftar videos kosong ->
           hasil 'EP | Episode #tag' tanpa nama & angka).
           Baru helper antrean_kartu_mesin(): bila daftar videos
           kosong, nama video diambil dari antrean kartu VIDEO &
           CAPTION tab yang sedang jalan (video_terpilih /
           _video_terpakai), lalu kartu tab pasangan lewat shell
           (Studio <-> CutMotions). Bila semua kosong, CAPTION 1 &
           CAPTION 2 tetap diketik + status PERINGATAN oranye yang
           jelas ('Pilih video lewat tombol PILIH VIDEO di kartu
           dulu'). Selftest: 3 cek baru CAP3_FALLBACK_KARTU /
           CAP3_FALLBACK_PASANGAN / CAP3_WARNING di --selftest-tema
           (total 50) - semua True.
     - v7.9: FITUR BARU 'TANGKAP DARI DIALOG SITUS' (permintaan
           user dgn gambar referensi kartu): TIDAK PERLU isi kartu
           lewat PILIH VIDEO dulu - bila antrean kartu kosong,
           langkah H alur CutMotions kini MENUNGGU user memilih
           video MANUAL di dialog 'Buka file' situs (maks 90 dtk,
           berhenti cepat begitu Buka diklik / nama stabil), lalu
           membaca isi kotak 'File name' Windows (ctypes user32:
           ComboBoxEx32->ComboBox->Edit dialog #32770; fallback
           Edit ID 1148/1152) dan memasukkan nama yang diselek
           OTOMATIS ke antrean kartu VIDEO & CAPTION - daftar
           bernomor di kartu langsung menampilkan video yang
           diselek (sesuai jumlah pilihan), nama dipakai caption
           berurutan, lalu dilepas otomatis (aturan v6.1 di
           _finish). Helper baru: urai_nama_dialog() (format kutip
           multi-file / titik koma / satu file, basename, buang
           wildcard) + baca_teks_kotak_dialog() (Windows saja,
           aman di OS lain). Metode baru _segarkan_kartu() (update
           daftar/kartu via root.after dari thread alur). Selftest:
           3 cek baru DIALOG_URAI_KUTIP / DIALOG_URAI_TITIK_KOMA /
           DIALOG_URAI_TAK_WAJAR di --selftest-tema (total 53) -
           semua True.
     - v8.0: FITUR BARU 'KLIK + OCR' (permintaan user dgn gambar
           referensi menu view 'List' - v7.9 gagal di lapangan).
           Cabang posisi langkah H kini: klik video pertama +
           SHIFT+panah bawah DIJALANKAN dulu seperti biasa, LALU
           nama-nama video terselek dibaca DUA CARA: (1) kotak
           'File name' dialog via WM_GETTEXT (SendMessageTimeoutW
           aman lintas proses - GetWindowTextW v7.9 sering kosong
           utk Edit milik proses lain; inilah dugaan sebab v7.9
           gagal), (2) fallback OCR baris terselek: area daftar
           file (SHELLDLL_DefView) di-screenshot, baris berlatar
           biru seleksi dideteksi per pita (kunci_warna_terselek +
           _band_terselek), tiap pita di-OCR (ocr_pil_gambar:
           RapidOCR/tesseract sama dgn fitur OCR CAPTION; teks
           putih-diatas-biru diinversi; token nama dipilih via
           pilih_nama_dari_teks_ocr). Nama masuk antrean kartu
           (antrian + video_terpilih di-rebind, jumlah=len, daftar
           kartu segar via _segarkan_kartu) - dipakai caption
           berurutan lalu dilepas otomatis (aturan v6.1). Menunggu
           manual 90 detik v7.9 DIHAPUS (jalan terus tanpa
           menunggu). Checkbox baru 'KLIK + OCR' (bawaan AKTIF) di
           tab CutMotions + vars/snapshot/settings klik_ocr.
           Dialog sebaiknya tampilan List/Details. Selftest: 3 cek
           baru KLIKOCR_WARNA / KLIKOCR_BAND / KLIKOCR_AMAN (total
           56) - semua True.
     - v8.1: PERBAIKAN KLIK + OCR (laporan user 'klik+ocr nya
           dimana?'): janji 'kartu boleh kosong' v8.0 ternyata
           MASIH DIBLOKIR dua gerbang alur lama: (1) 'Belum ada
           video dipilih' menuntut kartu terisi, (2) blok
           semua/riwayat memunculkan dialog caption-only / diam-
           diam return saat kartu kosong. Kini bila checkbox
           KLIK + OCR aktif dan kartu kosong (klik_kosong): kedua
           gerbang DILEWATI, antrian=[] diisi NANTI oleh hasil
           bacaan di langkah H; kolom JUMLAH VIDEO tetap wajib
           (menentukan berapa x SHIFT+panah). Pengaman baru: bila
           bacaan gagal DAN kartu kosong -> alur DIHENTIKAN dengan
           pesan jelas (bukan caption kosong); bila kartu terisi,
           perilaku lama (caption pakai antrean kartu) tetap.
           Pesan gerbang ditambah hint 'aktifkan KLIK + OCR'.
     - v8.2: KLIK + OCR DIAKSES ULANG (laporan user dgn 3 screenshot:
           dialog DARK MODE dgn baris terselek ABU + tampilan List
           DUA KOLOM (testes (1)-(13) kiri, (14)-(26) kanan) + tombol
           Open bahasa Inggris). Tiga pembaruan besar: (1) deteksi
           baris kini ADAPTIF BEBAS TEMA - latar dominan gambar
           dihitung (_latar_dominan), baris terselek = ada run piksel
           beda-dari-latar >= 60 px (pita highlight SOLID apapun
           warnanya: biru Win10, biru muda Win11, ABU dark mode);
           teks nama (run pendek), ikon & hover tidak lolos;
           (2) OCR per SEL kolom (_sel_terselek): di tiap pita,
           kolom x yang >= 60% tingginya warna highlight solid
           jadi satu sel - List dua kolom dibaca TERPISAH per kolom
           dan diurut MAJU KOLOM (x dulu lalu y) = persis urutan
           SHIFT+panah bawah Windows; (3) nama TANPA ekstensi:
           bersihkan_nama_ocr membuang token tanggal/jam ('testes
           (1) 12/21/2026 8:00 PM' -> 'testes (1)'). Pembaca kotak
           File name dicoba BANYAK kandidat Edit (ID 1152/1148
           didahulukan + rantai ComboBoxEx32/ComboBox + semua Edit
           lain) dgn WM_GETTEXT + fallback GetWindowTextW
           (_baca_teks_edit). Saat gagal, status kini memuat
           DIAGNOSA 'dialog=... kotak=... mesin=... sel=...' 
           (diag_klik_ocr) supaya ketahuan DI MANA macet. Tombol
           Open/Buka bahasa apa pun tidak berpengaruh (pencarian
           hanya kelas jendela). Selftest: +KLIKOCR_BAND_GELAP /
           KLIKOCR_SEL / KLIKOCR_NAMA (total 59) - semua True.
     - v8.3: PILIH+OCR VIDEO DIALOG di STUDIO MAKRO (permintaan
           user: 'yang selalu aku pakai ya itu STUDIO MAKRO - bisa
           ditambahkan saja ke STUDIO MAKRO?'). Tipe langkah baru
           PILIHOCR (label 'PILIH+OCR VIDEO DIALOG', tombol toolbar
           '+ PILIH+OCR' di baris 3): klik TITIK = video PERTAMA di
           dialog pilih file -> SHIFT+panah bawah (jumlah-1)x
           otomatis -> nama terselek DIBACA (kotak 'File name' via
           WM_GETTEXT, fallback OCR sel v8.2 bebas tema) -> LANGSUNG
           mengganti antrean yang sedang jalan (videos[:], objek
           list yang SAMA dipakai langkah sesudahnya) DAN mengisi
           daftar VIDEO TERPILIH kartu + UI segar
           (_refresh_video_list) -> langkah ISI VIDEO & CAPTION
           sesudahnya memakai nama sesuai URUTAN PILIHAN (ASAL NAMA
           VIDEO = 'Daftar video (urutan)'). Bisa dipakai di alur
           makro Studio ATAU sebagai langkah ekstra alur CutMotions
           (v5.5 embedding) - fungsi baru studio_pilih_ocr_dialog +
           tangkap_nama_dialog_terselek. Properti: JUMLAH VIDEO
           DISELEK (0 = ikut kartu), JEDA SEBELUM SHIFT+PANAH.
           Persist JSON via studio_bersihkan (jumlah_ocr). Selftest:
           +STUDIO_PILIHOCR (total 60) - semua True.
     - v8.3.1: PERBAIKAN - panel PROPERTI langkah PILIHOCR kini
           menampilkan baris POSISI X , Y + tombol AMBIL (5 dtk) +
           LIHAT (sebelumnya baris X,Y hanya dirender utk jenis
           KLIK/TANGGAL_JAM/VIDEO_CAPTION, jadi titik langkah
           klik+ocr TIDAK BISA diatur dari panel - detail tabel
           selalu 'belum diatur' dan langkah dilewati saat jalan).
           Uji ulang: tema 60/60 True, regresi 19/19 hijau.
     - v8.3.2: PERBAIKAN + FITUR BARU langkah klik+ocr (laporan
           user: 'nama yang diambil sama semua', 'urutan tidak
           beraturan - nomor 5 di paling atas', 'caption tidak
           berurutan hanya yang paling atas'):
           (a) baca nama SATU-PER-SATU lewat Ctrl+C (clipboard
               Windows, helper baca_clipboard_teks/kosongkan_clipboard
               - pyperclip atau ctypes CF_UNICODETEXT) + panah bawah
               antar nama -> urutan hasil = urutan klik, nama ASLI,
               tanpa SHIFT dan tanpa OCR (dulu: nama kembar & urutan
               acak);
           (b) runner Studio: tanpa blok ULANGI, idx = putaran-1
               (helper idx_langkah_studio) -> caption maju urut tiap
               putaran (dulu selalu 0 -> caption semua sama);
           (c) FITUR BARU: nama video terpakai LANGSUNG DIHAPUS dari
               antrean/box kartu (studio_lepas_nama_terpakai - pencocokan
               longgar path/basename/ekstensi) - permintaan user;
           (d) panel properti + detail tabel + PANDUAN disesuaikan;
           (e) selftest +3: PILIHOCR_CLIPBOARD, PILIHOCR_IDX_PUTARAN,
               PILIHOCR_LEPAS_NAMA (total tema kini 63).
     - v8.3.3: PERBAIKAN (laporan user v8.3.2: 'malah tidak ada
           sama sekali nama video dan angka videonya... video &
           caption videonya malah kosong') - di dialog user
           Ctrl+C/clipboard TIDAK menghasilkan teks, metode v8.3.2
           (clipboard saja) kosong total. Per item kini 3 cara
           berlapis (baca_satu_nama_terselek): clipboard Ctrl+C ->
           kotak 'File name' (WM_GETTEXT) -> OCR baris terselek
           (cara yang terbukti jalan di dialog user). Urutan tetap
           = urutan klik (navigasi panah bawah per item, semua cara
           membaca seleksi SAAT INI). Status memuat cara yang
           berhasil; pesan gagal memuat jumlah percobaan.
           Selftest +1: PILIHOCR_FALLBACK (total tema kini 64).
     - v8.3.4: PERBAIKAN (laporan user v8.3.3: 'video yang terselek
           hanya video pertama saja... video yang lain tidak
           terambil') - panah bawah POLOS tidak memindahkan seleksi
           di dialog user. Kembali ke mekanisme TERBUKTI v8.3.1:
           seleksi ditumbuhkan lewat SHIFT+panah bawah SATU PER
           SATU dan blok terselek dibaca OCR; nama baru = satu-
           satunya nama blok yang belum terlihat (helper
           kunci_nama - pembanding bebas ekstensi: clipboard/kotak
           memberi ekstensi, OCR tidak - dan nama_baru_dari_blok).
           Urutan tetap = urutan klik; item 1 tetap 3 cara
           (clipboard/kotak/OCR). Selftest +1: PILIHOCR_TUMBUH
           (total tema kini 65).
     - v8.3.5: PERBAIKAN (laporan user v8.3.4 + video rekaman:
           'yang di pakai sebagai caption hanya di nama video yg
           pertama di klik saja... captionnya sama semua untuk video
           yang berbeda'). Rekaman membuktikan PILIH+OCR v8.3.4
           BENAR (blok bertumbuh memilih testes (3),(4),(5); kotak
           File name menulis ketiganya; box terisi) tetapi caption
           memakai videos[idx] dan idx kembali 0 karena PILIH+OCR
           mengisi ulang box tiap alur dijalankan -> nama pertama
           dipakai terus (bukti: box berakhir (4),(5)). Kini
           pilih_nama_video_berikutnya(): caption ambil nama
           BERIKUTNYA yang belum pernah dipakai (urut klik),
           ingatan di mesin.nama_video_terpakai (bertahan lintas
           putaran & lintas run, pembanding kunci_nama bebas
           ekstensi); semua nama sudah dipakai -> ingatan di-reset
           (batch baru dari nama pertama). Berlaku utk caption3
           ('Caption 1 + Nama + Caption 2'), 'Nama video + caption
           dasar', dan antrean kartu. Selftest +1:
           PILIHOCR_NEXT_NAMA (total tema kini 66).
     - v8.3.6: PERCEPATAN proses selek+baca nama (permintaan user:
           'proses selek dan ocr nya agak sedikit lambat... apakah
           bisa sedikit di percepat') TANPA mengubah mekanisme
           terbukti: jeda antar video max(0.2, jeda) ->
           max(0.15, jeda*0.45) (default 0.5 -> ~0.22 detik); jeda
           retry OCR 0.4 -> 0.15; tunggu Ctrl+C 0.30 -> 0.15 dan
           kosongkan clipboard 0.10 -> 0.05; CARA BACA DIINGAT
           (mesin.cara_baca_dialog) - cara yang terbukti sukses
           (di dialog user = OCR) dicoba paling dulunya di run
           berikutnya (hemat ~0.4-0.5 detik per run), bila gagal
           ingatan dihapus & rantai penuh dicoba. OCR sendiri
           sudah efisien sejak v8.2 (hanya crop baris terselek).
           Perkiraan 5 video: ~6-9 detik -> ~3.5-5.5 detik.
           Selftest +1: PILIHOCR_CEPAT (total tema kini 67).
     - v8.3.7: PERCEPATAN BESAR fase selek (laporan user + video
           'lihat ini.mp4': 'proses select file nya masih terlalu
           lama') - rekaman menunjukkan blok nambah 1 baris tiap
           ~6-8 detik -> OCR di PC user ~3-4 detik per bacaan dan
           v8.3.6 memanggil OCR (jml-1) kali. Kini JALAN CEPAT:
           blok seleksi ditumbuhkan PENUH dulu (SHIFT+panah bawah
           (jml-1)x cepat ~0.15 detik/tekanan, TANPA OCR antar
           langkah) lalu OCR blok SEKALI (helper
           tumbuh_dan_baca_blok; diterima bila jumlah nama PASTI
           jml - blok = baris titik + baris di bawahnya urut visual
           atas->bawah = urutan klik). Bila jumlah tidak pas/OCR
           gagal -> SHIFT+panah ATAS kembali ke seleksi tunggal +
           baca per langkah v8.3.6 (fallback terbukti, teks
           panel/detail/docstring diikuti). 4-5 video: ~30 detik ->
           ~4-5 detik. Selftest +1: PILIHOCR_SEKALI (total tema
           kini 68).
     - v8.3.8: PERBAIKAN (laporan user + video 'lihat ini
           kawan.mp4': 'klik + ocr nya 2 kali men select file yang
           sama') - di rekaman, seleksi terlihat TUMBUH lalu
           MENYUSUT lalu TUMBUH lagi file yang sama. Dua akar &
           dua perbaikan: (A) jalur cepat v8.3.7 bila jumlah blok
           tidak pas menyusutkan seleksi (SHIFT+panah atas) lalu
           baca per langkah menumbuhkan ulang FILE YANG SAMA ->
           kini tumbuh_dan_baca_blok 3 usaha OCR dan hasil terbaik
           DIPAKAI APA ADANYA (pas=True bila jumlah pasti; status
           oranye jelas) - baca per langkah hanya bila OCR kosong
           total; (B) ANTI PILIH ULANG - langkah PILIH+OCR dengan
           TITIK SAMA saat dialog masih terbuka (belum Open)
           DILEWATI (penanda mesin.pilih_ocr_titik_terakhir diatur
           saat sukses, di-reset tiap run baru di _start; titik
           beda/dialog baru tetap dibaca). Selftest PILIHOCR_SEKALI
           diperbarui: pas/kurang/kosong (total tema kini 68,
           nomor cek sama).
     - v8.3.9: DUA PERBAIKAN (laporan user v8.3.8): (1) CAPTION
           VIDEO PERTAMA KOSONG ('EP | EPISODE - > DATA JLM...') -
           akar: penanda anti-pilih-ulang hanya di-reset di runner
           Studio, TIDAK di runner CutMotions -> penanda basi run
           sebelumnya melewati PILIH+OCR -> box kosong ->
           {angka}/{nama} kosong. Perbaikan: reset juga di runner
           CutMotions (_start kedua); saat skip, daftar video
           diisi ulang dari ingatan nama terakhir
           (mesin.pilih_ocr_nama_terakhir); penanda basi otomatis
           dihapus bila tidak ada dialog terbuka (self-heal);
           caption: sumber terakhir = mesin.video_terpilih.
           (2) JEDA 54 DETIK SETELAH SELEKSI - kolom JEDA besar
           (sisa era OCR lambat, mis. 15 detik) masih dipakai
           penuh: jeda klik + (jml-1) tekanan x jeda*0.3 ->
           kini DIBATASI: klik <=1 detik, tekanan <=0.5 detik,
           fallback per-langkah <=0.6 detik (kolom JEDA tetap
           dipakai utk langkah lain). Selftest +2:
           PILIHOCR_JEDA (jeda 60 dtk tidak memperlambat; uji waktu
           <4 dtk) + CAPTION_VT (total tema kini 70).
     - v8.4.0: LAPORAN+SARAN USER (PILIH+OCR 20 file): (1) hanya
           18 nama masuk box + 2 baris kacau '() ejunp japow' -
           AKAR: blok 20 file tidak muat di layar -> daftar
           menggulir saat seleksi tumbuh -> screenshot tunggal
           hanya memuat baris terlihat + baris tertangkap saat
           menggulir jadi kacau. PERBAIKAN (saran user 'capture
           area itu dgn OCR'): helper BARU baca_blok_dengan_gulir
           - capture berulang (maks 3) + GULIR KE ATAS dgn roda
           mouse di titik klik (seleksi tidak berpindah) + GABUNG
           urut atas->bawah (nama kembar dibuang) + FILTER baris
           kacau (karakter aneh/kurung kosong dibuang).
           (2) JEDA 2 MENIT 10 DETIK setelah selek 20 video - AKAR:
           OCR blok kosong total -> baca per langkah 20 baris x
           OCR ~6 dtk. PERBAIKAN: baca per langkah HANYA utk
           jml <= 8; jml > 8 blok dipakai apa adanya (status
           oranye) -> total ~10-30 dtk. (3) Box VIDEO & CAPTION
           diperbesar: Listbox height 4/3 -> 20 (dua tab, muat
           20 nama langsung). (4) Cache nama terpakai
           (nama_video_terpakai) DIRESET tiap run baru di kedua
           runner (laporan user: caption proses kedua masih
           memakai nama proses pertama). Selftest +1: BLOK_GULIR
           (merge 2 capture + filter kacau; total tema kini 71).
     - v8.4.1: LAPORAN USER (gambar box 20 video): masih ada teks
           tidak sesuai - baris 15 'model BAGUS dunia (15)  model
           BAGUS dunia a (' = DUA baris menyatu ((16) hilang!),
           baris 19 'S dunia( (20)' = baris terpotong setengah
           ((20) ganda), baris 6 '( (6)' = kurung ganda. AKAR:
           baris SETENGAH terlihat di tepi viewport saat capture
           (jahitan gulir) dibaca Tesseract sbg baris gabungan/
           fragmen - makin rawan bila nama panjang. PERBAIKAN di
           bersih_daftar: (a) baris gabungan dipecah di jarak 2+
           spasi; (b) fragmen dibuang bila berakhir '(' / ada
           '()' / '(' menempel huruf / '(' berdempet '(' / baris
           (c) potongan truncat-kanan (prefix nama lain, >=8 huruf,
           tak berakhir angka - 'model 1' vs 'model 12' aman)
           dibuang. Baris yang dibuang umumnya terbaca utuh di
           capture gulir berikutnya -> merge mengisi. Selftest +1:
           BLOK_BERSIH2 (artefak ASLI user; total tema kini 72).
     - v8.4.2: LAPORAN USER (gambar ke-2, nama lebih panjang
           'ZZZmodel BAGUS dunia (N)'): MASIH error di nomer 16-19
           - baris 15 lagi-lagi menyatu '(15) ZZZmodel BAGUSduni'
           ((16) hilang) dan baris 19 lagi-lagi terpotong kiri
           'BAGUS dunia (20)'. AKAR: fragmen seperti itu SAH secara
           karakter sehingga tidak mungkin dibedakan dari nama
           sah oleh aturan teks - artefak berasal dari OCR baris
           terselek di jahitan gulir. SOLUSI RADIKAL: SUMBER
           PERTAMA nama blok = KOTAK 'FILE NAME' DIALOG
           (baca_teks_kotak_dialog v8.3.6) - dialog Windows
           menulis SEMUA nama terselek sbg "a.mp4" "b.mp4" ...
           urut pilihan, PERSIS & TANPA OCR; diurai dgn
           urai_nama_dialog (v7.9, format kutip) + ekstensi
           dibuang; bila kosong/gagal -> capture+gulir OCR
           v8.4.1 tetap jadi cadangan. Bonus: hemat ~1 capture
           OCR (~6 dtk). Selftest +1: BLOK_KOTAK (kotak terbaca
           -> OCR tidak dipanggil; total tema kini 73).
     - v8.4.3: LAPORAN USER (gambar): semua nama kini bersih
           (v8.4.2 berhasil) TAPI urutannya salah - '(20)' jadi
           baris 1, sisanya (1)-(19). AKAR: kotak 'File name'
           dialog menulis item TERFOKUS dulu utk seleksi range
           SHIFT+panah (fokus berakhir di video terakhir), baru
           sisanya urut indeks. PERBAIKAN: helper baru
           urut_dari_angka_akhir - hasil kotak diurutkan kembali
           dgn ANGKA AKHIR nama (urutan logis folder = urutan
           klik) bila SEMUA nama punya angka akhir unik ('x (2)'
           sebelum 'x (10)'); bila tidak semua bernomor, urutan
           kotak dipakai apa adanya. Jalur OCR cadangan tidak
           disentuh (urutannya sudah visual). Selftest +1:
           BLOK_URUT ((20) kembali ke bawah + tanpa-angka utuh;
           total tema kini 74).
     - v8.4.4: PERMINTAAN USER: opsi ISI VIDEO & CAPTION BARU
           'Nama video + Caption 1 + Caption 2' - urutan dibalik
           dari 'Caption 1 + Nama video + Caption 2': nama video
           DI DEPAN, lalu CAPTION 1 ({angka} tetap diganti angka
           akhir nama video, boleh berkali-kali), lalu CAPTION 2
           (mis. 'model dunia - EP 3 | Episode 3 #tag'). Semua
           sumber nama (daftar/OCR/kotak File name) & aturan lepas
           nama tetap sama; pratinjau kolom PARAMETER & jendela
           bantuan ikut mencantumkan opsi baru. bangun_caption3
           dapat parameter nama_dulu (default False -> perilaku
           lama persis sama). Selftest +1: CAPTION3_DULU (total
           tema kini 75).
     - v8.4.5: LAPORAN USER: klik+ocr yang DI-COPY tidak bisa
           digunakan - hanya yang pertama jalan normal; harus buat
           baru setiap kali mau menambah. AKAR: pelindung v8.3.8
           'anti pilih ulang file yang sama' melompati SEMUA
           PILIH+OCR dgn TITIK SAMA selama 'dialog masih terbuka' -
           salinan pasti punya titik sama, dan pembandingnya tidak
           membedakan SESI: dialog yang sudah di-Open lalu dibuka
           lagi tetap terbaca 'masih terbuka' -> salinan selalu
           DILEWATI. PERBAIKAN: sesi dialog dibedakan lewat HANDLE
           jendela (temukan_dialog_buka_file sudah mengembalikan
           handle; helper baru pilihocr_sesi_sama): handle SAMA =
           sesi lama -> tetap dilewati (v8.3.8 tetap utuh);
           handle BEDA = dialog sesi BARU -> penanda dibuang dan
           salinan JALAN NORMAL seperti yang baru dibuat. Handle
           sesi dicatat saat klik+ocr sukses & saat mesin mulai.
           Bonus: putaran berikutnya (dialog baru) tidak berisiko
           terlewati penanda basi. Selftest +1: PILIHOCR_SESI
           (total tema kini 76).
     - v8.4.6: LAPORAN USER (teks): urutan box VIDEO & CAPTION
           kacau saat seleksi klik+ocr mencakup BEBERAPA kelompok
           nama dgn penomoran beda - masuk 'Gila! ... 1-17' dulu
           lalu 'demi dendam ... 61-63', harusnya 'demi dendam'
           dulu (urutan dialog). AKAR: perbaikan urutan v8.4.3
           memakai ANGKA AKHIR nama - utk kelompok beda seri,
           urut angka (1-17 < 61-63) TIDAK sama dgn urutan dialog
           (urutan folder: 'demi...' < 'Gila...'). PERBAIKAN:
           helper baru urut_alami_explorer - hasil kotak File
           name diurutkan dgn urutan ALAMI ala Windows Explorer
           (StrCmpLogicalW): huruf tanpa peduli besar/kecil,
           deret angka dibandingkan NUMERIK ('(2)' sebelum
           '(10)', 'palsu 9' sebelum 'palsu 10') = persis urutan
           folder = urutan klik, berlaku utk satu maupun banyak
           kelompok nama; kasus v8.4.3 ('(20)' di atas) tetap
           terbeneri. urut_dari_angka_akhir digantikan (tidak
           dipakai lagi). Catatan: benar selama dialog diurutkan
           by NAME (bawaan Windows). Selftest +1: BLOK_URUT2
           (2 kelompok nama - laporan user; total tema kini 77).

  Batas situs: maksimal 20 video / sekali jalan,
  judul video maksimal 250 karakter.

  Hotkey:
    F6         : Mulai (tab yang sedang aktif)
    F7 / ESC   : Berhenti
    F8 / ESC   : Berhenti MEREKAM (saat mode REKAM AKSI)

  Distribusi:
    - Installer Windows : CutUploaderPro-Setup.exe (tanpa Python)
    - EXE portabel      : CutUploaderPro.exe
    - Skrip Python      : butuh Python 3.9+ (lihat PANDUAN.txt)

  Dibuat dengan Python + tkinter + pynput (+ OpenCV/Pillow
  untuk pencarian gambar).
  Fokus utama: Windows desktop.
============================================================
"""

import tkinter as tk
import tkinter.font as tkfont
from tkinter import ttk, messagebox, filedialog
import threading
import time
import json
import datetime
import os
import sys
import re
import shutil
import tempfile

# Tampilan tajam & koordinat presisi di layar Windows High-DPI.
# Penting supaya posisi klik dan hasil screenshot cocok 1:1
# meski skala Windows 125% / 150%.
if sys.platform == "win32":
    try:
        import ctypes
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        pass

# ------------------------------------------------------------
# Library pynput: pengendali keyboard & mouse global
# ------------------------------------------------------------
PYNPUT_OK = False
IMPORT_ERROR = ""
try:
    from pynput import keyboard as kb_mod
    from pynput import mouse as mouse_mod
    from pynput.keyboard import Controller as KeyboardController, Key
    from pynput.mouse import Controller as MouseController, Button
    PYNPUT_OK = True
except Exception as _e:
    IMPORT_ERROR = str(_e)

# Stub minimal: supaya kode yang memakai Button/Key tetap aman
# (dan bisa diuji otomatis) meski pynput tidak terpasang.
if not PYNPUT_OK:
    class _NamaPalsu:
        def __init__(self, nama):
            self.nama = nama

        def __str__(self):
            return self.nama

    class Button:  # pengganti pynput.mouse.Button
        left = _NamaPalsu("Button.left")
        right = _NamaPalsu("Button.right")
        middle = _NamaPalsu("Button.middle")

    class Key:  # pengganti pynput.keyboard.Key
        ctrl = _NamaPalsu("Key.ctrl")
        shift = _NamaPalsu("Key.shift")
        alt = _NamaPalsu("Key.alt")
        alt_gr = _NamaPalsu("Key.alt_gr")
        enter = _NamaPalsu("Key.enter")
        esc = _NamaPalsu("Key.esc")
        f8 = _NamaPalsu("Key.f8")
        space = _NamaPalsu("Key.space")
        tab = _NamaPalsu("Key.tab")
        backspace = _NamaPalsu("Key.backspace")
        delete = _NamaPalsu("Key.delete")
        home = _NamaPalsu("Key.home")
        end = _NamaPalsu("Key.end")
        page_down = _NamaPalsu("Key.page_down")
        page_up = _NamaPalsu("Key.page_up")
        down = _NamaPalsu("Key.down")
        up = _NamaPalsu("Key.up")
        left = _NamaPalsu("Key.left")
        right = _NamaPalsu("Key.right")
        f2 = _NamaPalsu("Key.f2")
        f4 = _NamaPalsu("Key.f4")
        f5 = _NamaPalsu("Key.f5")

# ------------------------------------------------------------
# Pencarian gambar di layar (dipakai untuk memilih NEGARA
# lewat gambar referensi - template matching OpenCV).
# ------------------------------------------------------------
CV_OK = False
try:
    import cv2
    import numpy as np
    from PIL import ImageGrab
    CV_OK = True
except Exception:
    CV_OK = False

PIL_OK = False
try:
    from PIL import Image, ImageTk, ImageEnhance, ImageOps, ImageStat
    PIL_OK = True
except Exception:
    PIL_OK = False

APP_NAME = "CutUploader Pro"
APP_VERSION = "8.4.6"

VIDEO_EXTS = (".mp4", ".mov", ".avi", ".mkv", ".webm", ".m4v",
              ".3gp", ".flv", ".wmv", ".ts")

MAX_BATCH = 20    # batas situs: maks 20 video sekali upload
JUDUL_MAX = 250   # batas karakter judul video di situs


def app_dir():
    """Folder tempat aplikasi berada (aman juga saat sudah jadi .exe)."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.abspath(__file__))


def data_dir():
    """Folder data milik user yang SELALU bisa ditulisi.

    PENTING: saat aplikasi ter-install di C:\\Program Files,
    Windows melarang user biasa menulis file ke folder itu
    (Errno 13 Permission denied). Semua file yang DITULIS
    aplikasi - settings, riwayat, gambar referensi hasil
    potongan - wajib disimpan di folder data ini, BUKAN di
    folder aplikasi.

    v7.2: bila variabel lingkungan CUTUPLOADER_DATA_DIR diisi,
    folder itu yang dipakai - dipakai selftest supaya tes tidak
    membaca/mencemari data asli (tiap tes mulai dari kondisi
    bersih dan deterministik). Perilaku pengguna normal tidak
    berubah sedikit pun.
    """
    env = os.getenv("CUTUPLOADER_DATA_DIR")
    if env:
        try:
            os.makedirs(env, exist_ok=True)
            return env
        except Exception:
            pass
    base = os.getenv("LOCALAPPDATA") or os.getenv("APPDATA")
    if base:
        d = os.path.join(base, "CutUploaderPro")
    else:
        d = os.path.join(os.path.expanduser("~"), ".cutuploaderpro")
    try:
        os.makedirs(d, exist_ok=True)
        # pastikan benar-benar bisa ditulisi (uji tulis kecil)
        probe = os.path.join(d, ".tes_tulis")
        with open(probe, "w") as f:
            f.write("ok")
        os.remove(probe)
    except Exception:
        d = app_dir()
    return d


def _migrasi_file_lama(nama):
    """Pindahkan settings/riwayat lama dari folder aplikasi
    (mis. Program Files / folder EXE lama) ke folder data user,
    sekali saja - supaya pengguna lama tidak kehilangan setting."""
    try:
        lama = os.path.join(app_dir(), nama)
        baru = os.path.join(data_dir(), nama)
        if os.path.isfile(lama) and not os.path.isfile(baru):
            shutil.copyfile(lama, baru)
    except Exception:
        pass


SETTINGS_FILE = os.path.join(data_dir(), "cutuploader_settings.json")
RIWAYAT_FILE = os.path.join(data_dir(), "cutuploader_riwayat.json")
_migrasi_file_lama("cutuploader_settings.json")
_migrasi_file_lama("cutuploader_riwayat.json")

# ------------------------------------------------------------
# v5.1: gambar referensi CARI GAMBAR
#   - folder khusus "referensi" di dalam folder data (v4.1:
#     selalu bisa ditulisi, aman walau di C:\Program Files)
#   - setiap potongan disimpan sebagai FILE BARU unik
#     (ref_tanggal_jam.png) sehingga menu CARI GAMBAR bisa
#     dipakai berkali-kali dengan referensi berbeda-beda
#   - thumbnail kecil ditampilkan di panel properti langkah
# ------------------------------------------------------------
OVERLAY_POTONG_AKTIF = []   # daftar layar potong yang sedang terbuka


def folder_referensi():
    """Folder khusus gambar referensi di dalam folder data."""
    d = os.path.join(data_dir(), "referensi")
    try:
        os.makedirs(d, exist_ok=True)
    except Exception:
        d = data_dir()
    return d


def nama_referensi_unik(prefiks="ref"):
    """Nama file PNG unik: ref_YYYYMMDD_HHMMSS.png (anti-timpa).

    Setiap kali POTONG GAMBAR dipakai, hasilnya jadi file BARU -
    gambar referensi langkah yang lain TIDAK ikut tertimpa.
    """
    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    dasar = "{}_{}".format(prefiks, stamp)
    nama = dasar + ".png"
    n = 1
    while (os.path.isfile(os.path.join(folder_referensi(), nama))
           and n < 1000):
        nama = "{}_{}.png".format(dasar, n)
        n += 1
    return nama


def muat_thumbnail(path, maks_w=190, maks_h=54):
    """Muat gambar referensi sebagai PhotoImage kecil (atau None)."""
    if not PIL_OK or not path or not os.path.isfile(path):
        return None
    try:
        with Image.open(path) as im:
            w, h = im.size
            if w < 1 or h < 1:
                return None
            s = min(1.0, float(maks_w) / w, float(maks_h) / h)
            im2 = im.convert("RGB").resize(
                (max(1, int(w * s)), max(1, int(h * s))))
            return ImageTk.PhotoImage(im2)
    except Exception:
        return None


# ------------------------------------------------------------
# ------------------------------------------------------------
# v6.6 - Tema warna MODERN "MERAH-PUTIH": putih bersih dengan
# aksen merah (identitas bendera). Nama-nama konstanta lama
# DIPERTAHANKAN (C_BLUE = aksen utama, dst) supaya seluruh
# widget di seluruh file otomatis ikut tema baru tanpa harus
# diubah satu per satu - cukup ganti nilai di sini.
# ------------------------------------------------------------
C_BG      = "#FFFFFF"   # latar jendela & kartu (putih bersih)
C_PANEL   = "#FFF5F5"   # kotak isian / tabel (merah muda lembut)
C_PANEL2  = "#FDECEC"   # heading, tombol netral (merah muda)
C_LINE    = "#F2D7D7"   # garis bingkai kartu (merah muda pucat)
C_BLUE    = "#DC2626"   # AKSEN UTAMA = MERAH CUTUPLOADER
C_BLUE_D  = "#B91C1C"   # versi tua (teks aksen / tombol ditekan)
C_BLUE_L  = "#FEE2E2"   # sorotan lembut (tombol sekunder)
C_RED     = "#991B1B"   # merah gelap (tombol BERHENTI)
C_RED_D   = "#7F1D1D"
C_GREEN   = "#15803D"   # teks status (hijau tua, terbaca di putih)
C_GREEN_D = "#16A34A"   # hijau tombol (+ TAMBAH LANGKAH)
C_ORANGE  = "#D97706"   # aksen jeda / peringatan
C_TEXT    = "#1F2937"   # teks utama (abu gelap pekat)
C_MUTED   = "#8A8F99"   # teks redup
C_STRIPE  = "#FFF9F9"   # garis zebra tabel
C_SELROW  = "#FECACA"   # baris / sorotan terpilih
C_UNGU    = "#7C3AED"   # langkah TEKAN TOMBOL / ULANGI / langkah "S"
C_TEAL    = "#0D9488"   # langkah SCROLL

# v6.6: warna SIDEBAR NAVIGASI merah di kiri jendela
SIDEBAR_BG   = "#B91C1C"   # badan sidebar (merah tua)
SIDEBAR_BG2  = "#991B1B"   # tombol nav tidak aktif
SIDEBAR_AKT  = "#FFFFFF"   # tombol nav aktif (putih)
SIDEBAR_TEKS = "#FFE4E6"   # teks sekunder di sidebar
LEBAR_KIRI   = 384         # v6.6: lebar kolom pengaturan (2 kolom)

# v5.6: bungkus tk.Entry & tk.Checkbutton supaya tema gelap
# otomatis (kursor Entry putih, kotak centang gelap) tanpa
# harus mengubah satu per satu tempat widget dibuat.
# Class asli disimpan dulu supaya tidak rekursif.
_EntryAsli = tk.Entry
_CheckbuttonAsli = tk.Checkbutton
_KW_ENTRY_GELAP = dict(insertbackground=C_TEXT, disabledbackground=C_PANEL,
                       selectbackground=C_SELROW,
                       selectforeground=C_TEXT)
_KW_CHECK_GELAP = dict(selectcolor=C_PANEL2, activebackground=C_BG,
                       activeforeground=C_TEXT)

class _EntryTemaGelap(_EntryAsli):
    def __init__(self, *a, **kw):
        for k, v in _KW_ENTRY_GELAP.items():
            kw.setdefault(k, v)
        _EntryAsli.__init__(self, *a, **kw)

class _CheckbuttonTemaGelap(_CheckbuttonAsli):
    def __init__(self, *a, **kw):
        for k, v in _KW_CHECK_GELAP.items():
            kw.setdefault(k, v)
        _CheckbuttonAsli.__init__(self, *a, **kw)

tk.Entry = _EntryTemaGelap
tk.Checkbutton = _CheckbuttonTemaGelap

F_TITLE = ("Segoe UI", 14, "bold")
F_H     = ("Segoe UI", 10, "bold")
F_N     = ("Segoe UI", 10)
F_S     = ("Segoe UI", 9)
F_XS    = ("Segoe UI", 8)
F_MONO  = ("Consolas", 9)

# ------------------------------------------------------------
# v5.7 - Perangkat desain MODERN & ELEGAN: sudut membulat,
# tombol kapsul mengkilat, kartu kaca bersudut membulat,
# header gradien. Semuanya digambar sendiri di Canvas supaya
# tampil sama di Windows maupun Linux.
# ------------------------------------------------------------
def _campur(w1, w2, t):
    """Campur dua warna #rrggbb (t=0 -> w1, t=1 -> w2)."""
    try:
        r1, g1, b1 = int(w1[1:3], 16), int(w1[3:5], 16), int(w1[5:7], 16)
        r2, g2, b2 = int(w2[1:3], 16), int(w2[3:5], 16), int(w2[5:7], 16)
        return "#{:02x}{:02x}{:02x}".format(
            int(round(r1 + (r2 - r1) * t)),
            int(round(g1 + (g2 - g1) * t)),
            int(round(b1 + (b2 - b1) * t)))
    except Exception:
        return w1


def _cerahkan(warna, f=1.2):
    """Versi lebih terang (f=1.2 -> 20% menuju putih)."""
    return _campur(warna, "#FFFFFF", min(max(f - 1.0, 0.0), 1.0))


def _gelapkan(warna, f=0.25):
    """Versi lebih gelap (f=0.25 -> 25% menuju hitam)."""
    return _campur(warna, "#000000", min(max(f, 0.0), 1.0))


def kotak_bulat(cv, x1, y1, x2, y2, r, **kw):
    """Persegi bersudut MEMBULAT (poligon smooth) untuk Canvas."""
    r = max(1, min(int(r), int(x2 - x1) // 2, int(y2 - y1) // 2))
    titik = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r,
             x2, y2 - r, x2, y2, x2 - r, y2, x1 + r, y2,
             x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
    return cv.create_polygon(titik, smooth=True, **kw)


def menu_gelap(m):
    """v5.7: menu popup ikut tema gelap glass."""
    try:
        m.config(bg=C_PANEL2, fg=C_TEXT, activebackground=C_SELROW,
                 activeforeground=C_TEXT, bd=1, relief="flat", font=F_N)
    except Exception:
        pass


class TombolKapsul(tk.Canvas):
    """v5.7: tombol KAPSUL MEMBULAT & MENGKILAT (digambar Canvas).

    Pengganti modern tk.Button di toolbar: sudut membulat, kilau
    gradien lembut di badan tombol, efek sorot saat kursor di
    atas, efek tekan, dan keadaan nonaktif. API tk.Button yang
    dipakai aplikasi tetap didukung: config(state=, text=, bg=,
    fg=, command=, disabledforeground=, font=).
    """

    def __init__(self, parent, teks="", perintah=None, bg=None,
                 fg=None, font=None, radius=11, padx=11, tinggi=32,
                 garis=None, lebar_min=0):
        try:
            latar = parent.cget("bg")
        except Exception:
            latar = C_BG
        self._font = font or ("Segoe UI", 9, "bold")
        self._teks = teks
        self._perintah = perintah
        self._bg = bg or C_PANEL2
        self._fg = fg or C_TEXT
        self._dfg = None
        self._garis = garis
        self._radius = radius
        self._padx = padx
        self._lebar_min = lebar_min
        self._state = "normal"
        self._di_atas = False
        self._tekan = False
        super().__init__(parent, bg=latar, highlightthickness=0, bd=0,
                         height=tinggi, cursor="hand2")
        self.bind("<Configure>", lambda _e: self._gambar())
        self.bind("<Enter>", self._masuk)
        self.bind("<Leave>", self._keluar)
        self.bind("<ButtonPress-1>", self._tekan_mulai)
        self.bind("<ButtonRelease-1>", self._tekan_lepas)
        self._atur_lebar()

    # ---------- ukuran ----------
    def _atur_lebar(self):
        try:
            f = tkfont.Font(font=self._font)
            tw = max(f.measure(x) for x in
                     (self._teks.split("\n") or [""]))
        except Exception:
            tw = len(self._teks) * 7
        tk.Canvas.configure(self, width=max(self._lebar_min,
                                            int(tw) + self._padx * 2))

    # ---------- gambar ----------
    def _gambar(self, _e=None):
        self.delete("all")
        w = int(self.winfo_width())
        h = int(self.winfo_height())
        if w < 6 or h < 6:
            return
        r = max(2, min(self._radius, h // 2 - 1))
        if self._state == "disabled":
            isi = _campur(self._bg, C_BG, 0.55)
            teks = self._dfg or C_MUTED
            garis = C_LINE
            kilau = None
        elif self._tekan:
            isi = _gelapkan(self._bg, 0.18)
            teks = self._fg
            garis = _gelapkan(self._bg, 0.32)
            kilau = None
        elif self._di_atas:
            isi = _cerahkan(self._bg, 1.10)
            teks = self._fg
            garis = _cerahkan(self._bg, 1.5)
            kilau = _cerahkan(self._bg, 1.30)
        else:
            isi = self._bg
            teks = self._fg
            garis = self._garis or _gelapkan(self._bg, 0.30)
            kilau = _cerahkan(self._bg, 1.22)
        kotak_bulat(self, 1, 1, w - 2, h - 2, r, fill=isi, outline=garis)
        if kilau:
            # kilau: gradien vertikal halus mengikuti bentuk kapsul
            for y in range(2, h - 2):
                t = (y - 2) / float(max(1, h - 4))
                warna = _campur(kilau, isi, min(1.0, t * 1.55))
                dalam = 0
                if y < 1 + r:
                    dy = (1 + r) - y
                    if 0 <= dy < r:
                        dalam = r - int((r * r - dy * dy) ** 0.5)
                elif y > h - 2 - r:
                    dy = y - (h - 2 - r)
                    if 0 <= dy < r:
                        dalam = r - int((r * r - dy * dy) ** 0.5)
                self.create_line(2 + dalam, y, w - 2 - dalam, y,
                                 fill=warna)
        self.create_text(w / 2.0, h / 2.0, text=self._teks, fill=teks,
                         font=self._font)

    # ---------- interaksi ----------
    def _masuk(self, _e=None):
        if self._state == "normal":
            self._di_atas = True
            self._gambar()

    def _keluar(self, _e=None):
        self._di_atas = False
        self._tekan = False
        self._gambar()

    def _tekan_mulai(self, _e=None):
        if self._state == "normal":
            self._tekan = True
            self._gambar()

    def _tekan_lepas(self, e=None):
        if self._state != "normal":
            return
        tekan = self._tekan
        self._tekan = False
        self._gambar()
        if (tekan and e is not None
                and 0 <= e.x <= int(self.winfo_width())
                and 0 <= e.y <= int(self.winfo_height())
                and self._perintah):
            try:
                self._perintah()
            except Exception:
                pass

    # ---------- API ala tk.Button ----------
    def config(self, **kw):
        state = kw.pop("state", None)
        if state is not None:
            self._state = state
            self._di_atas = False
            tk.Canvas.configure(self, cursor="hand2"
                                if state == "normal" else "arrow")
        if "text" in kw:
            self._teks = kw.pop("text")
            self._atur_lebar()
        if "bg" in kw:
            self._bg = kw.pop("bg") or C_PANEL2
        if "fg" in kw:
            self._fg = kw.pop("fg") or C_TEXT
        if "disabledforeground" in kw:
            self._dfg = kw.pop("disabledforeground")
        if "command" in kw:
            self._perintah = kw.pop("command")
        if "font" in kw:
            self._font = kw.pop("font")
            self._atur_lebar()
        if kw:
            tk.Canvas.configure(self, **kw)
        self._gambar()

    configure = config


class TombolMenu(TombolKapsul):
    """v5.7: tombol kapsul yang membuka MENU saat diklik
    (pengganti modern tk.Menubutton)."""

    def __init__(self, parent, teks, menu=None, **kw):
        TombolKapsul.__init__(self, parent, teks=teks,
                              perintah=self._buka_menu, **kw)
        self._menu = menu

    def _buka_menu(self):
        m = self._menu
        if not m:
            return
        try:
            m.tk_popup(self.winfo_rootx(),
                       self.winfo_rooty() + self.winfo_height())
        finally:
            try:
                m.grab_release()
            except Exception:
                pass


class KartuBulat(tk.Frame):
    """v5.7: panel kaca bersudut MEMBULAT (bingkai digambar Canvas).

    Pengganti modern tk.LabelFrame: judul kecil di dalam kartu dan
    garis bingkai yang membulat di keempat sudutnya. Isi kartu
    ditaruh di .badan (frame di dalam kartu).
    """

    def __init__(self, parent, judul=None, radius=13, bg=C_BG,
                 garis=C_LINE, warna_judul=C_BLUE,
                 padding=(12, 7, 12, 9)):
        try:
            latar = parent.cget("bg")
        except Exception:
            latar = C_BG
        self._radius = radius
        self._bg = bg
        self._garis = garis
        super().__init__(parent, bg=latar)
        self.cv = tk.Canvas(self, bg=latar, highlightthickness=0, bd=0)
        self.cv.place(relwidth=1.0, relheight=1.0)
        # catatan: canvas dibuat lebih dulu dari judul/badan, jadi
        # otomatis berada di bawahnya (tidak perlu .lower() - nama
        # method itu milik item Canvas, bukan widget)
        kiri, atas, kanan, bawah = padding
        if judul:
            tk.Label(self, text=judul, bg=bg, fg=warna_judul,
                     font=F_H).pack(side="top", anchor="w",
                                    padx=kiri + 2, pady=(atas, 1))
            self.badan = tk.Frame(self, bg=bg)
            self.badan.pack(side="top", fill="both", expand=True,
                            padx=kiri, pady=(1, bawah))
        else:
            self.badan = tk.Frame(self, bg=bg)
            self.badan.pack(side="top", fill="both", expand=True,
                            padx=kiri, pady=(atas, bawah))
        self.bind("<Configure>", self._gambar)

    def _gambar(self, _e=None):
        w = int(self.winfo_width())
        h = int(self.winfo_height())
        if w < 8 or h < 8:
            return
        self.cv.delete("all")
        kotak_bulat(self.cv, 1, 1, w - 2, h - 2, self._radius,
                    fill=self._bg, outline=self._garis)


class HeaderKilau(tk.Canvas):
    """v5.7: header gradien mengkilat di atas tab
    (judul aplikasi + chip versi + hint hotkey)."""

    def __init__(self, parent, tinggi=64):
        super().__init__(parent, height=tinggi, bg=C_BG,
                         highlightthickness=0, bd=0)
        self.bind("<Configure>", lambda _e: self._gambar())

    def _gambar(self, _e=None):
        self.delete("all")
        w = int(self.winfo_width())
        h = int(self.winfo_height())
        if w < 40 or h < 20:
            return
        atas = _cerahkan(C_BLUE_L, 1.35)
        for y in range(h):
            t = y / float(max(1, h - 1))
            self.create_line(0, y, w, y, fill=_campur(atas, C_BG, t))
        self.create_line(0, h - 1, w, h - 1, fill=C_LINE)
        tengah = h / 2.0
        self.create_oval(18, tengah - 5, 28, tengah + 5, fill=C_BLUE,
                         outline="")
        self.create_text(38, tengah - 10, text=APP_NAME, anchor="w",
                         fill=C_TEXT, font=F_TITLE)
        self.create_text(39, tengah + 13, text="MACRO STUDIO EDITION",
                         anchor="w", fill=C_MUTED, font=F_XS)
        teks_v = "v{}".format(APP_VERSION)
        try:
            vw = tkfont.Font(font=F_H).measure(teks_v)
        except Exception:
            vw = 30
        kotak_bulat(self, w - vw - 34, tengah - 13, w - 16, tengah + 13,
                    12, fill=C_BLUE_L, outline=C_BLUE)
        self.create_text(w - 25 - vw / 2.0, tengah, text=teks_v,
                         fill=C_BLUE_D, font=F_H)
        self.create_text(w - vw - 48, tengah,
                         text="F6 Mulai   |   F7 / ESC Berhenti",
                         anchor="e", fill=C_MUTED, font=F_S)


class SidebarMerah(tk.Frame):
    """v6.6: bilah navigasi MERAH di kiri jendela (pengganti tab).

    Berisi merek aplikasi (logo + nama + chip versi), dua tombol
    halaman (STUDIO MAKRO / ALUR CUTMOTIONS) yang diisi ShellApp
    lewat .wadah_nav, serta hint hotkey di bagian bawah.
    Tombol halaman memakai TombolKapsul supaya efek sorot/tekan
    tetap hidup; keadaan aktif = putih dengan teks merah.
    """

    def __init__(self, parent, lebar=228):
        super().__init__(parent, bg=SIDEBAR_BG, width=lebar)
        self.pack_propagate(False)
        self._lebar = lebar

        # ---------- merek ----------
        atas = tk.Frame(self, bg=SIDEBAR_BG)
        atas.pack(side="top", fill="x", padx=16, pady=(18, 0))
        logo = tk.Canvas(atas, width=48, height=48, bg=SIDEBAR_BG,
                         highlightthickness=0, bd=0)
        logo.pack(side="top", anchor="w")
        kotak_bulat(logo, 1, 1, 47, 47, 13, fill="#FFFFFF", outline="")
        logo.create_polygon(19, 13, 19, 35, 38, 24,
                            fill=C_BLUE, smooth=True)
        tk.Label(self, text="CUTUPLOADER", bg=SIDEBAR_BG, fg="#FFFFFF",
                 font=("Segoe UI", 15, "bold")).pack(
            anchor="w", padx=16, pady=(8, 0))
        tk.Label(self, text="PRO  \u2022  MACRO STUDIO", bg=SIDEBAR_BG,
                 fg=SIDEBAR_TEKS, font=("Segoe UI", 8)).pack(
            anchor="w", padx=17)
        chip = tk.Label(self, text="v{}".format(APP_VERSION),
                        bg="#FFFFFF", fg=SIDEBAR_BG,
                        font=("Segoe UI", 9, "bold"), padx=9, pady=2)
        chip.pack(anchor="w", padx=16, pady=(8, 14))

        # ---------- pemisah ----------
        tk.Frame(self, bg="#7F1D1D", height=1).pack(
            fill="x", padx=16, pady=(0, 14))

        # ---------- wadah tombol halaman (diisi ShellApp) ----------
        self.wadah_nav = tk.Frame(self, bg=SIDEBAR_BG)
        self.wadah_nav.pack(side="top", fill="x", padx=12)

        # ---------- kaki sidebar: hint hotkey ----------
        tk.Frame(self, bg="#7F1D1D", height=1).pack(
            side="bottom", fill="x", padx=16, pady=(0, 10))
        kaki = tk.Frame(self, bg=SIDEBAR_BG)
        kaki.pack(side="bottom", fill="x", padx=17, pady=(0, 10))
        tk.Label(kaki, text="F6  =  JALANKAN", bg=SIDEBAR_BG,
                 fg=SIDEBAR_TEKS, font=("Segoe UI", 8, "bold"),
                 anchor="w").pack(fill="x")
        tk.Label(kaki, text="F7 / ESC  =  BERHENTI", bg=SIDEBAR_BG,
                 fg=SIDEBAR_TEKS, font=("Segoe UI", 8),
                 anchor="w").pack(fill="x")
        tk.Label(kaki, text="\u00a9 CutUploader Pro", bg=SIDEBAR_BG,
                 fg="#FCA5A5", font=("Segoe UI", 7),
                 anchor="w").pack(fill="x", pady=(6, 0))


class KolomGulir(tk.Frame):
    """v6.6: kolom vertikal yang BISA DIGULIR (kolom pengaturan
    kiri). Isi ditaruh di .badan; lebar isi selalu mengikuti
    lebar kolom supaya kartu-kartu pas penuh. Kalau tinggi isi
    melebihi kolom, muncul scrollbar di kanan - tidak ada lagi
    bagian kartu yang terpotong."""

    def __init__(self, parent, lebar=LEBAR_KIRI):
        super().__init__(parent, bg=C_BG, width=lebar)
        self.pack_propagate(False)
        self.cvs = tk.Canvas(self, bg=C_BG, highlightthickness=0,
                             bd=0)
        vsb = ttk.Scrollbar(self, orient="vertical",
                            command=self.cvs.yview)
        self.cvs.configure(yscrollcommand=vsb.set)
        vsb.pack(side="right", fill="y")
        self.cvs.pack(side="left", fill="both", expand=True)
        self.badan = tk.Frame(self.cvs, bg=C_BG)
        self._win = self.cvs.create_window(
            (0, 0), window=self.badan, anchor="nw")
        self.cvs.bind("<Configure>", self._atur_lebar)
        self.badan.bind(
            "<Configure>",
            lambda _e: self.cvs.configure(
                scrollregion=self.cvs.bbox("all")))
        # gulir roda mouse (Windows: MouseWheel, Linux: Button-4/5)
        for urutan in (self.cvs, self.badan):
            urutan.bind("<MouseWheel>", self._roda)
            urutan.bind("<Button-4>", self._roda)
            urutan.bind("<Button-5>", self._roda)

    def _atur_lebar(self, _e=None):
        self.cvs.itemconfigure(self._win,
                               width=self.cvs.winfo_width())

    def _roda(self, e):
        try:
            num = getattr(e, "num", None)
            if num == 4:
                self.cvs.yview_scroll(-2, "units")
            elif num == 5:
                self.cvs.yview_scroll(2, "units")
            else:
                self.cvs.yview_scroll(
                    -2 if getattr(e, "delta", 0) > 0 else 2,
                    "units")
        except Exception:
            pass


class StripSembunyiKiri(tk.Frame):
    """v7.6: strip SEMPIT di tepi kiri area kerja dengan tombol
    panah KIRI/KANAN untuk MENYEMBUNYIKAN kolom kartu pengaturan
    (VIDEO & CAPTION dst) dan MENAMPILKANNYA lagi.

    - kolom tampak  : tombol "\\u25c0" (klik = kolom melipat ke kiri,
      hanya tersisa area tabel/PROPERTI - pratinjau permintaan user)
    - kolom tersembunyi: strip tetap ada di tepi paling kiri,
      tombol berubah "\\u25b6" (klik = kolom muncul lagi persis di
      posisi semula, SEBELUM strip, dengan opsi pack yang sama)

    Kolom disembunyikan dengan pack_forget lalu dikembalikan
    memakai pack(before=strip) supaya urutan tata letak kiri -
    strip - area kerja selalu benar."""

    def __init__(self, parent, kolom, opsi_pack=None):
        """
        parent    : wadah tempat strip dipack (sama dengan kolom)
        kolom     : widget kolom kiri (KolomGulir) yang disembunyikan
        opsi_pack : dict opsi pack utk mengembalikan kolom persis
                    seperti semula (side/fill/padx/pady)
        """
        super().__init__(parent, bg=C_PANEL2, width=17,
                         highlightthickness=1,
                         highlightbackground=C_LINE)
        self.pack_propagate(False)
        self._kolom = kolom
        self._opsi = dict(opsi_pack or
                          {"side": "left", "fill": "y",
                           "padx": (8, 4), "pady": (4, 8)})
        self._tersembunyi = False
        self.btn = tk.Button(
            self, text="\u25c0", width=2, bd=0, relief="flat",
            bg=C_PANEL2, fg=C_TEXT, activebackground=C_SELROW,
            activeforeground=C_TEXT, font=F_XS, cursor="hand2",
            command=self.sembunyikan)
        self.btn.pack(side="top", pady=(4, 0))

    def sembunyikan(self):
        """Lipat kolom kartu ke kiri; tombol berubah jadi \\u25b6."""
        self._kolom.pack_forget()
        self._tersembunyi = True
        self.btn.config(text="\u25b6", command=self.tampilkan)

    def tampilkan(self):
        """Kembalikan kolom kartu tepat SEBELUM strip (posisi awal);
        tombol kembali jadi \\u25c0."""
        kw = dict(self._opsi)
        kw["before"] = self
        self._kolom.pack(**kw)
        self._tersembunyi = False
        self.btn.config(text="\u25c0", command=self.sembunyikan)

    def toggle(self):
        if self._tersembunyi:
            self.tampilkan()
        else:
            self.sembunyikan()

    def tersembunyi(self):
        return self._tersembunyi


class StripSembunyiAtas(tk.Frame):
    """v7.7: strip TIPIS mendatar di bawah sebuah kartu toolbar
    dengan tombol panah ATAS/BAWAH untuk MENYEMBUNYIKAN kartu
    toolbar (mis. kartu SALIN..TES CARI di tab STUDIO) dan
    MENAMPILKANNYA lagi - permintaan user (gambar referensi).

    - kartu tampak  : tombol "\\u25b2" (klik = kartu toolbar
      melipat; hanya tersisa strip tipis setinggi \u00b12 piksel)
    - kartu tersembunyi: strip tetap ada di posisinya, tombol
      berubah "\\u25bc" (klik = kartu muncul lagi persis di
      posisi semula, SEBELUM strip, dengan opsi pack yang sama)

    Kartu disembunyikan dengan pack_forget lalu dikembalikan
    memakai pack(before=strip) supaya urutan tata letak
    toolbar - strip - area bawah selalu benar (pola sama
    dengan StripSembunyiKiri v7.6)."""

    def __init__(self, parent, kartu, opsi_pack=None):
        """
        parent    : wadah tempat strip dipack (sama dengan kartu)
        kartu     : widget kartu toolbar yang disembunyikan
        opsi_pack : dict opsi pack utk mengembalikan kartu persis
                    seperti semula (side/fill/padx/pady)
        """
        super().__init__(parent, bg=C_PANEL2,
                         highlightthickness=1,
                         highlightbackground=C_LINE)
        self._kartu = kartu
        self._opsi = dict(opsi_pack or
                          {"side": "top", "fill": "x",
                           "padx": 6, "pady": (2, 2)})
        self._tersembunyi = False
        self.btn = tk.Button(
            self, text="\u25b2", width=3, bd=0, relief="flat",
            bg=C_PANEL2, fg=C_TEXT, activebackground=C_SELROW,
            activeforeground=C_TEXT, font=F_XS, cursor="hand2",
            command=self.sembunyikan)
        self.btn.pack(side="top", pady=(0, 1))

    def sembunyikan(self):
        """Lipat kartu toolbar; tombol berubah jadi \\u25bc."""
        self._kartu.pack_forget()
        self._tersembunyi = True
        self.btn.config(text="\u25bc", command=self.tampilkan)

    def tampilkan(self):
        """Kembalikan kartu toolbar tepat SEBELUM strip (posisi
        awal); tombol kembali jadi \\u25b2."""
        kw = dict(self._opsi)
        kw["before"] = self
        self._kartu.pack(**kw)
        self._tersembunyi = False
        self.btn.config(text="\u25b2", command=self.sembunyikan)

    def toggle(self):
        if self._tersembunyi:
            self.tampilkan()
        else:
            self.sembunyikan()

    def tersembunyi(self):
        return self._tersembunyi


class PanelGulir(tk.Frame):
    """v7.0: wadah yang BISA DIGULIR utk panel PROPERTI LANGKAH.

    Persis seperti bilah gulir pada aplikasi obrolan: kalau isi
    panel (form properti) melebihi tinggi kartunya, OTOMATIS muncul
    scrollbar kecil di sisi kanan yang bisa ditarik naik-turun;
    kalau isinya muat, scrollbar menghilang sendiri. Roda mouse di
    atas panel (termasuk di atas kolom isian) ikut menggulir."""

    def __init__(self, parent):
        super().__init__(parent, bg=C_BG)
        self.cvs = tk.Canvas(self, bg=C_BG, highlightthickness=0,
                             bd=0)
        self.vsb = ttk.Scrollbar(self, orient="vertical",
                                 command=self.cvs.yview)
        # v7.2: scrollbar HORIZONTAL (geser ke kiri/kanan) - gaya
        # sama: muncul kalau isi lebih lebar dari panel, hilang
        # kalau muat
        self.hsb = ttk.Scrollbar(self, orient="horizontal",
                                 command=self.cvs.xview)
        self.cvs.configure(yscrollcommand=self._sinkron,
                           xscrollcommand=self._sinkron_h)
        self.vsb.pack(side="right", fill="y")
        self.hsb.pack(side="bottom", fill="x")
        self.cvs.pack(side="left", fill="both", expand=True)
        self.badan = tk.Frame(self.cvs, bg=C_BG)
        self._win = self.cvs.create_window(
            (0, 0), window=self.badan, anchor="nw")
        self.cvs.bind("<Configure>", self._atur_lebar)
        self.badan.bind("<Configure>", self._atur_isi)
        self._vsb_tampil = True
        self._hsb_tampil = True
        # satu listener roda mouse global; HANYA aktif kalau pointer
        # sedang berada di dalam panel ini (jadi dua halaman yang
        # sama-sama memakai PanelGulir tidak saling berebut)
        try:
            top = self.winfo_toplevel()
            top.bind_all("<MouseWheel>", self._roda, add="+")
            top.bind_all("<Button-4>", self._roda, add="+")
            top.bind_all("<Button-5>", self._roda, add="+")
        except Exception:
            pass

    def _atur_isi(self, _e=None):
        # v7.2: digabung - update scrollregion + lebar isi setiap
        # kali ukuran alami konten berubah
        self.cvs.configure(scrollregion=self.cvs.bbox("all"))
        self._atur_lebar()

    def _atur_lebar(self, _e=None):
        # v7.2: lebar isi = maks(lebar canvas, lebar alami konten)
        # - kalau konten lebih lebar dari panel, isi TIDAK dipaksa
        # menyempit lagi, tapi bisa digeser ke kanan lewat scrollbar
        try:
            w = max(self.cvs.winfo_width(),
                    self.badan.winfo_reqwidth())
        except Exception:
            w = self.cvs.winfo_width()
        self.cvs.itemconfigure(self._win, width=w)

    def _sinkron(self, awal, akhir):
        self.vsb.set(awal, akhir)
        try:
            muat = (float(akhir) - float(awal)) >= 0.999
        except Exception:
            muat = True
        if muat and self._vsb_tampil:
            # isi muat -> scrollbar kecil menghilang sendiri
            self.vsb.pack_forget()
            self._vsb_tampil = False
        elif not muat and not self._vsb_tampil:
            # isi penuh -> muncul lagi di sisi kanan (urutan pack
            # dipulihkan dengan before= supaya tetap di slot kanan)
            self.vsb.pack(side="right", fill="y", before=self.cvs)
            self._vsb_tampil = True

    def _pointer_di_dalam(self):
        try:
            if not self.winfo_ismapped():
                return False
            x, y = self.winfo_pointerxy()
            wx, wy = self.winfo_rootx(), self.winfo_rooty()
            return (wx <= x < wx + self.winfo_width()
                    and wy <= y < wy + self.winfo_height())
        except Exception:
            return False

    def _roda(self, e):
        w = getattr(e, "widget", None)
        # widget yang punya guliran sendiri (dropdown, kotak teks
        # panjang, tabel) biarkan mengatur dirinya sendiri
        if isinstance(w, (ttk.Combobox, tk.Spinbox, tk.Listbox,
                          tk.Text, ttk.Treeview)):
            return
        if not self._pointer_di_dalam():
            return
        self._gulir(e)

    def _gulir(self, e):
        try:
            # v7.2: Shift + roda mouse = geser ke KIRI/KANAN
            if getattr(e, "state", 0) & 0x0001:
                ke_kiri = (getattr(e, "num", None) == 4
                           or getattr(e, "delta", 0) > 0)
                self.cvs.xview_scroll(-3 if ke_kiri else 3, "units")
                return
            num = getattr(e, "num", None)
            if num == 4:
                self.cvs.yview_scroll(-3, "units")
            elif num == 5:
                self.cvs.yview_scroll(3, "units")
            else:
                self.cvs.yview_scroll(
                    -3 if getattr(e, "delta", 0) > 0 else 3,
                    "units")
        except Exception:
            pass

    def _sinkron_h(self, awal, akhir):
        # v7.2: scrollbar horizontal gaya obrolan - muncul saat isi
        # lebih lebar dari panel, hilang sendiri saat muat
        self.hsb.set(awal, akhir)
        try:
            muat = (float(akhir) - float(awal)) >= 0.999
        except Exception:
            muat = True
        if muat and self._hsb_tampil:
            self.hsb.pack_forget()
            self._hsb_tampil = False
        elif not muat and not self._hsb_tampil:
            try:
                self.hsb.pack(side="bottom", fill="x",
                              before=self.cvs)
                self._hsb_tampil = True
            except Exception:
                pass

    def ke_atas(self):
        """Kembalikan guliran panel ke paling atas & tepi kiri."""
        try:
            self.cvs.yview_moveto(0)
            self.cvs.xview_moveto(0)  # v7.2
        except Exception:
            pass

    def mulai_isi(self):
        """Panggil SETELAH isi lama dikosongkan & SEBELUM isi baru
        ditaruh. Tk tidak pernah menyusutkan 'requested size'
        secara otomatis, jadi tanpa reset ini tinggi konten lama
        'nyangkut' dan scrollbar tetap muncul padahal isi baru
        sudah pendek."""
        try:
            self.badan.configure(height=1)
            for w in self.badan.winfo_children():
                w.configure(height=1)
        except Exception:
            pass


def render_properti_multi(tab, pilihan, catatan=""):
    """v5.7: isi panel PROPERTI saat BANYAK baris terpilih."""
    tab._loading_prop = True
    for wdg in tab.prop_body.winfo_children():
        wdg.destroy()
    try:
        tab.panel_prop.mulai_isi()  # v7.0: reset tinggi konten
    except Exception:
        pass
    tab.lbl_ambil = None
    kotak = tk.Frame(tab.prop_body, bg=C_BG)
    kotak.pack(fill="both", expand=True)
    tk.Label(kotak, text="{} LANGKAH DIPILIH".format(len(pilihan)),
             bg=C_BG, fg=C_BLUE, font=F_TITLE).pack(pady=(4, 4))
    pesan = ("Aksi massal untuk semua langkah terpilih:\n\n"
             "  -  Ctrl+C / SALIN   = salin semua langkah terpilih\n"
             "  -  Ctrl+V / TEMPEL  = tempel berurutan setelah acuan\n"
             "  -  Del / HAPUS      = hapus semua langkah terpilih\n"
             + catatan +
             "\n  -  Klik SATU baris (tanpa Ctrl/Shift) untuk "
             "menyunting propertinya di panel ini.")
    tk.Label(kotak, text=pesan, bg=C_BG, fg=C_MUTED, font=F_N,
             justify="left").pack()
    tab._loading_prop = False

# ------------------------------------------------------------
# Definisi 13 slot posisi klik di situs CutMotions (urutan A-J)
#   (kunci, label pendek, wajib?, nama lengkap)
# ------------------------------------------------------------
POSISI_DEF = [
    ("pos_jadwal",     "A - Jadwal rilis",        True,
     "TOMBOL 'JADWAL RILIS / PUBLIKASI'"),
    ("pos_negara",     "B - Dropdown NEGARA",     True,
     "DROPDOWN / KOTAK 'NEGARA' (sebelum daftar terbuka)"),
    ("pos_pilih_neg",  "C - Pilih negara",        True,
     "ITEM 'INDONESIA' PADA DAFTAR NEGARA (atau titik klik biasa "
     "bila tidak memakai pencarian gambar)"),
    ("pos_tanggal",    "D - Kolom tanggal-jam",   True,
     "KOLOM TANGGAL & JAM RILIS (tanggal-jam diketik otomatis)"),
    ("pos_oke",        "E - Tombol OKE",          True,
     "TOMBOL 'OKE' PADA DIALOG JADWAL"),
    ("pos_tambah",     "F - + Tambah video",      True,
     "TOMBOL '+ TAMBAH VIDEO'"),
    ("pos_bebas1",     "G - Klik bebas 1",        True,
     "TITIK KLIK BEBAS DI DIALOG PILIH FILE (bisa diulang + scroll)"),
    ("pos_video",      "H - Video pertama",       True,
     "VIDEO PERTAMA DI DAFTAR FILE (diklik, lalu Shift+panah bawah; "
     "TIDAK DIPAKAI bila KETIK NAMA FILE aktif)"),
    ("pos_bebas2",     "H2 - Klik bebas 2",       True,
     "TOMBOL 'BUKA/OPEN' / KLIK BEBAS SETELAH VIDEO TERPILIH"),
    ("pos_edit",       "I1 - EDIT baris-1",       True,
     "TOMBOL 'EDIT' PADA BARIS VIDEO TERATAS"),
    ("pos_judul",      "I2 - Kotak caption baris-1", True,
     "KOTAK CAPTION / JUDUL PADA BARIS TERATAS (saat editor terbuka)"),
    ("pos_konfirmasi", "I3 - Konfirmasi (opsional)", False,
     "TOMBOL 'KONFIRMASI' BARIS TERATAS - KOSONGKAN bila letaknya "
     "sama dengan tombol EDIT (I1)"),
    ("pos_submit",     "J - Tombol SUBMIT",       True,
     "TOMBOL 'SUBMIT / KIRIM' (halaman sudah discroll ke bawah)"),
]
POS_KUNCI = [p[0] for p in POSISI_DEF]
POS_WAJIB = [p[0] for p in POSISI_DEF if p[2]]
JUDUL_POSISI = {p[0]: p[3] for p in POSISI_DEF}
LABEL_POSISI = {p[0]: p[1] for p in POSISI_DEF}
SLOT_JADWAL = ("pos_jadwal", "pos_negara", "pos_pilih_neg",
               "pos_tanggal", "pos_oke")
SLOT_KODE = {
    "pos_jadwal": "A", "pos_negara": "B", "pos_pilih_neg": "C",
    "pos_tanggal": "D", "pos_oke": "E", "pos_tambah": "F",
    "pos_bebas1": "G", "pos_video": "H", "pos_bebas2": "H2",
    "pos_edit": "I1", "pos_judul": "I2", "pos_konfirmasi": "I3",
    "pos_submit": "J",
}

# ---- v4.2: pencarian gambar opsional pada SEMUA langkah ----
GAMBAR_AKSI_OPSI = ("Klik di gambar", "Pindah saja")
# v6.8: + "Tunggu sampai ketemu" - cari terus tanpa batas waktu
# sampai gambar muncul, baru lanjut ke langkah berikutnya.
GAMBAR_GAGAL_OPSI = ("Klik titik X,Y", "Lewati langkah", "Stop alur",
                     "Tunggu sampai ketemu")

# v5.3 (Studio): tidak ada lagi titik X,Y - fallback tanpa posisi
GAMBAR_GAGAL_OPSI_STUDIO = ("Lewati langkah", "Klik tengah area",
                            "Stop alur", "Tunggu sampai ketemu")


def gambar_langkah_default():
    """Config pencarian gambar untuk SATU langkah (bawaan/salinan)."""
    return {"aktif": False, "path": "", "aksi": "Klik di gambar",
            "gagal": "Klik titik X,Y", "radius": "", "mirip": ""}


# Parameter tambahan yang dimiliki SALINAN tiap jenis langkah
# (nama, label tampilan, lebar entry)
PARAM_DEF = {
    "pos_jadwal": [], "pos_negara": [], "pos_pilih_neg": [],
    "pos_oke": [], "pos_tambah": [], "pos_video": [],
    "pos_edit": [], "pos_judul": [], "pos_konfirmasi": [],
    "pos_tanggal": [("teks", "TANGGAL & JAM RILIS", 22)],
    "pos_bebas1": [("klik", "JUMLAH KLIK (0-500)", 6),
                   ("scroll", "JUMLAH SCROLL (0-50)", 6)],
    "pos_bebas2": [("klik", "JUMLAH KLIK (0-20)", 6)],
    "pos_submit": [("klik", "JUMLAH KLIK (1-10)", 6)],
}
PARAM_BAWAAN = {"teks": "", "klik": "1", "scroll": "0"}


# ============================================================
# v5.0 STUDIO MAKRO - langkah generik bebas (ala Jitbit)
# Semua jenis aksi jadi "menu" tersendiri; alur kerja disusun
# sendiri satu per satu pada tabel kosong di tab STUDIO MAKRO.
# ============================================================
JENIS_STUDIO = ("KLIK", "JEDA", "GAMBAR", "KETIK", "TANGGAL_JAM",
                "VIDEO_CAPTION", "PILIHOCR", "TOMBOL", "SCROLL",
                "CATATAN", "LOOP_MULAI", "LOOP_AKHIR")

LABEL_JENIS = {
    "KLIK": "KLIK TITIK",
    "JEDA": "JEDA / TUNGGU",
    "GAMBAR": "CARI GAMBAR",
    "KETIK": "KETIK TEKS",
    "TANGGAL_JAM": "ISI TANGGAL-JAM",
    "VIDEO_CAPTION": "ISI VIDEO & CAPTION",
    "TOMBOL": "TEKAN TOMBOL",
    "SCROLL": "SCROLL",
    "CATATAN": "CATATAN",
    "PILIHOCR": "PILIH+OCR VIDEO DIALOG",
    "LOOP_MULAI": "ULANGI - MULAI",
    "LOOP_AKHIR": "ULANGI - AKHIR",
}

# v5.2: sumber nilai langkah ISI TANGGAL-JAM
# v6.2: tambah "Studio Makro (tab ini)" - dari kartu VIDEO &
#       CAPTION di tab STUDIO MAKRO
SUMBER_TANGGAL_OPSI = ("Tab CutMotions", "Studio Makro (tab ini)",
                       "Tetap (isi sendiri)")

# v6.2: sumber data kartu VIDEO & CAPTION tab STUDIO MAKRO
# (menentukan asal videos/caption/tanggal saat F6 di Studio)
SUMBER_DATA_OPSI = ("Otomatis (Studio dulu, CutMotions kalau kosong)",
                    "Studio Makro (tab ini)",
                    "Tab CutMotions")

# v5.2: pilihan isi langkah ISI VIDEO & CAPTION
# v7.4: tambah "Nama video + caption dasar" - judul video DI DEPAN,
#       spasi - minus - spasi, lalu caption dasar (mis. 'melati -
#       #dangdut'). Pilihan ini TETAP video di depan walau kartu
#       VIDEO & CAPTION memakai urutan 'Caption - Video'.
# v7.8: tambah "Caption 1 + Nama video + Caption 2" - CAPTION 1
#       ({angka} = angka di akhir nama video, boleh ditulis
#       BEBERAPA KALI, semuanya diganti angka yang sama) - nama
#       video TANPA angka akhir - CAPTION 2 (mis. hashtag). Contoh
#       user: 'EP {angka} | Episode {angka}' + 'putri kerajaan (3)'
#       + '#alamgaib #snackfamily #Drama' -> 'EP 3 | Episode 3 -
#       putri kerajaan #alamgaib #snackfamily #Drama'.
# v8.4.4: 'Nama video + Caption 1 + Caption 2' - urutan dibalik
# (permintaan user): nama video di depan, lalu CAPTION 1 ({angka}),
# lalu CAPTION 2 - angka tetap dibaca dari akhir nama video.
ISI_VIDEO_OPSI = ("Jumlah video",
                  "Caption dasar + nama video",
                  "Nama video + caption dasar",
                  "Caption 1 + Nama video + Caption 2",
                  "Nama video + Caption 1 + Caption 2",
                  "Nama video saja",
                  "Teks sendiri + placeholder")

# v6.3: asal NAMA VIDEO utk langkah ISI VIDEO & CAPTION.
# "Daftar video (urutan)" = cara lama: baris ke-i pakai video ke-i
# daftar (terpengaruh urutan upload). "Baca nama di layar (OCR)" =
# aplikasi MEMBACA nama video di layar tiap baris, jadi urutan
# upload tidak berpengaruh (caption selalu ikut nama sebenarnya).
SUMBER_NAMA_OPSI = ("Daftar video (urutan)",
                    "Baca nama di layar (OCR)")

MOUSE_OPSI = ("Klik kiri", "Klik kanan", "Klik dobel")

# label pendek khusus tombol toolbar (menyesuaikan lebar jendela)
LABEL_TB = {
    "KLIK": "+ KLIK",
    "JEDA": "+ JEDA",
    "GAMBAR": "+ CARI GAMBAR",
    "KETIK": "+ KETIK",
    "TANGGAL_JAM": "+ TANGGAL-JAM",
    "VIDEO_CAPTION": "+ VIDEO+CAPTION",
    "TOMBOL": "+ TOMBOL",
    "SCROLL": "+ SCROLL",
    "CATATAN": "+ CATATAN",
    "PILIHOCR": "+ PILIH+OCR",
}

TOMBOL_KB_OPSI = (
    "Enter", "Tab", "Esc", "Spasi",
    "Panah Bawah", "Panah Atas", "Panah Kiri", "Panah Kanan",
    "Backspace", "Delete", "Home", "End", "Page Down", "Page Up",
    "Shift+Tab", "Shift+Panah Bawah", "Shift+Panah Atas",
    "Ctrl+A", "Ctrl+C", "Ctrl+V", "Ctrl+S", "Ctrl+Z",
    "F2", "F4", "F5",
)

# nama tombol -> (modifikasi, kunci pynput); kunci tanpa "Key."
TOMBOL_MAP = {
    "Enter": ("", "enter"), "Tab": ("", "tab"), "Esc": ("", "esc"),
    "Spasi": ("", "space"),
    "Panah Bawah": ("", "down"), "Panah Atas": ("", "up"),
    "Panah Kiri": ("", "left"), "Panah Kanan": ("", "right"),
    "Backspace": ("", "backspace"), "Delete": ("", "delete"),
    "Home": ("", "home"), "End": ("", "end"),
    "Page Down": ("", "page_down"), "Page Up": ("", "page_up"),
    "Shift+Tab": ("shift", "tab"),
    "Shift+Panah Bawah": ("shift", "down"),
    "Shift+Panah Atas": ("shift", "up"),
    "Ctrl+A": ("ctrl", "a"), "Ctrl+C": ("ctrl", "c"),
    "Ctrl+V": ("ctrl", "v"), "Ctrl+S": ("ctrl", "s"),
    "Ctrl+Z": ("ctrl", "z"),
    "F2": ("", "f2"), "F4": ("", "f4"), "F5": ("", "f5"),
}

# v5.4: tombol khusus yang DIREKAM saat REKAM AKSI
# (kunci = objek Key pynput/stub, nilai = nama di TOMBOL_KB_OPSI)
TOMBOL_REKAM_MAP = {
    Key.enter: "Enter", Key.tab: "Tab",
    Key.backspace: "Backspace", Key.delete: "Delete",
    Key.home: "Home", Key.end: "End",
    Key.page_up: "Page Up", Key.page_down: "Page Down",
    Key.up: "Panah Atas", Key.down: "Panah Bawah",
    Key.left: "Panah Kiri", Key.right: "Panah Kanan",
    Key.f2: "F2", Key.f4: "F4", Key.f5: "F5",
}

# v5.4: kombinasi Shift+Panah yang dikenali saat merekam
TOMBOL_REKAM_SHIFT = {
    "Panah Atas": "Shift+Panah Atas",
    "Panah Bawah": "Shift+Panah Bawah",
}


def studio_langkah_baru(jenis, uid, **isi):
    """Satu langkah generik Studio Makro dengan nilai bawaan aman."""
    l = {
        "uid": "s{}".format(uid),
        "jenis": jenis if jenis in JENIS_STUDIO else "KLIK",
        "nama": "",
        "aktif": True,
        "posisi": None,        # [x, y] - KLIK / titik acuan GAMBAR
        "jeda": 0.5,           # jeda sebelum langkah (detik)
        "jeda_klik": 0.30,     # jeda antar klik / tekan (detik)
        # KLIK
        "klik": 1,             # jumlah klik
        "tombol_mouse": "Klik kiri",
        "geser": 0,            # geser Y per putaran loop (piksel)
        # JEDA
        "detik": 1.0,
        # KETIK
        "teks": "",
        "ctrl_a": False,
        "enter": False,
        # TOMBOL
        "tombol_kb": "Enter",
        "jumlah_kb": 1,
        # SCROLL
        "arah": "Turun",
        "jumlah_scroll": 3,
        # CATATAN
        "catatan": "",
        # PILIHOCR (v8.3): jumlah video diselek (0 = ikut jumlah kartu)
        "jumlah_ocr": 0,
        # TANGGAL_JAM (v5.2)
        "sumber": "Tab CutMotions",  # v6.2: Studio lewat _tambah tab Studio
        # VIDEO_CAPTION (v5.2)
        "isi": "Caption dasar + nama video",
        # v6.3: asal nama video + area layar utk mode OCR
        "sumber_nama": SUMBER_NAMA_OPSI[0],
        "ocr_area": None,      # [x1,y1,x2,y2] area nama di layar
        # v7.8: CAPTION 1 (template {angka}) & CAPTION 2 (penutup)
        # utk opsi 'Caption 1 + Nama video + Caption 2'
        "cap1": "",
        "cap2": "",
        # LOOP_MULAI
        "jumlah_loop": 2,
        "ikut_video": False,   # ikut jumlah video tab CutMotions
        # GAMBAR
        "gambar": {"path": "", "aksi": "Klik di gambar",
                   "gagal": "Lewati langkah", "radius": "300",
                   "mirip": "0.80", "fokus": None},
    }
    # nilai bawaan khusus per jenis (sebelum isi menimpa)
    if jenis == "TANGGAL_JAM":
        l["ctrl_a"] = True
        l["teks"] = "2026-09-10 02:05:01"
    elif jenis == "VIDEO_CAPTION":
        l["ctrl_a"] = True
    elif jenis == "PILIHOCR":
        l["jeda_klik"] = 0.5   # dialog perlu waktu sebelum SHIFT+panah
    for k, v in isi.items():
        if k in l and v is not None:
            l[k] = v
    return l


def studio_bersihkan(daftar):
    """Sanitasi daftar langkah Studio dari file JSON (buang rusak)."""
    hasil = []
    if not isinstance(daftar, list):
        return hasil
    for e in daftar:
        if not isinstance(e, dict):
            continue
        jenis = str(e.get("jenis") or "")
        if jenis not in JENIS_STUDIO:
            continue
        l = studio_langkah_baru(jenis, 0)
        for k in l:
            if k == "uid":
                l["uid"] = str(e.get("uid") or "s0")
            elif k == "posisi":
                p = e.get("posisi")
                try:
                    l["posisi"] = [int(p[0]), int(p[1])] if p else None
                except Exception:
                    l["posisi"] = None
            elif k == "gambar":
                g = e.get("gambar")
                if isinstance(g, dict):
                    l["gambar"]["path"] = str(g.get("path") or "")
                    aksi = str(g.get("aksi") or "")
                    l["gambar"]["aksi"] = (aksi
                                           if aksi in GAMBAR_AKSI_OPSI
                                           else "Klik di gambar")
                    gagal = str(g.get("gagal") or "")
                    if gagal in GAMBAR_GAGAL_OPSI_STUDIO:
                        l["gambar"]["gagal"] = gagal
                    elif gagal == "Klik titik X,Y":
                        # makro lama v5.2: titik acuan jadi area
                        l["gambar"]["gagal"] = "Klik tengah area"
                    else:
                        l["gambar"]["gagal"] = "Lewati langkah"
                    l["gambar"]["radius"] = str(g.get("radius") or "300")
                    l["gambar"]["mirip"] = str(g.get("mirip") or "0.80")
                    # v5.3: AREA FOKUS [x1,y1,x2,y2] atau None
                    f = g.get("fokus")
                    if isinstance(f, (list, tuple)) and len(f) == 4:
                        try:
                            fx = [int(float(v)) for v in f]
                            l["gambar"]["fokus"] = [
                                min(fx[0], fx[2]), min(fx[1], fx[3]),
                                max(fx[0], fx[2]), max(fx[1], fx[3])]
                        except (ValueError, TypeError):
                            l["gambar"]["fokus"] = None
                    else:
                        l["gambar"]["fokus"] = None
            elif k == "aktif":
                # langkah tanpa kunci "aktif" dianggap AKTIF
                l[k] = bool(e.get(k, True))
            elif k in ("ctrl_a", "enter", "ikut_video"):
                l[k] = bool(e.get(k))
            elif k in ("jeda", "jeda_klik", "detik"):
                lo = 0.05 if k == "jeda_klik" else 0.0
                l[k] = _angka(e.get(k), l[k], lo, 86400)
            elif k in ("klik", "jumlah_kb", "jumlah_scroll", "geser",
                       "jumlah_loop", "jumlah_ocr"):
                l[k] = int(_angka(e.get(k), l[k], 0, 100000))
            elif k == "tombol_mouse":
                v = str(e.get(k) or "")
                l[k] = v if v in MOUSE_OPSI else "Klik kiri"
            elif k == "arah":
                v = str(e.get(k) or "")
                l[k] = v if v in ("Turun", "Naik") else "Turun"
            elif k == "sumber":
                v = str(e.get(k) or "")
                l[k] = (v if v in SUMBER_TANGGAL_OPSI
                        else "Tab CutMotions")
            elif k == "isi":
                v = str(e.get(k) or "")
                l[k] = (v if v in ISI_VIDEO_OPSI
                        else "Caption dasar + nama video")
            elif k == "sumber_nama":   # v6.3
                v = str(e.get(k) or "")
                l[k] = (v if v in SUMBER_NAMA_OPSI
                        else SUMBER_NAMA_OPSI[0])
            elif k == "ocr_area":      # v6.3: area nama di layar
                a = e.get(k)
                if isinstance(a, (list, tuple)) and len(a) == 4:
                    try:
                        ax = [int(float(v)) for v in a]
                        l[k] = [min(ax[0], ax[2]), min(ax[1], ax[3]),
                                max(ax[0], ax[2]), max(ax[1], ax[3])]
                    except (ValueError, TypeError):
                        l[k] = None
                else:
                    l[k] = None
            elif k in ("teks", "catatan", "tombol_kb", "nama",
                       "cap1", "cap2"):   # cap1/cap2: v7.8
                l[k] = str(e.get(k) if e.get(k) is not None else l[k])
        hasil.append(l)
    return hasil


# ------------------------------------------------------------
# v5.4 REKAM AKSI - ubah kejadian mentah hasil rekaman menjadi
# langkah Studio Makro. Dipisah dari GUI supaya bisa diuji
# otomatis tanpa layar / pynput.
# ------------------------------------------------------------
def perekam_bangun_langkah(kejadian, mulai_uid=0, jeda_maks=10.0):
    """Ubah urutan kejadian rekaman menjadi langkah Studio Makro.

    kejadian = list dict hasil rekaman (urut waktu):
      {"tipe": "klik", "x": .., "y": .., "tombol": "kiri"/"kanan",
       "waktu": waktu_unix}
      {"tipe": "char", "teks": "a", "waktu": ..}   (karakter tercetak)
      {"tipe": "tombol", "nama": "Enter", "waktu": ..}
      {"tipe": "scroll", "arah": "Turun"/"Naik", "waktu": ..}

    Aturan penggabungan:
      - Huruf/angka berurutan digabung jadi SATU langkah KETIK.
      - 2 klik kiri < 0,45 detik di posisi hampir sama = Klik dobel.
      - Gulungan mouse searah berurutan (< 1,5 detik) jadi SATU
        langkah SCROLL dengan jumlah gulungan digabung.
      - Jeda antar langkah = jarak waktu kejadian asli, dibatasi
        0,1 - jeda_maks detik (biarkan user menyunting).

    Mengembalikan (daftar_langkah, uid_terakhir_dipakai).
    """
    langkah = []
    uid = int(mulai_uid)
    terakhir = [None]     # waktu kejadian sebelumnya (list = mutable)

    def jeda_dari(waktu):
        if terakhir[0] is None:
            return 0.2
        return round(_angka(waktu - terakhir[0], 0.1, 0.1, jeda_maks), 1)

    def tambah(jenis, waktu, **isi):
        nonlocal uid
        uid += 1
        l = studio_langkah_baru(jenis, uid, **isi)
        l["jeda"] = jeda_dari(waktu)
        langkah.append(l)
        return l

    teks_buf = []                      # huruf berurutan belum dilucutkan
    teks_mulai = [None]
    teks_akhir = [None]
    scroll_buf = [None]                # gulungan berurutan belum dilucutkan
    klik_terakhir = [None]             # utk deteksi klik dobel

    def flush_teks():
        """Lucutkan huruf terkumpul jadi satu langkah KETIK."""
        if not teks_buf:
            return None
        l = tambah("KETIK", teks_mulai[0], teks="".join(teks_buf))
        terakhir[0] = teks_akhir[0]
        teks_buf.clear()
        teks_mulai[0] = teks_akhir[0] = None
        return l

    def flush_scroll():
        """Lucutkan gulungan terkumpul jadi satu langkah SCROLL."""
        if scroll_buf[0] is None:
            return None
        s = scroll_buf[0]
        l = tambah("SCROLL", s["waktu"], arah=s["arah"],
                   jumlah_scroll=s["jumlah"])
        terakhir[0] = s["waktu_akhir"]
        scroll_buf[0] = None
        return l

    for ev in kejadian:
        if not isinstance(ev, dict):
            continue
        tipe = ev.get("tipe")
        waktu = _angka(ev.get("waktu"), 0.0, 0, 1e18)
        if tipe == "klik":
            flush_teks()
            flush_scroll()
            x = int(_angka(ev.get("x"), 0, 0, 100000))
            y = int(_angka(ev.get("y"), 0, 0, 100000))
            kanan = (ev.get("tombol") == "kanan")
            # deteksi klik dobel: klik kiri berikutnya < 0,45 dtk dan
            # posisinya hampir sama (<= 6 px) -> ubah langkah sebelumnya
            kt = klik_terakhir[0]
            if (not kanan and kt is not None
                    and abs(waktu - kt["waktu"]) <= 0.45
                    and abs(x - kt["x"]) <= 6
                    and abs(y - kt["y"]) <= 6):
                kt["langkah"]["tombol_mouse"] = "Klik dobel"
                klik_terakhir[0] = None
                terakhir[0] = waktu
                continue
            l = tambah("KLIK", waktu, posisi=[x, y],
                       tombol_mouse="Klik kanan" if kanan
                       else "Klik kiri")
            klik_terakhir[0] = None if kanan else {
                "langkah": l, "x": x, "y": y, "waktu": waktu}
            terakhir[0] = waktu
        elif tipe == "char":
            ch = str(ev.get("teks") or "")
            if not ch:
                continue
            if not teks_buf:
                flush_scroll()
                teks_mulai[0] = waktu
            teks_buf.append(ch)
            teks_akhir[0] = waktu
            klik_terakhir[0] = None
        elif tipe == "tombol":
            flush_teks()
            flush_scroll()
            nama = str(ev.get("nama") or "")
            if nama:
                tambah("TOMBOL", waktu, tombol_kb=nama)
            terakhir[0] = waktu
        elif tipe == "scroll":
            flush_teks()
            arah = "Naik" if ev.get("arah") == "Naik" else "Turun"
            s = scroll_buf[0]
            if (s is not None and s["arah"] == arah
                    and abs(waktu - s["waktu_akhir"]) <= 1.5):
                s["jumlah"] += 1
                s["waktu_akhir"] = waktu
            else:
                flush_scroll()
                scroll_buf[0] = {"arah": arah, "jumlah": 1,
                                 "waktu": waktu, "waktu_akhir": waktu}
            klik_terakhir[0] = None
    flush_teks()
    flush_scroll()
    return langkah, uid


def area_dari_langkah(l):
    """v5.3: hitung AREA FOKUS pencarian gambar dari sebuah langkah.

    Urutan prioritas:
      1. l["gambar"]["fokus"]  - kotak [x1,y1,x2,y2] pilihan user.
      2. l["posisi"] + radius  - makro lama v5.2 (titik acuan)
         dikonversi jadi kotak persegi, supaya makro lama tetap
         berjalan tanpa diubah.
      3. None                  - cari di seluruh layar.
    """
    g = l.get("gambar") or {}
    f = g.get("fokus")
    if isinstance(f, (list, tuple)) and len(f) == 4:
        try:
            fx = [int(v) for v in f]
            return [min(fx[0], fx[2]), min(fx[1], fx[3]),
                    max(fx[0], fx[2]), max(fx[1], fx[3])]
        except (ValueError, TypeError):
            pass
    titik = l.get("posisi")
    if titik:
        try:
            px, py = int(titik[0]), int(titik[1])
        except (ValueError, TypeError, IndexError):
            return None
        r = int(_angka(g.get("radius"), 300, 10, 4000))
        return [max(0, px - r), max(0, py - r), px + r, py + r]
    return None


def isi_placeholder(teks, idx, caption, videos, jumlah=None):
    """Ganti {caption} {video} {no} {jumlah} pada teks langkah.

    idx    = nomor putaran loop dalam (0-based);
    videos = daftar nama file video (baris ke-idx dipakai);
    jumlah = jumlah video total (bawaan: sepanjang daftar videos).
    """
    teks = str(teks or "")
    if "{" not in teks:
        return teks
    if videos:
        nama = videos[idx] if 0 <= idx < len(videos) else videos[0]
        nama = os.path.splitext(os.path.basename(nama))[0]
        caption_val = compose_caption(caption, nama)
    else:
        # tidak ada video: caption dasar saja, {video} kosong
        nama = ""
        caption_val = (caption or "").strip()
    if jumlah is None:
        jumlah = len(videos) if videos else 0
    teks = teks.replace("{caption}", caption_val)
    teks = teks.replace("{video}", nama)
    teks = teks.replace("{no}", str(idx + 1))
    teks = teks.replace("{jumlah}", str(jumlah))
    return teks


def cari_akhir_loop(langkah, i):
    """Dari LOOP_MULAI di indeks i, cari indeks LOOP_AKHIR pasangannya.

    Tahan blok bersarang (loop dalam loop). Bila tidak ada pasangan,
    kembalikan -1.
    """
    dalam = 0
    for j in range(i + 1, len(langkah)):
        t = langkah[j].get("jenis")
        if t == "LOOP_MULAI":
            dalam += 1
        elif t == "LOOP_AKHIR":
            if dalam == 0:
                return j
            dalam -= 1
    return -1


# ------------------------------------------------------------
# v5.5: Tampilan & mesin eksekusi langkah Studio Makro sebagai
# FUNGSI MODUL - dipakai BERSAMA oleh tab STUDIO MAKRO dan
# tab ALUR CUTMOTIONS (A-J). Dengan begini SEMUA menu Studio
# (klik, jeda, cari gambar, ketik, tanggal-jam, video+caption,
# tombol, scroll, catatan, blok ULANGI) bisa dimasukkan ke
# dalam alur CutMotions dan dijalankan tepat di posisinya.
# ------------------------------------------------------------


def studio_detail_teks(l):
    """Teks kolom DETAIL untuk satu langkah Studio (semua jenis)."""
    jenis = l["jenis"]
    pos = l.get("posisi")
    pos_t = "({},{})".format(pos[0], pos[1]) if pos else "belum diatur"
    if jenis == "KLIK":
        mode = str(l.get("tombol_mouse") or "Klik kiri").lower()
        n = int(_angka(l.get("klik"), 1, 0, 500))
        geser = int(_angka(l.get("geser"), 0, 0, 100000))
        teks = "{} | {}x".format(pos_t, mode)
        if n != 1:
            teks += " x{}".format(n)
        if geser:
            teks += " | geser +{} px/putaran".format(geser)
        return teks
    if jenis == "PILIHOCR":
        jml = int(_angka(l.get("jumlah_ocr"), 0, 0, 100000))
        return ("{} | klik+baca blok sekaligus | jumlah: {}"
                .format(pos_t, jml if jml else "ikut kartu"))
    if jenis == "JEDA":
        return "tunggu {:.1f} detik".format(
            _angka(l.get("detik"), 1.0, 0, 86400))
    if jenis == "GAMBAR":
        g = l.get("gambar") or {}
        gm = os.path.basename(str(g.get("path") or "")) \
            if g.get("path") else "(gambar belum dipilih)"
        aksi_t = ("pindah saja"
                  if g.get("aksi") == "Pindah saja" else "klik gambar")
        f = g.get("fokus")
        if isinstance(f, (list, tuple)) and len(f) == 4:
            fokus_t = "fokus ({},{})-({},{})".format(
                f[0], f[1], f[2], f[3])
        else:
            fokus_t = "cari di seluruh layar"
        return "{} | {} | {}".format(fokus_t, gm, aksi_t)
    if jenis == "KETIK":
        t = str(l.get("teks") or "")
        if len(t) > 42:
            t = t[:42] + "..."
        extra = " | Ctrl+A dulu" if l.get("ctrl_a") else ""
        if l.get("enter"):
            extra += " | Enter"
        return '"{}"{}'.format(t, extra)
    if jenis == "TANGGAL_JAM":
        sumber = str(l.get("sumber") or "Tab CutMotions")
        if sumber == "Tetap (isi sendiri)":
            val = str(l.get("teks") or "(kosong)")
            if len(val) > 22:
                val = val[:22] + "..."
            return "{} | tetap: {}".format(pos_t, val)
        if sumber == "Studio Makro (tab ini)":
            return "{} | dari kartu VIDEO & CAPTION Studio".format(pos_t)
        return "{} | dari kartu VIDEO & CAPTION tab CutMotions".format(
            pos_t)
    if jenis == "VIDEO_CAPTION":
        isi = str(l.get("isi") or "Caption dasar + nama video")
        if isi == "Teks sendiri + placeholder":
            t = str(l.get("teks") or "")
            if len(t) > 26:
                t = t[:26] + "..."
            teks = "{} | teks: {}".format(pos_t, t or "(kosong)")
        elif isi in ("Caption 1 + Nama video + Caption 2",
                     "Nama video + Caption 1 + Caption 2"):
            # v7.8: pratinjau CAPTION 1 & CAPTION 2 di kolom PARAMETER
            c1 = str(l.get("cap1") or "")
            if len(c1) > 20:
                c1 = c1[:20] + "..."
            c2 = str(l.get("cap2") or "")
            if len(c2) > 16:
                c2 = c2[:16] + "..."
            teks = "{} | cap1: {} | cap2: {}".format(
                pos_t, c1 or "(kosong)", c2 or "(kosong)")
        else:
            teks = "{} | {}".format(pos_t, isi.lower())
        # v6.3: tanda mode OCR
        if str(l.get("sumber_nama") or "") == "Baca nama di layar (OCR)":
            a = l.get("ocr_area")
            arah_t = ("({},{})-({},{})".format(*a) if a
                      else "area belum dipilih")
            teks += " | BACA LAYAR {}".format(arah_t)
        return teks
    if jenis == "TOMBOL":
        return "tekan {} x{}".format(
            l.get("tombol_kb"),
            int(_angka(l.get("jumlah_kb"), 1, 1, 500)))
    if jenis == "SCROLL":
        return "{} x{}".format(
            l.get("arah"),
            int(_angka(l.get("jumlah_scroll"), 3, 0, 1000)))
    if jenis == "CATATAN":
        t = str(l.get("catatan") or l.get("nama") or l.get("label") or "")
        if len(t) > 60:
            t = t[:60] + "..."
        return t
    if jenis == "LOOP_MULAI":
        if l.get("ikut_video"):
            return "ulangi sebanyak jumlah video (tab CutMotions)"
        return "ulangi {}x".format(int(_angka(l.get("jumlah_loop"),
                                              2, 0, 100000)))
    return "kembali ke ULANGI-MULAI di atas"


def studio_ulang_teks(l):
    """Teks kolom ULANGI untuk satu langkah Studio (semua jenis)."""
    jenis = l["jenis"]
    if jenis == "KLIK":
        n = int(_angka(l.get("klik"), 1, 0, 500))
        return "pindah saja" if n == 0 else "{} klik".format(n)
    if jenis == "JEDA":
        return "-"
    if jenis == "GAMBAR":
        return "cari gambar"
    if jenis == "KETIK":
        return "1 ketikan"
    if jenis in ("TANGGAL_JAM", "VIDEO_CAPTION"):
        return "1 ketikan (isi otomatis)"
    if jenis == "TOMBOL":
        return "{} tekanan".format(int(_angka(l.get("jumlah_kb"), 1,
                                              1, 500)))
    if jenis == "SCROLL":
        return "{}x gulungan".format(int(_angka(
            l.get("jumlah_scroll"), 3, 0, 1000)))
    if jenis == "LOOP_MULAI":
        if l.get("ikut_video"):
            return "x jumlah video"
        return "{}x".format(int(_angka(l.get("jumlah_loop"), 2, 0,
                                       100000)))
    if jenis == "LOOP_AKHIR":
        return "akhir blok"
    return "-"


def studio_klik_titik(mesin, titik):
    """Pindahkan mouse lalu klik kiri satu titik."""
    try:
        mesin.mouse.position = (int(titik[0]), int(titik[1]))
        time.sleep(0.15)
        mesin.mouse.click(Button.left, 1)
    except Exception:
        pass


def studio_ketik(mesin, teks, ctrl_a=False, enter=False):
    """Ketik teks di posisi kursor (pilihan Ctrl+A / Enter)."""
    if not teks and not enter:
        return
    try:
        if ctrl_a:
            time.sleep(0.2)
            with mesin.kb.pressed(Key.ctrl):
                mesin.kb.press("a")
                mesin.kb.release("a")
            time.sleep(0.15)
        if teks:
            mesin.kb.type(teks)
        if enter:
            time.sleep(0.1)
            mesin.kb.press(Key.enter)
            mesin.kb.release(Key.enter)
    except Exception as e:
        mesin._set_status("Gagal mengetik: {}".format(e), C_ORANGE)


def studio_gambar_cari(mesin, l):
    """v5.3: cari gambar referensi lalu LANGSUNG DIKLIK / dipindah.

    v5.5: kini fungsi modul bersama - bisa dipakai langkah CARI
    GAMBAR di Studio MaKRO maupun di dalam alur CutMotions.
    TANPA titik acuan X,Y - gambar dicari di AREA FOKUS (atau
    seluruh layar). Kembalikan "stop" bila alur harus berhenti.
    """
    g = l.get("gambar") or {}
    path = str(g.get("path") or "").strip()
    nama = str(l.get("nama") or l.get("label") or "") \
        or LABEL_JENIS["GAMBAR"]
    if not path or not os.path.isfile(path):
        mesin._set_status(
            "Gambar referensi '{}' belum ada - langkah dilewati "
            "(klik POTONG GAMBAR di panel properti).".format(nama),
            C_ORANGE)
        return None
    if not CV_OK:
        mesin._set_status(
            "opencv-python belum terpasang - langkah CARI GAMBAR "
            "'{}' dilewati.".format(nama), C_ORANGE)
        return None
    mirip = _angka(g.get("mirip"), 0.8, 0.5, 0.99)
    area = area_dari_langkah(l)
    if area:
        desk = "area fokus ({},{})-({},{})".format(area[0], area[1],
                                                   area[2], area[3])
    else:
        desk = "seluruh layar"
    hasil = None
    pesan = ""
    # v6.8: mode "Tunggu sampai ketemu" - pencarian TANPA batas
    # waktu (tidak lagi 3x percobaan); tetap bisa dihentikan lewat
    # tombol/hotkey stop karena stop_event dicek tiap putaran.
    pilihan_gagal = str(g.get("gagal") or "Lewati langkah")
    tunggu = pilihan_gagal == "Tunggu sampai ketemu"
    percobaan = 0
    while True:
        percobaan += 1
        if tunggu and mesin.stop_event.is_set():
            mesin._finish(
                "Dihentikan saat MENUNGGU gambar '{}' (tidak pernah "
                "ketemu). {}".format(os.path.basename(path), pesan),
                warn=True)
            return "stop"
        if tunggu:
            mesin._set_status(
                "MENUNGGU gambar '{}' di {} (percobaan {}, TANPA "
                "batas waktu - tekan STOP untuk berhenti)...".format(
                    os.path.basename(path), desk, percobaan), C_ORANGE)
        else:
            mesin._set_status(
                "Cari gambar '{}' di {} (percobaan {}/3, "
                "multi-skala)...".format(os.path.basename(path), desk,
                                         percobaan), C_GREEN)
        hasil, pesan = cari_di_layar_area(path, area, mirip)
        if hasil:
            break
        if not tunggu and percobaan >= 3:
            break
        mesin._sleep(1.0)
    if hasil:
        x, y, skor = hasil
        if str(g.get("aksi")) == "Pindah saja":
            try:
                mesin.mouse.position = (x, y)
            except Exception:
                pass
            mesin._set_status(
                "Gambar '{}' KETEMU di ({}, {}) - kemiripan {:.0%} - "
                "mouse DIPINDAH tanpa klik.".format(nama, x, y, skor),
                C_GREEN)
            return None
        mesin._set_status(
            "Gambar '{}' KETEMU di ({}, {}) - kemiripan {:.0%} - "
            "diklik.".format(nama, x, y, skor), C_GREEN)
        studio_klik_titik(mesin, (x, y))
        return None
    # ---- tidak ketemu setelah 3 percobaan (mode NON-tunggu) ----
    # (mode "Tunggu sampai ketemu" hanya keluar loop saat ketemu /
    # dihentikan user, jadi tidak pernah sampai ke sini)
    if pilihan_gagal == "Stop alur":
        mesin._finish("Dihentikan: gambar '{}' tidak ketemu 3x. {}"
                      .format(os.path.basename(path), pesan), warn=True)
        return "stop"
    if pilihan_gagal == "Klik tengah area" and area:
        tengah = ((area[0] + area[2]) // 2, (area[1] + area[3]) // 2)
        mesin._set_status(
            "Gambar '{}' tidak ketemu - klik tengah area fokus {}. "
            "{}".format(nama, tengah, pesan), C_ORANGE)
        studio_klik_titik(mesin, tengah)
        return None
    mesin._set_status("Gambar '{}' tidak ketemu - langkah dilewati. "
                      "{}".format(nama, pesan), C_ORANGE)
    return None


def studio_jalankan_langkah(mesin, l, idx=0, videos=None, caption="",
                            jumlah=None, tanggal="", geser_baris=0,
                            tanggal_studio=None):
    """Jalankan SATU langkah Studio (semua jenis kecuali blok ULANGI).

    mesin       : objek dengan mouse, kb, stop_event, _sleep,
                  _set_status, _finish (kedua tab memenuhinya).
    idx         : nomor putaran ULANGI (0-based) / baris caption.
    videos      : daftar nama file video (untuk placeholder).
    caption     : caption dasar.
    jumlah      : jumlah video total (bila None: panjang videos).
    tanggal     : tanggal-jam rilis sumber "Tab CutMotions".
    geser_baris : geser Y tambahan (px) - posisi baris video pada
                  fase caption alur CutMotions (i x JARAK ANTAR BARIS).
    tanggal_studio : v6.2 tanggal-jam rilis dari kartu VIDEO &
                  CAPTION tab STUDIO MAKRO (sumber "Studio Makro
                  (tab ini)").

    Kembalikan "stop" bila alur harus dihentikan, selain itu None.
    """
    jenis = str(l.get("jenis") or "")
    if jenis == "CATATAN":
        teks = str(l.get("catatan") or l.get("nama") or l.get("label")
                   or "")
        if teks:
            mesin._set_status("CATATAN: {}".format(teks), C_BLUE)
        return None
    if jenis == "JEDA":
        d = _angka(l.get("detik"), 1.0, 0, 86400)
        mesin._set_status("Tunggu {:.1f} detik...".format(d), C_GREEN)
        mesin._sleep(d)
        return None
    if jenis == "KLIK":
        titik = l.get("posisi")
        if not titik:
            mesin._set_status("Posisi klik belum diatur - langkah "
                              "dilewati.", C_ORANGE)
            return None
        geser = int(_angka(l.get("geser"), 0, 0, 100000)) * idx \
            + int(geser_baris or 0)
        tujuan = (int(titik[0]), int(titik[1]) + geser)
        n = int(_angka(l.get("klik"), 1, 0, 500))
        jk = max(0.05, _angka(l.get("jeda_klik"), 0.3, 0.05, 60))
        mode = l.get("tombol_mouse") if l.get("tombol_mouse") \
            in MOUSE_OPSI else "Klik kiri"
        try:
            mesin.mouse.position = tujuan
            time.sleep(0.12)
        except Exception:
            pass
        for k in range(n):
            if mesin.stop_event.is_set():
                break
            try:
                if mode == "Klik kanan":
                    mesin.mouse.click(Button.right, 1)
                elif mode == "Klik dobel":
                    mesin.mouse.click(Button.left, 2)
                else:
                    mesin.mouse.click(Button.left, 1)
            except Exception:
                pass
            if k < n - 1:
                time.sleep(jk)
        return None
    if jenis == "GAMBAR":
        return studio_gambar_cari(mesin, l)
    if jenis == "PILIHOCR":
        # v8.3: SEBELUM salinan videos dibuat di bawah, supaya
        # penggantian antrean terasa di langkah-langkah sesudahnya
        return studio_pilih_ocr_dialog(mesin, l, videos, jumlah)
    videos = list(videos or [])
    jumlah_total = int(jumlah) if jumlah else len(videos)
    if jenis == "KETIK":
        teks = isi_placeholder(l.get("teks", ""), idx, caption, videos,
                               jumlah_total)
        studio_ketik(mesin, teks, bool(l.get("ctrl_a")),
                     bool(l.get("enter")))
        return None
    if jenis == "TANGGAL_JAM":
        sumber = str(l.get("sumber") or "Tab CutMotions")
        if sumber == "Tetap (isi sendiri)":
            teks = str(l.get("teks") or "").strip()
        elif sumber == "Studio Makro (tab ini)":
            teks = str(tanggal_studio or "").strip()
        else:
            teks = str(tanggal or "").strip()
        if not teks:
            mesin._set_status(
                "Tanggal-jam masih KOSONG - langkah dilewati. Isi kolom "
                "TANGGAL & JAM RILIS di kartu VIDEO & CAPTION (tab "
                "Studio atau tab CutMotions), atau ganti sumber nilai / "
                "isi tetap di properti langkah.", C_ORANGE)
            return None
        rapikan = parse_tanggal(teks)
        if rapikan:
            teks = rapikan
        else:
            mesin._set_status(
                "Format tanggal '{}' tidak dikenal - diketik apa adanya "
                "(format benar: 2026-09-10 02:05:01).".format(teks),
                C_ORANGE)
        if l.get("posisi"):
            studio_klik_titik(mesin, l["posisi"])
            mesin._sleep(0.4)
        mesin._set_status("Isi tanggal-jam rilis: {}".format(teks),
                          C_GREEN)
        studio_ketik(mesin, teks, bool(l.get("ctrl_a", True)),
                     bool(l.get("enter")))
        return None
    if jenis == "VIDEO_CAPTION":
        isi = str(l.get("isi") or "Caption dasar + nama video")
        # v6.3: mode BACA NAMA DI LAYAR - nama video dibaca (OCR)
        # dari layar, bukan dari urutan daftar. Bila OCR gagal,
        # otomatis jatuh ke urutan daftar supaya alur tetap jalan.
        nama_layar = None
        if str(l.get("sumber_nama") or "") == "Baca nama di layar (OCR)":
            nama_layar, _pesan_ocr = baca_nama_video_layar(mesin, l,
                                                           videos)
        if isi == "Jumlah video":
            teks = str(jumlah_total)
        elif isi == "Nama video saja":
            teks = nama_layar if nama_layar else isi_placeholder(
                "{video}", idx, caption, videos, jumlah_total)
        elif isi == "Nama video + caption dasar":
            # v7.4: judul video SELALU di depan (spasi - minus -
            # spasi lalu caption), TIDAK terpengaruh pilihan URUTAN
            # CAPTION di kartu VIDEO & CAPTION. Ikut mode OCR baca
            # nama di layar; tanpa OCR pakai urutan daftar video.
            if nama_layar:
                teks = compose_caption(caption, nama_layar,
                                       video_dulu=True)
            elif videos:
                # v8.3.5: nama BERIKUTNYA yang belum pernah dipakai
                # (urut klik) - bukan videos[idx] yang bisa mengulang
                # nama pertama terus (laporan user v8.3.4: caption
                # semua video sama)
                nm, _reset_p = pilih_nama_video_berikutnya(mesin,
                                                           videos)
                nm = os.path.splitext(os.path.basename(nm))[0]
                studio_lepas_nama_terpakai(mesin, nm)
                teks = compose_caption(caption, nm, video_dulu=True)
            else:
                teks = (caption or "").strip()
        elif isi in ("Caption 1 + Nama video + Caption 2",
                     "Nama video + Caption 1 + Caption 2"):
            # v8.4.4: opsi 'Nama video + Caption 1 + Caption 2' =
            # urutan dibalik (nama di depan) - logika sumber nama
            # & angka PERSIS sama, hanya urutan penyusunan beda.
            # v7.8: CAPTION 1 (template {angka}) - NAMA VIDEO (tanpa
            # angka akhir) - CAPTION 2. Angka di AKHIR nama video
            # ('putri kerajaan (3)' -> '3') dipakai di {angka} pada
            # CAPTION 1 - {angka} boleh ditulis BEBERAPA KALI (semua
            # diganti angka yang sama, mis. 'EP {angka} | Episode
            # {angka}' -> 'EP 3 | Episode 3') - lalu angka & tanda
            # kurungnya DIBUANG dari nama video.
            # Aturan user: nama video dari antrean dipakai SEKALI
            # untuk caption lalu dilepas (pola v6.1: daftar video
            # dikosongkan setelah alur selesai). Ikut mode OCR baca
            # nama di layar; tanpa OCR pakai urutan daftar video.
            nm = nama_layar
            if not nm and videos:
                # v8.3.5: nama BERIKUTNYA yang belum pernah dipakai
                # (urut klik) - ingatan terpakai bertahan walau box
                # diisi ulang PILIH+OCR / alur diulang (laporan user
                # v8.3.4: caption semua video memakai nama pertama)
                nm, _reset_p = pilih_nama_video_berikutnya(mesin,
                                                           videos)
            # v7.8.1: daftar videos KOSONG (kartu sumber belum diisi -
            # video dipilih manual di dialog situs - atau AMBIL DATA
            # DARI menunjuk tab yang kosong) -> jatuh ke antrean kartu
            # VIDEO & CAPTION tab yang sedang jalan, lalu kartu tab
            # pasangannya, supaya nama video & angka tetap ada.
            if not nm:
                antre = antrean_kartu_mesin(mesin)
                if antre:
                    # v8.3.5: antrean kartu juga ambil nama berikutnya
                    nm, _reset_p = pilih_nama_video_berikutnya(
                        mesin, antre)
            if not nm:
                # v8.3.9: sumber TERAKHIR - ingatan video_terpilih
                # (nama yang pernah dibaca PILIH+OCR) supaya
                # {angka}/{nama} tidak kosong di caption pertama
                # (laporan user v8.3.8: 'EP | EPISODE - > DATA...').
                vt = list(getattr(mesin, "video_terpilih", None) or [])
                if vt:
                    nm, _reset_p = pilih_nama_video_berikutnya(mesin, vt)
                    if nm:
                        mesin._set_status(
                            "Nama video dari ingatan PILIH+OCR "
                            "terakhir ({}) - box & kartu kosong."
                            .format(nm), C_ORANGE)
            if nm and not nama_layar:
                # v8.3.2 (permintaan user): nama terpakai LANGSUNG
                # DIHAPUS dari box/antrean kartu.
                studio_lepas_nama_terpakai(mesin, nm)
            angka = angka_akhir_video(nm) if nm else ""
            nm_tampil = nama_tanpa_angka_akhir(nm) if nm else ""
            teks = bangun_caption3(l.get("cap1"), l.get("cap2"),
                                   nm_tampil, angka,
                                   nama_dulu=(isi == "Nama video "
                                              "+ Caption 1 + "
                                              "Caption 2"))
            if not nm:
                mesin._set_status(
                    "Nama video TIDAK ADA: daftar video & kartu VIDEO & "
                    "CAPTION kosong (atau OCR gagal) - hanya CAPTION 1 & "
                    "CAPTION 2 yang diketik. Pilih video lewat tombol "
                    "PILIH VIDEO di kartu dulu supaya nama + angka ikut "
                    "terisi.", C_ORANGE)
        elif isi == "Teks sendiri + placeholder":
            if nama_layar:
                teks = str(l.get("teks") or "")
                if "{" in teks:
                    cap_val = compose_caption(caption, nama_layar)
                    teks = teks.replace("{caption}", cap_val)
                    teks = teks.replace("{video}", nama_layar)
                    teks = teks.replace("{no}", str(idx + 1))
                    teks = teks.replace("{jumlah}", str(jumlah_total))
            else:
                teks = isi_placeholder(str(l.get("teks") or ""), idx,
                                       caption, videos, jumlah_total)
        else:
            teks = (compose_caption(caption, nama_layar)
                    if nama_layar else isi_placeholder(
                        "{caption}", idx, caption, videos, jumlah_total))
        if not teks:
            mesin._set_status(
                "Tidak ada teks untuk diketik (daftar video / jumlah "
                "kosong) - langkah dilewati.", C_ORANGE)
            return None
        if l.get("posisi"):
            studio_klik_titik(mesin, l["posisi"])
            mesin._sleep(0.4)
        mesin._set_status("Isi {}: {}".format(isi.lower(), teks), C_GREEN)
        studio_ketik(mesin, teks, bool(l.get("ctrl_a", True)),
                     bool(l.get("enter")))
        return None
    if jenis == "TOMBOL":
        nama = str(l.get("tombol_kb") or "Enter").strip() or "Enter"
        n = int(_angka(l.get("jumlah_kb"), 1, 1, 500))
        jk = max(0.05, _angka(l.get("jeda_klik"), 0.3, 0.05, 60))
        mod, kunci = TOMBOL_MAP.get(nama, ("", None))
        try:
            if kunci is None:
                if len(nama) == 1:
                    for k in range(n):
                        if mesin.stop_event.is_set():
                            break
                        mesin.kb.type(nama)
                        if k < n - 1:
                            time.sleep(jk)
                else:
                    mesin._set_status("Tombol '{}' tidak dikenal - "
                                      "dilewati.".format(nama), C_ORANGE)
                return None
            obj = getattr(Key, kunci, None)
            if obj is None:
                mesin._set_status("Tombol '{}' tidak dikenal - dilewati."
                                  .format(nama), C_ORANGE)
                return None

            def tekan():
                mesin.kb.press(obj)
                mesin.kb.release(obj)

            if mod == "shift":
                with mesin.kb.pressed(Key.shift):
                    for k in range(n):
                        if mesin.stop_event.is_set():
                            break
                        tekan()
                        if k < n - 1:
                            time.sleep(jk)
            elif mod == "ctrl":
                with mesin.kb.pressed(Key.ctrl):
                    for k in range(n):
                        if mesin.stop_event.is_set():
                            break
                        tekan()
                        if k < n - 1:
                            time.sleep(jk)
            else:
                for k in range(n):
                    if mesin.stop_event.is_set():
                        break
                    tekan()
                    if k < n - 1:
                        time.sleep(jk)
        except Exception as e:
            mesin._set_status("Gagal menekan tombol: {}".format(e),
                              C_ORANGE)
        return None
    if jenis == "SCROLL":
        n = int(_angka(l.get("jumlah_scroll"), 3, 0, 1000))
        arah = -3 if l.get("arah") == "Turun" else 3
        jk = max(0.05, _angka(l.get("jeda_klik"), 0.3, 0.05, 60))
        for k in range(n):
            if mesin.stop_event.is_set():
                break
            try:
                mesin.mouse.scroll(0, arah)
            except Exception:
                pass
            if k < n - 1:
                time.sleep(jk)
        return None
    return None


def template_cutmotions_steps(cfg, mulai_uid=0):
    """Bangun langkah Studio versi bebas dari setelan tab CutMotions.

    cfg = dict berisi posisi A-J + nilai vars tab CutMotions
    (lihat StudioMakroTab._template_cutmotions).
    Kembalikan list langkah generik siap edit/jalankan.
    """
    steps = []
    ctr = [int(mulai_uid)]

    def add(jenis, **kw):
        ctr[0] += 1
        steps.append(studio_langkah_baru(jenis, ctr[0], **kw))

    pos = cfg.get("posisi") or {}

    def P(k):
        p = pos.get(k)
        return list(p) if p else None

    if not cfg.get("skip_jadwal"):
        add("KLIK", nama="A - Klik 'Jadwal rilis'", posisi=P("pos_jadwal"))
        add("KLIK", nama="B - Klik dropdown 'NEGARA'",
            posisi=P("pos_negara"))
        g = cfg.get("gambar_c")
        if g and g.get("aktif") and g.get("path"):
            gagal_c = str(g.get("gagal") or "")
            if gagal_c not in GAMBAR_GAGAL_OPSI_STUDIO:
                gagal_c = ("Klik tengah area"
                           if gagal_c == "Klik titik X,Y"
                           else "Lewati langkah")
            add("GAMBAR", nama="C - Pilih negara (cari gambar)",
                posisi=P("pos_pilih_neg"),
                gambar={"path": str(g.get("path") or ""),
                        "aksi": g.get("aksi") or "Klik di gambar",
                        "gagal": gagal_c,
                        "radius": str(g.get("radius") or "300"),
                        "mirip": str(g.get("mirip") or "0.80"),
                        "fokus": None})
        else:
            add("KLIK", nama="C - Pilih negara", posisi=P("pos_pilih_neg"))
        add("KLIK", nama="D - Klik kolom tanggal", posisi=P("pos_tanggal"))
        add("TANGGAL_JAM", nama="D - Isi tanggal-jam rilis",
            teks=cfg.get("tanggal", ""), sumber="Tetap (isi sendiri)")
        add("KLIK", nama="E - Klik 'OKE'", posisi=P("pos_oke"))
    add("KLIK", nama="F - Klik '+ Tambah video'", posisi=P("pos_tambah"))
    nk = int(_angka(cfg.get("klik_bebas1"), 2, 0, 500))
    ns = int(_angka(cfg.get("scroll_bebas1"), 0, 0, 50))
    if nk:
        add("KLIK", nama="G - Klik dialog pilih file",
            posisi=P("pos_bebas1"), klik=nk)
    if ns:
        add("SCROLL", nama="G - Scroll dialog pilih file",
            arah=cfg.get("arah_scroll") or "Turun", jumlah_scroll=ns)
    add("KLIK", nama="H - Klik video pertama", posisi=P("pos_video"))
    jumlah = max(1, int(_angka(cfg.get("jumlah"), 5, 1, MAX_BATCH)))
    if jumlah > 1:
        add("TOMBOL", nama="H - Shift+panah bawah (pilih batch)",
            tombol_kb="Shift+Panah Bawah", jumlah_kb=jumlah - 1,
            jeda_klik=0.15)
    nk2 = int(_angka(cfg.get("klik_bebas2"), 1, 0, 20))
    if nk2:
        add("KLIK", nama="H2 - Klik tombol 'Buka'", posisi=P("pos_bebas2"),
            klik=nk2)
    tunggu = _angka(cfg.get("tunggu"), 60, 0, 86400)
    add("CATATAN", nama="Menunggu {} video selesai terupload...".format(
        jumlah))
    add("JEDA", nama="Tunggu upload selesai", detik=tunggu * jumlah)
    jarak = int(_angka(cfg.get("jarak_baris"), 85, 1, 2000))
    add("LOOP_MULAI", nama="Ulangi caption per baris video",
        jumlah_loop=jumlah, ikut_video=True)
    add("KLIK", nama="I1 - Klik tombol 'Edit'", posisi=P("pos_edit"),
        geser=jarak)
    add("KLIK", nama="I2 - Klik kotak caption", posisi=P("pos_judul"),
        geser=jarak)
    add("VIDEO_CAPTION", nama="I2 - Isi caption video ini",
        isi="Caption dasar + nama video", ctrl_a=True)
    add("KLIK", nama="I3 - Klik 'Konfirmasi'",
        posisi=P("pos_konfirmasi") or P("pos_edit"), geser=jarak)
    add("LOOP_AKHIR", nama="Selesai ulangi caption")
    add("SCROLL", nama="Scroll ke bawah (menuju tombol Submit)",
        arah="Turun", jumlah_scroll=10)
    if cfg.get("auto_kirim", True):
        nsub = int(_angka(cfg.get("klik_submit"), 1, 1, 10))
        add("KLIK", nama="J - Klik 'SUBMIT'", posisi=P("pos_submit"),
            klik=nsub)
    return steps


def jeda_default_per():
    """Jeda sebelum langkah (detik) untuk tiap slot - bisa diubah user."""
    return {k: 1.0 for k in POS_KUNCI}


def jeda_klik_default_per():
    """Jeda antar klik di dalam satu langkah (detik)."""
    d = {k: 0.30 for k in POS_KUNCI}
    d["pos_video"] = 0.15   # jeda antar tekanan panah bawah (Shift)
    return d


# v7.3: URUTAN CAPTION - pilihan penulisan di kartu VIDEO & CAPTION.
# "Caption - Video" = cara lama: '#dangdut - melati'
# "Video - Caption" = baru v7.3: 'melati - #dangdut' (judul video di
# depan, spasi, minus, spasi, lalu caption dasar).
CAPTION_URUTAN_OPSI = ("Caption - Video", "Video - Caption")

# Nilai global yang dibaca mesin eksekusi (di-set saat tombol MULAI
# ditekan dari kartu tab aktif, jadi ikut pola snapshot seperti
# pengaturan lain - perubahan di tengah jalan tidak mengubah alur).
_URUTAN_CAPTION = {"video_dulu": False}


def set_urutan_caption(video_dulu):
    """v7.3: pasang urutan caption untuk mesin eksekusi."""
    _URUTAN_CAPTION["video_dulu"] = bool(video_dulu)


def caption_video_dulu_aktif():
    """v7.3: True bila mesin menulis 'video - caption'."""
    return bool(_URUTAN_CAPTION["video_dulu"])


def compose_caption(caption, filename, video_dulu=None):
    """Gabungkan caption dasar + nama file.

    Contoh: caption '#dangdut', file 'melati.mp4' -> '#dangdut - melati'
    v7.3: bila urutan 'Video - Caption' dipilih (video_dulu=True)
    hasilnya 'melati - #dangdut'.
    Jika caption kosong, cukup nama file saja.
    """
    if video_dulu is None:
        video_dulu = _URUTAN_CAPTION["video_dulu"]
    name = os.path.splitext(os.path.basename(filename))[0]
    # v7.5: lapisan kedua - buang ekstensi yang lolos bila nama
    # bawaan OCR masih bersampah ('melati.mp4.' -> 'melati')
    name = buang_ekstensi_akhir(name) or name
    caption = (caption or "").strip()
    if caption:
        if video_dulu:
            return "{} - {}".format(name, caption)
        return "{} - {}".format(caption, name)
    return name


# v7.8: angka di AKHIR nama video utk opsi
# 'Caption 1 + Nama video + Caption 2' - 'putri kerajaan (3)'
# -> '3' dipakai di {angka} CAPTION 1 (boleh berkali-kali) lalu
# DIBUANG dari nama - tanda kurung pembuka ikut dibuang supaya
# tidak tersisa 'putri kerajaan ('.
_RE_ANGKA_AKHIR = re.compile(r"\s*\(?\s*(\d+)\s*\)?\s*$")


def angka_akhir_video(nama):
    """v7.8: angka di AKHIR nama video.

    'putri kerajaan (3).mp4' -> '3';  'film 12.mkv' -> '12';
    tanpa angka di akhir -> ''. Ekstensi dibuang dulu dgn pola
    buang_ekstensi_akhir (lapisan v7.5) supaya hasil OCR yang
    masih membawa '.mp4' tetap benar."""
    dasar = os.path.splitext(os.path.basename(str(nama or "")))[0]
    dasar = buang_ekstensi_akhir(dasar) or dasar
    m = _RE_ANGKA_AKHIR.search(dasar)
    return m.group(1) if m else ""


def nama_tanpa_angka_akhir(nama):
    """v7.8: nama video TANPA angka di akhirnya (angkanya sudah
    dipindah ke CAPTION 1 lewat {angka}).

    'putri kerajaan (3).mp4' -> 'putri kerajaan';
    'film 12.mkv' -> 'film';  tanpa angka -> nama apa adanya."""
    dasar = os.path.splitext(os.path.basename(str(nama or "")))[0]
    dasar = buang_ekstensi_akhir(dasar) or dasar
    bersih = _RE_ANGKA_AKHIR.sub("", dasar)
    return bersih.strip(" -_. ").strip()


def bangun_caption3(cap1, cap2, nama, angka, nama_dulu=False):
    """v7.8: susun 'Caption 1 + Nama video + Caption 2'.

    cap1  : template CAPTION 1; {angka} diganti angka akhir nama
            video dan BOLEH DITULIS BEBERAPA KALI ('EP {angka} |
            Episode {angka}' + '3' -> 'EP 3 | Episode 3').
    nama  : nama video TANPA angka akhir (sudah lewat
            nama_tanpa_angka_akhir).
    cap2  : teks penutup (mis. hashtag).

    Hasil: 'CAPTION 1 - NAMA VIDEO CAPTION 2'; bagian kosong
    dilewati, spasi ganda dirapatkan. Contoh user: 'EP {angka} |
    Episode {angka}' + 'putri kerajaan' + '#alamgaib #snackfamily
    #Drama' + angka '3' -> 'EP 3 | Episode 3 - putri kerajaan
    #alamgaib #snackfamily #Drama'.

    v8.4.4: nama_dulu=True -> 'NAMA VIDEO - CAPTION 1 CAPTION 2'
    (opsi 'Nama video + Caption 1 + Caption 2' - permintaan user)."""
    cap1 = re.sub(r"\s{2,}", " ", str(cap1 or "").replace(
        "{angka}", str(angka or ""))).strip()
    cap1 = cap1.strip(" -|").strip()
    nama = str(nama or "").strip()
    cap2 = re.sub(r"\s{2,}", " ", str(cap2 or "")).strip()
    if nama_dulu:
        # v8.4.4: nama video DI DEPAN - 'model dunia - EP 3 | Episode 3'
        hasil = ("{} - {}".format(nama, cap1) if nama and cap1
                 else nama or cap1)
    elif cap1 and nama:
        hasil = "{} - {}".format(cap1, nama)
    else:
        hasil = cap1 or nama
    if cap2:
        hasil = "{} {}".format(hasil, cap2) if hasil else cap2
    return re.sub(r"\s{2,}", " ", hasil).strip()


def antrean_kartu_mesin(mesin):
    """v7.8.1: kandidat daftar NAMA video dari kartu VIDEO & CAPTION
    tab yang sedang jalan (dan tab pasangannya).

    Dipakai sbg fallback bila langkah ISI VIDEO & CAPTION dipanggil
    TANPA daftar videos - mis. kartu sumber masih kosong (video
    dipilih manual di dialog situs) atau AMBIL DATA DARI menunjuk
    tab yang kosongnya. Urutan: kartu tab yang jalan dulu, lalu
    kartu tab pasangan (Studio <-> CutMotions). Kembalikan daftar
    NAMA file (basename, tanpa path)."""
    kandidat = []

    def _dari(obj):
        try:
            if obj is None:
                return
            if hasattr(obj, "_video_terpakai"):
                kandidat.extend(
                    os.path.basename(p)
                    for p in (obj._video_terpakai() or [])
                    if str(p).strip())
            elif hasattr(obj, "video_terpilih"):
                kandidat.extend(
                    os.path.basename(p)
                    for p in (obj.video_terpilih or [])
                    if str(p).strip())
        except Exception:
            pass

    # kartu tab yang sedang menjalankan alur
    _dari(mesin)
    # lalu kartu tab pasangan lewat shell (tanpa membaca ulang mesin)
    shell = getattr(mesin, "shell", None)
    if shell is not None and shell is not mesin:
        cut = getattr(shell, "tab_cut", None)
        stu = getattr(shell, "tab_studio", None)
        if cut is not mesin:
            _dari(cut)
        if stu is not mesin:
            _dari(stu)
    return kandidat


# ------------------------------------------------------------
# v7.9: TANGKAP DARI DIALOG SITUS - bila antrean kartu kosong, alur
# menunggu user memilih video MANUAL di dialog 'Buka file' Windows,
# membaca isi kotak 'File name' dialog, lalu memasukkan nama yang
# diselek OTOMATIS ke antrean kartu VIDEO & CAPTION (dipakai caption
# berurutan, lalu dilepas oleh aturan v6.1 di _finish).
# ------------------------------------------------------------

def urai_nama_dialog(teks):
    """v7.9: ubah isi kotak 'File name' dialog jadi daftar nama file.

    Format dialog Windows yang ditangani:
    - banyak file : "a.mp4" "b (12).mp4"  (dikutip, spasi)
    - gaya lama   : a.mp4; b.mp4          (dipisah titik koma)
    - satu file   : a.mp4
    Nama dipangkas jadi basename; jalur folder, wildcard, dan isian
    kosong dibuang. Urutan hasil = urutan pilihan user.
    """
    if not teks:
        return []
    teks = str(teks).strip()
    if '"' in teks:
        bagian = re.findall(r'"([^"]+)"', teks)
    elif ";" in teks:
        bagian = teks.split(";")
    elif "\n" in teks:
        bagian = teks.splitlines()
    else:
        bagian = [teks]
    hasil = []
    for p in bagian:
        p = str(p).strip()
        if not p or "*" in p or "?" in p:
            continue
        p = re.split(r"[\\/]+", p)[-1].strip()
        if p:
            hasil.append(p)
    return hasil


# v8.2: DIAGNOSA tangkapan terakhir KLIK + OCR (ditampilkan di pesan
# status saat gagal - supaya kelihatan DI MANA macetnya)
_DIAG_DIALOG = "belum"
_DIAG_KOTAK = "belum"
_DIAG_PITA = "belum"
_DIAG_MESIN = ""


def diag_klik_ocr():
    """v8.2: ringkasan diagnosa tangkapan terakhir (status gagal)."""
    return ("dialog={} kotak={} mesin={} sel={}".format(
        _DIAG_DIALOG, _DIAG_KOTAK,
        _DIAG_MESIN or "tidak-ada", _DIAG_PITA))


def temukan_dialog_buka_file():
    """v8.0 (Windows): cari jendela dialog 'Buka file' (#32770)
    yang sedang tampil (harus memuat daftar file SHELLDLL_DefView
    atau kotak nama ComboBoxEx32). Kembalikan handle, atau None.
    v8.2: hasil dicatat utk diagnosa."""
    global _DIAG_DIALOG
    if os.name != "nt":
        _DIAG_DIALOG = "bukan-windows"
        return None
    try:
        import ctypes
        user32 = ctypes.windll.user32
        user32.GetForegroundWindow.restype = ctypes.c_void_p
        user32.FindWindowExW.restype = ctypes.c_void_p
        user32.IsWindowVisible.restype = ctypes.c_bool
        kbuf = ctypes.create_unicode_buffer(256)

        def kelas_jendela(h):
            user32.GetClassNameW(h, kbuf, 256)
            return kbuf.value

        # utamakan dialog foreground (dialog Buka selalu paling depan)
        kandidat = []
        fg = user32.GetForegroundWindow()
        if fg and kelas_jendela(fg) == "#32770":
            kandidat.append(fg)

        @ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p,
                            ctypes.c_void_p)
        def kumpul(h, _l):
            try:
                if user32.IsWindowVisible(h) and \
                        kelas_jendela(h) == "#32770" and \
                        h not in kandidat:
                    kandidat.append(h)
            except Exception:
                pass
            return True

        user32.EnumWindows(kumpul, None)
        for d in kandidat:
            if user32.FindWindowExW(d, None, "SHELLDLL_DefView",
                                    None) or \
                    user32.FindWindowExW(d, None, "ComboBoxEx32",
                                         None):
                _DIAG_DIALOG = "ketemu"
                return d
        _DIAG_DIALOG = "tidak-ketemu"
        return None
    except Exception as e:
        _DIAG_DIALOG = "error:" + str(e)[:40]
        return None


def _baca_teks_edit(user32, ed):
    """v8.2: baca teks satu kontrol Edit lintas proses:
    WM_GETTEXT (SendMessageTimeoutW) dulu, fallback GetWindowTextW."""
    buf = ctypes.create_unicode_buffer(4096)
    n = ctypes.c_size_t(0)
    ok = None
    try:
        ok = user32.SendMessageTimeoutW(
            ed, 0x000D, 4096, ctypes.cast(buf, ctypes.c_void_p),
            0x0002, 1000, ctypes.byref(n))  # WM_GETTEXT|ABORTIFHUNG
    except Exception:
        ok = None
    if ok and buf.value:
        return buf.value
    try:
        if user32.GetWindowTextW(ed, buf, 4096):
            return buf.value
    except Exception:
        pass
    return buf.value if ok else ""


def baca_teks_kotak_dialog():
    """v8.2 (Windows): baca isi kotak 'File name' dialog Buka file.
    Kandidat Edit dicoba BANYAK: Edit ID 1152/1148 (edt1/cmb13 -
    kotak File name dialog Vista+), rantai ComboBoxEx32 -> ComboBox
    -> Edit, lalu SEMUA Edit lain di dialog. Tiap Edit dibaca
    WM_GETTEXT (SendMessageTimeoutW, aman lintas proses) + fallback
    GetWindowTextW; teks non-kosong pertama yang dipakai.
    Kembalikan teks mentah ('' bila gagal - selalu aman dipanggil)."""
    global _DIAG_KOTAK
    if os.name != "nt":
        return ""
    try:
        import ctypes
        user32 = ctypes.windll.user32
        user32.FindWindowExW.restype = ctypes.c_void_p
        d = temukan_dialog_buka_file()
        if not d:
            _DIAG_KOTAK = "tanpa-dialog"
            return ""
        kbuf = ctypes.create_unicode_buffer(256)
        kandidat_ed = []
        lain = []
        # 1) semua Edit langsung di dialog - yang ID kotak nama
        #    (1152 = edt1, 1148 = cmb13) didahulukan
        e = user32.FindWindowExW(d, None, "Edit", None)
        while e:
            try:
                if user32.GetDlgCtrlID(e) in (1148, 1152):
                    kandidat_ed.append(e)
                else:
                    lain.append(e)
            except Exception:
                pass
            e = user32.FindWindowExW(d, e, "Edit", None)
        # 2) rantai combo modern: ComboBoxEx32 -> ComboBox -> Edit
        cbx = user32.FindWindowExW(d, None, "ComboBoxEx32", None)
        cb = cbx or user32.FindWindowExW(d, None, "ComboBox", None)
        if cb:
            if user32.GetClassNameW(cb, kbuf, 256) and \
                    kbuf.value == "ComboBox":
                ed = user32.FindWindowExW(cb, None, "Edit", None)
            else:
                cb2 = user32.FindWindowExW(cb, None, "ComboBox", None)
                ed = user32.FindWindowExW(cb2, None, "Edit", None) \
                    if cb2 else None
            if ed:
                kandidat_ed.append(ed)
            if cbx:
                ed2 = user32.FindWindowExW(cbx, None, "ComboBox", None)
                ed3 = user32.FindWindowExW(ed2, None, "Edit", None) \
                    if ed2 else None
                if ed3:
                    kandidat_ed.append(ed3)
        kandidat_ed.extend(lain)
        teks = ""
        for ed in kandidat_ed:
            t = _baca_teks_edit(user32, ed)
            if t.strip():
                teks = t
                break
        _DIAG_KOTAK = (teks.strip()[:50] or "kosong")
        return teks
    except Exception as e:
        _DIAG_KOTAK = "error:" + str(e)[:40]
        return ""


def kunci_warna_terselek(r, g, b):
    """v8.0: True bila warna mirip highlight biru seleksi Windows
    (Win10/11: 0,120,215 dan aksen serupa; hover abu & putih tidak
    lolos). Masih dipakai selftest - deteksi v8.2 kini ADAPTIF."""
    try:
        r, g, b = int(r), int(g), int(b)
    except Exception:
        return False
    return b > 120 and b >= r + 30 and b >= g + 15 and r < 170


def _jarak_warna(a, b):
    """v8.2: jarak euclidean dua warna RGB."""
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 +
            (a[2] - b[2]) ** 2) ** 0.5


def _latar_dominan(px, w, h):
    """v8.2: warna latar dominan gambar (warna yang paling banyak)."""
    hitung = {}
    for y in range(0, h, 2):
        for x in range(0, w, 4):
            try:
                c = px[x, y][:3]
            except Exception:
                continue
            hitung[c] = hitung.get(c, 0) + 1
    if not hitung:
        return (255, 255, 255)
    return max(hitung.items(), key=lambda kv: kv[1])[0]


def _band_terselek(px, w, h):
    """v8.2 ADAPTIF (bebas tema): cari pita baris terselek pada
    gambar daftar file dialog. Baris dianggap terselek bila ada
    RUN piksel warna-beda-dari-latar sepanjang >= 60 px (pita solid
    highlight) - otomatis mengenali highlight BIRU Win10, biru muda
    Win11, ABU dark mode, dsb. Teks nama (huruf terpisah-pisah,
    run pendek), ikon (16 px) & hover tidak lolos.
    Kembalikan daftar (y0, y1) dari atas ke bawah; pita berurutan
    tinggi >= 10 px. Murni PIL (tanpa OCR) - bisa diuji lintas
    platform."""
    latar = _latar_dominan(px, w, h)
    band = []
    y0 = None
    for y in range(h):
        run = 0
        run_maks = 0
        beda_total = 0
        total = 0
        for x in range(0, w, 2):
            total += 1
            try:
                beda = _jarak_warna(px[x, y][:3], latar) >= 40
            except Exception:
                beda = False
            if beda:
                run += 1
                beda_total += 1
                if run > run_maks:
                    run_maks = run
            else:
                run = 0
        # run >= 30 (langkah 2 px = 60 px) dan >= 5% sampel beda
        aktif = run_maks >= 30 and total > 0 and \
            beda_total * 20 >= total
        if aktif and y0 is None:
            y0 = y
        elif not aktif and y0 is not None:
            if y - y0 >= 10:
                band.append((y0, y - 1))
            y0 = None
    if y0 is not None and h - y0 >= 10:
        band.append((y0, h - 1))
    return band


def _sel_terselek(px, w, h):
    """v8.2: sel terselek dari pita - potongan kolom (x0, y0, x1,
    y1) yang >= 60% tinggi pita-nya berwarna highlight SOLID (bukan
    teks). Penting utk dialog tampilan List multi-kolom: tiap kolom
    jadi satu sel. Urutan hasil = maju kolom (x dulu, lalu y) -
    sama dgn urutan SHIFT+panah bawah Windows (kolom 1 turun semua,
    lalu kolom 2)."""
    latar = _latar_dominan(px, w, h)
    sel = []
    for (y0, y1) in _band_terselek(px, w, h):
        tinggi = y1 - y0 + 1
        # warna highlight dominan di pita ini (bukan latar)
        hit = {}
        for yy in range(y0, y1 + 1):
            for x in range(0, w, 2):
                try:
                    c = px[x, yy][:3]
                except Exception:
                    continue
                if _jarak_warna(c, latar) >= 40:
                    hit[c] = hit.get(c, 0) + 1
        if not hit:
            continue
        hlt = max(hit.items(), key=lambda kv: kv[1])[0]
        kolom = [False] * w
        for x in range(w):
            cocok = 0
            for yy in range(y0, y1 + 1):
                try:
                    if _jarak_warna(px[x, yy][:3], hlt) < 40:
                        cocok += 1
                except Exception:
                    pass
            kolom[x] = cocok * 5 >= tinggi * 3   # >= 60%
        batas = []
        x0 = None
        kosong = 0
        for x in range(w):
            if kolom[x]:
                if x0 is None:
                    x0 = x
                kosong = 0
            elif x0 is not None:
                kosong += 1
                if kosong > 2:
                    if (x - kosong) - x0 + 1 >= 60:
                        batas.append((x0, x - kosong))
                    x0 = None
                    kosong = 0
        if x0 is not None and w - x0 >= 60:
            batas.append((x0, w - 1))
        for (a, b) in batas:
            sel.append((a, y0, b, y1))
    sel.sort(key=lambda s: (s[0], s[1]))
    return sel


def pilih_nama_dari_teks_ocr(teks):
    """v8.0: ambil token yang paling mungkin nama file dari hasil
    OCR satu baris (token terakhir yang memuat titik/ekstensi -
    mis. baris Details: 'daftar video ku (1).mp4 12/21/2026 8:00
    PM' -> '(1).mp4'... penuh dengan bagian depannya bila OCR
    menggab; hanya token ekstensi yang dipastikan)."""
    token = re.split(r"\s+", str(teks or "").strip())
    for t in reversed(token):
        t = t.strip(".,;:|\"'")
        if "." in t and len(t) >= 4:
            return t
    return ""


def bersihkan_nama_ocr(teks):
    """v8.2: bersihkan hasil OCR satu SEL nama file.
    - bila ada token dgn titik/ekstensi -> dipilih (cara v8.0)
    - bila TIDAK (ekstensi disembunyikan - mis. 'testes (1) 12/21/
      2026 8:00 PM'): token bertipe tanggal/jam (ada '/' atau ':')
      dan sesudahnya dibuang -> 'testes (1)'"""
    pilih = pilih_nama_dari_teks_ocr(teks)
    if pilih:
        return pilih
    token = re.split(r"\s+", str(teks or "").strip())
    batas = len(token)
    for i, t in enumerate(token):
        if "/" in t or ":" in t:
            batas = i
            break
    nama = " ".join(token[:batas]).strip(".,;:|\"'")
    return nama if len(nama) >= 3 else ""


def ocr_pil_gambar(img):
    """v8.0: OCR satu gambar PIL -> teks ('' bila gagal / tidak ada
    mesin). Memakai mesin yang sama dgn fitur OCR CAPTION
    (RapidOCR / tesseract). Tulisan putih di latar gelap (baris
    terselek biru) dibalik dulu supaya terbaca."""
    mesin = ocr_engine_aktif()
    if not mesin:
        return ""
    global _OCR_OBJ
    try:
        abu = img.convert("L")
        from PIL import ImageOps, ImageStat
        if ImageStat.Stat(abu).mean[0] < 128:
            abu = ImageOps.invert(abu)
        if mesin == "rapidocr":
            if _OCR_OBJ is None:
                from rapidocr_onnxruntime import RapidOCR
                _OCR_OBJ = RapidOCR()
            import numpy as _np
            rgb = Image.merge("RGB", (abu, abu, abu))
            arr = _np.array(rgb)[:, :, ::-1].copy()   # RGB -> BGR
            hasil, _el = _OCR_OBJ(arr)
            if hasil:
                return " ".join(
                    str(r[1]).strip()
                    for r in hasil if len(r) >= 2 and r[1])
            return ""
        import pytesseract
        return pytesseract.image_to_string(abu, config="--psm 7")
    except Exception:
        return ""


def tangkap_baris_terselek(im):
    """v8.2: dari screenshot daftar file dialog, ambil nama SEL
    terselek (highlight APAPUN - biru/abu/dark mode, per kolom,
    cocok dgn tampilan List multi-kolom) urut maju kolom (x dulu,
    lalu y - sama dgn urutan SHIFT+panah bawah) via OCR.
    Kembalikan daftar nama ([] bila tidak ada sel/teks)."""
    global _DIAG_PITA
    try:
        im = im.convert("RGB")
    except Exception:
        return []
    w, h = im.size
    if w < 60 or h < 60:
        return []
    try:
        px = im.load()
    except Exception:
        return []
    hasil = []
    for (x0, y0, x1, y1) in _sel_terselek(px, w, h):
        pot = im.crop((max(0, x0 - 1), max(0, y0 - 1),
                       min(w, x1 + 2), min(h, y1 + 2)))
        pw, ph = pot.size
        if pw < 40 or ph < 8:
            continue
        pot = pot.resize((min(pw * 2, 4000), min(ph * 2, 4000)))
        nama = bersihkan_nama_ocr(ocr_pil_gambar(pot))
        if nama:
            hasil.append(nama)
    _DIAG_PITA = str(len(hasil))
    return hasil


def ocr_baris_terselek_dialog():
    """v8.0 (Windows): screenshot area daftar file dialog 'Buka
    file' (anak SHELLDLL_DefView) lalu OCR sel-sel terselek.
    Kembalikan daftar nama ([] bila gagal - selalu aman)."""
    global _DIAG_MESIN
    _DIAG_MESIN = ocr_engine_aktif() or "tidak-ada"
    if os.name != "nt":
        return []
    try:
        import ctypes
        user32 = ctypes.windll.user32
        user32.FindWindowExW.restype = ctypes.c_void_p
        d = temukan_dialog_buka_file()
        if not d:
            return []

        class RECT(ctypes.Structure):
            _fields_ = [("kiri", ctypes.c_long),
                        ("atas", ctypes.c_long),
                        ("kanan", ctypes.c_long),
                        ("bawah", ctypes.c_long)]

        rc = RECT()
        host = user32.FindWindowExW(d, None, "SHELLDLL_DefView", None)
        if not user32.GetWindowRect(host or d, ctypes.byref(rc)):
            return []
        bbox = (max(0, rc.kiri), max(0, rc.atas), rc.kanan, rc.bawah)
        if bbox[2] - bbox[0] < 60 or bbox[3] - bbox[1] < 60:
            return []
        return tangkap_baris_terselek(ImageGrab.grab(bbox=bbox))
    except Exception:
        return []


def tangkap_nama_dialog_terselek():
    """v8.3: baca nama-nama video terselek di dialog pilih file yang
    sedang tampil. Kotak 'File name' dibaca dulu (WM_GETTEXT, paling
    akurat), fallback OCR sel terselek (v8.2 - bebas tema).
    Kembalikan (daftar_nama, cara) - aman di Linux:
    ([], 'bukan-windows')."""
    if os.name != "nt":
        return [], "bukan-windows"
    try:
        teks = baca_teks_kotak_dialog()
        nama = urai_nama_dialog(teks)
        if nama:
            return nama, "kotak-nama"
        nama = ocr_baris_terselek_dialog()
        if nama:
            return nama, "ocr-sel"
        return [], "gagal"
    except Exception:
        return [], "gagal"


def baca_clipboard_teks():
    """v8.3.2: baca teks clipboard Windows (tanpa dependensi baru:
    coba pyperclip bila terpasang, lalu ctypes CF_UNICODETEXT).
    Kembalikan str atau None (gagal/bukan teks)."""
    if os.name != "nt":
        return None
    try:
        import pyperclip
        t = pyperclip.paste()
        if isinstance(t, str):
            return t
    except Exception:
        pass
    try:
        import ctypes
        u = ctypes.windll.user32
        k = ctypes.windll.kernel32
        CF_UNICODETEXT = 13
        if not u.OpenClipboard(0):
            return None
        try:
            if not u.IsClipboardFormatAvailable(CF_UNICODETEXT):
                return None
            h = u.GetClipboardData(CF_UNICODETEXT)
            if not h:
                return None
            p = k.GlobalLock(h)
            if not p:
                return None
            try:
                return ctypes.wstring_at(p)
            finally:
                k.GlobalUnlock(h)
        finally:
            u.CloseClipboard()
    except Exception:
        return None


def kosongkan_clipboard():
    """v8.3.2: kosongkan clipboard sebelum Ctrl+C supaya hasil baca
    PASTI berasal dari salinan nama yang baru (bukan isian lama)."""
    if os.name != "nt":
        return
    try:
        import pyperclip
        pyperclip.copy("")
        return
    except Exception:
        pass
    try:
        import ctypes
        u = ctypes.windll.user32
        if u.OpenClipboard(0):
            u.EmptyClipboard()
            u.CloseClipboard()
    except Exception:
        pass


def studio_lepas_nama_terpakai(mesin, nm):
    """v8.3.2 (permintaan user): nama video yang BARU DIPAKAI untuk
    caption LANGSUNG DIHAPUS dari antrean kartu (box VIDEO TERPILIH)
    supaya kelihatan sisa mana yang belum, dan tidak terpakai dua
    kali. Pencocokan longgar: path/basename, dengan/tanpa ekstensi.
    Aman dipanggil dari thread pekerja."""
    if not nm:
        return
    try:
        vt = list(getattr(mesin, "video_terpilih", []) or [])
        dasar = os.path.splitext(os.path.basename(str(nm)))[0].lower()

        def sama(v):
            b = os.path.splitext(os.path.basename(str(v)))[0].lower()
            return b == dasar or str(v).lower() == str(nm).lower()

        sisa = [v for v in vt if not sama(v)]
        if len(sisa) != len(vt):
            mesin.video_terpilih = sisa
            if hasattr(mesin, "_refresh_video_list"):
                mesin._refresh_video_list()
            elif hasattr(mesin, "_update_count"):
                mesin._update_count()
            if hasattr(mesin, "root") and                     hasattr(mesin, "_update_preview"):
                mesin.root.after(0, mesin._update_preview)
    except Exception:
        pass


def idx_langkah_studio(loop_stack, putaran):
    """v8.3.2: indeks nama video utk langkah yang berjalan: di dalam
    blok ULANGI-MULAI/AKHIR = counter blok (seperti dulu); TANPA blok
    (alur berulang lewat ULANGI SEMUA / PUTARAN) = nomor putaran-1 -
    dulu selalu 0 sehingga caption semua putaran memakai nama paling
    atas saja (laporan user v8.3.1: 'caption tidak berurutan')."""
    if loop_stack:
        return int(loop_stack[-1].get("idx", 0) or 0)
    return max(0, int(putaran or 1) - 1)


def kunci_nama(n):
    """v8.3.4: kunci pembanding nama video: basename TANPA ekstensi,
    huruf kecil, tanpa spasi tepi - supaya nama dari clipboard
    ('...\\testes (1).mp4'), kotak nama ('testes (1).mp4') dan OCR
    ('testes (1)') dianggap video yang sama."""
    return os.path.splitext(os.path.basename(str(n)))[0].strip().lower()


def nama_baru_dari_blok(blok, terlihat):
    """v8.3.4: nama-nama blok terselek yang BELUM terlihat. Tiap
    langkah SHIFT+panah bawah menambah TEPAT satu baris di bawah
    blok, jadi hasil ini (biasanya satu nama) = video berikutnya
    menurut urutan klik. Pembandingan pakai kunci_nama (bebas
    ekstensi - clipboard/kotak memberi ekstensi, OCR tidak)."""
    return [n for n in (blok or [])
            if kunci_nama(n) and kunci_nama(n) not in terlihat]


def pilih_nama_video_berikutnya(mesin, daftar):
    """v8.3.5: ambil nama video BERIKUTNYA yang BELUM pernah dipakai
    caption, berurutan dari atas daftar (= urutan klik). Ingatan
    'sudah dipakai' disimpan di mesin.nama_video_terpakai (kunci
    nama bebas ekstensi) sehingga TETAP KONSISTEN walau box VIDEO &
    CAPTION diisi ulang oleh PILIH+OCR atau alur dijalankan ulang -
    laporan user v8.3.4: caption semua putaran memakai nama video
    pertama terus ('EP 3' semua) karena PILIH+OCR mengisi ulang box
    dan idx mengulang dari 0. Bila SEMUA nama di daftar sudah
    pernah dipakai -> ingatan di-reset (putaran batch baru dimulai
    dari nama pertama). Kembalikan (nama, direset)."""
    terpakai = getattr(mesin, "nama_video_terpakai", None)
    if not isinstance(terpakai, set):
        terpakai = set()
        try:
            mesin.nama_video_terpakai = terpakai
        except Exception:
            pass
    urut = [n for n in (daftar or []) if str(n).strip()]
    if not urut:
        return None, False
    sisa = [n for n in urut if kunci_nama(n) not in terpakai]
    direset = False
    if not sisa:
        terpakai.clear()
        direset = True
        sisa = urut
    nm = sisa[0]
    terpakai.add(kunci_nama(nm))
    return nm, direset


def baca_satu_nama_terselek(mesin):
    """v8.3.6: baca nama video yang TERSELEK SAAT INI di dialog
    pilih file (seleksi satu item) dengan TIGA cara - siapa pun
    yang berhasil dipakai. v8.3.6: cara yang TERBUKTI sukses
    diingat di mesin.cara_baca_dialog dan dicoba PALING DULU di
    run berikutnya (hemat ~0.4-0.5 detik; laporan user: proses
    selek+OCR terasa lambat); bila cara ingatan gagal, ingatan
    dihapus dan rantai penuh dicoba:
      1. Ctrl+C -> clipboard Windows (nama ASLI + ekstensi)
      2. kotak 'File name' dialog (WM_GETTEXT, nama + ekstensi)
      3. OCR baris terselek (v8.2 - bebas tema, tanpa ekstensi;
         cara yang terbukti jalan di dialog user)
    Semua cara membaca seleksi SAAT INI (tidak tergantung posisi
    baris di layar), jadi urutan hasil = urutan navigasi panah.
    Kembalikan (daftar_nama, cara)."""

    def coba_ocr():
        try:
            return ocr_baris_terselek_dialog() or []
        except Exception:
            return []

    def coba_clipboard():
        kosongkan_clipboard()
        time.sleep(0.05)
        try:
            with mesin.kb.pressed(Key.ctrl):
                mesin.kb.press("c")
                mesin.kb.release("c")
        except Exception:
            pass
        time.sleep(0.15)
        return urai_nama_dialog(baca_clipboard_teks() or "")

    def coba_kotak():
        try:
            return urai_nama_dialog(baca_teks_kotak_dialog() or "")
        except Exception:
            return []

    cara_ingat = getattr(mesin, "cara_baca_dialog", None)
    if cara_ingat == "ocr-sel":
        percobaan = [("ocr-sel", coba_ocr),
                     ("clipboard", coba_clipboard),
                     ("kotak-nama", coba_kotak)]
    elif cara_ingat == "kotak-nama":
        percobaan = [("kotak-nama", coba_kotak),
                     ("clipboard", coba_clipboard),
                     ("ocr-sel", coba_ocr)]
    else:
        percobaan = [("clipboard", coba_clipboard),
                     ("kotak-nama", coba_kotak),
                     ("ocr-sel", coba_ocr)]
    for label, fungsi in percobaan:
        pot = fungsi()
        if pot:
            try:
                mesin.cara_baca_dialog = label
            except Exception:
                pass
            return pot, label
    if cara_ingat:
        try:
            mesin.cara_baca_dialog = None
        except Exception:
            pass
    return [], "gagal"


def urut_alami_explorer(daftar):
    """v8.4.6: urutkan daftar nama dgn urutan ALAMI ala Windows
    Explorer (StrCmpLogicalW): huruf tanpa peduli besar/kecil,
    deret angka dibandingkan NUMERIK ('(2)' sebelum '(10)',
    'palsu 9' sebelum 'palsu 10').

    Kotak 'File name' dialog menulis item TERFOKUS dulu utk
    seleksi range SHIFT+panah (laporan user v8.4.2: '(20)' jadi
    baris 1). v8.4.3 mengurutkan dgn ANGKA AKHIR nama - MELESET
    saat seleksi mencakup BEBERAPA kelompok nama dengan
    penomoran beda (laporan user v8.4.5: 'demi dendam ... 61-63'
    berada DI ATAS 'Gila! ... 1-17' di dialog, tapi urut angka
    menaruh 1-17 dulu karena 1 < 61). Urutan alami = urutan
    folder = urutan klik; berlaku utk satu maupun banyak
    kelompok nama (benar selama dialog diurutkan by NAME -
    bawaan Windows)."""
    def kunci(s):
        return [(0, int(p)) if p.isdigit() else (1, p.lower())
                for p in re.split(r"(\d+)", str(s or ""))]
    return sorted(daftar, key=kunci)


def baca_blok_dengan_gulir(mesin, titik, jml, jeda_baca):
    """v8.4.0 (SARAN USER v8.3.9: 'capture area itu dengan OCR'):
    baca nama blok seleksi dengan CAPTURE BERULANG + GULIR KE ATAS.

    Latar (laporan user): jml=20 -> hanya 18 nama + 2 baris kacau
    ('() ejunp japow') - blok 20 file tidak muat di layar sehingga
    daftar ikut menggulir saat seleksi tumbuh; screenshot tunggal
    hanya memuat baris yang TERLIHAT (baris yang tergulir keluar
    hilang) dan baris yang tertangkap SAAT daftar menggulir jadi
    kacau (huruf tercermin). Cara: capture 1 -> bila jumlah kurang,
    gulir ke ATAS (roda mouse di titik klik - posisi baris terselek
    TIDAK berubah), tunggu, capture lagi, GABUNG urut atas->bawah
    (nama kembar dibuang) + buang baris kacau (karakter aneh atau
    kurung kosong '()'). Maks 3 capture (di PC user ~6 dtk/capture
    -> total ~10-30 dtk). Kembalikan (daftar, pas)."""
    aneh = re.compile(r"[^A-Za-z0-9 ()\-_.&']")

    def buang_prefix_ganda(daftar):
        """v8.4.1: buang potongan-awal nama truncat (mis. 'model
        BAGUS duni' dari 'model BAGUS dunia (15)') - hanya bila
        potongan >= 8 huruf & TIDAK berakhir angka supaya nama
        sah seperti 'model 1' vs 'model 12' tetap aman."""
        buang = set()
        for x in daftar:
            if len(x) >= 8 and not x[-1:].isdigit():
                for y in daftar:
                    if y != x and y.startswith(x):
                        buang.add(x)
                        break
        return [n for n in daftar if n not in buang]

    def bersih_daftar(daftar):
        hasil = []
        for n0 in daftar or []:
            # v8.4.1: baris GABUNGAN 2 nama (laporan user: 'model
            # BAGUS dunia (15)  model BAGUS dunia a (' - (16)
            # hilang) -> pecah di jarak 2+ spasi
            for n in re.split(r"\s{2,}", str(n0).strip()):
                n = n.strip()
                if not n:
                    continue
                if aneh.search(n) or "()" in n:
                    continue      # baris kacau OCR -> dibuang
                # v8.4.1: baris TERPOTONG/SETENGAH di jahitan gulir
                # (laporan user: 'S dunia( (20)', '( (6)') -> buang:
                # '(' menempel huruf atau '(' berdempet '('
                if re.search(r"\w\(", n) \
                        or re.search(r"\(\s*\(", n) \
                        or re.search(r"\(\s*$", n):
                    continue
                hasil.append(n)
        return list(dict.fromkeys(hasil))

    def capture():
        try:
            return bersih_daftar(ocr_baris_terselek_dialog() or [])
        except Exception:
            return []

    def gulir_ke_atas():
        try:
            if titik:
                mesin.mouse.position = (int(titik[0]), int(titik[1]))
                time.sleep(0.15)
                mesin.mouse.scroll(0, 5)
                time.sleep(0.3)
            else:
                time.sleep(0.3)
        except Exception:
            time.sleep(0.3)

    # v8.4.2: SUMBER PERTAMA = kotak 'File name' dialog - teks
    # PERSIS semua nama terselek (multi-seleksi ditulis dialog sbg
    # "a.mp4" "b.mp4" ... urut pilihan) TANPA OCR -> artefak OCR
    # (baris menyatu/terpotong di jahitan gulir - laporan user 2x
    # di baris 15-19) hilang di sumbernya. Kotak kosong/gagal ->
    # capture+gulir OCR seperti sebelumnya (cadangan).
    time.sleep(0.3)
    try:
        dari_kotak = []
        for p in urai_nama_dialog(baca_teks_kotak_dialog() or ""):
            nm = buang_ekstensi_akhir(p) or p
            if nm:
                dari_kotak.append(nm)
    except Exception:
        dari_kotak = []
    dari_kotak = list(dict.fromkeys(dari_kotak))
    if dari_kotak:
        # v8.4.6: kotak menulis item TERFOKUS dulu utk seleksi
        # range SHIFT+panah (laporan user v8.4.2: '(20)' jadi
        # baris 1) -> urutkan kembali dgn urutan ALAMI ala
        # Windows Explorer (huruf tanpa peduli besar/kecil,
        # deret angka NUMERIK) = urutan folder = urutan klik.
        # v8.4.3 memakai ANGKA AKHIR - meleset saat seleksi
        # mencakup BEBERAPA kelompok nama dgn penomoran beda
        # (laporan user: 'demi dendam ... 61-63' DI ATAS
        # 'Gila! ... 1-17' di dialog, tapi urut angka menaruh
        # 1-17 dulu karena 1 < 61).
        terurut = urut_alami_explorer(dari_kotak)
        return terurut, len(terurut) == jml
    time.sleep(0.5 + (0.3 if jml >= 10 else 0.0))
    gabung = []
    for coba in range(3):
        if mesin.stop_event.is_set():
            break
        daftar = capture()
        if daftar:
            # capture terbaru paling ATAS -> didepan urutan
            gabung = list(dict.fromkeys(daftar + gabung))
        if len(gabung) >= jml:
            break
        if coba < 2:
            gulir_ke_atas()
    gabung = buang_prefix_ganda(gabung)
    return gabung, len(gabung) == jml


def tumbuh_dan_baca_blok(mesin, titik, jml, jeda_baca):
    """v8.3.7: JALAN CEPAT - tumbuhkan blok seleksi PENUH (SHIFT+
    panah bawah (jml-1) kali, TANPA OCR di antaranya, ~0.15 detik
    per tekanan) lalu OCR blok SEKALI di akhir. Latar: video user
    v8.3.6 menunjukkan OCR ~3-4 detik per bacaan di PC-nya sehingga
    baca per langkah butuh ~6-8 detik per video; dengan cara ini
    OCR hanya 1x (5 video: ~30 detik -> ~4-5 detik). Blok = baris
    titik + (jml-1) baris di bawahnya, urut visual atas->bawah =
    urutan klik.
    v8.3.8: 3 usaha OCR; bila jumlah tetap tidak pas juga, hasil
    TERBAIK (terbanyak) DIPAKAI APA ADANYA - pemanggil TIDAK boleh
    mengecilkan seleksi lalu menumbuhkan blok yang sama lagi
    (laporan user v8.3.7: 'klik + ocr nya 2 kali men select file
    yang sama'). Kembalikan (daftar, pas) - pas=True bila jumlah
    PASTI jml; None bila OCR kosong total / berhenti (barulah
    pemanggil boleh jatuh ke baca per langkah v8.3.6)."""
    if jml <= 1:
        return None
    try:
        for _ in range(jml - 1):
            if mesin.stop_event.is_set():
                return None
            with mesin.kb.pressed(Key.shift):
                mesin.kb.press(Key.down)
                mesin.kb.release(Key.down)
            time.sleep(max(0.12, min(jeda_baca * 0.3, 0.5)))
    except Exception:
        return None
    # v8.4.0: capture + GULIR-merge menggantikan capture tunggal
    # (baris tergulir keluar tidak hilang lagi; baris kacau dibuang)
    hasil = baca_blok_dengan_gulir(mesin, titik, jml, jeda_baca)
    if hasil and hasil[0]:
        return hasil
    return None


def pilihocr_sesi_sama(mesin, dlg):
    """v8.4.5: True bila dialog yang terbuka adalah SESI LAMA
    (handle jendela sama dengan sesi klik+ocr terakhir) -> langkah
    PILIH+OCR titik sama boleh DILEWATI (anti pilih ulang v8.3.8).
    Handle BEDA = dialog sesi BARU -> False -> langkah tetap jalan
    (salinan klik+ocr bisa dipakai seperti yang baru dibuat -
    laporan user)."""
    return dlg is not None and dlg == getattr(
        mesin, "pilih_ocr_dialog_terakhir", None)


def studio_pilih_ocr_dialog(mesin, l, videos, jumlah):
    """v8.3.2: langkah PILIH+OCR VIDEO DIALOG - klik TITIK = video
    PERTAMA di dialog pilih file. v8.3.7 JALAN CEPAT: blok
    seleksi ditumbuhkan PENUH (SHIFT+panah bawah cepat, TANPA OCR
    antar langkah) lalu SEMUA nama dibaca OCR SEKALI (video user
    v8.3.6: OCR ~3-4 detik/bacaan di PC-nya -> baca per langkah
    ~6-8 detik per video). Blok = baris titik + baris di bawahnya
    urut visual atas->bawah = urutan klik. v8.3.8: bila jumlah
    tidak pas -> blok dipakai APA ADANYA (TIDAK menyusut lalu
    menumbuhkan ulang file yang sama - laporan user 'klik + ocr
    nya 2 kali men select file yang sama'); PILIH+OCR dgn titik
    sama saat dialog masih terbuka DILEWATI; baca per langkah
    v8.3.6 hanya bila OCR kosong total.
    (v8.3 lama: SHIFT+panah blok + baca kotak/OCR -> nama kembar &
    urutan acak - laporan user.) Nama LANGSUNG:
      - mengganti antrean nama yang sedang jalan (videos[:] - objek
        list yang SAMA dipakai langkah sesudahnya, termasuk ISI
        VIDEO & CAPTION dan blok ULANGI ikut-video)
      - mengisi daftar VIDEO TERPILIH kartu tab ini + UI segar
    Kembalikan "stop" bila alur harus berhenti, selain itu None."""
    titik = l.get("posisi")
    if not titik:
        mesin._set_status("PILIH+OCR: posisi klik belum diatur - "
                          "langkah dilewati. Isi X,Y di PROPERTI "
                          "langkah (tombol PILIH TITIK).", C_ORANGE)
        return None
    if mesin.stop_event.is_set():
        return "stop"
    # v8.3.8: ANTI PILIH ULANG YANG SAMA (laporan user v8.3.7: 'klik
    # + ocr nya 2 kali men select file yang sama') - bila langkah
    # PILIH+OCR dengan TITIK SAMA sudah jalan di sesi dialog yang
    # sama (dialog masih terbuka - belum di-Open/ditutup), langkah
    # kedua DILEWATI: nama sudah ada di box, seleksi tidak perlu
    # diulang. Titik beda / dialog baru (sesi baru) -> tetap dibaca.
    sudah_t = getattr(mesin, "pilih_ocr_titik_terakhir", None)
    if sudah_t and os.name == "nt" \
            and tuple(sudah_t) == tuple(titik or ()):
        try:
            _dlg = temukan_dialog_buka_file()
        except Exception:
            _dlg = None
        try:
            if _dlg is not None and pilihocr_sesi_sama(mesin, _dlg):
                # v8.3.9: saat DILEWATI, isi ulang daftar video dari
                # ingatan nama terakhir supaya langkah ISI VIDEO &
                # CAPTION TETAP punya nama ({angka}/{nama} tidak
                # kosong di video pertama - laporan user v8.3.8).
                nama_ingat = list(
                    getattr(mesin, "pilih_ocr_nama_terakhir", None)
                    or [])
                if nama_ingat and videos is not None and not (
                        videos or []):
                    try:
                        videos[:] = list(nama_ingat)
                    except Exception:
                        pass
                mesin._set_status("PILIH+OCR: dilewati - titik sama & "
                                  "dialog SESI LAMA masih terbuka & "
                                  "nama sudah dibaca langkah PILIH+OCR "
                                  "sebelumnya (anti pilih ulang file "
                                  "yang sama).", C_ORANGE)
                return None
            if _dlg is not None:
                # v8.4.5: dialog SESI BARU (handle jendela BEDA -
                # sudah di-Open lalu dibuka lagi) -> JANGAN dilewati:
                # salinan klik+ocr / langkah kedua tetap menjalankan
                # seleksi baru (laporan user: salinan tidak bisa
                # dipakai, harus buat baru). Penanda lama dibuang.
                mesin.pilih_ocr_titik_terakhir = None
        except Exception:
            pass
    else:
        # v8.3.9: penanda basi / titik beda & TIDAK ada dialog
        # terbuka -> hapus penanda supaya tidak melewati PILIH+OCR
        # pada sesi dialog yang benar-benar baru (self-heal).
        try:
            if os.name == "nt" and not temukan_dialog_buka_file():
                mesin.pilih_ocr_titik_terakhir = None
        except Exception:
            pass
    studio_klik_titik(mesin, titik)
    # v8.3.9: jeda klik DIBATASI 1 detik - kolom JEDA besar (sisa era
    # OCR lambat, mis. 15 detik) membuat langkah diam lama SETELAH
    # klik (laporan user: 54 detik sampai proses berikutnya); dialog
    # cuma butuh <=1 detik untuk siap.
    mesin._sleep(max(0.05, min(_angka(l.get("jeda_klik"), 0.5, 0.05,
                               60), 1.0)))
    jml = int(_angka(l.get("jumlah_ocr"), 0, 0, 100000))
    if jml < 1:
        jml = int(jumlah or 0)
    if jml < 1:
        jml = len(videos or [])
    jml = max(0, min(jml, 999))
    # v8.3.4: mekanisme TERBUKTI di dialog user (v8.3.1): blok
    # terselek ditumbuhkan SHIFT+panah bawah dan dibaca OCR. Item 1
    # dibaca seleksi tunggal (3 cara), tiap langkah berikut menambah
    # tepat satu baris di bawah -> nama baru = satu-satunya nama
    # blok yang belum terlihat -> urutan tetap = urutan klik.
    # (v8.3.3 pakai panah bawah polos per item: di dialog user
    # seleksi tidak berpindah -> hanya video pertama terambil.)
    nama_baru = []
    diag = []
    cara_pakai = set()
    terlihat = set()
    gagal_blok = 0
    jeda_baca = max(0.05, _angka(l.get("jeda_klik"), 0.5, 0.05, 60))
    # v8.3.7: JALAN CEPAT - tumbuhkan blok PENUH dulu (SHIFT+panah
    # cepat, TANPA OCR antar langkah) lalu OCR SEKALI di akhir
    # (video user v8.3.6: OCR ~3-4 detik per bacaan di PC-nya ->
    # baca per langkah ~6-8 detik per video; kini 5 video ~4-5
    # detik). Bila jumlah tidak pas -> blok dipakai apa adanya
    # (v8.3.8, TIDAK memilih ulang - laporan user: file yang sama
    # terpilih 2x); baca per langkah hanya bila OCR kosong total.
    cepat_ok = False
    if jml > 1:
        mesin._set_status("PILIH+OCR: menumbuhkan blok {} video "
                          "(SHIFT+panah cepat)...".format(jml), C_BLUE)
        cepat = tumbuh_dan_baca_blok(mesin, titik, jml, jeda_baca)
        if cepat:
            blok_cepat, pas = cepat
            nama_baru = list(blok_cepat)
            cara_pakai.add("ocr-blok")
            cepat_ok = True
            if pas:
                mesin._set_status("PILIH+OCR: blok {} nama terbaca "
                                  "sekaligus (OCR 1x)...".format(
                                      len(blok_cepat)), C_BLUE)
            else:
                mesin._set_status("PILIH+OCR: blok terbaca {} nama "
                                  "(diminta {}) - dipakai apa adanya, "
                                  "TIDAK memilih ulang (bila kurang: "
                                  "periksa jeda/tema dialog).".format(
                                      len(blok_cepat), jml), C_ORANGE)
    if not cepat_ok and 1 < jml <= 8:
        # OCR kosong total -> kembali ke seleksi TUNGGAL (video 1).
        # v8.4.0: hanya utk jml <= 8 - jml besar x OCR ~6 dtk/baris
        # = ~2 menit (laporan user: 20 video = 2m10s); utk jml > 8
        # blok dipakai apa adanya (status oranye) - total ~10-30 dtk.
        try:
            for _ in range(jml - 1):
                if mesin.stop_event.is_set():
                    return "stop"
                with mesin.kb.pressed(Key.shift):
                    mesin.kb.press(Key.up)
                    mesin.kb.release(Key.up)
                time.sleep(0.08)
        except Exception:
            pass
    if not cepat_ok:
        # item 1: seleksi tunggal, 3 cara (clipboard / kotak / OCR)
        potongan, cara_k = baca_satu_nama_terselek(mesin)
        if potongan:
            nama_baru.append(potongan[0])
            terlihat.add(kunci_nama(potongan[0]))
            cara_pakai.add(cara_k)
        else:
            diag.append("nama 1/{} tidak terbaca ({})".format(jml, cara_k))
        # item 2+: tumbuhkan seleksi satu per satu (SHIFT+panah bawah)
        for k in range(1, jml):
            if mesin.stop_event.is_set():
                return "stop"
            mesin._set_status(
                "PILIH+OCR: menambah video {}/{} (SHIFT+panah bawah)..."
                .format(k + 1, jml), C_BLUE)
            try:
                with mesin.kb.pressed(Key.shift):
                    mesin.kb.press(Key.down)
                    mesin.kb.release(Key.down)
            except Exception as e:
                diag.append("SHIFT+panah gagal: {}".format(e))
            time.sleep(max(0.15, min(jeda_baca * 0.45, 0.6)))
            blok = []
            for coba in range(2):
                try:
                    blok = ocr_baris_terselek_dialog() or []
                except Exception:
                    blok = []
                if nama_baru_dari_blok(blok, terlihat):
                    break
                time.sleep(0.15)
            baru = nama_baru_dari_blok(blok, terlihat)
            if not blok:
                gagal_blok += 1
                diag.append("blok {}/{} tidak terbaca".format(k + 1, jml))
                if gagal_blok >= 2:
                    break
                continue
            gagal_blok = 0
            if not baru:
                diag.append("seleksi {}/{} tidak bertambah (ujung "
                            "daftar?)".format(k + 1, jml))
                break
            for n in blok:
                terlihat.add(kunci_nama(n))
            if len(nama_baru) == 0 and len(baru) > 1:
                # item 1 gagal dibaca: baris 1 ikut di blok pertama -
                # ambil semua urut keluaran OCR (visual atas -> bawah)
                nama_baru.extend(baru)
            else:
                nama_baru.append(baru[-1])   # baris terbawah = terbaru
                if len(baru) > 1:
                    diag.append("blok {}/{} +{} nama baru".format(
                        k + 1, jml, len(baru)))
            cara_pakai.add("ocr-blok")
        # v8.3.7: jalan per langkah = FALLBACK (lebih lambat tapi
        # terbukti) - dipakai hanya bila blok sekaligus tidak pas
    nama_baru = list(dict.fromkeys(nama_baru))   # buang nama kembar
    if not nama_baru:
        pesan = ("PILIH+OCR: nama video tidak terbaca setelah {} "
                 "percobaan x 3 cara (clipboard/kotak/OCR) "
                 "(DIAGNOSA: {}). Nama lama tetap dipakai.".format(
                     jml,
                     "; ".join(diag) if diag else "tidak ada data"))
        if not (videos or []):
            pesan += (" Kartu juga kosong - langkah ISI VIDEO & "
                      "CAPTION sesudahnya dilewati (tidak ada nama).")
        mesin._set_status(pesan, C_ORANGE)
        return None
    if videos is not None:
        try:
            videos[:] = list(nama_baru)
        except Exception:
            pass
    try:
        mesin.video_terpilih = list(nama_baru)
        if hasattr(mesin, "_refresh_video_list"):
            mesin._refresh_video_list()
        elif hasattr(mesin, "_update_count"):
            mesin._update_count()
        if hasattr(mesin, "root") and hasattr(mesin, "_update_preview"):
            mesin.root.after(0, mesin._update_preview)
    except Exception:
        pass
    try:
        mesin.pilih_ocr_titik_terakhir = tuple(titik or ())
        mesin.pilih_ocr_nama_terakhir = list(nama_baru)
        try:
            mesin.pilih_ocr_dialog_terakhir = \
                temukan_dialog_buka_file()
        except Exception:
            mesin.pilih_ocr_dialog_terakhir = None
    except Exception:
        pass
    mesin._set_status(
        "PILIH+OCR: {} nama masuk daftar urutan (urut klik, cara: "
        "{}) - caption maju per putaran; nama terpakai otomatis "
        "dilepas dari box.".format(
            len(nama_baru),
            ", ".join(sorted(cara_pakai)) or "tidak ada"), C_GREEN)
    return None


def daftar_video(folder):
    """Kembalikan daftar file video di folder, urut nama A->Z."""
    if not folder or not os.path.isdir(folder):
        return []
    hasil = []
    try:
        for nama in os.listdir(folder):
            lengkap = os.path.join(folder, nama)
            if os.path.isfile(lengkap) and \
                    nama.lower().endswith(VIDEO_EXTS):
                hasil.append(nama)
    except Exception:
        pass
    hasil.sort(key=lambda s: s.lower())
    return hasil


def nama_file_dialog(daftar):
    """v6.0/v6.1: bangun teks untuk diketik di kotak 'Nama file' dialog buka.

    Windows (dan dialog buka file standar) menerima BANYAK file
    sekaligus bila namanya ditulis BERANTAI DENGAN TANDA KUTIP:
        "C:\\video\\pertama.mp4" "C:\\video\\kedua.mp4"
    v6.1: `daftar` berisi PATH LENGKAP dari daftar video terpilih,
    jadi dialog pilih file boleh terbuka di folder mana pun - nama
    yang diketik tetap ketemu. Hasilnya: file yang terpilih PERSIS
    daftar yang diminta, dalam urutan yang sama (urutan pilih =
    urutan upload = urutan caption).
    """
    return " ".join('"{}"'.format(str(f)) for f in (daftar or []))


# ------------------------------------------------------------
# v6.3: BACA NAMA VIDEO DI LAYAR (OCR)
# Masalah: urutan video di halaman situs bisa BEDA dari urutan
# daftar video (tergantung urutan upload / tampilan situs),
# sehingga caption baris ke-i bisa salah nama. Solusi: aplikasi
# memotong area tulisan nama video di layar, MEMBACANYA (OCR),
# lalu caption mengikuti nama yang benar-benar tertera.
# Mesin OCR dipilih otomatis:
#   1. RapidOCR (pip install rapidocr-onnxruntime - paling mudah,
#      tanpa program tambahan, murni Python)
#   2. Tesseract (pytesseract + program Tesseract-OCR)
# Bila tidak ada yang terpasang, alur tetap jalan memakai cara
# lama (urutan daftar video) + peringatan.
# ------------------------------------------------------------
_OCR_OBJ = None      # instance RapidOCR (model lambat dimuat -> cache)
_OCR_JENIS = None    # "rapidocr" | "tesseract" | None
_OCR_CEK = False     # sudah pernah mendeteksi?


def ocr_engine_aktif():
    """Deteksi mesin OCR yang tersedia (cek sekali, hasil di-cache).

    Kembalikan "rapidocr" / "tesseract", atau None bila tidak ada.
    """
    global _OCR_JENIS, _OCR_CEK
    if _OCR_CEK:
        return _OCR_JENIS
    _OCR_CEK = True
    try:
        import rapidocr_onnxruntime  # noqa: F401
        _OCR_JENIS = "rapidocr"
        return _OCR_JENIS
    except Exception:
        pass
    try:
        import pytesseract
        pytesseract.get_tesseract_version()
        _OCR_JENIS = "tesseract"
    except Exception:
        _OCR_JENIS = None
    return _OCR_JENIS


def kemiripan_teks(a, b):
    """Rasio kemiripan dua teks 0..1 (1 = identik) Levenshtein."""
    a, b = str(a or ""), str(b or "")
    if a == b:
        return 1.0
    la, lb = len(a), len(b)
    if la == 0 or lb == 0:
        return 0.0
    prev = list(range(lb + 1))
    for i in range(1, la + 1):
        cur = [i] + [0] * lb
        ca = a[i - 1]
        for j in range(1, lb + 1):
            biaya = 0 if ca == b[j - 1] else 1
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1,
                         prev[j - 1] + biaya)
        prev = cur
    return 1.0 - prev[lb] / max(la, lb)


def potong_sampai_ekstensi(teks):
    """v6.4: batasi hasil OCR SAMPAI EKSTENSI FILE saja.

    Area bacaan kadang ikut membaca teks lain di sekitar nama
    video (tanggal rilis, ukuran file, tulisan UI, bahkan nama
    video baris lain). Karena nama video SELALU berakhir dengan
    ekstensi (.mp4 / .mkv / .ts / ...), hasil bacaan dipotong
    tepat di akhir ekstensi PALING AWAL yang dikenal - apa pun
    teks SETELAH ekstensi itu dibuang.

    Contoh:
      '#nontondisnack ...(22).mp4 24 September 2026 - 12 MB'
        -> '#nontondisnack ...(22).mp4'
      'a.mkv b.mp4 c.ts'  -> 'a.mkv'  (baris pertama saja)

    Ekstensi yang menempel huruf/angka (mis. '.mp4x', '.mp42026')
    TIDAK dianggap akhir nama - salah baca tidak memotong. Bila
    tidak ada ekstensi dikenal, teks dikembalikan apa adanya
    (aturan lama).
    """
    t = " ".join(str(teks or "").split())
    if not t:
        return ""
    low = t.lower()
    kandidat = None  # (posisi_mulai, posisi_akhir) ekstensi paling awal
    for ext in VIDEO_EXTS:
        cari = 0
        while True:
            i = low.find(ext, cari)
            if i < 0:
                break
            akhir = i + len(ext)
            sesudah = low[akhir:akhir + 1]
            # batas kata: setelah ekstensi bukan huruf/angka/titik
            if not sesudah or not (sesudah.isalnum() or sesudah == "."):
                if kandidat is None or i < kandidat[0]:
                    kandidat = (i, akhir)
                break
            cari = i + 1
    if kandidat is None:
        return t
    return t[:kandidat[1]].rstrip()


# v7.5: ekstensi media utk pembersihan nama (video + gambar) -
# diurut dari yang terpanjang supaya varian panjang dicek dulu
_EKST_MEDIA = sorted(
    {e.lstrip(".").lower() for e in VIDEO_EXTS} | {"jpg", "jpeg", "png"},
    key=len, reverse=True)
# v7.5: pola ekstensi file di AKHIR teks, TOLERAN SAMPAH OCR -
# OCR kerap menempelkan spasi/titik/tanda baca pada ekstensi
# (.mp4.  .mp4.!  .mp4 :  . mp4  .MP4) sehingga cek batas kata
# v6.4 yang ketat MELEWATKANNYA dan ekstensi ikut DITULISKAN.
_POLA_EKST_AKHIR = re.compile(
    r"[\s.]*\.\s*(?:" + "|".join(
        re.escape(e) for e in _EKST_MEDIA) +
    r")[\s.]*['\".,;:!?)\]}]*\s*$",
    re.IGNORECASE)


def buang_ekstensi_akhir(teks):
    """v7.5: buang ekstensi file di AKHIR teks, toleran sampah OCR.

    Lapisan terakhir pembersihan nama video (menutup celah v6.4):
    bila OCR menambah karakter tepat SETELAH ekstensi, ekstensi
    tidak dikenal dan ikut dituliskan ke caption. Contoh:
      'melati.mp4.'    -> 'melati'
      'melati.mp4.!'   -> 'melati'
      'melati .mp4'    -> 'melati'
      'melati. mp4'    -> 'melati'
      'melati.MP4 :'   -> 'melati'
      'melati (2).mp4' -> 'melati (2)'
      'file.mp4x'      -> 'file.mp4x'   (menempel huruf - utuh)
      'file.mp42026'   -> 'file.mp42026' (utuh)
      'file.backup'    -> 'file.backup' (bukan ekstensi dikenal)
    """
    t = str(teks or "").strip()
    if not t or "." not in t:
        return t
    baru = _POLA_EKST_AKHIR.sub("", t).strip(" .-;,")
    return baru


def rapikan_nama_terbaca(teks):
    """Bersihkan hasil OCR jadi nama video yang layak.

    - gabungkan spasi/baris baru berlebih
    - v6.4: bila teksnya kebanyakan (ada tulisan lain di sekitar
      nama), potong SAMPAI EKSTENSI FILE saja (.mp4/.mkv/.ts/...)
      - lihat potong_sampai_ekstensi()
    - buang ekstensi file bila OCR sempat membacanya (.mp4 dll);
      v7.5: lewat buang_ekstensi_akhir() yang TOLERAN sampah OCR
      ('.mp4.', '.mp4 !', '. mp4' - dulu lolos & ikut dituliskan)
    """
    t = potong_sampai_ekstensi(teks)
    # v7.5: pembersih akhir regex toleran menggantikan cek kaki
    # lama yang ketat (gagal saat ada karakter setelah ekstensi)
    return buang_ekstensi_akhir(t)


def cocokkan_nama_terdekat(teks, kandidat, ambang=0.60):
    """Cari nama video ASLI yang paling mirip dengan hasil OCR.

    OCR sering salah baca 1-2 karakter (mis. '(22)' terbaca '(2)'),
    padahal daftar video kita tahu persis - jadi hasil bacaan
    DICOCCOKKAN ke nama asli terdekat (huruf besar-kecil, spasi,
    dan tanda baca diabaikan). Kembalikan (nama_asli, skor), atau
    (None, skor) bila tidak ada yang melewati ambang.
    """
    def norm(s):
        return "".join(ch for ch in str(s).lower() if ch.isalnum())

    target = norm(teks)
    if not target:
        return None, 0.0
    terbaik, skor_b = None, 0.0
    for k in (kandidat or []):
        nk = norm(os.path.splitext(os.path.basename(k))[0])
        if not nk:
            continue
        skor = kemiripan_teks(target, nk)
        if skor > skor_b:
            terbaik, skor_b = k, skor
    if terbaik is not None and skor_b >= ambang:
        return terbaik, skor_b
    return None, skor_b


def baca_teks_area(x1, y1, x2, y2, percobaan=2):
    """Potong area layar lalu BACA TULISANNYA di situ (OCR).

    Kembalikan (teks, "") saat berhasil membaca sesuatu,
    atau ("", pesan_penjelasan) saat gagal.
    """
    if not PIL_OK or ImageGrab is None:
        return "", "Pillow belum terpasang (pip install pillow)"
    mesin = ocr_engine_aktif()
    if not mesin:
        return "", ("mesin OCR belum terpasang. Install sekali saja "
                    "lewat CMD:  pip install rapidocr-onnxruntime")
    try:
        x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
    except (ValueError, TypeError):
        return "", "koordinat area OCR tidak valid"
    if x2 < x1:
        x1, x2 = x2, x1
    if y2 < y1:
        y1, y2 = y2, y1
    if (x2 - x1) < 8 or (y2 - y1) < 6:
        return "", "area OCR terlalu kecil (minimal 8x6 px)"
    bbox = (max(0, x1), max(0, y1), x2, y2)
    pesan = ""
    global _OCR_OBJ
    for _c in range(max(1, percobaan)):
        try:
            img = ImageGrab.grab(bbox=bbox).convert("L")
            w, h = img.size
            if w and h:
                # perbesar 2x supaya tulisan kecil tetap terbaca
                img = img.resize((min(w * 2, 4000), min(h * 2, 4000)))
            teks = ""
            if mesin == "rapidocr":
                if _OCR_OBJ is None:
                    from rapidocr_onnxruntime import RapidOCR
                    _OCR_OBJ = RapidOCR()
                import numpy as _np
                rgb = Image.merge("RGB", (img, img, img))
                arr = _np.array(rgb)[:, :, ::-1].copy()   # RGB -> BGR
                hasil, _el = _OCR_OBJ(arr)
                if hasil:
                    teks = " ".join(
                        str(r[1]).strip()
                        for r in hasil if len(r) >= 2 and r[1])
            else:
                import pytesseract
                teks = pytesseract.image_to_string(img, config="--psm 6")
            teks = " ".join(str(teks or "").split())
            if teks:
                return teks, ""
            pesan = "tidak ada tulisan terbaca di area itu"
        except Exception as e:
            pesan = str(e)
        time.sleep(0.4)
    return "", pesan


def baca_nama_video_layar(mesin, l, kandidat=None):
    """v6.3: baca NAMA VIDEO baris aktif langsung dari layar (OCR).

    Dipakai langkah ISI VIDEO & CAPTION mode "Baca nama di layar".
    Area bacaan = l["ocr_area"] [x1,y1,x2,y2] pilihan user; bila
    kosong, dipakai area kira-kira di KIRI titik klik langkah
    (lebar 676 px, tinggi 60 px - sebaiknya diatur manual lewat
    tombol PILIH AREA NAMA supaya tepat).

    Kembalikan (nama_tanpa_ekstensi, "") saat berhasil; nama dari
    daftar ASLI bila cocok (koreksi salah baca OCR), atau nama
    mentah hasil OCR bila tidak ada padanannya. Kembalikan
    (None, pesan) saat gagal - pemanggil jatuh ke urutan daftar.
    """
    area = l.get("ocr_area")
    if isinstance(area, (list, tuple)) and len(area) == 4:
        sumber = "area pilihan"
    else:
        area = None
    if area is None and l.get("posisi"):
        try:
            px, py = int(l["posisi"][0]), int(l["posisi"][1])
            area = [max(0, px - 700), max(0, py - 30),
                    max(0, px - 24), py + 30]
            sumber = "area perkiraan di kiri titik klik"
        except (ValueError, TypeError, IndexError):
            area = None
    if area is None:
        mesin._set_status(
            "BACA NAMA DI LAYAR aktif tapi AREA NAMA belum dipilih - "
            "langkah ini memakai urutan daftar video. Klik langkahnya "
            "lalu tekan PILIH AREA NAMA DI LAYAR.", C_ORANGE)
        return None, "area kosong"
    teks, pesan = baca_teks_area(*area)
    if not teks:
        mesin._set_status(
            "OCR gagal membaca nama ({}: {}) - memakai urutan daftar "
            "video.".format(sumber, pesan), C_ORANGE)
        return None, pesan
    nama = rapikan_nama_terbaca(teks)
    # v7.5: lapisan kedua - jamin nama TANPA ekstensi walau
    # hasil potongan masih bersampah ('melati.mp4.' -> 'melati')
    nama = buang_ekstensi_akhir(nama)
    if not nama:
        mesin._set_status(
            "OCR terbaca kosong - memakai urutan daftar video.",
            C_ORANGE)
        return None, "kosong"
    asli, skor = cocokkan_nama_terdekat(nama, kandidat or [])
    if asli:
        mesin._set_status(
            "Nama di layar terbaca '{}' -> video '{}' (padanan "
            "{:.0%}).".format(nama, os.path.splitext(
                os.path.basename(asli))[0], skor),
            C_GREEN)
        return os.path.splitext(os.path.basename(asli))[0], ""
    mesin._set_status(
        "Nama di layar terbaca: '{}' (tidak ada padanan di daftar "
        "video - dipakai apa adanya).".format(nama), C_GREEN)
    return nama, ""


def parse_tanggal(teks):
    """Rapikan '2026-09-10 02:05:01' (detik boleh dilewat).

    Kembalikan string format '%Y-%m-%d %H:%M:%S',
    atau None bila formatnya salah.
    """
    teks = (teks or "").strip()
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M"):
        try:
            return datetime.datetime.strptime(
                teks, fmt).strftime("%Y-%m-%d %H:%M:%S")
        except ValueError:
            continue
    return None


def _angka(teks, bawaan, lo=None, hi=None):
    """Parse angka dari teks dengan aman (terima koma desimal)."""
    try:
        v = float(str(teks).strip().replace(",", "."))
    except (ValueError, TypeError):
        return bawaan
    if lo is not None:
        v = max(lo, v)
    if hi is not None:
        v = min(hi, v)
    return v


def _baca_angka(nama, teks, bawaan=None, bulat=False):
    """v5.9: baca angka isian untuk validasi F6 (jelas per kolom).

    - Kosong  -> kembalikan `bawaan` (kolom opsional tidak menggagalkan
      alur lagi; dulu jadi penyebab "JUMLAH VIDEO dan WAKTU harus diisi
      angka" walau kolom lain sudah diisi).
    - Koma diterima sebagai desimal (mis. "1,5" -> 1.5; "2,0" -> 2).
    - Isi tapi bukan angka -> raise ValueError((nama, teks)) supaya
      pesan error MENUNJUK kolom yang salah, bukan menyalahkan semua.
    """
    teks = str(teks if teks is not None else "").strip()
    if not teks:
        return bawaan
    try:
        v = float(teks.replace(",", "."))
    except ValueError:
        raise ValueError((nama, teks))
    return int(v) if bulat else v


def putaran_bersih(teks, bawaan=1):
    """v6.7: baca isi box ULANGI SEMUA (PUTARAN) -> bilangan 1..999.

    Kosong / rusak -> `bawaan`; koma diterima ("2,7" -> 2); nilai
    di luar rentang dijepit ke 1..999. Isi 1 berarti alur jalan
    sekali saja (perilaku lama).
    """
    try:
        n = int(_angka(str(teks).strip(), bawaan, 1, 999))
    except Exception:
        n = bawaan
    return max(1, min(999, int(n)))


def cari_di_layar(gambar_path, cx, cy, radius, kemiripan=0.8):
    """Cari gambar referensi di layar dalam RADIUS piksel dari titik
    acuan (cx, cy) - dipakai untuk memilih negara lewat gambar.

    v4.0: multi-skala (tahan beda zoom), laporan error jelas,
    dan skor terbaik selalu dilaporkan supaya mudah dikoreksi.

    Kembalikan ((x, y, skor), "") saat ketemu,
    atau (None, pesan_penjelasan) saat gagal.
    """
    if not CV_OK:
        return None, ("opencv-python belum terpasang. Install lewat CMD: "
                      "pip install opencv-python  (atau pakai versi EXE "
                      "yang sudah menyatukannya)")
    try:
        tpl = cv2.imread(gambar_path)
        if tpl is None:
            return None, ("File gambar tidak bisa dibaca: "
                          + str(gambar_path))
        th, tw = tpl.shape[:2]
        if tw < 6 or th < 6:
            return None, "Gambar referensi terlalu kecil (minimal 6x6 px)."
        r = max(int(radius), tw // 2 + 20, th // 2 + 20)
        left = max(0, int(cx) - r)
        top = max(0, int(cy) - r)
        grab = ImageGrab.grab(bbox=(left, top, int(cx) + r, int(cy) + r))
        layar = np.array(grab)[:, :, ::-1].copy()   # RGB -> BGR
        if layar.shape[0] < th or layar.shape[1] < tw:
            return None, ("Area pencarian lebih kecil dari gambar - "
                          "perbesar RADIUS.")
        terbaik = None
        # Beberapa skala: zoom browser saat memotong gambar bisa
        # berbeda dengan zoom saat pencarian (penyebab error paling
        # umum pada template matching).
        for skala in (1.0, 0.9, 1.1, 0.8, 1.25, 0.7):
            if skala == 1.0:
                t = tpl
            else:
                try:
                    t = cv2.resize(tpl, (max(6, int(tw * skala)),
                                         max(6, int(th * skala))))
                except Exception:
                    continue
            hh, ww = t.shape[:2]
            if layar.shape[0] < hh or layar.shape[1] < ww:
                continue
            hasil = cv2.matchTemplate(layar, t, cv2.TM_CCOEFF_NORMED)
            _mn, skor, _mnloc, lok = cv2.minMaxLoc(hasil)
            kandidat = (left + lok[0] + ww // 2,
                        top + lok[1] + hh // 2, skor)
            if terbaik is None or skor > terbaik[2]:
                terbaik = kandidat
            if skor >= kemiripan:
                return kandidat, ""
        skor_b = terbaik[2] if terbaik else 0.0
        return None, ("Gambar tidak ditemukan (kemiripan terbaik "
                      "{:.0%}, ambang {:.0%}). Coba: potong ulang gambar "
                      "lewat tombol POTONG GAMBAR, perbesar RADIUS, atau "
                      "turunkan KEMIRIPAN ke 0.70.".format(
                          skor_b, kemiripan))
    except Exception as e:
        return None, "Error pencarian gambar: {}".format(e)


def cari_di_layar_area(gambar_path, area, kemiripan=0.8):
    """v5.3: cari gambar referensi di dalam AREA FOKUS persegi.

    area = [x1, y1, x2, y2] koordinat layar (boleh terbalik,
    dinormalkan di sini), atau None = cari di SELURUH LAYAR.
    Tidak butuh titik acuan X,Y lagi - gambar referensi bisa
    langsung diklik begitu ketemu.

    Kembalikan ((x, y, skor), "") saat ketemu,
    atau (None, pesan_penjelasan) saat gagal.
    """
    if not CV_OK:
        return None, ("opencv-python belum terpasang. Install lewat CMD: "
                      "pip install opencv-python  (atau pakai versi EXE "
                      "yang sudah menyatukannya)")
    try:
        tpl = cv2.imread(gambar_path)
        if tpl is None:
            return None, ("File gambar tidak bisa dibaca: "
                          + str(gambar_path))
        th, tw = tpl.shape[:2]
        if tw < 6 or th < 6:
            return None, "Gambar referensi terlalu kecil (minimal 6x6 px)."
        if float(tpl.std(axis=(0, 1)).max()) < 2.0:
            # warna rata membuat matchTemplate tidak valid (false 100%)
            return None, ("Gambar referensi polos (warna rata tanpa "
                          "tulisan/gambar) - potong ulang bagian yang "
                          "berisi tulisan atau tombol.")
        x1 = y1 = 0
        bbox = None
        if area:
            try:
                ax = [int(v) for v in area]
                x1, y1 = max(0, min(ax[0], ax[2])), max(0, min(ax[1],
                                                               ax[3]))
                x2, y2 = max(0, max(ax[0], ax[2])), max(0,
                                                        max(ax[1], ax[3]))
                bbox = (x1, y1, max(x1 + 1, x2), max(y1 + 1, y2))
            except (ValueError, TypeError, IndexError):
                bbox = None
        grab = ImageGrab.grab(bbox=bbox) if bbox else ImageGrab.grab()
        layar = np.array(grab)[:, :, ::-1].copy()   # RGB -> BGR
        if layar.shape[0] < th or layar.shape[1] < tw:
            return None, ("Area fokus lebih kecil dari gambar referensi - "
                          "perbesar AREA FOKUS.")
        terbaik = None
        # Multi-skala: zoom browser saat memotong gambar bisa berbeda
        # dengan zoom saat pencarian (penyebab error paling umum).
        for skala in (1.0, 0.9, 1.1, 0.8, 1.25, 0.7):
            if skala == 1.0:
                t = tpl
            else:
                try:
                    t = cv2.resize(tpl, (max(6, int(tw * skala)),
                                         max(6, int(th * skala))))
                except Exception:
                    continue
            hh, ww = t.shape[:2]
            if layar.shape[0] < hh or layar.shape[1] < ww:
                continue
            hasil = cv2.matchTemplate(layar, t, cv2.TM_CCOEFF_NORMED)
            _mn, skor, _mnloc, lok = cv2.minMaxLoc(hasil)
            kandidat = (x1 + lok[0] + ww // 2,
                        y1 + lok[1] + hh // 2, skor)
            if terbaik is None or skor > terbaik[2]:
                terbaik = kandidat
            if skor >= kemiripan:
                return kandidat, ""
        skor_b = terbaik[2] if terbaik else 0.0
        return None, ("Gambar tidak ditemukan (kemiripan terbaik "
                      "{:.0%}, ambang {:.0%}). Coba: potong ulang gambar "
                      "lewat POTONG GAMBAR, perbesar AREA FOKUS, atau "
                      "turunkan KEMIRIPAN ke 0.70.".format(
                          skor_b, kemiripan))
    except Exception as e:
        return None, "Error pencarian gambar: {}".format(e)


# ============================================================
# v6.9 - GULIR CEPAT TABEL LANGKAH (klik & TAHAN)
# Daftar langkah bisa ratusan baris (200an titik); menggulir
# pakai roda mouse / panah satu-satu itu lambat. Empat tombol
# di bawah tabel: dua tombol klik-TAHAN yang menggulir terus
# selama ditahan (makin lama makin cepat) + dua tombol lompat
# yang langsung menampilkan & memilih LANGKAH 1 / langkah
# TERAKHIR. Dipakai tabel tab CutMotions & tab Studio.
# ============================================================
GULIR_JEDA_MULA = 160    # jeda awal antar putaran (ms, pelan dulu)
GULIR_JEDA_MIN = 24      # jeda tercepat saat tombol lama ditahan
GULIR_JEDA_LANGKAH = 7   # percepatan tiap putaran (ms)
GULIR_BARIS = 3          # jumlah baris digulir tiap putaran


def gulir_tahan_mulai(tree, arah, state):
    """Mulai menggulir tabel TERUS selama tombol ditahan.

    arah -1 = ke atas, +1 = ke bawah. Putaran dijadwalkan lewat
    tree.after dan kapan pun bisa dibatalkan gulir_tahan_stop()
    (tombol dilepas / kursor keluar / widget hancur).
    """
    gulir_tahan_stop(tree, state)
    state["n"] = 0
    tree.yview_scroll(arah * GULIR_BARIS, "units")  # respons instan

    def _tick():
        try:
            tree.yview_scroll(arah * GULIR_BARIS, "units")
        except tk.TclError:
            state["id"] = None
            return
        state["n"] += 1
        jeda = max(GULIR_JEDA_MIN, GULIR_JEDA_MULA
                   - state["n"] * GULIR_JEDA_LANGKAH)
        state["id"] = tree.after(jeda, _tick)

    state["id"] = tree.after(GULIR_JEDA_MULA, _tick)


def gulir_tahan_stop(tree, state):
    """Hentikan pengguliran tahan (tombol dilepas/kursor keluar)."""
    if state.get("id") is not None:
        try:
            tree.after_cancel(state["id"])
        except Exception:
            pass
    state["id"] = None
    state["n"] = 0


def lompat_titik_tabel(tree, ke="atas"):
    """Tampilkan & pilih LANGKAH pertama/terakhir di tabel.

    Mengembalikan True bila ada baris yang dilompati. Barisnya
    juga DIPILIH supaya panel PROPERTI langsung menampilkannya -
    persis seperti user mengklik baris itu dengan mouse.
    """
    semua = tree.get_children()
    if not semua:
        return False
    iid = semua[0] if ke == "atas" else semua[-1]
    try:
        tree.see(iid)
        tree.focus(iid)
        tree.selection_set(iid)
    except tk.TclError:
        return False
    return True


def buat_strip_gulir(badan, tree):
    """Baris tombol GULIR CEPAT di bawah tabel langkah (v6.9).

    Dipanggil SEBELUM tree.pack() supaya strip dapat slot bawah
    kartu, lalu tabel + scrollbar mengisi ruang di atasnya.
    """
    state = {"id": None, "n": 0}
    strip = tk.Frame(badan, bg=C_BG)
    strip.pack(side="bottom", fill="x", pady=(4, 1))

    def tombol(teks, cmd=None, arah=0, bg=C_PANEL2, fg=C_TEXT):
        b = tk.Button(strip, text=teks, bg=bg, fg=fg, font=F_XS,
                      relief="raised", bd=1, cursor="hand2",
                      activebackground=C_SELROW,
                      activeforeground=fg)
        if cmd is not None:
            b.configure(command=cmd)
        if arah:
            b.bind("<ButtonPress-1>",
                   lambda _e: gulir_tahan_mulai(tree, arah, state))
            b.bind("<ButtonRelease-1>",
                   lambda _e: gulir_tahan_stop(tree, state))
            # kursor keluar dari tombol = dianggap dilepas
            b.bind("<Leave>",
                   lambda _e: gulir_tahan_stop(tree, state))
        b.pack(side="left", padx=(0, 4), ipadx=6, ipady=2)
        return b

    # label ringkas agar 4 tombol muat sampai lebar jendela minimum
    b_atas = tombol("▲ ATAS (tahan)", arah=-1)
    b_bawah = tombol("▼ BAWAH (tahan)", arah=+1)
    tk.Frame(strip, bg=C_LINE, width=2).pack(side="left", fill="y",
                                             padx=5, pady=2)
    b_l1 = tombol("↑ LANGKAH 1",
                  cmd=lambda: lompat_titik_tabel(tree, "atas"),
                  bg=C_BLUE_L, fg=C_BLUE_D)
    b_la = tombol("↓ LANGKAH TERAKHIR",
                  cmd=lambda: lompat_titik_tabel(tree, "bawah"),
                  bg=C_BLUE_L, fg=C_BLUE_D)
    # bonus: tombol keyboard Home/End = lompat seperti tombolnya
    tree.bind("<Home>",
              lambda _e: (lompat_titik_tabel(tree, "atas"),
                         "break")[1])
    tree.bind("<End>",
              lambda _e: (lompat_titik_tabel(tree, "bawah"),
                         "break")[1])
    # referensi untuk selftest & penyetelan kecepatan
    strip._gulir_tombol = {"atas": b_atas, "bawah": b_bawah,
                           "lompat1": b_l1, "lompatakhir": b_la,
                           "state": state}
    return strip


# ============================================================
# v5.6 - MESIN REKAM AKSI BERSAMA (mixin untuk 2 tab)
# Sebelumnya hanya ada di tab STUDIO MAKRO. Kini mesinnya jadi
# mixin yang dipakai tab STUDIO MAKRO dan tab ALUR CUTMOTIONS
# (A-J): merekam klik/ketikan/scroll lewat listener pynput,
# mengubah kejadian jadi langkah (perekam_bangun_langkah), lalu
# menyisipkan hasilnya ke alur masing-masing tab lewat hook
# perekam_sisipkan() yang diisi tiap tab.
# ============================================================
class PerekamAksiMixin:
    def perekam_init_state(self):
        """State perekam - dipanggil dari __init__ tiap tab."""
        self.merekam = False
        self._rekam_kejadian = []
        self._rekam_listener_mouse = None
        self._rekam_listener_kb = None
        self._rekam_banner = None
        self._rekam_mod = set()

    # ---- hook yang diisi tiap tab ----
    def perekam_uid_mulai(self):
        """Nomor uid awal untuk langkah hasil rekaman."""
        return 0

    def perekam_sisipkan(self, baru, uid_akhir):
        """Masukkan langkah hasil rekaman ke alur tab ini."""
        raise NotImplementedError

    # ================== MULAI / BERHENTI REKAM ==================
    def _rekam_mulai(self):
        """Klik tombol ● REKAM AKSI (atau menu > Rekam Aksi)."""
        if self.merekam:
            self._rekam_berhenti()
            return
        if self.running:
            messagebox.showwarning(
                APP_NAME,
                "Alur di tab ini sedang BERJALAN.\n\nTunggu sampai "
                "selesai atau tekan F7 dulu, baru merekam.")
            return
        if not PYNPUT_OK:
            messagebox.showerror(
                APP_NAME,
                "Library pynput belum terpasang.\n\n"
                "Buka CMD lalu jalankan:\n  pip install pynput")
            return
        lain = self.shell.tab_lain(self) if self.shell is not self \
            else None
        if lain is not None and lain.running:
            messagebox.showwarning(
                APP_NAME,
                "Alur di tab lain sedang berjalan.\n\nTunggu sampai "
                "selesai atau tekan F7 dulu.")
            return
        # v5.6: perekam hanya boleh jalan di SATU tab
        if lain is not None and getattr(lain, "merekam", False):
            messagebox.showwarning(
                APP_NAME,
                "Perekam sedang berjalan di tab lain.\n\nTekan F8 "
                "(atau ESC) dulu untuk menghentikan rekaman di "
                "sana.")
            return
        if not messagebox.askyesno(
                APP_NAME,
                "MULAI MEREKAM AKSI?\n\n"
                "Setelah jendela ini tersembunyi, SEMUA klik, ketikan, "
                "dan gulungan mouse kamu terekam otomatis menjadi "
                "langkah:\n"
                "  - Klik  -> langkah KLIK TITIK (klik dobel dikenali)\n"
                "  - Huruf / angka  -> langkah KETIK TEKS\n"
                "  - Enter / Tab / panah / Ctrl+A dll  -> langkah "
                "TEKAN TOMBOL\n"
                "  - Gulungan mouse  -> langkah SCROLL\n\n"
                "Tekan F8 (atau ESC) untuk BERHENTI merekam. Hasilnya "
                "DITAMBAH ke alur kerja di tab ini - tidak menimpa "
                "langkah lama.\n\n"
                "Catatan: selagi merekam, jangan menekan F8/ESC di "
                "aplikasi lain kecuali memang mau berhenti merekam.\n\n"
                "Lanjutkan?"):
            return
        self._set_status("Rekam mulai dalam 3 detik - siapkan aplikasi "
                         "yang aksinya mau direkam...", C_ORANGE)
        threading.Thread(target=self._rekam_hitung_mundur,
                         daemon=True).start()

    def _rekam_hitung_mundur(self):
        try:
            for s in range(3, 0, -1):
                self.root.after(0, lambda s=s: self._set_status(
                    "Rekam mulai dalam {} detik...".format(s), C_ORANGE))
                time.sleep(1)
            self.root.after(0, self._rekam_mulai_sekarang)
        except Exception:
            pass

    def _rekam_mulai_sekarang(self):
        if self.merekam or self.running or not PYNPUT_OK:
            return
        self._rekam_kejadian = []
        self._rekam_mod = set()
        try:
            self.root.winfo_toplevel().withdraw()
        except Exception:
            pass
        self.root.after(250, self._rekam_mulai_lanjut)

    def _rekam_mulai_lanjut(self):
        if self.merekam or self.running or not PYNPUT_OK:
            return
        try:
            self._rekam_banner = BannerRekam(self.wadah)
        except Exception:
            self._rekam_banner = None
        try:
            self.btn_rekam.config(text="■ STOP REKAM (F8)",
                                  command=self._rekam_berhenti,
                                  bg="#991B1B")
        except Exception:
            pass
        self.merekam = True
        try:
            self._rekam_listener_mouse = mouse_mod.Listener(
                on_click=self._rekam_on_klik,
                on_scroll=self._rekam_on_scroll)
            self._rekam_listener_mouse.daemon = True
            self._rekam_listener_mouse.start()
            self._rekam_listener_kb = kb_mod.Listener(
                on_press=self._rekam_on_tekan,
                on_release=self._rekam_on_lepas)
            self._rekam_listener_kb.daemon = True
            self._rekam_listener_kb.start()
        except Exception as e:
            self._rekam_bersihkan()
            messagebox.showerror(APP_NAME,
                                 "Gagal memulai perekaman:\n{}".format(e))
            return
        self._set_status("MEREKAM... semua klik / ketikan / scroll "
                         "terekam. Tekan F8 untuk berhenti.", C_RED)

    def _rekam_bersihkan(self):
        """Matikan listener + banner + pulihkan tombol & jendela."""
        self.merekam = False
        for ls in (self._rekam_listener_mouse, self._rekam_listener_kb):
            try:
                if ls is not None:
                    ls.stop()
            except Exception:
                pass
        self._rekam_listener_mouse = None
        self._rekam_listener_kb = None
        self._rekam_kejadian = []
        if self._rekam_banner is not None:
            try:
                self._rekam_banner.tutup()
            except Exception:
                pass
            self._rekam_banner = None
        try:
            self.btn_rekam.config(text="● REKAM AKSI",
                                  command=self._rekam_mulai,
                                  bg="#DC2626")
        except Exception:
            pass
        try:
            self.root.winfo_toplevel().deiconify()
        except Exception:
            pass

    def _rekam_catat(self, ev):
        """Catat satu kejadian (dipanggil dari thread listener).

        pynput di X11 kadang mengirim kejadian DOBEL untuk satu
        tekanan tombol (jarak < 5 ms, isi sama persis) - buang
        duplikatnya. Tekanan manusia tercepat >= 50 ms, jadi
        ambang 20 ms aman untuk huruf kembar (mis. 'll').
        """
        if ev.get("tipe") in ("tombol", "char") and self._rekam_kejadian:
            ahir = self._rekam_kejadian[-1]
            if (ahir.get("tipe") == ev.get("tipe")
                    and ahir.get("nama") == ev.get("nama")
                    and ahir.get("teks") == ev.get("teks")
                    and abs(ev.get("waktu", 0)
                            - ahir.get("waktu", 0)) < 0.02):
                return
        self._rekam_kejadian.append(ev)
        self.root.after(0, self._rekam_perbarui_banner)

    def _rekam_perbarui_banner(self):
        b = self._rekam_banner
        if b is None:
            return
        n_klik = sum(1 for e in self._rekam_kejadian
                     if e.get("tipe") == "klik")
        n_teks = sum(1 for e in self._rekam_kejadian
                     if e.get("tipe") in ("char", "tombol"))
        n_scroll = sum(1 for e in self._rekam_kejadian
                       if e.get("tipe") == "scroll")
        try:
            b.perbarui(n_klik, n_teks, n_scroll)
        except Exception:
            pass

    def _rekam_di_banner(self, x, y):
        """True bila klik/scroll terjadi di atas banner (abaikan)."""
        b = self._rekam_banner
        if b is None:
            return False
        try:
            bx, by = b.winfo_rootx(), b.winfo_rooty()
            bw = max(1, b.winfo_width())
            bh = max(1, b.winfo_height())
            return bx <= x <= bx + bw and by <= y <= by + bh
        except Exception:
            return False

    def _rekam_on_klik(self, x, y, tombol, pressed):
        if not pressed or self._rekam_di_banner(x, y):
            return
        if tombol == Button.left:
            nama = "kiri"
        elif tombol == Button.right:
            nama = "kanan"
        else:
            return          # klik tengah diabaikan
        self._rekam_catat({"tipe": "klik", "x": int(x), "y": int(y),
                           "tombol": nama, "waktu": time.time()})

    def _rekam_on_scroll(self, x, y, dx, dy):
        if not dy or self._rekam_di_banner(x, y):
            return
        self._rekam_catat({"tipe": "scroll",
                           "arah": "Naik" if dy > 0 else "Turun",
                           "waktu": time.time()})

    def _rekam_on_tekan(self, key):
        try:
            if key in (Key.f8, Key.esc):
                self.root.after(0, self._rekam_berhenti)
                return
        except Exception:
            pass
        if key in (Key.ctrl, Key.ctrl_l, Key.ctrl_r):
            self._rekam_mod.add("ctrl")
            return
        if key in (Key.shift, Key.shift_l, Key.shift_r):
            self._rekam_mod.add("shift")
            return
        if key in (Key.alt, Key.alt_l, Key.alt_r, Key.alt_gr):
            self._rekam_mod.add("alt")
            return
        ch = getattr(key, "char", None)
        if "ctrl" in self._rekam_mod:
            # kombinasi Ctrl+huruf yang dikenal aplikasi -> TOMBOL
            huruf = None
            if ch and len(ch) == 1:
                o = ord(ch.lower())
                if 97 <= o <= 122:
                    huruf = chr(o - 32)
                elif 1 <= o <= 26:
                    huruf = chr(o + 64)
            if huruf and ("Ctrl+" + huruf) in TOMBOL_KB_OPSI:
                self._rekam_catat({"tipe": "tombol",
                                   "nama": "Ctrl+" + huruf,
                                   "waktu": time.time()})
            return          # kombinasi Ctrl lain tidak terekam
        if ch and len(ch) == 1 and ch.isprintable() \
                and ch not in "\r\n\t\x00\x7f":
            self._rekam_catat({"tipe": "char", "teks": ch,
                               "waktu": time.time()})
            return
        nama = TOMBOL_REKAM_MAP.get(key)
        if nama is None:
            return
        if "shift" in self._rekam_mod and nama in TOMBOL_REKAM_SHIFT:
            nama = TOMBOL_REKAM_SHIFT[nama]
        self._rekam_catat({"tipe": "tombol", "nama": nama,
                           "waktu": time.time()})

    def _rekam_on_lepas(self, key):
        for nama_mod, kunci in (
                ("ctrl", (Key.ctrl, Key.ctrl_l, Key.ctrl_r)),
                ("shift", (Key.shift, Key.shift_l, Key.shift_r)),
                ("alt", (Key.alt, Key.alt_l, Key.alt_r, Key.alt_gr))):
            if key in kunci:
                self._rekam_mod.discard(nama_mod)

    def _rekam_berhenti(self):
        """Stop rekaman, ubah kejadian jadi langkah, tampilkan lagi."""
        if not self.merekam:
            return
        kejadian = list(self._rekam_kejadian)
        self._rekam_bersihkan()
        if not kejadian:
            self._set_status("Rekaman dihentikan - tidak ada aksi yang "
                             "terekam.", C_MUTED)
            return
        baru, uid_akhir = perekam_bangun_langkah(
            kejadian, self.perekam_uid_mulai())
        if not baru:
            self._set_status("Rekaman dihentikan - kejadian tidak bisa "
                             "dijadikan langkah.", C_MUTED)
            return
        self.perekam_sisipkan(baru, uid_akhir)


class CutMotionsTab(PerekamAksiMixin):
    """Tab ALUR CUTMOTIONS (A-J) - otomatis uploader batch CutMotions.

    Bila `shell` diberikan, tab ini ditanam di Notebook aplikasi v5.0
    (menubar/statusbar/hotkey milik ShellApp). Bila `shell` kosong,
    tab berjalan sendiri sebagai jendela utama (mode lama).
    """

    # ================== INISIALISASI ==================
    def __init__(self, root, shell=None):
        self.root = root
        self.wadah = root
        self.shell = shell if shell is not None else self
        if shell is None:
            # mode mandiri (jendela utama langsung)
            self.root.title("{} v{} - Alur CutMotions (A-J)".format(
                APP_NAME, APP_VERSION))
            self.root.geometry("1000x880")
            # v7.6: ikut bisa dikecilkan sampai paling kecil
            self.root.minsize(220, 140)
            if sys.platform == "win32":
                try:
                    self.root.iconbitmap(os.path.join(app_dir(),
                                                      "icon.ico"))
                except Exception:
                    pass

        self.root.configure(bg=C_BG)
        self.stop_event = threading.Event()
        self.running = False

        # ---- data makro (profil aktif) ----
        self.posisi = {k: None for k in POS_KUNCI}
        self.jeda_per = jeda_default_per()        # jeda sebelum langkah
        self.jeda_klik_per = jeda_klik_default_per()  # jeda antar klik
        # v4.2: config pencarian gambar opsional per langkah bawaan
        self.gambar_langkah = {k: gambar_langkah_default()
                               for k in POS_KUNCI}
        # v4.2: salinan langkah (hasil SALIN/TEMPEL)
        self.langkah_extra = []       # list of dict (lihat _tempel_langkah)
        self.papan_klip = None        # langkah yang sedang disalin
        # v7.3: UNDO (Ctrl+Z) - tumpukan keadaan langkah + path SIMPAN
        self._tumpukan_undo = []
        self._tumpukan_redo = []
        self.profil_terakhir = ""     # file profil terakhir SIMPAN/BUKA
        self._extra_counter = 0
        # v5.9: slot bawaan A-J yang DIHAPUS user (bisa dikembalikan);
        # langkah mati = tak tampil di tabel & dilewati mesin saat F6
        self.slot_mati = set()
        self._potong_target = None    # tujuan POTONG GAMBAR aktif
        # v5.6: state REKAM AKSI (mesin bersama, lihat PerekamAksiMixin)
        self.perekam_init_state()
        self.sel = "pos_jadwal"                   # slot terpilih di tabel
        self._loading = True                      # penjaga trace variabel
        self._loading_prop = False

        # ---- riwayat upload: {kunci: [nama file, ...]} ----
        # urutan isi riwayat = urutan baris video di situs (atas ke bawah)
        self.riwayat = {}
        # v6.3: area [x1,y1,x2,y2] tulisan NAMA VIDEO baris teratas
        # di situs, utk mode BACA NAMA DI LAYAR (OCR) fase caption
        self.ocr_area = None

        # ---- v6.1: daftar video TERPILIH (path lengkap) ----
        # urutan = urutan saat user memilih di dialog = urutan upload
        # = urutan caption. Nama-namanya tampil di kartu VIDEO &
        # CAPTION dan OTOMATIS DIHAPUS begitu alur selesai sukses.
        self.video_terpilih = []
        self.video_dir_ingat = ""   # folder terakhir dibuka dialog pilih

        # ---- variabel isian (StringVar agar mudah disimpan/muat) ----
        V = self.vars = {}
        for kunci, bawaan in [
            ("jumlah", "5"),
            # v7.3: URUTAN CAPTION - "Caption - Video" (cara lama) atau
            # "Video - Caption" (judul video di depan, baru v7.3)
            ("caption", "#dangdut"),
            ("urutan_caption", CAPTION_URUTAN_OPSI[0]),
            ("mundur", "5"), ("jeda_dialog", "2"), ("jeda_langkah", "1"),
            ("tunggu", "60"), ("tanggal", "2026-09-10 02:05:01"),
            # v6.7: ULANGI SEMUA (PUTARAN) - seluruh alur diulang dari
            # langkah pertama sebanyak N putaran (1 = sekali jalan)
            ("putaran", "1"),
            ("radius", "300"), ("kemiripan", "0.80"),
            ("klik_bebas1", "2"), ("scroll_bebas1", "0"),
            ("arah_scroll", "Turun"), ("klik_bebas2", "1"),
            ("jarak_baris", "85"), ("klik_submit", "1"),
            ("gambar_ref", ""),
        ]:
            V[kunci] = tk.StringVar(value=bawaan)
        V["skip_uploaded"] = tk.BooleanVar(value=True)
        V["skip_jadwal"] = tk.BooleanVar(value=False)
        V["pakai_gambar"] = tk.BooleanVar(value=False)
        V["auto_kirim"] = tk.BooleanVar(value=True)
        # v6.0: ketik NAMA FILE di dialog pilih file supaya video yang
        # diupload PERSIS daftar yang dipakai untuk caption
        V["ketik_nama"] = tk.BooleanVar(value=True)
        # v8.0: KLIK + OCR - nama video terselek di dialog dibaca
        # otomatis (kotak 'File name' / OCR baris biru) lalu masuk
        # antrean kartu & dipakai caption sesuai urutan
        V["klik_ocr"] = tk.BooleanVar(value=True)
        # v6.3: BACA NAMA VIDEO DI LAYAR (OCR) di fase caption -
        # caption mengikuti nama yang TERBACA di layar per baris
        V["baca_ocr"] = tk.BooleanVar(value=False)
        V["ocr_area_txt"] = tk.StringVar(value="belum dipilih")
        for kunci in V:
            V[kunci].trace_add("write", self._terapkan_opts)

        self.pv = {}   # variabel panel properti (dibuat saat render)

        if PYNPUT_OK:
            if shell is None:
                self.kb = KeyboardController()
                self.mouse = MouseController()
                self._listener = kb_mod.Listener(on_press=self._on_key)
                self._listener.daemon = True
                self._listener.start()
            else:
                # satu set controller bersama dari ShellApp
                self.kb = self.shell.kb
                self.mouse = self.shell.mouse
        else:
            self.kb = None
            self.mouse = None

        self._build_ui()
        self._load_settings()
        self._load_riwayat()
        self._loading = False
        self._refresh_tabel()
        self._render_properti()
        self._update_count()
        self._update_preview()
        if shell is None:
            self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    # ================== PEMBANGUNAN TAMPILAN ==================
    def _build_ui(self):
        # ----- Baris menu (hanya saat mode mandiri; v5.0 menubar
        #      milik ShellApp supaya berlaku untuk kedua tab) -----
        if self.shell is not self:
            self.lbl_status = self.shell.lbl_status
        else:
            menubar = tk.Menu(self.root)
            m_berkas = tk.Menu(menubar, tearoff=0)
            m_berkas.add_command(label="Simpan Profil Makro...",
                                 command=self._simpan_profil)
            m_berkas.add_command(label="Buka Profil Makro...",
                                 command=self._buka_profil)
            m_berkas.add_separator()
            m_berkas.add_command(label="Keluar", command=self._on_close)
            menubar.add_cascade(label="Berkas", menu=m_berkas)

            m_alat = tk.Menu(menubar, tearoff=0)
            m_alat.add_command(label="Tes Cari Gambar (langkah C)",
                               command=self._tes_cari)
            m_alat.add_command(label="Potong Gambar Referensi (seret "
                               "langsung di layar)",
                               command=self._potong_gambar)
            m_alat.add_separator()
            m_alat.add_command(label="Lihat Riwayat Upload...",
                               command=self._lihat_riwayat)
            m_alat.add_command(label="Bersihkan Riwayat Upload",
                               command=self._bersihkan_riwayat)
            m_alat.add_separator()
            m_alat.add_command(label="Reset Semua Posisi",
                               command=self._reset_posisi)
            m_alat.add_command(label="Cek Kelengkapan Library",
                               command=self._cek_lengkap)
            menubar.add_cascade(label="Alat", menu=m_alat)

            m_bantu = tk.Menu(menubar, tearoff=0)
            m_bantu.add_command(label="Buka Panduan",
                                command=self._buka_panduan)
            m_bantu.add_command(label="Tentang", command=self._tentang)
            menubar.add_cascade(label="Bantuan", menu=m_bantu)
            self.root.config(menu=menubar)

            # ----- Statusbar paling bawah (dipack dulu supaya selalu
            #       tampak) - hanya mode mandiri; v5.0 pakai statusbar
            #       bersama dari ShellApp -----
            status = tk.Frame(self.root, bg=C_BG, bd=1, relief="sunken")
            status.pack(side="bottom", fill="x")
            self.lbl_status = tk.Label(status, anchor="w", bg=C_BG,
                                       fg=C_GREEN, font=F_S,
                                       text="Siap - login manual dulu "
                                       "di situs (Versi lama > Rilis "
                                       "karya), lalu tekan F6")
            self.lbl_status.pack(side="left", fill="x", expand=True,
                                 padx=6, pady=3)
            tk.Label(status, anchor="e", bg=C_BG, fg=C_MUTED, font=F_XS,
                     text="v{}  |  F6 = Mulai   F7/ESC = Berhenti".format(
                         APP_VERSION)).pack(side="right", padx=6)

        # ----- v6.6: TATA LETAK 2 KOLOM -----
        #  kiri  = kolom pengaturan BISA DIGULIR: kartu VIDEO &
        #          CAPTION lalu kartu WAKTU & UNGGAH
        #  kanan = area kerja: toolbar + tabel langkah + PROPERTI
        kiri = KolomGulir(self.root, lebar=LEBAR_KIRI)
        kiri.pack(side="left", fill="y", padx=(8, 4), pady=(4, 8))
        # v7.6: strip SEMBUNYI/TAMPILKAN kolom kartu (sama dengan
        # tab Studio) - kolom kiri bisa dilipat ke kiri/kanan
        self.strip_sembunyi = StripSembunyiKiri(self.root, kiri)
        self.strip_sembunyi.pack(side="left", fill="y")
        kanan = tk.Frame(self.root, bg=C_BG)
        kanan.pack(side="left", fill="both", expand=True)
        self.kolom_kiri = kiri
        self.area_kanan = kanan

        # ----- Kartu WAKTU & UNGGAH (kolom kiri, di bawah kartu
        #       VIDEO & CAPTION) -----
        kartu_w = KartuBulat(kiri.badan, judul="WAKTU & UNGGAH (detik)",
                             padding=(10, 6, 10, 8))
        kartu_w.pack(side="top", fill="x", pady=(0, 6))
        self.kartu_waktu = kartu_w
        w = kartu_w.badan
        # v6.6: 4 kotak waktu tersusun rapi 2x2
        bts_w1 = tk.Frame(w, bg=C_BG)
        bts_w1.pack(fill="x", pady=(2, 1))
        bts_w2 = tk.Frame(w, bg=C_BG)
        bts_w2.pack(fill="x", pady=(1, 2))
        for baris_w, kunci, label in [
            (bts_w1, "mundur", "MUNDUR SEBELUM MULAI"),
            (bts_w1, "jeda_dialog", "JEDA BUKA DIALOG/EDITOR"),
            (bts_w2, "jeda_langkah", "JEDA ANTAR LANGKAH"),
            (bts_w2, "tunggu", "TUNGGU UPLOAD / VIDEO"),
        ]:
            cell = tk.Frame(baris_w, bg=C_BG)
            cell.pack(side="left", fill="x", expand=True, padx=(0, 8))
            tk.Label(cell, text=label, bg=C_BG, fg=C_MUTED,
                     font=F_XS, anchor="w").pack(anchor="w")
            tk.Entry(cell, textvariable=self.vars[kunci], width=6,
                     bg=C_PANEL, fg=C_TEXT, relief="solid", bd=1,
                     font=F_N, justify="center",
                     highlightthickness=0).pack(anchor="w", ipady=3)
        # v6.7: box ULANGI SEMUA (PUTARAN) - cukup isi angka berapa
        # kali seluruh proses mau diulang dari langkah pertama
        bts_w3 = tk.Frame(w, bg=C_BG)
        bts_w3.pack(fill="x", pady=(1, 2))
        cell_p = tk.Frame(bts_w3, bg=C_BG)
        cell_p.pack(side="left", fill="x", expand=True, padx=(0, 8))
        tk.Label(cell_p, text="ULANGI SEMUA (PUTARAN)", bg=C_BG,
                 fg=C_MUTED, font=F_XS, anchor="w").pack(anchor="w")
        tk.Entry(cell_p, textvariable=self.vars["putaran"], width=6,
                 bg=C_PANEL, fg=C_TEXT, relief="solid", bd=1,
                 font=F_N, justify="center",
                 highlightthickness=0).pack(anchor="w", ipady=3)
        tk.Button(w, text="TERAPKAN JEDA ANTAR LANGKAH\nKE SEMUA "
                          "LANGKAH",
                  command=self._terapkan_jeda_semua, bg=C_BLUE_L,
                  fg=C_BLUE_D, font=F_XS, relief="raised", bd=1,
                  cursor="hand2",
                  activebackground=C_SELROW).pack(fill="x", pady=(0, 3))
        tk.Checkbutton(w, text="Lewati video yang sudah pernah "
                               "terupload (riwayat otomatis)",
                       variable=self.vars["skip_uploaded"],
                       bg=C_BG, fg=C_TEXT, font=F_XS, anchor="w",
                       wraplength=352, justify="left",
                       command=self._update_count).pack(fill="x")
        tk.Checkbutton(w, text="Lewati langkah JADWAL (A-E) - langsung "
                               "ke 'Tambah video'",
                       variable=self.vars["skip_jadwal"],
                       bg=C_BG, fg=C_TEXT, font=F_XS, anchor="w",
                       wraplength=352, justify="left").pack(fill="x")
        tk.Label(w, text="MUNDUR = persiapan sebelum mulai (dipakai "
                         "juga sebagai jeda antar putaran).  JEDA BUKA "
                         "DIALOG/EDITOR = menunggu dialog / editor "
                         "terbuka.  JEDA ANTAR LANGKAH = nilai awal "
                         "kolom JEDA di tabel.  TUNGGU UPLOAD PER VIDEO "
                         "dikali jumlah video.  ULANGI SEMUA = setelah "
                         "langkah terakhir selesai, SEMUA proses dimulai "
                         "lagi dari langkah pertama (isi 1 / kosong = "
                         "sekali jalan seperti biasa).",
                 bg=C_BG, fg=C_MUTED, font=F_XS, anchor="w",
                 justify="left", wraplength=352).pack(fill="x",
                                                      pady=(0, 4))

        # ----- Toolbar (area kanan atas) -----
        tb = KartuBulat(kanan, radius=14, padding=(10, 7, 10, 8))
        tb.pack(side="top", fill="x", padx=6, pady=(6, 0))
        tb_r1 = tk.Frame(tb.badan, bg=C_BG)
        tb_r1.pack(side="top", fill="x")
        tb_r2 = tk.Frame(tb.badan, bg=C_BG)
        tb_r2.pack(side="top", fill="x")
        tb_r3 = tk.Frame(tb.badan, bg=C_BG)
        tb_r3.pack(side="top", fill="x")
        # v7.6.1: simpan rujukan baris utk selftest (maks 5 tombol)
        self.tb_rows = (tb_r1, tb_r2, tb_r3)
        self.btn_start = self._tb_btn(tb_r1, "JALANKAN  (F6)",
                                      self._start, bg=C_BLUE,
                                      fg="white", aktif=C_BLUE_D)
        self.btn_stop = self._tb_btn(tb_r1, "BERHENTI  (F7)", self._stop,
                                     bg=C_RED, fg="white",
                                     aktif=C_RED_D)
        self.btn_stop.config(state="disabled", disabledforeground="#FECACA")
        # v5.6: REKAM AKSI kini juga ada di tab ALUR CUTMOTIONS
        self.btn_rekam = self._tb_btn(tb_r1, "● REKAM AKSI",
                                      self._rekam_mulai,
                                      bg="#DC2626", fg="white",
                                      aktif="#EF4444")
        self._tb_pemisah(tb_r1)
        # v5.5: SEMUA menu STUDIO MAKRO bisa dimasukkan ke alur A-J
        m_tambah = tk.Menu(self.root, tearoff=0)
        menu_gelap(m_tambah)
        self._isi_menu_tambah(m_tambah)
        self.mb_tambah = TombolMenu(tb_r1, "+ TAMBAH LANGKAH \u25be",
                                    menu=m_tambah, bg=C_GREEN_D,
                                    fg="white")
        self.mb_tambah.pack(side="left", padx=(2, 2), pady=2)
        # v6.6: baris 2 & 3 - alat bantu (font kecil agar muat di
        # lebar kolom kanan yang lebih sempit)
        self._tb_btn(tb_r2, "TES CARI GAMBAR", self._tes_cari,
                     font=F_XS)
        self._tb_btn(tb_r2, "POTONG GAMBAR REFERENSI", self._potong_gambar,
                     font=F_XS)
        self._tb_pemisah(tb_r2)
        self._tb_btn(tb_r2, "SALIN LANGKAH", self._salin_langkah,
                     font=F_XS)
        self._tb_btn(tb_r2, "TEMPEL LANGKAH", self._tempel_langkah,
                     font=F_XS)
        self._tb_btn(tb_r3, "HAPUS SALINAN", self._hapus_langkah,
                     font=F_XS)
        self._tb_pemisah(tb_r3)
        self._tb_btn(tb_r3, "SIMPAN PROFIL", self._simpan_profil,
                     font=F_XS)
        self._tb_btn(tb_r3, "BUKA PROFIL", self._buka_profil,
                     font=F_XS)

        # ----- Kartu VIDEO & CAPTION (kolom kiri, bagian atas) -----
        # v6.1: TANPA PILIH FOLDER - user cukup memilih file
        # videonya langsung (bisa banyak + campur folder); nama
        # masing-masing LANGSUNG TERSIMPAN di daftar di bawah,
        # dipakai PERSIS untuk caption, dan otomatis kosong lagi
        # setelah alur selesai.
        kartu_v = KartuBulat(kiri.badan, judul="VIDEO & CAPTION",
                             padding=(10, 6, 10, 8))
        # before=kartu_w: VIDEO & CAPTION tampil di ATAS kartu WAKTU
        kartu_v.pack(side="top", fill="x", before=kartu_w)
        self.kartu_video = kartu_v
        v = kartu_v.badan
        tk.Label(v, text="VIDEO TERPILIH", bg=C_BG, fg=C_MUTED,
                 font=F_XS, anchor="w").pack(fill="x", pady=(2, 0))
        self.lbl_video_status = tk.Label(
            v, text="Belum ada video - klik PILIH VIDEO...",
            bg=C_BG, fg=C_ORANGE, font=F_XS, anchor="w",
            wraplength=352, justify="left")
        self.lbl_video_status.pack(fill="x", pady=(0, 3))
        # v6.6: tombol video tersusun rapi 2x2 (pas kolom sempit)
        rv1 = tk.Frame(v, bg=C_BG)
        rv1.pack(fill="x")
        tk.Button(rv1, text="PILIH VIDEO...", command=self._pilih_video,
                  bg=C_BLUE, fg="white", font=F_XS, relief="raised",
                  bd=1, cursor="hand2",
                  activebackground=C_BLUE_D).pack(side="left", padx=(0, 4),
                                                  ipadx=4, ipady=2)
        tk.Button(rv1, text="TAMBAH VIDEO...", command=self._tambah_video,
                  bg=C_BLUE_L, fg=C_BLUE_D, font=F_XS, relief="raised",
                  bd=1, cursor="hand2",
                  activebackground=C_SELROW).pack(side="left", ipadx=4,
                                                  ipady=2)
        rv2 = tk.Frame(v, bg=C_BG)
        rv2.pack(fill="x", pady=(3, 3))
        tk.Button(rv2, text="HAPUS TERPILIH",
                  command=self._hapus_video_pilihan,
                  bg=C_PANEL2, fg=C_TEXT, font=F_XS, relief="raised",
                  bd=1, cursor="hand2",
                  activebackground=C_SELROW).pack(side="left", padx=(0, 4),
                                                  ipadx=4, ipady=2)
        tk.Button(rv2, text="KOSONGKAN", command=self._kosongkan_video,
                  bg=C_PANEL2, fg=C_TEXT, font=F_XS, relief="raised",
                  bd=1, cursor="hand2",
                  activebackground=C_SELROW).pack(side="left", ipadx=4,
                                                  ipady=2)
        # ---- daftar nama video yang tersimpan (bisa dipilih utk
        #      dihapus per item lewat HAPUS TERPILIH) ----
        f_daftar = tk.Frame(v, bg=C_BG)
        f_daftar.pack(fill="x", pady=(0, 3))
        self.lb_video = tk.Listbox(
            f_daftar, bg=C_PANEL, fg=C_TEXT, font=F_MONO,
            relief="solid", bd=1, height=20, exportselection=False,
            selectmode="extended", activestyle="none")
        self.lb_video.pack(side="left", fill="both", expand=True)
        vsb_v = ttk.Scrollbar(f_daftar, orient="vertical",
                              command=self.lb_video.yview)
        self.lb_video.configure(yscrollcommand=vsb_v.set)
        vsb_v.pack(side="left", fill="y")
        r2 = tk.Frame(v, bg=C_BG)
        r2.pack(fill="x", pady=(0, 2))
        tk.Label(r2, text="JUMLAH VIDEO (maks {}):".format(MAX_BATCH),
                 bg=C_BG, fg=C_MUTED, font=F_XS).pack(side="left")
        tk.Entry(r2, textvariable=self.vars["jumlah"], width=5,
                 bg=C_PANEL, fg=C_TEXT, relief="solid", bd=1, font=F_N,
                 justify="center",
                 highlightthickness=0).pack(side="left", padx=(4, 0),
                                            ipady=3)
        self.lbl_count = tk.Label(r2, text="-", bg=C_BG, fg=C_BLUE,
                                  font=F_XS, anchor="e",
                                  wraplength=130, justify="right")
        self.lbl_count.pack(side="right")
        rc = tk.Frame(v, bg=C_BG)
        rc.pack(fill="x", pady=(0, 2))
        tk.Label(rc, text="CAPTION DASAR:", bg=C_BG, fg=C_MUTED,
                 font=F_XS).pack(side="left")
        tk.Entry(rc, textvariable=self.vars["caption"], width=24,
                 bg=C_PANEL, fg=C_TEXT, relief="solid", bd=1, font=F_N,
                 highlightthickness=0).pack(side="left", padx=(4, 0),
                                            ipady=3)
        # v7.3: URUTAN CAPTION - bisa dibalik: judul video dulu,
        # spasi, minus, spasi, lalu caption (contoh: melati - #dangdut)
        ru = tk.Frame(v, bg=C_BG)
        ru.pack(fill="x", pady=(0, 2))
        tk.Label(ru, text="URUTAN CAPTION:", bg=C_BG, fg=C_MUTED,
                 font=F_XS).pack(side="left")
        om_u = tk.OptionMenu(ru, self.vars["urutan_caption"],
                             *CAPTION_URUTAN_OPSI)
        om_u.configure(bg=C_PANEL2, fg=C_TEXT, font=F_XS,
                       activebackground=C_SELROW, relief="raised", bd=1,
                       highlightthickness=0)
        om_u.pack(side="left", padx=(4, 0))
        tk.Label(
            v, text="'Caption - Video' = #dangdut - melati (cara lama) "
                    "| 'Video - Caption' = melati - #dangdut (judul di "
                    "depan). Nama video diambil dari daftar/OCR nama "
                    "di layar.",
            bg=C_BG, fg=C_MUTED, font=F_XS, anchor="w",
            justify="left", wraplength=352).pack(fill="x", pady=(0, 2))
        self.lbl_preview = tk.Label(v, text="-", bg=C_BG, fg=C_GREEN,
                                    font=F_MONO, anchor="w",
                                    wraplength=352, justify="left")
        self.lbl_preview.pack(fill="x", pady=(0, 2))
        # v6.0: KETIK NAMA FILE - video yang diupload PASTI sama
        # dengan nama yang dipakai di caption
        tk.Checkbutton(
            v, text="KETIK NAMA FILE di dialog pilih file - nama "
                    "video yang diupload PASTI sama dengan caption "
                    "(disarankan)",
            variable=self.vars["ketik_nama"], bg=C_BG, fg=C_TEXT,
            font=F_XS, anchor="w", wraplength=352,
            justify="left").pack(fill="x")
        tk.Label(
            v, text="Aktif: nama-nama video TERPILIH diketik di kotak "
                    "'Nama file' dialog - video yang masuk PERSIS "
                    "daftar caption; dialog boleh terbuka di folder "
                    "mana pun (Langkah H tidak dipakai).",
            bg=C_BG, fg=C_MUTED, font=F_XS, anchor="w",
            justify="left", wraplength=352).pack(fill="x")
        # v8.0: KLIK + OCR - nama video terselek di dialog dibaca
        # otomatis dan masuk antrean kartu VIDEO & CAPTION
        tk.Checkbutton(
            v, text="KLIK + OCR - nama video terselek di dialog "
                    "dibaca otomatis (kotak 'File name' / OCR baris "
                    "biru) lalu masuk antrean kartu & caption "
                    "(disarankan)",
            variable=self.vars["klik_ocr"], bg=C_BG, fg=C_TEXT,
            font=F_XS, anchor="w", wraplength=352,
            justify="left").pack(fill="x")
        tk.Label(
            v, text="Aktif: klik video pertama + SHIFT+panah bawah "
                    "tetap dijalankan, nama yang terselek DIBACA dan "
                    "dipakai caption sesuai urutan pilihan - kartu "
                    "boleh kosong. Dialog sebaiknya tampilan "
                    "List/Details.",
            bg=C_BG, fg=C_MUTED, font=F_XS, anchor="w",
            justify="left", wraplength=352).pack(fill="x")
        # v6.3: BACA NAMA VIDEO DI LAYAR (OCR) - anti salah urutan
        # di fase caption bila urutan video di situs beda dari daftar
        tk.Checkbutton(
            v, text="BACA NAMA VIDEO DI LAYAR (OCR) - caption "
                    "mengikuti nama yang TERBACA di layar tiap "
                    "baris (urutan upload tidak berpengaruh)",
            variable=self.vars["baca_ocr"], bg=C_BG, fg=C_TEXT,
            font=F_XS, anchor="w", wraplength=352,
            justify="left").pack(fill="x")
        ro1 = tk.Frame(v, bg=C_BG)
        ro1.pack(fill="x", pady=(2, 0))
        tk.Label(ro1, text="AREA NAMA BARIS 1:", bg=C_BG, fg=C_MUTED,
                 font=F_XS).pack(side="left")
        tk.Entry(ro1, textvariable=self.vars["ocr_area_txt"], width=16,
                 bg=C_PANEL, fg=C_TEXT, relief="solid", bd=1, font=F_N,
                 highlightthickness=0, state="readonly",
                 readonlybackground=C_PANEL).pack(side="left", padx=(4, 0),
                                                  ipady=2)
        ro2 = tk.Frame(v, bg=C_BG)
        ro2.pack(fill="x", pady=(3, 0))
        tk.Button(ro2, text="PILIH AREA NAMA...",
                  command=self._pilih_area_ocr, bg=C_BLUE, fg="white",
                  font=F_XS, relief="raised", bd=1, cursor="hand2",
                  activebackground=C_BLUE_D).pack(side="left", padx=(0, 3),
                                                  ipadx=3, ipady=2)
        tk.Button(ro2, text="KOSONGKAN",
                  command=self._kosongkan_area_ocr, bg=C_PANEL2,
                  fg=C_TEXT, font=F_XS, relief="raised", bd=1,
                  cursor="hand2",
                  activebackground=C_SELROW).pack(side="left", padx=(0, 3),
                                                  ipadx=3, ipady=2)
        tk.Button(ro2, text="TES BACA NAMA", command=self._tes_baca_ocr,
                  bg=C_PANEL2, fg=C_TEXT, font=F_XS, relief="raised",
                  bd=1, cursor="hand2",
                  activebackground=C_SELROW).pack(side="left", ipadx=3,
                                                  ipady=2)
        tk.Label(
            v, text="v6.3 - caption TIDAK SAMA dengan videonya (mis. "
                    "baris (22) malah dapat caption (1))? Centang ini: "
                    "sebelum mengetik caption tiap baris, aplikasi "
                    "MEMBACA tulisan nama videonya di layar (AI/OCR) "
                    "lalu mengetik caption dari nama itu; kotak area "
                    "otomatis bergeser turun mengikuti baris. Butuh "
                    "mesin OCR (sekali saja): pip install "
                    "rapidocr-onnxruntime - tanpa itu alur tetap jalan "
                    "cara biasa. AREA dipilih dengan menyeret kotak di "
                    "atas TULISAN NAMA video baris teratas di situs.",
            bg=C_BG, fg=C_ORANGE, font=F_XS, anchor="w",
            justify="left", wraplength=352).pack(fill="x", pady=(2, 4))

        # ----- Area tengah: tabel langkah + panel properti -----
        paned = tk.PanedWindow(kanan, orient="vertical", sashwidth=5,
                               bg=C_LINE, bd=0)
        paned.pack(side="top", fill="both", expand=True, padx=6, pady=4)

        # ---- tabel langkah makro (v5.7: kartu membulat + MULTI-
        #      PILIH: Ctrl+Klik / Shift+Klik / Ctrl+A) ----
        f_tb = KartuBulat(
            paned,
            judul="LANGKAH MAKRO - klik pilih 1; tahan CTRL/SHIFT "
                  "pilih banyak; Ctrl+C salin; Del hapus",
            padding=(8, 5, 8, 6))
        paned.add(f_tb, minsize=300, height=380, stretch="always")
        gaya = ttk.Style()
        try:
            gaya.theme_use("clam")
        except Exception:
            pass
        gaya.configure("Makro.Treeview", rowheight=26,
                       background=C_PANEL, fieldbackground=C_PANEL,
                       foreground=C_TEXT, font=F_N, borderwidth=0)
        gaya.configure("Makro.Treeview.Heading", font=F_H,
                       background=C_PANEL2, foreground=C_TEXT,
                       relief="flat")
        gaya.map("Makro.Treeview",
                 background=[("selected", C_BLUE)],
                 foreground=[("selected", "white")])
        kolom = ("no", "nama", "detail", "jeda", "ulang")
        self.tree = ttk.Treeview(f_tb.badan, columns=kolom,
                                 show="headings",
                                 style="Makro.Treeview",
                                 selectmode="extended")
        for k, t, w_, a in [
            ("no", "#", 38, "center"),
            ("nama", "LANGKAH", 180, "w"),
            ("detail", "DETAIL / KOORDINAT", 240, "w"),
            ("jeda", "JEDA", 50, "center"),
            ("ulang", "ULANGI", 140, "w"),
        ]:
            self.tree.heading(k, text=t)
            self.tree.column(k, width=w_, anchor=a, stretch=(k == "detail"))
        # v7.2: kolom DETAIL tidak boleh menyempit di bawah 240 -
        # di jendela sempit tabel jadi lebih lebar dari kartunya
        # sehingga scrollbar HORIZONTAL (geser kiri/kanan) aktif
        self.tree.column("detail", minwidth=240)
        vsb = ttk.Scrollbar(f_tb.badan, orient="vertical",
                            command=self.tree.yview)
        self.tree.configure(yscrollcommand=vsb.set)
        # v6.9: tombol GULIR CEPAT (klik & tahan) + lompat LANGKAH 1
        # / TERAKHIR - dipack SEBELUM tabel agar slot bawah kartunya
        # pasti (tabel + scrollbar mengisi ruang di atas strip ini)
        self.strip_gulir = buat_strip_gulir(f_tb.badan, self.tree)
        self.tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="left", fill="y")
        # v7.2: scrollbar HORIZONTAL gaya obrolan (spt tab Studio) -
        # muncul saat kolom lebih lebar dari kartu, hilang saat muat
        hsb = ttk.Scrollbar(f_tb.badan, orient="horizontal",
                            command=self.tree.xview)
        self._hsb_tb = hsb
        self._hsb_tb_tampil = False
        self.tree.configure(xscrollcommand=self._sinkron_hsb_tb)
        self.tree.tag_configure("genap", background=C_STRIPE)
        self.tree.tag_configure("ganjil", background=C_PANEL)
        self.tree.tag_configure("salinan", foreground=C_BLUE)
        self.tree.tag_configure("studio", foreground=C_UNGU)
        self.tree.bind("<<TreeviewSelect>>", self._on_pilih_baris)
        # v7.3: Ctrl+C/V di tabel kini "break" - diproses di sini SAJA
        # (di luar tabel otomatis oleh penangan global ShellApp,
        # jadi tidak pernah dobel tempel)
        self.tree.bind("<Control-c>",
                       lambda _e: (self._salin_langkah(), "break")[1])
        self.tree.bind("<Control-v>",
                       lambda _e: (self._tempel_langkah(), "break")[1])
        self.tree.bind("<Delete>", lambda _e: self._hapus_langkah())
        self.tree.bind("<Control-a>", self._pilih_semua)
        self.tree.bind("<Button-3>", self._menu_klik_kanan)

        # ---- panel properti (kartu membulat) ----
        self.f_prop = KartuBulat(paned, judul="PROPERTI LANGKAH",
                                 padding=(8, 5, 8, 6))
        paned.add(self.f_prop, minsize=230, height=280, stretch="always")
        # v7.0: isi panel properti BISA DIGULIR - kalau form lebih
        # tinggi dari kartunya, scrollbar kecil otomatis muncul di
        # sisi kanan (seperti bilah gulir aplikasi obrolan)
        self.panel_prop = PanelGulir(self.f_prop.badan)
        self.panel_prop.pack(fill="both", expand=True)
        self.prop_body = tk.Frame(self.panel_prop.badan, bg=C_BG)
        self.prop_body.pack(fill="both", expand=True)

    # ---------- pembantu tampilan ----------
    def _tb_btn(self, parent, teks, cmd, bg=None, fg=None, aktif=None,
                font=None):
        # v5.7: tombol kapsul membulat menggantikan tk.Button datar
        b = TombolKapsul(parent, teks=teks, perintah=cmd,
                         bg=bg or C_PANEL2, fg=fg or C_TEXT, font=font)
        b.pack(side="left", padx=3, pady=2)
        return b

    def _pilih_semua(self, _ev=None):
        """v5.7: Ctrl+A - pilih semua baris di tabel."""
        semua = self.tree.get_children()
        if semua:
            self.tree.selection_set(semua)
        return "break"

    def _tb_pemisah(self, parent):
        tk.Frame(parent, bg=C_LINE, width=2).pack(side="left", fill="y",
                                                  padx=4, pady=4)

    def _sinkron_hsb_tb(self, awal, akhir):
        """v7.2: scrollbar HORIZONTAL tabel gaya obrolan - muncul
        saat kolom lebih lebar dari kartunya (geser ke kiri/kanan),
        hilang sendiri saat semua kolom muat."""
        hsb = self._hsb_tb
        try:
            hsb.set(awal, akhir)
            muat = (float(akhir) - float(awal)) >= 0.999
        except Exception:
            return
        if muat and self._hsb_tb_tampil:
            hsb.pack_forget()
            self._hsb_tb_tampil = False
        elif not muat and not self._hsb_tb_tampil:
            try:
                if self.tree.winfo_manager() == "pack":
                    hsb.pack(side="bottom", fill="x",
                             before=self.tree)
                    self._hsb_tb_tampil = True
            except Exception:
                pass

    def _baris_prop(self, label, lebar_label=30):
        """Satu baris kontrol di panel properti."""
        row = tk.Frame(self.prop_body, bg=C_BG)
        row.pack(fill="x", pady=1)
        tk.Label(row, text=label, bg=C_BG, fg=C_MUTED, font=F_XS,
                 width=lebar_label, anchor="e").pack(side="left",
                                                     padx=(0, 6))
        return row

    def _ent_prop(self, row, var, lebar=8, tengah=True):
        e = tk.Entry(row, textvariable=var, width=lebar, bg=C_PANEL,
                     fg=C_TEXT, relief="solid", bd=1, font=F_N,
                     justify="center" if tengah else "left",
                     highlightthickness=0)
        e.pack(side="left", ipady=3)
        return e

    def _btn_prop(self, row, teks, cmd, bg=C_BLUE_L, fg=C_BLUE_D):
        b = tk.Button(row, text=teks, command=cmd, bg=bg, fg=fg,
                      font=F_XS, relief="raised", bd=1, cursor="hand2",
                      activebackground=C_SELROW, activeforeground=fg)
        b.pack(side="left", padx=(6, 0), ipadx=6, ipady=2)
        return b

    # ================== TABEL LANGKAH ==================
    def _detail_slot(self, kunci):
        pos = self.posisi.get(kunci)
        pos_t = "({},{})".format(pos[0], pos[1]) if pos else "belum diatur"
        V = self.vars
        if kunci == "pos_pilih_neg":
            cfg = self.gambar_langkah.get(kunci) or {}
            if cfg.get("aktif"):
                g = os.path.basename(cfg.get("path")) \
                    if cfg.get("path") else "(gambar belum dipilih)"
                aksi_t = ("pindah saja"
                          if cfg.get("aksi") == "Pindah saja"
                          else "klik gambar")
                return "{} | gambar: {} | {} | radius {} px | mirip {}".format(
                    pos_t, g, aksi_t,
                    cfg.get("radius") or V["radius"].get(),
                    cfg.get("mirip") or V["kemiripan"].get())
            return pos_t + " | klik biasa"
        if kunci == "pos_tanggal":
            return "{} | ketik: {}".format(pos_t, V["tanggal"].get())
        if kunci == "pos_bebas1":
            return "{} | {} klik + {} scroll {}".format(
                pos_t, V["klik_bebas1"].get(), V["scroll_bebas1"].get(),
                V["arah_scroll"].get())
        if kunci == "pos_video":
            return "{} | Shift+turun otomatis".format(pos_t)
        if kunci == "pos_bebas2":
            return "{} | {} klik".format(pos_t, V["klik_bebas2"].get())
        if kunci == "pos_konfirmasi":
            return "{} | jarak antar baris {} px".format(
                pos_t, V["jarak_baris"].get())
        if kunci == "pos_submit":
            return "{} | {} klik".format(pos_t, V["klik_submit"].get())
        return pos_t

    def _ulang_slot(self, kunci):
        V = self.vars
        if kunci == "pos_pilih_neg":
            cfg = self.gambar_langkah.get(kunci) or {}
            return "cari gambar" if cfg.get("aktif") else "1 klik"
        if kunci == "pos_tanggal":
            return "klik + ketik"
        if kunci == "pos_bebas1":
            return "{} klik + {}x scroll".format(V["klik_bebas1"].get(),
                                                 V["scroll_bebas1"].get())
        if kunci == "pos_video":
            return "Shift+turun (batch)"
        if kunci == "pos_bebas2":
            return "{} klik".format(V["klik_bebas2"].get())
        if kunci == "pos_konfirmasi":
            return "per video (jarak {} px)".format(V["jarak_baris"].get())
        if kunci == "pos_submit":
            return "{} klik".format(V["klik_submit"].get())
        return "1 klik"

    # ---------- v4.2: salinan langkah (copy-paste) ----------
    def _iid_ekstra(self, uid):
        """Ambil dict salinan berdasar uid (atau None)."""
        if not uid:
            return None
        for e in self.langkah_extra:
            if e.get("uid") == uid:
                return e
        return None

    def _uid_ekstra_baru(self):
        """v5.8: uid unik 'x{n}' anti-bentrok untuk langkah tambahan.

        Dulu nomor lanjut dari _extra_counter yang saat memuat profil
        diisi JUMLAH langkah. Setelah menghapus langkah (apalagi hapus
        massal v5.7) lalu aplikasi dibuka ulang, nomor bisa MENABRAK
        uid lama - langkah baru (mis. CARI GAMBAR ke-3) tidak muncul
        di tabel seakan-akan 'hanya bisa ditambah 2x'. Kini nomor yang
        sudah dipakai selalu dilewati, jadi CARI GAMBAR bisa
        ditambahkan BERAPAPUN kalinya.
        """
        while True:
            self._extra_counter += 1
            uid = "x{}".format(self._extra_counter)
            if not self._iid_ekstra(uid):
                return uid

    def _params_dari_global(self, sumber):
        """Nilai awal parameter salinan diambil dari setelan global."""
        V = self.vars
        if sumber == "pos_tanggal":
            return {"teks": V["tanggal"].get()}
        if sumber == "pos_bebas1":
            return {"klik": V["klik_bebas1"].get(),
                    "scroll": V["scroll_bebas1"].get()}
        if sumber == "pos_bebas2":
            return {"klik": V["klik_bebas2"].get()}
        if sumber == "pos_submit":
            return {"klik": V["klik_submit"].get()}
        return {}

    def _urutan_lengkap(self):
        """Semua iid baris tabel (bawaan A-J + salinan) urut tampil."""
        anak = {}
        for e in self.langkah_extra:
            anak.setdefault(e.get("setelah"), []).append(e["uid"])
        hasil = []

        def emit(anchor):
            for uid in anak.get(anchor, ()):  # kedalaman dulu
                if uid not in hasil:        # anti siklus
                    hasil.append(uid)
                    emit(uid)

        for k in POS_KUNCI:
            # v5.9: slot yang DIHAPUS (slot_mati) tak tampil, tetapi
            # langkah tambahan yang menempel padanya tetap tampil &
            # tetap dijalankan di posisinya
            if k not in self.slot_mati:
                hasil.append(k)
            emit(k)
        # salinan yang tak tersambung ke urutan (file profil rusak)
        # tetap ditampilkan supaya tidak hilang
        for e in self.langkah_extra:
            if e["uid"] not in hasil:
                hasil.append(e["uid"])
        return hasil

    def _detail_ekstra(self, e):
        # v5.5: langkah gaya Studio tampil dengan format Studio
        if str(e.get("jenis") or "") in JENIS_STUDIO:
            return "S | " + studio_detail_teks(e)
        pos = e.get("posisi")
        pos_t = "({},{})".format(pos[0], pos[1]) if pos else "belum diatur"
        teks = "SALINAN | " + pos_t
        g = e.get("gambar") or {}
        if g.get("aktif"):
            teks += " | gambar: {}".format(
                os.path.basename(g.get("path") or "(kosong)"))
            if g.get("aksi") == "Pindah saja":
                teks += " (pindah saja)"
        p = e.get("params") or {}
        sumber = e.get("sumber")
        if sumber == "pos_tanggal":
            teks += " | ketik: {}".format(p.get("teks")
                                          or self.vars["tanggal"].get())
        elif sumber == "pos_bebas1":
            teks += " | {} klik + {} scroll {}".format(
                p.get("klik", "1"), p.get("scroll", "0"),
                self.vars["arah_scroll"].get())
        elif sumber in ("pos_bebas2", "pos_submit"):
            teks += " | {} klik".format(p.get("klik", "1"))
        elif sumber == "pos_video":
            teks += " | Shift+turun otomatis"
        return teks

    def _ulang_ekstra(self, e):
        if str(e.get("jenis") or "") in JENIS_STUDIO:
            return studio_ulang_teks(e)
        g = e.get("gambar") or {}
        sumber = e.get("sumber")
        if sumber == "pos_tanggal":
            return "klik + ketik"
        if sumber == "pos_bebas1":
            p = e.get("params") or {}
            return "{} klik + {}x scroll".format(p.get("klik", "1"),
                                                 p.get("scroll", "0"))
        if sumber == "pos_video":
            return "Shift+turun (batch)"
        if sumber in ("pos_bebas2", "pos_submit"):
            return "{} klik".format((e.get("params") or {}).get("klik",
                                                                 "1"))
        return "cari gambar" if g.get("aktif") else "1 klik"

    def _refresh_tabel(self):
        if not hasattr(self, "tree"):
            return
        anak = self.tree.get_children()
        if anak:
            self.tree.delete(*anak)
        for i, iid in enumerate(self._urutan_lengkap()):
            if iid in POS_KUNCI:
                kode = SLOT_KODE.get(iid, iid)
                label = LABEL_POSISI[iid]
                detail = self._detail_slot(iid)
                ulang = self._ulang_slot(iid)
                jeda_t = "{:.1f}s".format(self.jeda_per.get(iid, 1.0))
                tag = "genap" if i % 2 == 0 else "ganjil"
            else:
                e = self._iid_ekstra(iid)
                if not e:
                    continue
                if str(e.get("jenis") or "") in JENIS_STUDIO:
                    kode = "S"      # v5.5: langkah gaya Studio
                    tag = "studio"
                else:
                    kode = "+"
                    tag = "salinan"
                label = str(e.get("label") or iid)
                detail = self._detail_ekstra(e)
                ulang = self._ulang_ekstra(e)
                jeda_t = "{:.1f}s".format(float(e.get("jeda", 1.0)))
            self.tree.insert("", "end", iid=iid, tags=(tag,), values=(
                kode, label, detail, jeda_t, ulang))
        if self.sel and self.tree.exists(self.sel):
            try:
                # v6.5: pulihkan seleksi SECARA SENYAP - bila dipulihkan
                # biasa, event <<TreeviewSelect>> memicu _render_properti
                # yang MENGHANCURKAN panel properti di tengah user
                # mengetik -> fokus box hilang setelah 1 huruf (bug UX:
                # "ketik 1 huruf langsung keluar")
                if tuple(self.tree.selection()) != (self.sel,):
                    self._senyap_pilih = True
                    try:
                        self.tree.selection_set(self.sel)
                        self.tree.see(self.sel)
                    finally:
                        self._senyap_pilih = False
                else:
                    self.tree.see(self.sel)
            except Exception:
                pass

    def _on_pilih_baris(self, _ev=None):
        # v6.5: event <<TreeviewSelect>> buatan _refresh_tabel
        # (pemulihan seleksi setelah tabel diisi ulang) datang SECARA
        # ASINKRON dari antrean event - tepat saat user sedang
        # mengetik. Bila seleksinya SAMA dengan saat panel terakhir
        # dirender, jangan render ulang: render ulang menghancurkan
        # box properti dan fokus ketikannya hilang setelah 1 huruf.
        if getattr(self, "_senyap_pilih", False):
            return
        sel = self.tree.selection()
        if not sel:
            return
        if tuple(sel) == getattr(self, "_render_sel", None):
            return
        self.sel = sel[0]
        self._render_properti()

    # ================== PANEL PROPERTI ==================
    def _render_properti(self):
        self._loading_prop = True
        try:
            self.panel_prop.ke_atas()  # v7.0: mulai selalu dari atas
        except Exception:
            pass
        try:
            self._render_sel = tuple(self.tree.selection())  # v6.5
        except Exception:
            pass
        for wdg in self.prop_body.winfo_children():
            wdg.destroy()
        try:
            self.panel_prop.mulai_isi()  # v7.0: reset tinggi konten
        except Exception:
            pass
        # v5.7: BANYAK baris terpilih -> panel aksi massal
        pilihan = self.tree.selection()
        if len(pilihan) > 1:
            render_properti_multi(
                self, pilihan,
                "\n  -  (langkah bawaan A-J tidak bisa dihapus)\n")
            return
        iid = self.sel
        ek = None
        if iid not in POS_KUNCI:
            ek = self._iid_ekstra(iid) if iid else None
            if not ek:
                self._loading_prop = False
                return
        V = self.vars
        if ek and str(ek.get("jenis") or "") in JENIS_STUDIO:
            self._render_prop_studio(ek, iid)
            return
        if ek:
            kunci = ek.get("sumber")
            label = ek.get("label") or iid
            ket = ("SALINAN LANGKAH (titik klik tambahan) - "
                   + JUDUL_POSISI.get(kunci, kunci))
            pos = ek.get("posisi")
            jeda_v = float(ek.get("jeda", 1.0))
            jk_v = float(ek.get("jeda_klik", 0.3))
            cfg_g = ek.get("gambar") or gambar_langkah_default()
        else:
            kunci = iid
            label = LABEL_POSISI[kunci]
            ket = JUDUL_POSISI[kunci]
            pos = self.posisi.get(kunci)
            jeda_v = self.jeda_per.get(kunci, 1.0)
            jk_v = self.jeda_klik_per.get(kunci, 0.3)
            cfg_g = self.gambar_langkah.get(kunci) or gambar_langkah_default()

        kepala = tk.Frame(self.prop_body, bg=C_BG)
        kepala.pack(fill="x", pady=(0, 4))
        tk.Label(kepala, text="{}   -   {}".format(label, ket), bg=C_BG,
                 fg=C_TEXT, font=F_H, anchor="w",
                 wraplength=860, justify="left").pack(fill="x")

        # ---- posisi X / Y + AMBIL + LIHAT ----
        self.pv = {
            "x": tk.StringVar(value=str(pos[0]) if pos else ""),
            "y": tk.StringVar(value=str(pos[1]) if pos else ""),
            "jeda": tk.StringVar(value="{:.1f}".format(jeda_v)),
            "jeda_klik": tk.StringVar(value="{:.2f}".format(jk_v)),
        }
        r = self._baris_prop("POSISI X , Y")
        self._ent_prop(r, self.pv["x"], 6)
        tk.Label(r, text=",", bg=C_BG, fg=C_MUTED,
                 font=F_N).pack(side="left", padx=2)
        self._ent_prop(r, self.pv["y"], 6)
        self._btn_prop(r, "AMBIL (5 dtk)",
                       lambda k=iid: self._ambil_posisi(k))
        self._btn_prop(r, "LIHAT",
                       lambda k=iid: self._lihat_posisi(k), bg=C_BG)
        tk.Label(r, text="bisa juga diketik manual", bg=C_BG, fg=C_MUTED,
                 font=F_XS).pack(side="left", padx=6)

        # ---- jeda per langkah ----
        r = self._baris_prop("JEDA SEBELUM LANGKAH (detik)")
        self._ent_prop(r, self.pv["jeda"], 6)
        tk.Label(r, text="JEDA ANTAR KLIK (detik)", bg=C_BG, fg=C_MUTED,
                 font=F_XS).pack(side="left", padx=(12, 4))
        self._ent_prop(r, self.pv["jeda_klik"], 6)
        tk.Label(r, text="jeda antar klik berulang / panah Shift "
                         "di langkah ini", bg=C_BG, fg=C_MUTED,
                 font=F_XS).pack(side="left", padx=6)

        # ---- kontrol khusus ----
        if ek:
            # salinan: parameter milik sendiri (bukan variabel global)
            for nama_p, label_p, lebar in PARAM_DEF.get(kunci, []):
                r = self._baris_prop(label_p)
                var_p = tk.StringVar(value=str(
                    (ek.get("params") or {}).get(nama_p, "")))
                self.pv["p_" + nama_p] = var_p
                self._ent_prop(r, var_p, lebar)
                if kunci == "pos_tanggal" and nama_p == "teks":
                    tk.Label(r, text="format: 2026-09-10 02:05:01 "
                                     "(detik boleh dilewat)",
                             bg=C_BG, fg=C_MUTED,
                             font=F_XS).pack(side="left", padx=6)
                if kunci == "pos_bebas1" and nama_p == "scroll":
                    tk.Label(r, text="arah scroll mengikuti setelan "
                                     "langkah G",
                             bg=C_BG, fg=C_MUTED,
                             font=F_XS).pack(side="left", padx=6)
            if kunci in ("pos_edit", "pos_judul", "pos_konfirmasi"):
                tk.Label(self.prop_body,
                         text="Salinan langkah caption mengikuti baris "
                              "video: gesernya otomatis pakai JARAK ANTAR "
                              "BARIS milik langkah I3.",
                         bg=C_BG, fg=C_MUTED, font=F_XS, anchor="w",
                         wraplength=860, justify="left").pack(
                             fill="x", pady=(4, 0))
            if kunci == "pos_submit":
                tk.Label(self.prop_body,
                         text="Salinan SUBMIT dijalankan setelah klik "
                              "SUBMIT utama (J).",
                         bg=C_BG, fg=C_MUTED, font=F_XS, anchor="w",
                         wraplength=860, justify="left").pack(
                             fill="x", pady=(4, 0))
        elif kunci == "pos_tanggal":
            r = self._baris_prop("TANGGAL & JAM RILIS")
            self._ent_prop(r, V["tanggal"], 22)
            tk.Label(r, text="format: 2026-09-10 02:05:01 "
                             "(detik boleh dilewat)", bg=C_BG, fg=C_MUTED,
                     font=F_XS).pack(side="left", padx=6)
        elif kunci == "pos_bebas1":
            r = self._baris_prop("JUMLAH KLIK (0-500)")
            self._ent_prop(r, V["klik_bebas1"], 6)
            tk.Label(r, text="JUMLAH SCROLL (0-50)", bg=C_BG, fg=C_MUTED,
                     font=F_XS).pack(side="left", padx=(12, 4))
            self._ent_prop(r, V["scroll_bebas1"], 6)
            tk.Label(r, text="ARAH SCROLL", bg=C_BG, fg=C_MUTED,
                     font=F_XS).pack(side="left", padx=(12, 4))
            tk.OptionMenu(r, V["arah_scroll"], "Turun",
                          "Naik").pack(side="left")
            tk.Label(self.prop_body,
                     text="Alternatif sesuai permintaan: klik bebas "
                          "berulang 1-500x, ATAU 1 klik lalu scroll "
                          "beberapa kali (isi klik=1, scroll=jumlah).",
                     bg=C_BG, fg=C_MUTED, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(
                         fill="x", pady=(4, 0))
        elif kunci == "pos_bebas2":
            r = self._baris_prop("JUMLAH KLIK (0-20)")
            self._ent_prop(r, V["klik_bebas2"], 6)
            tk.Label(r, text="mis. tombol 'Buka' pada dialog file",
                     bg=C_BG, fg=C_MUTED, font=F_XS).pack(side="left",
                                                          padx=6)
        elif kunci == "pos_konfirmasi":
            r = self._baris_prop("JARAK ANTAR BARIS (piksel)")
            self._ent_prop(r, V["jarak_baris"], 6)
            tk.Label(self.prop_body,
                     text="Caption mengalir ke baris berikutnya otomatis: "
                          "5 video = 5x, 20 video = 20x. Bila tombol "
                          "Konfirmasi letaknya sama dengan Edit, kosongkan "
                          "X,Y pada slot ini (otomatis pakai titik Edit).",
                     bg=C_BG, fg=C_MUTED, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(
                         fill="x", pady=(4, 0))
        elif kunci == "pos_submit":
            r = self._baris_prop("JUMLAH KLIK (1-10)")
            self._ent_prop(r, V["klik_submit"], 6)
            tk.Checkbutton(self.prop_body,
                           text="Klik SUBMIT otomatis di akhir (matikan "
                                "kalau mau cek dulu manual)",
                           variable=V["auto_kirim"], bg=C_BG, fg=C_TEXT,
                           font=F_XS, anchor="w").pack(fill="x", pady=(4, 0))

        # ---- v4.2: PENCARIAN GAMBAR untuk SEMUA langkah ----
        pemisah = tk.Frame(self.prop_body, bg=C_LINE, height=1)
        pemisah.pack(fill="x", pady=(6, 2))
        tk.Label(self.prop_body,
                 text="PENCARIAN GAMBAR (opsional) - gambar ketemu bisa "
                      "DIKLIK langsung, atau mouse hanya DIPINDAH ke sana",
                 bg=C_BG, fg=C_BLUE, font=F_XS, anchor="w",
                 wraplength=860, justify="left").pack(fill="x")
        self.pv["g_aktif"] = tk.BooleanVar(value=bool(cfg_g.get("aktif")))
        self.pv["g_path"] = tk.StringVar(value=str(cfg_g.get("path") or ""))
        self.pv["g_aksi"] = tk.StringVar(value=cfg_g.get("aksi")
                                         if cfg_g.get("aksi")
                                         in GAMBAR_AKSI_OPSI
                                         else "Klik di gambar")
        self.pv["g_gagal"] = tk.StringVar(value=cfg_g.get("gagal")
                                          if cfg_g.get("gagal")
                                          in GAMBAR_GAGAL_OPSI
                                          else "Klik titik X,Y")
        self.pv["g_radius"] = tk.StringVar(
            value=str(cfg_g.get("radius") or ""))
        self.pv["g_mirip"] = tk.StringVar(
            value=str(cfg_g.get("mirip") or ""))
        tk.Checkbutton(self.prop_body,
                       text="Aktifkan CARI GAMBAR pada langkah ini "
                            "(cari potongan layar dalam radius titik "
                            "X,Y di atas)",
                       variable=self.pv["g_aktif"], bg=C_BG, fg=C_TEXT,
                       font=F_XS, anchor="w").pack(fill="x", pady=(2, 0))
        r = self._baris_prop("GAMBAR REFERENSI")
        self._ent_prop(r, self.pv["g_path"], 42, tengah=False)
        self._btn_prop(r, "PILIH GAMBAR...",
                       lambda k=iid: self._pilih_gambar_ref(k))
        self._btn_prop(r, "POTONG GAMBAR...",
                       lambda k=iid: self._potong_gambar(("langkah", k)))
        # v5.1: pratinjau gambar referensi langkah ini
        self.pv["g_thumb"] = tk.Label(self.prop_body, bg=C_PANEL,
                                      relief="solid", bd=1, anchor="w")
        self.pv["g_thumb"].pack(anchor="w", padx=18, pady=(3, 2))
        _thumb = muat_thumbnail(str((cfg_g or {}).get("path") or ""))
        if _thumb is not None:
            self.pv["g_thumb"].configure(image=_thumb)
            self.pv["g_thumb"].image = _thumb
        else:
            self.pv["g_thumb"].configure(
                text="  Belum ada gambar referensi - klik POTONG GAMBAR, "
                     "lalu SERET kotak langsung di layar  ",
                fg=C_MUTED, font=F_XS)
        r = self._baris_prop("SAAT KETEMU:")
        tk.OptionMenu(r, self.pv["g_aksi"],
                      *GAMBAR_AKSI_OPSI).pack(side="left")
        tk.Label(r, text="SAAT TIDAK KETEMU:", bg=C_BG, fg=C_MUTED,
                 font=F_XS).pack(side="left", padx=(12, 4))
        tk.OptionMenu(r, self.pv["g_gagal"],
                      *GAMBAR_GAGAL_OPSI).pack(side="left")
        r = self._baris_prop("RADIUS (px) | KEMIRIPAN:")
        self._ent_prop(r, self.pv["g_radius"], 6)
        self._ent_prop(r, self.pv["g_mirip"], 6)
        tk.Label(r, text="kosongkan = pakai nilai global", bg=C_BG,
                 fg=C_MUTED, font=F_XS).pack(side="left", padx=6)
        self._btn_prop(r, "TES CARI LANGKAH INI", self._tes_cari)
        tk.Label(self.prop_body,
                 text="v5.1: POTONG GAMBAR = layar dibekukan sejenak, lalu "
                      "SERET kotak LANGSUNG di area yang diinginkan "
                      "(hanya area itu yang disimpan; ESC = batal). "
                      "Setiap potongan jadi file BARU di folder "
                      "data\\referensi, jadi bisa dipakai berkali-kali "
                      "dengan referensi berbeda-beda. Zoom browser jangan "
                      "diubah setelah gambar dipotong. Mode 'Pindah saja' "
                      "tidak mengklik - cocok untuk hover atau hanya "
                      "kalibrasi posisi.",
                 bg=C_BG, fg=C_ORANGE, font=F_XS, anchor="w",
                 wraplength=860, justify="left").pack(
                     fill="x", pady=(4, 0))
        # v6.8: penjelasan pilihan SAAT TIDAK KETEMU
        tk.Label(self.prop_body,
                 text="v6.8 SAAT TIDAK KETEMU: Klik titik X,Y = pakai "
                      "posisi langkah | Lewati langkah = langsung ke "
                      "langkah berikutnya | Stop alur = alur berhenti | "
                      "Tunggu sampai ketemu = dicari TERUS tanpa batas "
                      "waktu sampai gambarnya muncul, baru lanjut (bisa "
                      "dihentikan lewat tombol/hotkey STOP kapan saja).",
                 bg=C_BG, fg=C_BLUE, font=F_XS, anchor="w",
                 wraplength=860, justify="left").pack(
                     fill="x", pady=(2, 0))

        self.lbl_ambil = tk.Label(self.prop_body, text="", bg=C_BG,
                                  fg=C_ORANGE, font=F_XS, anchor="w",
                                  wraplength=860, justify="left")
        self.lbl_ambil.pack(fill="x", pady=(4, 0))

        # ---- sambungkan perubahan -> simpan ----
        # (v5.1: lewati widget non-variable seperti pv["g_thumb"])
        for var in self.pv.values():
            if isinstance(var, tk.Variable):
                var.trace_add("write", self._terapkan_prop)
        self._loading_prop = False

    def _render_prop_studio(self, ek, iid):
        """v5.5: panel PROPERTI untuk langkah gaya Studio di alur A-J."""
        l = ek
        jenis = l["jenis"]
        judul = str(l.get("label") or "") or LABEL_JENIS[jenis]
        self.pv = {
            "label": tk.StringVar(value=judul),
            "jeda": tk.StringVar(value="{:.1f}".format(
                _angka(l.get("jeda"), 0.5, 0, 86400))),
        }
        kepala = tk.Frame(self.prop_body, bg=C_BG)
        kepala.pack(fill="x", pady=(0, 4))
        tk.Label(kepala, text="{}   -   LANGKAH STUDIO: {}".format(
                     judul, LABEL_JENIS[jenis]),
                 bg=C_BG, fg=C_TEXT, font=F_H, anchor="w",
                 wraplength=860, justify="left").pack(fill="x")

        r = self._baris_prop("NAMA LANGKAH")
        self._ent_prop(r, self.pv["label"], 30, tengah=False)
        r = self._baris_prop("JEDA SEBELUM LANGKAH (detik)")
        self._ent_prop(r, self.pv["jeda"], 6)

        pos = l.get("posisi")
        if jenis in ("KLIK", "TANGGAL_JAM", "VIDEO_CAPTION", "PILIHOCR"):
            self.pv["x"] = tk.StringVar(value=str(pos[0]) if pos else "")
            self.pv["y"] = tk.StringVar(value=str(pos[1]) if pos else "")
            r = self._baris_prop("POSISI KLIK DULU (opsional) X , Y")
            self._ent_prop(r, self.pv["x"], 6)
            tk.Label(r, text=",", bg=C_BG, fg=C_MUTED,
                     font=F_N).pack(side="left", padx=2)
            self._ent_prop(r, self.pv["y"], 6)
            self._btn_prop(r, "AMBIL (5 dtk)",
                           lambda k=iid: self._ambil_posisi(k))
            self._btn_prop(r, "LIHAT",
                           lambda k=iid: self._lihat_posisi(k), bg=C_BG)
            tk.Label(r, text="dikosongkan = langsung aksi tanpa klik",
                     bg=C_BG, fg=C_MUTED,
                     font=F_XS).pack(side="left", padx=6)

        if jenis == "KLIK":
            self.pv["tombol_mouse"] = tk.StringVar(
                value=l.get("tombol_mouse")
                if l.get("tombol_mouse") in MOUSE_OPSI else "Klik kiri")
            self.pv["klik"] = tk.StringVar(value=str(
                int(_angka(l.get("klik"), 1, 0, 500))))
            self.pv["jeda_klik"] = tk.StringVar(value="{:.2f}".format(
                _angka(l.get("jeda_klik"), 0.3, 0.05, 60)))
            self.pv["geser"] = tk.StringVar(value=str(
                int(_angka(l.get("geser"), 0, 0, 100000))))
            r = self._baris_prop("JENIS KLIK")
            tk.OptionMenu(r, self.pv["tombol_mouse"],
                          *MOUSE_OPSI).pack(side="left")
            tk.Label(r, text="JUMLAH KLIK:", bg=C_BG, fg=C_MUTED,
                     font=F_XS).pack(side="left", padx=(12, 4))
            self._ent_prop(r, self.pv["klik"], 6)
            tk.Label(r, text="JEDA ANTAR KLIK (detik):", bg=C_BG,
                     fg=C_MUTED, font=F_XS).pack(side="left",
                                                 padx=(12, 4))
            self._ent_prop(r, self.pv["jeda_klik"], 6)
            r = self._baris_prop("GESER PER PUTARAN ULANGI (px)")
            self._ent_prop(r, self.pv["geser"], 7)
            tk.Label(r, text="Untuk klik per baris video dalam blok "
                             "ULANGI / fase caption: klik turun sejauh "
                             "nilai ini x nomor putaran.",
                     bg=C_BG, fg=C_MUTED, font=F_XS, wraplength=520,
                     justify="left").pack(side="left", padx=6)
        elif jenis == "PILIHOCR":
            self.pv["jumlah_ocr"] = tk.StringVar(value=str(
                int(_angka(l.get("jumlah_ocr"), 0, 0, 100000))))
            self.pv["jeda_klik"] = tk.StringVar(value="{:.2f}".format(
                _angka(l.get("jeda_klik"), 0.5, 0.05, 60)))
            tk.Label(
                self.prop_body,
                text="PILIH+OCR VIDEO DIALOG (v8.3.2): TITIK X,Y "
                     "di atas = video PERTAMA di dialog pilih file. "
                     "Saat jalan: klik titik itu, blok seleksi "
                     "DITUMBUHKAN PENUH dengan SHIFT+panah bawah "
                     "(cepat, tanpa OCR antar langkah), lalu SEMUA "
                     "nama dibaca OCR SEKALI - urutan hasil = "
                     "URUTAN KLIK; jumlah tidak pas -> dipakai "
                     "apa adanya (tidak memilih ulang); langkah "
                     "PILIH+OCR dgn titik sama saat dialog masih "
                     "terbuka dilewati (anti pilih ulang); jeda "
                     "klik & antar tekanan dibatasi otomatis "
                     "(<=1/0.5 detik) walau kolom JEDA besar. "
                     "Nama masuk DAFTAR VIDEO (URUTAN) kartu; caption "
                     "maju urut per putaran dan NAMA YANG SUDAH "
                     "DIPAKAI OTOMATIS DIHAPUS dari box. Tip: taruh "
                     "langkah ini SEKALI di awal (di luar ULANGI "
                     "SEMUA) supaya cepat. Pakai dialog buka file "
                     "Windows standar (Ctrl+C menyalin nama file).",
                bg=C_BG, fg=C_BLUE, font=F_XS, anchor="w",
                wraplength=860, justify="left").pack(fill="x")
            r = self._baris_prop("JUMLAH VIDEO DISELEK (0 = ikut kartu)")
            self._ent_prop(r, self.pv["jumlah_ocr"], 6)
            tk.Label(r, text="JEDA ANTAR NAMA (detik):",
                     bg=C_BG, fg=C_MUTED, font=F_XS).pack(
                         side="left", padx=(12, 4))
            self._ent_prop(r, self.pv["jeda_klik"], 6)
        elif jenis == "JEDA":
            self.pv["detik"] = tk.StringVar(value="{:.1f}".format(
                _angka(l.get("detik"), 1.0, 0, 86400)))
            r = self._baris_prop("TUNGGU BERAPA DETIK")
            self._ent_prop(r, self.pv["detik"], 8)
            tk.Label(r, text="mis. 2.5 (boleh koma atau titik)",
                     bg=C_BG, fg=C_MUTED,
                     font=F_XS).pack(side="left", padx=6)
        elif jenis == "GAMBAR":
            g = l.get("gambar") or \
                studio_langkah_baru("GAMBAR", 0)["gambar"]
            self.pv["g_path"] = tk.StringVar(
                value=str(g.get("path") or ""))
            self.pv["g_aksi"] = tk.StringVar(
                value=g.get("aksi") if g.get("aksi") in GAMBAR_AKSI_OPSI
                else "Klik di gambar")
            self.pv["g_gagal"] = tk.StringVar(
                value=g.get("gagal") if g.get("gagal")
                in GAMBAR_GAGAL_OPSI_STUDIO else "Lewati langkah")
            self.pv["g_mirip"] = tk.StringVar(
                value=str(g.get("mirip") or "0.80"))
            f = g.get("fokus")
            if isinstance(f, (list, tuple)) and len(f) == 4:
                fokus_teks = "({},{}) - ({},{})".format(
                    f[0], f[1], f[2], f[3])
            else:
                fokus_teks = "Seluruh layar (tidak dibatasi)"
            self.pv["g_fokus"] = tk.StringVar(value=fokus_teks)
            tk.Label(self.prop_body,
                     text="TANPA perlu mengisi X,Y: gambar referensi "
                          "dicari lalu LANGSUNG DIKLIK (atau hanya "
                          "dipindah). AREA FOKUS opsional membatasi "
                          "daerah pencarian.",
                     bg=C_BG, fg=C_BLUE, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(fill="x")
            r = self._baris_prop("GAMBAR REFERENSI")
            self._ent_prop(r, self.pv["g_path"], 42, tengah=False)
            self._btn_prop(r, "PILIH GAMBAR...",
                           lambda k=iid: self._pilih_gambar_ref(k))
            self._btn_prop(r, "POTONG GAMBAR...",
                           lambda k=iid: self._potong_gambar(
                               ("langkah", k)))
            self.pv["g_thumb"] = tk.Label(self.prop_body, bg=C_PANEL,
                                          relief="solid", bd=1, anchor="w")
            self.pv["g_thumb"].pack(anchor="w", padx=18, pady=(3, 2))
            _thumb = muat_thumbnail(str(g.get("path") or ""))
            if _thumb is not None:
                self.pv["g_thumb"].configure(image=_thumb)
                self.pv["g_thumb"].image = _thumb
            else:
                self.pv["g_thumb"].configure(
                    text="  Belum ada gambar - klik POTONG GAMBAR, lalu "
                         "SERET kotak langsung di layar  ",
                    fg=C_MUTED, font=F_XS)
            r = self._baris_prop("AREA FOKUS (opsional)")
            self._ent_prop(r, self.pv["g_fokus"], 26, tengah=False)
            self._btn_prop(r, "PILIH AREA FOKUS...",
                           lambda k=iid: self._pilih_area_fokus(k))
            self._btn_prop(r, "KOSONGKAN",
                           lambda k=iid: self._fokus_kosongkan(k),
                           bg=C_BG)
            tk.Label(r, text="diisi dengan MENYERET kotak di layar",
                     bg=C_BG, fg=C_MUTED,
                     font=F_XS).pack(side="left", padx=6)
            r = self._baris_prop("SAAT KETEMU:")
            tk.OptionMenu(r, self.pv["g_aksi"],
                          *GAMBAR_AKSI_OPSI).pack(side="left")
            tk.Label(r, text="SAAT TIDAK KETEMU:", bg=C_BG, fg=C_MUTED,
                     font=F_XS).pack(side="left", padx=(12, 4))
            tk.OptionMenu(r, self.pv["g_gagal"],
                          *GAMBAR_GAGAL_OPSI_STUDIO).pack(side="left")
            r = self._baris_prop("KEMIRIPAN:")
            self._ent_prop(r, self.pv["g_mirip"], 6)
            self._btn_prop(r, "TES CARI LANGKAH INI", self._tes_cari)
            # v6.8: penjelasan pilihan SAAT TIDAK KETEMU
            tk.Label(self.prop_body,
                     text="v6.8 SAAT TIDAK KETEMU: Lewati langkah = "
                          "langsung ke langkah berikutnya | Klik tengah "
                          "area = klik tengah AREA FOKUS | Stop alur = "
                          "alur berhenti | Tunggu sampai ketemu = dicari "
                          "TERUS tanpa batas waktu sampai gambarnya "
                          "muncul, baru lanjut (bisa dihentikan lewat "
                          "tombol/hotkey STOP kapan saja).",
                     bg=C_BG, fg=C_BLUE, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(
                         fill="x", pady=(2, 0))
        elif jenis == "KETIK":
            self.pv["teks"] = tk.StringVar(value=str(l.get("teks") or ""))
            self.pv["ctrl_a"] = tk.BooleanVar(
                value=bool(l.get("ctrl_a")))
            self.pv["enter"] = tk.BooleanVar(value=bool(l.get("enter")))
            r = self._baris_prop("TEKS YANG DIKETIK")
            self._ent_prop(r, self.pv["teks"], 46, tengah=False)
            tk.Label(self.prop_body,
                     text="Placeholder: {caption} = caption dasar + nama "
                          "video baris ini  |  {video} = nama video  |  "
                          "{no} = nomor putaran ULANGI / baris  |  "
                          "{jumlah} = jumlah video. Di fase caption alur "
                          "A-J, teks otomatis mengikuti baris video yang "
                          "sedang diproses.",
                     bg=C_BG, fg=C_BLUE, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(fill="x")
            tk.Checkbutton(self.prop_body,
                           text="Ctrl+A dulu (timpa isi kotak yang lama)",
                           variable=self.pv["ctrl_a"], bg=C_BG, fg=C_TEXT,
                           font=F_XS, anchor="w").pack(fill="x")
            tk.Checkbutton(self.prop_body,
                           text="Tekan Enter setelah selesai mengetik",
                           variable=self.pv["enter"], bg=C_BG, fg=C_TEXT,
                           font=F_XS, anchor="w").pack(fill="x")
        elif jenis == "TANGGAL_JAM":
            self.pv["sumber"] = tk.StringVar(
                value=l.get("sumber")
                if l.get("sumber") in SUMBER_TANGGAL_OPSI
                else "Tab CutMotions")
            self.pv["teks"] = tk.StringVar(value=str(l.get("teks") or ""))
            self.pv["ctrl_a"] = tk.BooleanVar(
                value=bool(l.get("ctrl_a", True)))
            self.pv["enter"] = tk.BooleanVar(value=bool(l.get("enter")))
            r = self._baris_prop("AMBIL NILAI TANGGAL-JAM DARI:")
            tk.OptionMenu(r, self.pv["sumber"],
                          *SUMBER_TANGGAL_OPSI).pack(side="left")
            tk.Label(self.prop_body,
                     text="'Tab CutMotions' = pakai kolom TANGGAL & JAM "
                          "RILIS di atas (ubah sekali, semua ikut).  "
                          "'Studio Makro (tab ini)' = pakai kolom "
                          "TANGGAL & JAM RILIS di kartu VIDEO & CAPTION "
                          "tab Studio.  'Tetap' = pakai nilai di bawah "
                          "ini.",
                     bg=C_BG, fg=C_BLUE, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(fill="x")
            r = self._baris_prop("TANGGAL & JAM RILIS")
            self._ent_prop(r, self.pv["teks"], 22, tengah=False)
            tk.Label(r, text="format 2026-09-10 02:05:01",
                     bg=C_BG, fg=C_MUTED,
                     font=F_XS).pack(side="left", padx=6)
            tk.Checkbutton(self.prop_body,
                           text="Ctrl+A dulu (timpa isi kolom yang lama)",
                           variable=self.pv["ctrl_a"], bg=C_BG, fg=C_TEXT,
                           font=F_XS, anchor="w").pack(fill="x")
            tk.Checkbutton(self.prop_body,
                           text="Tekan Enter setelah selesai mengetik",
                           variable=self.pv["enter"], bg=C_BG, fg=C_TEXT,
                           font=F_XS, anchor="w").pack(fill="x")
        elif jenis == "VIDEO_CAPTION":
            self.pv["isi"] = tk.StringVar(
                value=l.get("isi") if l.get("isi") in ISI_VIDEO_OPSI
                else "Caption dasar + nama video")
            self.pv["teks"] = tk.StringVar(value=str(l.get("teks") or ""))
            self.pv["ctrl_a"] = tk.BooleanVar(
                value=bool(l.get("ctrl_a", True)))
            self.pv["enter"] = tk.BooleanVar(value=bool(l.get("enter")))
            # v6.3: asal nama video (urutan daftar ATAU baca layar)
            self.pv["sumber_nama"] = tk.StringVar(
                value=l.get("sumber_nama")
                if l.get("sumber_nama") in SUMBER_NAMA_OPSI
                else SUMBER_NAMA_OPSI[0])
            oa = l.get("ocr_area")
            if isinstance(oa, (list, tuple)) and len(oa) == 4:
                ocr_teks = "({},{}) - ({},{})".format(*oa)
            else:
                ocr_teks = "belum dipilih"
            # v7.8: CAPTION 1 (template {angka}) & CAPTION 2
            self.pv["cap1"] = tk.StringVar(value=str(l.get("cap1") or ""))
            self.pv["cap2"] = tk.StringVar(value=str(l.get("cap2") or ""))
            self.pv["ocr_txt"] = tk.StringVar(value=ocr_teks)
            r = self._baris_prop("YANG DIKETIK OTOMATIS:")
            tk.OptionMenu(r, self.pv["isi"],
                          *ISI_VIDEO_OPSI).pack(side="left")
            tk.Label(self.prop_body,
                     text="Jumlah video = angka di kolom JUMLAH VIDEO.  "
                          "Caption dasar + nama video = mis. '#dangdut - "
                          "melati' (nama video baris yang sedang "
                          "diproses di fase caption).  Nama video + "
                          "caption dasar = sebaliknya, mis. 'melati - "
                          "#dangdut' (judul video DI DEPAN, spasi - "
                          "minus - spasi, lalu caption; tetap begitu "
                          "walau kartu pilih urutan lain).  Nama video "
                          "saja = mis. 'melati'.  Caption 1 + Nama "
                          "video + Caption 2 (v7.8) = isi kolom "
                          "CAPTION 1 & CAPTION 2 di bawah.  Nama "
                          "video + Caption 1 + Caption 2 (v8.4.4) = "
                          "sama tapi nama video DI DEPAN (mis. "
                          "'model - EP 1 | Episode 1 #tag').",
                     bg=C_BG, fg=C_BLUE, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(fill="x")
            # v7.8: CAPTION 1 ({angka}) - nama video - CAPTION 2
            r = self._baris_prop("CAPTION 1 (v7.8 - pakai {angka})")
            self._ent_prop(r, self.pv["cap1"], 40, tengah=False)
            tk.Label(self.prop_body,
                     text="Dipakai kalau pilihan di atas = 'Caption 1 + "
                          "Nama video + Caption 2'. Urutannya: CAPTION 1 "
                          "dulu, lalu NAMA VIDEO tanpa angka akhirnya, "
                          "lalu CAPTION 2. {angka} = angka di AKHIR nama "
                          "video: 'putri kerajaan (3)' -> '3'; boleh "
                          "ditulis BEBERAPA KALI (semuanya diganti "
                          "angka yang sama). Contoh: CAPTION 1 'EP "
                          "{angka} | Episode {angka}' + video 'putri "
                          "kerajaan (3)' + CAPTION 2 '#alamgaib "
                          "#snackfamily #Drama' = 'EP 3 | Episode 3 - "
                          "putri kerajaan #alamgaib #snackfamily "
                          "#Drama'. Nama video dari antrean dipakai "
                          "SEKALI untuk caption lalu dilepas - begitu "
                          "pula video berikutnya.",
                     bg=C_BG, fg=C_BLUE, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(fill="x")
            r = self._baris_prop("CAPTION 2 (penutup, mis. hashtag)")
            self._ent_prop(r, self.pv["cap2"], 40, tengah=False)
            # v6.3: ASAL NAMA VIDEO - anti salah urutan di fase caption
            r = self._baris_prop("ASAL NAMA VIDEO (v6.3)")
            tk.OptionMenu(r, self.pv["sumber_nama"],
                          *SUMBER_NAMA_OPSI).pack(side="left")
            tk.Label(r, text="OCR = anti salah urutan",
                     bg=C_BG, fg=C_MUTED, font=F_XS).pack(side="left",
                                                          padx=6)
            r = self._baris_prop("AREA NAMA DI LAYAR (mode OCR)")
            self._ent_prop(r, self.pv["ocr_txt"], 26, tengah=False)
            self._btn_prop(r, "PILIH AREA NAMA DI LAYAR...",
                           lambda k=iid: self._pilih_area_nama_ekstra(k))
            self._btn_prop(r, "KOSONGKAN",
                           lambda k=iid: self._area_nama_kosongkan_ekstra(
                               k), bg=C_BG)
            self._btn_prop(r, "TES BACA NAMA", self._tes_baca_ekstra)
            tk.Label(self.prop_body,
                     text="v6.3 - caption TIDAK SAMA dengan video barisnya? "
                          "Pilih 'Baca nama di layar (OCR)' lalu PILIH AREA "
                          "NAMA DI LAYAR: seret kotak TEPAT di atas TULISAN "
                          "NAMA VIDEO baris paling atas di situs. Saat fase "
                          "caption jalan, aplikasi MEMBACA nama tiap baris "
                          "(area otomatis bergeser mengikuti baris) lalu "
                          "mengetik caption dari nama itu - urutan upload "
                          "tidak berpengaruh lagi. Hasil baca yang sedikit "
                          "salah otomatis dicocokkan ke nama di daftar.",
                     bg=C_BG, fg=C_ORANGE, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(fill="x",
                                                          pady=(2, 0))
            r = self._baris_prop("TEKS SENDIRI + PLACEHOLDER")
            self._ent_prop(r, self.pv["teks"], 46, tengah=False)
            tk.Label(self.prop_body,
                     text="Dipakai kalau pilihan di atas = 'Teks "
                          "sendiri'. Placeholder: {caption} | {video} | "
                          "{no} | {jumlah}.  Mode OCR: {video} = nama "
                          "HASIL BACAAN LAYAR.",
                     bg=C_BG, fg=C_MUTED, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(fill="x")
            tk.Checkbutton(self.prop_body,
                           text="Ctrl+A dulu (timpa isi kolom yang lama)",
                           variable=self.pv["ctrl_a"], bg=C_BG, fg=C_TEXT,
                           font=F_XS, anchor="w").pack(fill="x")
            tk.Checkbutton(self.prop_body,
                           text="Tekan Enter setelah selesai mengetik",
                           variable=self.pv["enter"], bg=C_BG, fg=C_TEXT,
                           font=F_XS, anchor="w").pack(fill="x")
        elif jenis == "TOMBOL":
            self.pv["tombol_kb"] = tk.StringVar(
                value=str(l.get("tombol_kb") or "Enter"))
            self.pv["jumlah_kb"] = tk.StringVar(value=str(
                int(_angka(l.get("jumlah_kb"), 1, 1, 500))))
            self.pv["jeda_klik"] = tk.StringVar(value="{:.2f}".format(
                _angka(l.get("jeda_klik"), 0.3, 0.05, 60)))
            r = self._baris_prop("TOMBOL YANG DITEKAN")
            ttk.Combobox(r, textvariable=self.pv["tombol_kb"],
                         values=list(TOMBOL_KB_OPSI), width=20,
                         font=F_N).pack(side="left", ipady=2)
            tk.Label(r, text="  (bisa ketik 1 huruf sendiri, mis. a)",
                     bg=C_BG, fg=C_MUTED,
                     font=F_XS).pack(side="left", padx=4)
            r = self._baris_prop("JUMLAH TEKAN")
            self._ent_prop(r, self.pv["jumlah_kb"], 6)
            tk.Label(r, text="JEDA ANTAR TEKAN (detik):", bg=C_BG,
                     fg=C_MUTED, font=F_XS).pack(side="left",
                                                 padx=(12, 4))
            self._ent_prop(r, self.pv["jeda_klik"], 6)
        elif jenis == "SCROLL":
            self.pv["arah"] = tk.StringVar(
                value=l.get("arah")
                if l.get("arah") in ("Turun", "Naik") else "Turun")
            self.pv["jumlah_scroll"] = tk.StringVar(value=str(
                int(_angka(l.get("jumlah_scroll"), 3, 0, 1000))))
            r = self._baris_prop("ARAH SCROLL")
            tk.OptionMenu(r, self.pv["arah"], "Turun",
                          "Naik").pack(side="left")
            tk.Label(r, text="JUMLAH GULUNGAN:", bg=C_BG, fg=C_MUTED,
                     font=F_XS).pack(side="left", padx=(12, 4))
            self._ent_prop(r, self.pv["jumlah_scroll"], 6)
        elif jenis == "CATATAN":
            self.pv["catatan"] = tk.StringVar(
                value=str(l.get("catatan") or ""))
            r = self._baris_prop("ISI CATATAN")
            self._ent_prop(r, self.pv["catatan"], 46, tengah=False)
            tk.Label(self.prop_body,
                     text="Catatan hanya penanda di tabel - tidak ada "
                          "aksi yang dijalankan.",
                     bg=C_BG, fg=C_MUTED, font=F_XS,
                     anchor="w").pack(fill="x")
        elif jenis == "LOOP_MULAI":
            self.pv["jumlah_loop"] = tk.StringVar(value=str(
                int(_angka(l.get("jumlah_loop"), 2, 0, 100000))))
            self.pv["ikut_video"] = tk.BooleanVar(
                value=bool(l.get("ikut_video")))
            r = self._baris_prop("JUMLAH ULANGAN")
            self._ent_prop(r, self.pv["jumlah_loop"], 7)
            tk.Checkbutton(self.prop_body,
                           text="Ikut JUMLAH VIDEO di kolom isian atas "
                                "(angka di sini diabaikan)",
                           variable=self.pv["ikut_video"], bg=C_BG,
                           fg=C_TEXT, font=F_XS,
                           anchor="w").pack(fill="x")
            tk.Label(self.prop_body,
                     text="Semua langkah di ANTARA 'ULANGI-MULAI' dan "
                          "'ULANGI-AKHIR' diulang sesuai jumlah di atas. "
                          "Gunakan GESER PER PUTARAN pada langkah KLIK "
                          "di dalamnya agar klik turun ke baris "
                          "berikutnya.",
                     bg=C_BG, fg=C_MUTED, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(
                         fill="x", pady=(4, 0))
        else:  # LOOP_AKHIR
            tk.Label(self.prop_body,
                     text="Akhir blok ULANGI - langkah di antara "
                          "ULANGI-MULAI dan sini diulang sesuai jumlah "
                          "ulangan.",
                     bg=C_BG, fg=C_MUTED, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(
                         fill="x", pady=(4, 0))

        # ---- aktif + info ----
        self.pv["aktif"] = tk.BooleanVar(value=bool(l.get("aktif", True)))
        tk.Checkbutton(self.prop_body,
                       text="LANGKAH AKTIF (lepas centang = dilewati "
                            "saat jalan)",
                       variable=self.pv["aktif"], bg=C_BG, fg=C_TEXT,
                       font=F_XS, anchor="w").pack(fill="x", pady=(4, 0))
        self.lbl_ambil = tk.Label(self.prop_body, text="", bg=C_BG,
                                  fg=C_ORANGE, font=F_XS, anchor="w",
                                  wraplength=860, justify="left")
        self.lbl_ambil.pack(fill="x", pady=(4, 0))
        for var in self.pv.values():
            if isinstance(var, tk.Variable):
                var.trace_add("write", self._terapkan_prop)
        self._loading_prop = False

    def _terapkan_prop_studio(self, l):
        """v5.5: simpan panel PROPERTI langkah gaya Studio."""
        try:
            x = int(float(str(self.pv["x"].get()).strip() or "nan"))
            y = int(float(str(self.pv["y"].get()).strip() or "nan"))
            l["posisi"] = [x, y]
        except (KeyError, ValueError, TypeError):
            pass
        try:
            l["jeda"] = max(0.0, float(
                str(self.pv["jeda"].get()).replace(",", ".")))
        except (KeyError, ValueError, TypeError):
            pass
        l["label"] = self.pv["label"].get()
        jenis = l["jenis"]
        if jenis == "KLIK":
            l["tombol_mouse"] = self.pv["tombol_mouse"].get()
            l["klik"] = int(_angka(self.pv["klik"].get(), 1, 0, 500))
            l["jeda_klik"] = _angka(self.pv["jeda_klik"].get(), 0.3,
                                    0.05, 60)
            l["geser"] = int(_angka(self.pv["geser"].get(), 0, 0,
                                    100000))
        elif jenis == "PILIHOCR":
            l["jumlah_ocr"] = int(_angka(self.pv["jumlah_ocr"].get(),
                                         0, 0, 100000))
            l["jeda_klik"] = _angka(self.pv["jeda_klik"].get(), 0.5,
                                    0.05, 60)
        elif jenis == "JEDA":
            l["detik"] = _angka(self.pv["detik"].get(), 1.0, 0, 86400)
        elif jenis == "GAMBAR":
            g = l.setdefault("gambar", {})
            g["path"] = self.pv["g_path"].get().strip()
            aksi = self.pv["g_aksi"].get()
            g["aksi"] = (aksi if aksi in GAMBAR_AKSI_OPSI
                         else "Klik di gambar")
            gagal = self.pv["g_gagal"].get()
            g["gagal"] = (gagal if gagal in GAMBAR_GAGAL_OPSI_STUDIO
                          else "Lewati langkah")
            g["mirip"] = self.pv["g_mirip"].get().strip()
            # fokus diatur lewat tombol PILIH AREA FOKUS / KOSONGKAN
        elif jenis == "KETIK":
            l["teks"] = self.pv["teks"].get()
            l["ctrl_a"] = bool(self.pv["ctrl_a"].get())
            l["enter"] = bool(self.pv["enter"].get())
        elif jenis == "TANGGAL_JAM":
            sumber = self.pv["sumber"].get()
            l["sumber"] = (sumber if sumber in SUMBER_TANGGAL_OPSI
                           else "Tab CutMotions")
            l["teks"] = self.pv["teks"].get()
            l["ctrl_a"] = bool(self.pv["ctrl_a"].get())
            l["enter"] = bool(self.pv["enter"].get())
        elif jenis == "VIDEO_CAPTION":
            isi = self.pv["isi"].get()
            l["isi"] = (isi if isi in ISI_VIDEO_OPSI
                        else "Caption dasar + nama video")
            # v6.3: asal nama video (area OCR diatur lewat tombol)
            if "sumber_nama" in self.pv:
                sn = self.pv["sumber_nama"].get()
                l["sumber_nama"] = (sn if sn in SUMBER_NAMA_OPSI
                                    else SUMBER_NAMA_OPSI[0])
            l["teks"] = self.pv["teks"].get()
            # v7.8: CAPTION 1 & CAPTION 2
            l["cap1"] = self.pv["cap1"].get()
            l["cap2"] = self.pv["cap2"].get()
            l["ctrl_a"] = bool(self.pv["ctrl_a"].get())
            l["enter"] = bool(self.pv["enter"].get())
        elif jenis == "TOMBOL":
            l["tombol_kb"] = (self.pv["tombol_kb"].get().strip()
                              or "Enter")
            l["jumlah_kb"] = int(_angka(self.pv["jumlah_kb"].get(), 1,
                                        1, 500))
            l["jeda_klik"] = _angka(self.pv["jeda_klik"].get(), 0.3,
                                    0.05, 60)
        elif jenis == "SCROLL":
            l["arah"] = self.pv["arah"].get()
            l["jumlah_scroll"] = int(_angka(
                self.pv["jumlah_scroll"].get(), 3, 0, 1000))
        elif jenis == "CATATAN":
            l["catatan"] = self.pv["catatan"].get()
        elif jenis == "LOOP_MULAI":
            l["jumlah_loop"] = int(_angka(
                self.pv["jumlah_loop"].get(), 2, 0, 100000))
            l["ikut_video"] = bool(self.pv["ikut_video"].get())
        l["aktif"] = bool(self.pv["aktif"].get())
        self._refresh_tabel()

    def _terapkan_prop(self, *_):
        if self._loading_prop:
            return
        iid = self.sel
        ek = None
        if iid not in POS_KUNCI:
            ek = self._iid_ekstra(iid) if iid else None
            if not ek:
                return
        if ek and str(ek.get("jenis") or "") in JENIS_STUDIO:
            self._terapkan_prop_studio(ek)
            return
        try:
            x = int(float(str(self.pv["x"].get()).strip() or "nan"))
            y = int(float(str(self.pv["y"].get()).strip() or "nan"))
            pos_baru = [x, y]
        except (ValueError, TypeError):
            pos_baru = None
        try:
            jeda_baru = max(0.0, float(
                str(self.pv["jeda"].get()).replace(",", ".")))
        except ValueError:
            jeda_baru = None
        try:
            jk_baru = max(0.05, float(
                str(self.pv["jeda_klik"].get()).replace(",", ".")))
        except ValueError:
            jk_baru = None
        if ek:
            ek["posisi"] = pos_baru
            if jeda_baru is not None:
                ek["jeda"] = jeda_baru
            if jk_baru is not None:
                ek["jeda_klik"] = jk_baru
            params = ek.setdefault("params", {})
            for nama_p, _l, _w in PARAM_DEF.get(ek.get("sumber"), []):
                if "p_" + nama_p in self.pv:
                    params[nama_p] = self.pv["p_" + nama_p].get()
        else:
            kunci = iid
            self.posisi[kunci] = pos_baru
            if jeda_baru is not None:
                self.jeda_per[kunci] = jeda_baru
            if jk_baru is not None:
                self.jeda_klik_per[kunci] = jk_baru
        if "g_aktif" in self.pv:
            cfg = (ek.get("gambar") if ek else
                   self.gambar_langkah.setdefault(
                       iid, gambar_langkah_default()))
            cfg["aktif"] = bool(self.pv["g_aktif"].get())
            cfg["path"] = self.pv["g_path"].get().strip()
            aksi_g = self.pv["g_aksi"].get()
            cfg["aksi"] = aksi_g if aksi_g in GAMBAR_AKSI_OPSI \
                else "Klik di gambar"
            gagal_g = self.pv["g_gagal"].get()
            cfg["gagal"] = gagal_g if gagal_g in GAMBAR_GAGAL_OPSI \
                else "Klik titik X,Y"
            cfg["radius"] = self.pv["g_radius"].get().strip()
            cfg["mirip"] = self.pv["g_mirip"].get().strip()
        self._refresh_tabel()

    def _terapkan_opts(self, *_):
        """Variabel isian berubah -> segarkan tabel/pratinjau."""
        if self._loading:
            return
        self._refresh_tabel()
        if hasattr(self, "lbl_count"):
            self._update_count()
            self._update_preview()

    def _terapkan_jeda_semua(self):
        v = _angka(self.vars["jeda_langkah"].get(), 1.0, 0.0, 3600)
        for k in POS_KUNCI:
            self.jeda_per[k] = v
        for ek in self.langkah_extra:
            ek["jeda"] = v
        self._refresh_tabel()
        self._render_properti()
        self._set_status("Jeda {:.1f} detik diterapkan ke semua langkah "
                         "(kolom JEDA).".format(v), C_GREEN)

    # ================== AMBIL / LIHAT POSISI ==================
    def _tampilkan_info(self, teks, warna=C_ORANGE):
        if hasattr(self, "lbl_ambil") and self.lbl_ambil.winfo_exists():
            self.lbl_ambil.config(text=teks, fg=warna)

    def _ambil_posisi(self, iid):
        if not PYNPUT_OK:
            messagebox.showerror(
                APP_NAME, "Library pynput belum terpasang.\n\n"
                          "Buka CMD lalu jalankan:\n  pip install pynput")
            return
        ek = self._iid_ekstra(iid) if iid not in POS_KUNCI else None
        if ek:
            judul = ek.get("label") or iid
        else:
            judul = LABEL_POSISI.get(iid, iid)

        def kerja():
            try:
                for s in range(5, 0, -1):
                    self.root.after(0, lambda s=s: self._tampilkan_info(
                        "Arahkan mouse ke {} dan diamkan... {}".format(
                            judul, s)))
                    self.root.after(0, lambda s=s: self._set_status(
                        "Ambil posisi {} ... {}".format(judul, s), C_ORANGE))
                    time.sleep(1)
                px, py = self.mouse.position

                def isi():
                    if ek:
                        ek["posisi"] = [int(px), int(py)]
                    else:
                        self.posisi[iid] = [int(px), int(py)]
                    self._refresh_tabel()
                    if self.sel == iid:
                        self._render_properti()
                    self._tampilkan_info(
                        "{} tersimpan: X={}, Y={}".format(judul, int(px),
                                                          int(py)), C_GREEN)
                    self._set_status(
                        "{} = ({}, {}) tersimpan.".format(judul, int(px),
                                                          int(py)), C_GREEN)
                    self._save_settings()

                self.root.after(0, isi)
            except Exception:
                self.root.after(0, lambda: self._tampilkan_info(
                    "Gagal mengambil posisi.", C_RED))

        threading.Thread(target=kerja, daemon=True).start()

    def _lihat_posisi(self, iid):
        if not PYNPUT_OK:
            return
        if iid in POS_KUNCI:
            pos = self.posisi.get(iid)
        else:
            ek = self._iid_ekstra(iid)
            pos = ek.get("posisi") if ek else None
        if not pos:
            messagebox.showinfo(APP_NAME,
                                "Posisi ini belum diatur. Klik dulu AMBIL "
                                "(atau isi X,Y manual).")
            return
        try:
            self.mouse.position = (pos[0], pos[1])
        except Exception:
            pass

    # ================== GAMBAR REFERENSI (SEMUA LANGKAH) ==================
    def _pasang_gambar_langkah(self, iid, path):
        """Pasang file gambar pada satu langkah (bawaan/salinan)."""
        self.vars["gambar_ref"].set(path)   # ingat gambar terakhir
        nama = iid
        if iid and iid not in POS_KUNCI:
            ek = self._iid_ekstra(iid)
            if ek:
                cfg = ek.setdefault("gambar", gambar_langkah_default())
                cfg["aktif"] = True
                cfg["path"] = path
                nama = ek.get("label") or iid
        elif iid in POS_KUNCI:
            cfg = self.gambar_langkah.setdefault(
                iid, gambar_langkah_default())
            cfg["aktif"] = True
            cfg["path"] = path
            nama = LABEL_POSISI.get(iid, iid)
        else:
            return
        self._save_settings()
        self._refresh_tabel()
        if self.sel == iid:
            self._render_properti()
        self._set_status("Gambar referensi terpasang pada {}: {}".format(
            nama, path), C_GREEN)
        self._tampilkan_info("Gambar dipasang pada {}: {}".format(
            nama, os.path.basename(path)), C_GREEN)

    def _pilih_gambar_ref(self, iid=None):
        iid = iid or self.sel
        f = filedialog.askopenfilename(
            title="Pilih gambar referensi (potongan layar)",
            filetypes=[("Gambar", "*.png *.jpg *.jpeg *.bmp"),
                       ("Semua file", "*.*")])
        if f:
            self._pasang_gambar_langkah(iid, f)

    def _potong_gambar(self, target=None):
        """v5.1: potong gambar referensi LANGSUNG DI LAYAR.

        Aplikasi disembunyikan sejenak, layar dibekukan fullscreen,
        lalu user MENYERET kotak langsung di area yang diinginkan -
        hanya area yang diseret yang disimpan (bukan seluruh layar).
        Hasil selalu file BARU di folder data\\referensi sehingga
        bisa dipakai berkali-kali dengan referensi berbeda-beda.

        Gambar dipasang pada LANGKAH TERPILIH (v4.2).
        """
        if not PIL_OK or not CV_OK:
            messagebox.showwarning(
                APP_NAME,
                "Fitur potong gambar butuh Pillow + OpenCV.\n\n"
                "Buka CMD lalu jalankan:\n"
                "  pip install pillow opencv-python")
            return
        self._potong_target = target if target is not None else (
            ("langkah", self.sel) if self.sel else None)

        def kerja():
            try:
                for s in range(3, 0, -1):
                    self.root.after(0, lambda s=s: self._set_status(
                        "Layar akan DIBEKUKAN dalam {} detik - pastikan "
                        "area yang mau dipotong terlihat...".format(s),
                        C_ORANGE))
                    time.sleep(1)
                # v5.1: sembunyikan jendela aplikasi dulu supaya area
                # di baliknya juga bisa dipotong
                induk = self.root.winfo_toplevel()
                self.root.after(0, induk.withdraw)
                time.sleep(0.4)
                img = ImageGrab.grab()
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror(
                    APP_NAME, "Gagal mengambil screenshot:\n{}".format(e)))
                self.root.after(0, self._tampil_lagi)
                return

            def tampil():
                try:
                    OverlayPotong(self.root, img, self._gambar_terpotong)
                except Exception as e:
                    messagebox.showerror(
                        APP_NAME,
                        "Gagal membuka layar potong:\n{}".format(e))
                finally:
                    self._tampil_lagi()

            self.root.after(0, tampil)

        threading.Thread(target=kerja, daemon=True).start()

    def _tampil_lagi(self):
        """Tampilkan kembali jendela utama setelah potong selesai."""
        try:
            self.root.winfo_toplevel().deiconify()
        except Exception:
            pass

    def _gambar_terpotong(self, path):
        target = getattr(self, "_potong_target", None)
        iid = target[1] if (target and target[0] == "langkah" and
                            len(target) > 1) else self.sel
        self._pasang_gambar_langkah(iid, path)
        self._set_status("Gambar referensi tersimpan: {}".format(path),
                         C_GREEN)

    def _tes_cari(self):
        """Tes pencarian gambar pada LANGKAH TERPILIH di tabel."""
        if not PYNPUT_OK:
            messagebox.showerror(APP_NAME, "Library pynput belum terpasang.")
            return
        if not CV_OK:
            messagebox.showwarning(
                APP_NAME,
                "opencv-python belum terpasang - pencarian gambar tidak "
                "bisa dipakai.\n\nBuka CMD lalu jalankan:\n"
                "  pip install opencv-python\n\n"
                "Atau pakai CutUploaderPro.exe (OpenCV sudah menyatu).")
            return
        iid = self.sel
        if iid in POS_KUNCI:
            cfg = self.gambar_langkah.get(iid) or {}
            pos = self.posisi.get(iid)
            nama = LABEL_POSISI.get(iid, iid)
        else:
            ek = self._iid_ekstra(iid) if iid else None
            if not ek:
                messagebox.showinfo(
                    APP_NAME,
                    "Klik dulu satu baris langkah di tabel yang mau "
                    "dites cari gambarnya.")
                return
            if ek.get("jenis") == "GAMBAR":
                # v5.5: langkah CARI GAMBAR gaya Studio -> uji pakai AREA
                self._tes_cari_studio(ek)
                return
            cfg = ek.get("gambar") or {}
            pos = ek.get("posisi")
            nama = ek.get("label") or iid
        gambar = str(cfg.get("path") or "").strip()
        if not cfg.get("aktif"):
            messagebox.showinfo(
                APP_NAME,
                "Cari gambar belum DIAKTIFKAN pada langkah {}.\n\n"
                "Centang 'Aktifkan CARI GAMBAR pada langkah ini' di panel "
                "properti.".format(nama))
            return
        if not gambar or not os.path.isfile(gambar):
            messagebox.showinfo(
                APP_NAME,
                "Pilih dulu gambar referensi langkah {}.\n\nCara termudah: "
                "klik 'POTONG GAMBAR...' pada langkah itu, lalu seret "
                "kotak di atas tulisan/gambarnya.".format(nama))
            return
        if not pos:
            messagebox.showinfo(
                APP_NAME,
                "Atur dulu posisi langkah {} sebagai titik acuan "
                "pencarian (tombol AMBIL).".format(nama))
            return
        V = self.vars
        radius = int(_angka(cfg.get("radius"),
                            _angka(V["radius"].get(), 300, 50, 2000),
                            50, 2000))
        mirip = _angka(cfg.get("mirip"),
                       _angka(V["kemiripan"].get(), 0.8, 0.5, 0.99),
                       0.5, 0.99)

        def kerja():
            self.root.after(0, lambda: self._set_status(
                "Mencari '{}' dalam radius {} px (multi-skala)...".format(
                    os.path.basename(gambar), radius), C_ORANGE))
            hasil, pesan = cari_di_layar(gambar, pos[0], pos[1],
                                         radius, mirip)

            def lapor():
                if hasil:
                    x, y, skor = hasil
                    try:
                        self.mouse.position = (x, y)
                    except Exception:
                        pass
                    mode_t = ("pindah saja"
                              if cfg.get("aksi") == "Pindah saja"
                              else "akan diklik")
                    self._set_status(
                        "TES OK: gambar KETEMU di ({}, {}) - kemiripan "
                        "{:.0%}. Mouse dipindah ke sana (tidak diklik; "
                        "mode langkah ini: {})."
                        .format(x, y, skor, mode_t), C_GREEN)
                    self._tampilkan_info(
                        "TES OK: ketemu di ({}, {}), kemiripan {:.0%}."
                        .format(x, y, skor), C_GREEN)
                else:
                    self._set_status("TES GAGAL: " + pesan, C_RED)
                    self._tampilkan_info("TES GAGAL: " + pesan, C_RED)
                    messagebox.showwarning(APP_NAME,
                                           "Gambar tidak ketemu.\n\n"
                                           + pesan)

            self.root.after(0, lapor)

        threading.Thread(target=kerja, daemon=True).start()

    # ================== v4.2: SALIN / TEMPEL / HAPUS LANGKAH ==========
    def _menu_klik_kanan(self, ev):
        iid = self.tree.identify_row(ev.y)
        # v5.7: klik kanan pada baris yang SUDAH terpilih bersama
        # tidak boleh merusak pilihan banyak
        if iid and iid not in self.tree.selection():
            self.tree.selection_set(iid)
        n = len(self.tree.selection())
        m = tk.Menu(self.root, tearoff=0)
        menu_gelap(m)
        m.add_command(label="Tahan CTRL / SHIFT saat klik = pilih "
                            "banyak langkah",
                      state="disabled")
        m.add_separator()
        sub_st = tk.Menu(m, tearoff=0)
        menu_gelap(sub_st)
        self._isi_menu_tambah(sub_st)
        m.add_cascade(label="Tambah langkah STUDIO di sini",
                      menu=sub_st)
        m.add_separator()
        m.add_command(label="Salin {}  (Ctrl+C)".format(
                          "{} langkah terpilih".format(n) if n > 1
                          else "langkah ini"),
                      command=self._salin_langkah)
        m.add_command(label="Tempel salinan di sini  (Ctrl+V)",
                      command=self._tempel_langkah)
        # v7.3: undo/redo juga bisa dari klik kanan
        m.add_command(label="Undo (batalkan perubahan terakhir)  "
                            "(Ctrl+Z)", command=self._undo)
        m.add_command(label="Ulangi yang di-undo  (Ctrl+Y)",
                      command=self._undo_redo)
        # v5.9: semua langkah (termasuk bawaan A-J) bisa dihapus;
        # bawaan A-J yang terhapus bisa dikembalikan dari sini
        if self.slot_mati:
            sub_k = tk.Menu(m, tearoff=0)
            menu_gelap(sub_k)
            for k in POS_KUNCI:
                if k not in self.slot_mati:
                    continue

                def kembalikan(k=k):
                    self.slot_mati.discard(k)
                    self._refresh_tabel()
                    self._save_settings()
                    self._set_status(
                        "Langkah bawaan {} dikembalikan ke alur.".format(
                            SLOT_KODE.get(k, k)), C_GREEN)

                sub_k.add_command(
                    label="Kembalikan {}  ({})".format(
                        SLOT_KODE.get(k, k), LABEL_POSISI.get(k, k)),
                    command=kembalikan)
            m.add_cascade(label="Kembalikan langkah bawaan yang "
                                "dihapus", menu=sub_k)
        m.add_command(label="Hapus {}  (Del)".format(
                          "langkah terpilih" if n > 1
                          else "langkah ini"),
                      command=self._hapus_langkah)
        try:
            m.tk_popup(ev.x_root, ev.y_root)
        finally:
            m.grab_release()

    # ================== UNDO v7.3 ==================
    def _keadaan_langkah(self):
        """v7.3: salinan seluruh keadaan langkah tab CutMotions."""
        return {
            "langkah_extra": json.loads(json.dumps(self.langkah_extra)),
            "posisi": {k: (list(v) if v else None)
                       for k, v in self.posisi.items()},
            "gambar_langkah": json.loads(
                json.dumps(self.gambar_langkah)),
            "jeda_per": dict(self.jeda_per),
            "jeda_klik_per": dict(self.jeda_klik_per),
            "slot_mati": set(self.slot_mati),
            "sel": self.sel,
        }

    def _undo_push(self):
        """v7.3: simpan keadaan SEKARANG sebelum operasi yang mengubah
        langkah (tempel/hapus/tambah/geser/reset/buka profil)."""
        try:
            self._tumpukan_undo.append(self._keadaan_langkah())
            if len(self._tumpukan_undo) > 60:
                self._tumpukan_undo.pop(0)
            self._tumpukan_redo.clear()
        except Exception:
            pass

    def _undo_pulihkan(self, keadaan):
        """v7.3: pasang kembali keadaan langkah lalu segarkan UI."""
        if not keadaan:
            return
        self.langkah_extra = keadaan["langkah_extra"]
        self.posisi = keadaan["posisi"]
        self.gambar_langkah = keadaan["gambar_langkah"]
        self.jeda_per = keadaan["jeda_per"]
        self.jeda_klik_per = keadaan["jeda_klik_per"]
        self.slot_mati = keadaan["slot_mati"]
        self.sel = keadaan["sel"]
        self._refresh_tabel()
        self._render_properti()

    def _undo(self):
        """v7.3: Ctrl+Z - batalkan operasi langkah terakhir."""
        if not self._tumpukan_undo:
            self._set_status("Tidak ada yang bisa di-undo.", C_MUTED)
            return
        self._tumpukan_redo.append(self._keadaan_langkah())
        keadaan = self._tumpukan_undo.pop()
        self._undo_pulihkan(keadaan)
        self._set_status("UNDO berhasil - alur kembali seperti "
                         "sebelumnya (Ctrl+Y = ulangi lagi).", C_GREEN)

    def _undo_redo(self):
        """v7.3: Ctrl+Y - pasang lagi yang tadi di-undo."""
        if not self._tumpukan_redo:
            self._set_status("Tidak ada yang bisa di-ulangi (redo).",
                             C_MUTED)
            return
        self._tumpukan_undo.append(self._keadaan_langkah())
        keadaan = self._tumpukan_redo.pop()
        self._undo_pulihkan(keadaan)
        self._set_status("REDO berhasil - perubahan undo dipasang lagi.",
                         C_GREEN)

    def _salin_langkah(self, diam=False):
        """v5.7: salin SEMUA langkah terpilih ke papan klip.

        Pilihan banyak didapat dengan menahan CTRL / SHIFT saat
        mengklik baris (atau Ctrl+A untuk semua). Urutan salinan
        mengikuti urutan tampil di tabel.
        v7.3: `diam=True` (panggilan global Ctrl+C di luar tabel)
        -> tidak ada jendela pesan, cukup status bar.
        """
        pilih = list(self.tree.selection())
        if not pilih and self.sel:
            pilih = [self.sel]
        urut = self._urutan_lengkap()
        pilih = [i for i in urut if i in pilih] + \
            [i for i in pilih if i not in urut]
        klip = []
        for iid in pilih:
            if iid in POS_KUNCI:
                klip.append({
                    "sumber": iid,
                    "params": dict(self._params_dari_global(iid)),
                    "posisi": (list(self.posisi.get(iid))
                               if self.posisi.get(iid) else None),
                    "gambar": dict(self.gambar_langkah.get(iid)
                                   or gambar_langkah_default()),
                    "jeda": self.jeda_per.get(iid, 1.0),
                    "jeda_klik": self.jeda_klik_per.get(iid, 0.3),
                })
                continue
            ek = self._iid_ekstra(iid)
            if not ek:
                continue
            if str(ek.get("jenis") or "") in JENIS_STUDIO:
                # v5.5: langkah gaya Studio disalin utuh
                klip.append({"jenis_step": json.loads(
                    json.dumps(ek))})
            else:
                klip.append({
                    "sumber": ek.get("sumber"),
                    "params": dict(ek.get("params") or {}),
                    "posisi": (list(ek["posisi"])
                               if ek.get("posisi") else None),
                    "gambar": dict(ek.get("gambar")
                                   or gambar_langkah_default()),
                    "jeda": float(ek.get("jeda", 1.0)),
                    "jeda_klik": float(ek.get("jeda_klik", 0.3)),
                })
        if not klip:
            if diam:   # v7.3: panggilan global -> cukup status bar
                self._set_status(
                    "Klik dulu baris langkah yang mau disalin "
                    "(Ctrl/SHIFT = banyak, Ctrl+A = semua).", C_ORANGE)
                return
            messagebox.showinfo(
                APP_NAME,
                "Klik dulu satu baris langkah di tabel yang mau "
                "disalin.\n\nTahan CTRL atau SHIFT saat mengklik untuk "
                "memilih BANYAK langkah sekaligus (Ctrl+A = semua).")
            return
        self.papan_klip = {"banyak": klip}
        self._set_status(
            "{} langkah disalin. Klik baris acuan lalu TEMPEL "
            "LANGKAH (Ctrl+V).".format(len(klip)), C_GREEN)

    def _tempel_langkah(self, diam=False):
        """v5.7: tempel 1 ATAU BANYAK salinan berurutan setelah acuan.

        Urutan tempel = urutan saat disalin; langkah kedua dst
        dirantai setelah hasil tempel sebelumnya.
        v7.3: `diam=True` (panggilan global Ctrl+V di luar tabel)
        -> tidak ada jendela pesan, cukup status bar; keadaan lama
        disimpan dulu supaya bisa di-undo (Ctrl+Z).
        """
        klip = self.papan_klip
        if not klip:
            if diam:   # v7.3: panggilan global -> cukup status bar
                self._set_status(
                    "Belum ada langkah yang disalin - tekan Ctrl+C "
                    "dulu di tabel.", C_ORANGE)
                return
            messagebox.showinfo(
                APP_NAME,
                "Belum ada langkah yang disalin.\n\nKlik satu baris di "
                "tabel, lalu klik SALIN LANGKAH dulu.\n(Tahan CTRL/SHIFT "
                "saat mengklik untuk menyalin banyak sekaligus.)")
            return
        self._undo_push()   # v7.3: bisa di-undo dengan Ctrl+Z
        items = klip.get("banyak") or [klip]
        anchor = self.sel if (
            self.sel and (self.sel in POS_KUNCI
                          or self._iid_ekstra(self.sel))) else POS_KUNCI[-1]
        dipaste = []
        for it in items:
            if it.get("jenis_step"):
                # v5.5: langkah gaya Studio (utuh, parameter ikut)
                self._studio_counter = getattr(self, "_studio_counter",
                                               0) + 1
                baru = json.loads(json.dumps(it["jenis_step"]))
                baru["uid"] = self._uid_ekstra_baru()  # v5.8: anti-bentrok
                baru["setelah"] = anchor
                baru["label"] = "{} #{}".format(
                    LABEL_JENIS.get(baru.get("jenis"), "LANGKAH STUDIO"),
                    self._studio_counter)
                self.langkah_extra.append(baru)
                anchor = baru["uid"]
                dipaste.append(baru["uid"])
            elif it.get("sumber"):
                uid = self._uid_ekstra_baru()      # v5.8: anti-bentrok
                kode = SLOT_KODE.get(it["sumber"], "?")
                ek = {"uid": uid, "sumber": it["sumber"],
                      "setelah": anchor,
                      "label": "{} - salinan {}".format(
                          kode, uid[1:]),
                      "posisi": (list(it["posisi"]) if it.get("posisi")
                                 else None),
                      "jeda": float(it.get("jeda", 1.0)),
                      "jeda_klik": float(it.get("jeda_klik", 0.3)),
                      "params": dict(it.get("params") or {}),
                      "gambar": dict(it.get("gambar")
                                     or gambar_langkah_default())}
                self.langkah_extra.append(ek)
                anchor = uid
                dipaste.append(uid)
        if not dipaste:
            messagebox.showinfo(APP_NAME,
                                "Papan klip kosong / isinya tidak "
                                "dikenal. Salin ulang langkahnya.")
            return
        self._refresh_tabel()
        self.sel = dipaste[-1]
        try:
            self.tree.selection_set(*dipaste)
            self.tree.see(self.sel)
        except Exception:
            pass
        self._render_properti()
        self._save_settings()
        self._set_status(
            "{} langkah ditempel berurutan setelah acuan - atur "
            "posisinya (AMBIL) bila perlu, lalu jalankan F6.".format(
                len(dipaste)), C_GREEN)

    def _hapus_langkah(self):
        """v5.9: hapus SEMUA langkah terpilih - TERMASUK bawaan A-J.

        - Salinan/langkah Studio: benar-benar dibuang dari profil.
        - Langkah bawaan A-J: ditandai MATI (slot_mati) - hilang dari
          tabel & dilewati mesin saat F6, tapi bisa DIKEMBALIKAN
          lewat klik kanan tabel > Kembalikan langkah bawaan.
        Dulu bawaan A-J menolak dihapus - user meminta semua langkah
        bisa dihapus manual.
        """
        pilih = list(self.tree.selection())
        if not pilih and self.sel:
            pilih = [self.sel]
        urut = self._urutan_lengkap()
        pilih = [i for i in urut if i in pilih] + \
            [i for i in pilih if i not in urut]
        terhapus = []
        slot_mati_baru = []
        for iid in pilih:
            if iid in POS_KUNCI:
                if iid not in self.slot_mati:
                    slot_mati_baru.append(iid)
                continue
            ek = self._iid_ekstra(iid)
            if ek:
                terhapus.append(ek)
        if not terhapus and not slot_mati_baru:
            messagebox.showinfo(
                APP_NAME,
                "Pilih dulu baris yang mau dihapus.\n\nTahan CTRL/SHIFT "
                "saat mengklik untuk menghapus banyak langkah "
                "sekaligus.")
            return
        n_slot = len(slot_mati_baru)
        if len(terhapus) == 1 and not n_slot:
            pesan = "Hapus salinan '{}'?".format(
                terhapus[0].get("label") or terhapus[0]["uid"])
        else:
            pesan = ("Hapus {} langkah terpilih sekaligus?".format(
                len(terhapus) + n_slot))
            if n_slot:
                daftar = ", ".join(SLOT_KODE.get(s, s)
                                   for s in slot_mati_baru)
                pesan += ("\n\nTermasuk {} langkah bawaan alur ({}): "
                          "langkah itu DILEWATI saat jalan, dan bisa "
                          "DIKEMBALIKAN lewat klik kanan tabel > "
                          "Kembalikan langkah bawaan.".format(
                              n_slot, daftar))
        if not messagebox.askyesno(APP_NAME, pesan):
            return
        self._undo_push()   # v7.3: hapus bisa di-undo (Ctrl+Z)
        for iid in slot_mati_baru:
            self.slot_mati.add(iid)
        for ek in terhapus:
            iid = ek["uid"]
            # rantai anak-anaknya naik ke acuan si penghapus
            for lain in self.langkah_extra:
                if lain.get("setelah") == iid:
                    lain["setelah"] = ek.get("setelah") or "pos_jadwal"
            # v5.9: buang SEMUA entri ber-uid itu (anti sisa dobel)
            self.langkah_extra[:] = [x for x in self.langkah_extra
                                     if x.get("uid") != iid]
        if terhapus:
            anchor = terhapus[0].get("setelah") or "pos_jadwal"
        elif slot_mati_baru:
            anchor = slot_mati_baru[0]
        else:
            anchor = "pos_jadwal"
        self.sel = anchor
        self._refresh_tabel()
        urut2 = self._urutan_lengkap()
        # bila acuan ikut hilang dari tampilan, pilih baris pertama
        self.sel = anchor if anchor in urut2 else \
            (urut2[0] if urut2 else None)
        try:
            if self.sel and self.tree.exists(self.sel):
                self.tree.selection_set(self.sel)
        except Exception:
            pass
        self._render_properti()
        self._save_settings()
        pesan_h = []
        if terhapus:
            pesan_h.append("{} salinan/langkah tambahan dihapus".format(
                len(terhapus)))
        if slot_mati_baru:
            pesan_h.append("{} langkah bawaan dimatikan ({})".format(
                n_slot, ", ".join(SLOT_KODE.get(s, s)
                                  for s in slot_mati_baru)))
        self._set_status("{}.".format("; ".join(pesan_h)).capitalize(),
                         C_ORANGE)

    # ================== v5.5: LANGKAH STUDIO DI ALUR A-J ==================
    # ================== v5.6: HOOK REKAM AKSI (mixin) ==================
    def perekam_uid_mulai(self):
        return 0        # uid ditimpa jadi "x{n}" di perekam_sisipkan

    def perekam_sisipkan(self, baru, uid_akhir):
        """v5.6: hasil REKAM AKSI masuk ALUR CUTMOTIONS (A-J).

        Langkah hasil rekaman disisipkan SETELAH baris terpilih
        (atau di akhir alur bila tidak ada) - berantai, urutannya
        persis seperti yang terekam - lalu langsung bisa disunting
        di panel PROPERTI seperti langkah Studio lainnya.
        """
        anchor = self.sel if (
            self.sel and (self.sel in POS_KUNCI
                          or self._iid_ekstra(self.sel))) else POS_KUNCI[-1]
        for l in baru:
            self._studio_counter = getattr(self, "_studio_counter", 0) + 1
            l["uid"] = self._uid_ekstra_baru()     # v5.8: anti-bentrok
            l["setelah"] = anchor
            l["label"] = "{} #{}".format(
                LABEL_JENIS.get(l.get("jenis"), "LANGKAH STUDIO"),
                self._studio_counter)
            anchor = l["uid"]
            self.langkah_extra.append(l)
        self._refresh_tabel()
        self.sel = baru[0]["uid"]
        try:
            self.tree.selection_set(self.sel)
            self.tree.see(self.sel)
        except Exception:
            pass
        self._render_properti()
        self._save_settings()
        n_klik = sum(1 for l in baru if l["jenis"] == "KLIK")
        n_ketik = sum(1 for l in baru if l["jenis"] in ("KETIK", "TOMBOL"))
        n_scroll = sum(1 for l in baru if l["jenis"] == "SCROLL")
        self._set_status(
            "REKAMAN SELESAI: {} langkah masuk ALUR CUTMOTIONS "
            "({} klik, {} ketikan/tombol, {} scroll) - posisinya tepat "
            "setelah langkah acuan; sunting bila perlu lalu JALANKAN "
            "(F6).".format(len(baru), n_klik, n_ketik, n_scroll), C_GREEN)

    def _isi_menu_tambah(self, m):
        """Isi menu '+ TAMBAH LANGKAH' - semua menu STUDIO MAKRO."""
        for jenis, label in [
            ("KLIK", "+ KLIK TITIK"),
            ("JEDA", "+ JEDA / TUNGGU"),
            ("GAMBAR", "+ CARI GAMBAR (klik / pindah kursor)"),
            ("KETIK", "+ KETIK TEKS"),
            ("TANGGAL_JAM", "+ ISI TANGGAL-JAM (kolom tanggal rilis)"),
            ("VIDEO_CAPTION",
             "+ ISI VIDEO & CAPTION (jumlah / caption + nama video)"),
            ("TOMBOL", "+ TEKAN TOMBOL"),
            ("SCROLL", "+ SCROLL"),
            ("CATATAN", "+ CATATAN"),
        ]:
            m.add_command(label=label,
                          command=lambda j=jenis: self._tambah_studio(j))
        m.add_separator()
        m.add_command(label="+ ULANGI - MULAI (blok pengulangan)",
                      command=lambda: self._tambah_studio("LOOP_MULAI"))
        m.add_command(label="+ ULANGI - AKHIR",
                      command=lambda: self._tambah_studio("LOOP_AKHIR"))

    def _tambah_studio(self, jenis):
        """v5.5: sisipkan langkah gaya Studio Makro ke alur A-J.

        Langkah disisipkan SETELAH baris terpilih (atau di akhir
        alur bila tidak ada) dan dijalankan TEPAT di posisinya.
        """
        if jenis not in JENIS_STUDIO:
            return
        self._undo_push()   # v7.3: tambah langkah bisa di-undo
        anchor = self.sel if (
            self.sel and (self.sel in POS_KUNCI
                          or self._iid_ekstra(self.sel))) else POS_KUNCI[-1]
        self._studio_counter = getattr(self, "_studio_counter", 0) + 1
        l = studio_langkah_baru(jenis, 0)
        l["uid"] = self._uid_ekstra_baru()      # v5.8: anti-bentrok
        l["setelah"] = anchor
        l["label"] = "{} #{}".format(LABEL_JENIS[jenis],
                                     self._studio_counter)
        self.langkah_extra.append(l)
        self._refresh_tabel()
        self.sel = l["uid"]
        try:
            self.tree.selection_set(l["uid"])
            self.tree.see(l["uid"])
        except Exception:
            pass
        self._render_properti()
        self._save_settings()
        nama_acuan = (LABEL_POSISI.get(anchor, anchor)
                      if anchor in POS_KUNCI
                      else ((self._iid_ekstra(anchor) or {}).get("label")
                            or "langkah terpilih"))
        self._set_status(
            "{} ditambahkan setelah {} - atur di panel PROPERTI. "
            "Langkah dijalankan tepat di posisinya dalam alur "
            "A-J.".format(LABEL_JENIS[jenis], nama_acuan), C_GREEN)

    def _pilih_area_fokus(self, uid=None):
        """v5.5: pilih AREA FOKUS langkah CARI GAMBAR di alur A-J.

        Teknik sama dengan tab Studio: layar dibekukan fullscreen,
        lalu user MENYERET kotak - hasilnya koordinat area, bukan
        file gambar.
        """
        if not PIL_OK:
            messagebox.showwarning(
                APP_NAME,
                "Fitur area fokus butuh Pillow.\n\nBuka CMD lalu jalankan:\n"
                "  pip install pillow")
            return
        uid = uid or self.sel
        ek = self._iid_ekstra(uid) if (uid and uid not in POS_KUNCI) \
            else None
        if not ek or ek.get("jenis") != "GAMBAR":
            messagebox.showinfo(
                APP_NAME,
                "Pilih dulu baris CARI GAMBAR (langkah STUDIO berkode S) "
                "yang mau diberi AREA FOKUS.")
            return
        self._fokus_uid = uid

        def kerja():
            try:
                for s in range(3, 0, -1):
                    self.root.after(0, lambda s=s: self._set_status(
                        "Layar akan DIBEKUKAN dalam {} detik - siapkan "
                        "halaman tempat gambar biasanya muncul...".format(
                            s), C_ORANGE))
                    time.sleep(1)
                induk = self.root.winfo_toplevel()
                self.root.after(0, induk.withdraw)
                time.sleep(0.4)
                img = ImageGrab.grab()
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror(
                    APP_NAME,
                    "Gagal mengambil screenshot:\n{}".format(e)))
                self.root.after(0, self._tampil_lagi)
                return

            def tampil():
                try:
                    OverlayPotong(self.wadah, img, None,
                                  on_batal=self._potong_batal,
                                  mode="area",
                                  on_area=self._area_terpilih)
                except Exception as e:
                    messagebox.showerror(
                        APP_NAME,
                        "Gagal membuka layar pilih area:\n{}".format(e))
                finally:
                    self._tampil_lagi()

            self.root.after(0, tampil)

        threading.Thread(target=kerja, daemon=True).start()

    def _area_terpilih(self, koord):
        ek = self._iid_ekstra(getattr(self, "_fokus_uid", None))
        if not ek:
            return
        ek.setdefault("gambar", {})["fokus"] = list(koord)
        self._save_settings()
        self._refresh_tabel()
        if self.sel == ek["uid"]:
            self._render_properti()
        self._set_status(
            "AREA FOKUS tersimpan: ({},{}) - ({},{})  - gambar dicari "
            "hanya di dalam kotak itu.".format(koord[0], koord[1],
                                               koord[2], koord[3]),
            C_GREEN)

    def _potong_batal(self):
        self._set_status("Potong gambar / area fokus dibatalkan (ESC).",
                         C_MUTED)

    def _fokus_kosongkan(self, uid):
        ek = self._iid_ekstra(uid) if (uid and uid not in POS_KUNCI) \
            else None
        if not ek:
            return
        ek.setdefault("gambar", {})["fokus"] = None
        self._save_settings()
        self._refresh_tabel()
        if self.sel == uid:
            self._render_properti()
        self._set_status("Area fokus dikosongkan - gambar dicari di "
                         "seluruh layar.", C_GREEN)

    # ---------- v6.3: AREA NAMA DI LAYAR (OCR) langkah VIDEO_CAPTION
    # gaya Studio di alur A-J ----------
    def _pilih_area_nama_ekstra(self, iid=None):
        """Pilih area tulisan NAMA VIDEO baris teratas di layar.

        Layar dibekukan, user MENYERET kotak di atas tulisan nama
        video baris paling atas di situs. Hasil = [x1,y1,x2,y2]
        disimpan di langkah ISI VIDEO & CAPTION terpilih (kunci
        "ocr_area"); saat fase caption jalan, kotak ini otomatis
        bergeser turun mengikuti baris yang sedang diproses.
        """
        if not PIL_OK:
            messagebox.showwarning(
                APP_NAME,
                "Fitur area nama butuh Pillow.\n\nBuka CMD lalu jalankan:\n"
                "  pip install pillow")
            return
        uid = iid or self.sel
        ek = self._iid_ekstra(uid) if (uid and uid not in POS_KUNCI) \
            else None
        if not ek or ek.get("jenis") != "VIDEO_CAPTION":
            messagebox.showinfo(
                APP_NAME,
                "Pilih dulu baris ISI VIDEO & CAPTION (langkah STUDIO "
                "berkode S) yang mau diberi AREA NAMA.")
            return
        self._area_nama_uid = uid

        def kerja():
            try:
                for s in range(3, 0, -1):
                    self.root.after(0, lambda s=s: self._set_status(
                        "Layar akan DIBEKUKAN dalam {} detik - pastikan "
                        "TULISAN NAMA video baris teratas terlihat..."
                        .format(s), C_ORANGE))
                    time.sleep(1)
                induk = self.root.winfo_toplevel()
                self.root.after(0, induk.withdraw)
                time.sleep(0.4)
                img = ImageGrab.grab()
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror(
                    APP_NAME,
                    "Gagal mengambil screenshot:\n{}".format(e)))
                self.root.after(0, self._tampil_lagi)
                return

            def tampil():
                try:
                    OverlayPotong(self.wadah, img, None,
                                  on_batal=self._potong_batal,
                                  mode="area",
                                  on_area=self._area_nama_terpilih_ekstra)
                except Exception as e:
                    messagebox.showerror(
                        APP_NAME,
                        "Gagal membuka layar pilih area:\n{}".format(e))
                finally:
                    self._tampil_lagi()

            self.root.after(0, tampil)

        threading.Thread(target=kerja, daemon=True).start()

    def _area_nama_terpilih_ekstra(self, koord):
        ek = self._iid_ekstra(getattr(self, "_area_nama_uid", None))
        if not ek:
            return
        ek["ocr_area"] = list(koord)
        self._save_settings()
        self._refresh_tabel()
        if self.sel == ek.get("uid"):
            self._render_properti()
        self._set_status(
            "AREA NAMA tersimpan: ({},{}) - ({},{})  - saat alur jalan, "
            "nama video tiap baris DIBACA (OCR) di kotak itu (ikut "
            "bergeser per baris).".format(koord[0], koord[1],
                                          koord[2], koord[3]), C_GREEN)

    def _area_nama_kosongkan_ekstra(self, iid=None):
        ek = self._iid_ekstra(iid) if (iid and iid not in POS_KUNCI) \
            else None
        if not ek:
            return
        ek["ocr_area"] = None
        self._save_settings()
        self._refresh_tabel()
        if self.sel == ek.get("uid"):
            self._render_properti()
        self._set_status("Area nama dikosongkan - mode OCR akan memakai "
                         "area perkiraan di kiri titik klik langkah.",
                         C_GREEN)

    def _tes_baca_ekstra(self):
        """TES BACA NAMA langkah ISI VIDEO & CAPTION terpilih (alur A-J).

        Screenshot area nama lalu OCR - hasil ditampilkan TANPA
        mengetik apa pun, supaya user bisa memastikan kotak area
        sudah tepat sebelum alur dijalankan.
        """
        ek = self._iid_ekstra(self.sel)
        if not ek or ek.get("jenis") != "VIDEO_CAPTION":
            messagebox.showinfo(APP_NAME,
                                "Pilih dulu baris ISI VIDEO & CAPTION.")
            return
        if ocr_engine_aktif() is None:
            messagebox.showwarning(
                APP_NAME,
                "Mesin OCR belum terpasang.\n\nBuka CMD lalu jalankan "
                "(sekali saja):\n"
                "  pip install rapidocr-onnxruntime")
            return
        area = ek.get("ocr_area")
        if not (isinstance(area, (list, tuple)) and len(area) == 4):
            if ek.get("posisi"):
                px, py = int(ek["posisi"][0]), int(ek["posisi"][1])
                area = [max(0, px - 700), max(0, py - 30),
                        max(0, px - 24), py + 30]
                pesan_area = "area PERKIRAAN di kiri titik klik (belum " \
                             "ada pilihan manual)"
            else:
                messagebox.showinfo(
                    APP_NAME,
                    "AREA NAMA belum dipilih dan langkah belum punya "
                    "titik klik.\n\nKlik PILIH AREA NAMA DI LAYAR dulu, "
                    "lalu seret kotak di atas tulisan nama videonya.")
                return
        else:
            pesan_area = "area pilihan"
        kandidat = [os.path.basename(p) for p in self.video_terpilih]
        self._set_status("Tes OCR baca nama ({})...".format(pesan_area),
                         C_ORANGE)

        def kerja():
            teks, pesan = baca_teks_area(*area)

            def lapor():
                if not teks:
                    self._set_status("TES GAGAL: {}".format(pesan), C_RED)
                    messagebox.showwarning(
                        APP_NAME,
                        "OCR gagal membaca apa pun di area itu.\n\n{}"
                        "\n\nCoba perlebar kotak area atau perbesar zoom "
                        "browser.".format(pesan))
                    return
                nama = rapikan_nama_terbaca(teks)
                asli, skor = cocokkan_nama_terdekat(nama, kandidat)
                if asli:
                    pendek = os.path.splitext(os.path.basename(
                        asli))[0]   # v7.5: tampil TANPA .mp4
                    self._set_status(
                        "TES OK: terbaca '{}' -> video '{}' ({:.0%})."
                        .format(nama, pendek, skor),
                        C_GREEN)
                    messagebox.showinfo(
                        APP_NAME,
                        "TES OK!\n\nTulisan terbaca : {}\nVideo padanan  : "
                        "{}\nKemiripan        : {:.0%}\n\nCaption nanti "
                        "akan memakai nama video ini.".format(
                            nama, pendek, skor))
                else:
                    self._set_status(
                        "TES: terbaca '{}' (tanpa padanan di daftar "
                        "video - akan dipakai apa adanya).".format(nama),
                        C_ORANGE)
                    messagebox.showinfo(
                        APP_NAME,
                        "Tulisan terbaca : {}\n\nTidak ada padanan di "
                        "daftar video (kemiripan tertinggi {:.0%}) - "
                        "teks terbaca akan dipakai apa adanya.\n\nKalau "
                        "rasanya kurang tepat, rapikan kotak areanya "
                        "(hanya tulisan nama videonya saja).".format(
                            nama, skor))

            self.root.after(0, lapor)

        threading.Thread(target=kerja, daemon=True).start()

    # ---------- v6.3: AREA NAMA DI LAYAR (OCR) untuk FASE CAPTION
    # alur A-J (kartu VIDEO & CAPTION, bukan langkah ekstra) ----------
    def _refresh_area_ocr(self):
        """Tampilkan koordinat AREA NAMA BARIS 1 di kartu."""
        if getattr(self, "ocr_area", None):
            self.vars["ocr_area_txt"].set("({},{}) - ({},{})".format(
                *self.ocr_area))
        else:
            self.vars["ocr_area_txt"].set("belum dipilih")

    def _pilih_area_ocr(self):
        """Pilih area tulisan NAMA VIDEO baris teratas di situs.

        Layar dibekukan, user MENYERET kotak di atas tulisan nama
        video baris paling atas. Saat fase caption jalan, kotak ini
        otomatis bergeser turun mengikuti baris yang diproses.
        """
        if not PIL_OK:
            messagebox.showwarning(
                APP_NAME,
                "Fitur area nama butuh Pillow.\n\nBuka CMD lalu jalankan:\n"
                "  pip install pillow")
            return

        def kerja():
            try:
                for s in range(3, 0, -1):
                    self.root.after(0, lambda s=s: self._set_status(
                        "Layar akan DIBEKUKAN dalam {} detik - pastikan "
                        "TULISAN NAMA video baris teratas terlihat..."
                        .format(s), C_ORANGE))
                    time.sleep(1)
                induk = self.root.winfo_toplevel()
                self.root.after(0, induk.withdraw)
                time.sleep(0.4)
                img = ImageGrab.grab()
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror(
                    APP_NAME,
                    "Gagal mengambil screenshot:\n{}".format(e)))
                self.root.after(0, self._tampil_lagi)
                return

            def tampil():
                try:
                    OverlayPotong(self.wadah, img, None,
                                  on_batal=self._potong_batal,
                                  mode="area",
                                  on_area=self._area_ocr_terpilih)
                except Exception as e:
                    messagebox.showerror(
                        APP_NAME,
                        "Gagal membuka layar pilih area:\n{}".format(e))
                finally:
                    self._tampil_lagi()

            self.root.after(0, tampil)

        threading.Thread(target=kerja, daemon=True).start()

    def _area_ocr_terpilih(self, koord):
        self.ocr_area = list(koord)
        self._refresh_area_ocr()
        self._save_settings()
        self._set_status(
            "AREA NAMA BARIS 1 tersimpan: ({},{}) - ({},{})  - saat fase "
            "caption jalan, nama video tiap baris DIBACA (OCR) di kotak "
            "itu (ikut bergeser per baris).".format(
                koord[0], koord[1], koord[2], koord[3]), C_GREEN)

    def _kosongkan_area_ocr(self):
        if not self.ocr_area:
            return
        self.ocr_area = None
        self._refresh_area_ocr()
        self._save_settings()
        self._set_status("AREA NAMA BARIS 1 dikosongkan.", C_GREEN)

    def _tes_baca_ocr(self):
        """TES BACA NAMA untuk fase caption alur A-J.

        Screenshot AREA NAMA lalu OCR - hasil ditampilkan TANPA
        mengetik apa pun, supaya user bisa memastikan kotak area
        sudah tepat sebelum alur dijalankan.
        """
        if ocr_engine_aktif() is None:
            messagebox.showwarning(
                APP_NAME,
                "Mesin OCR belum terpasang.\n\nBuka CMD lalu jalankan "
                "(sekali saja):\n"
                "  pip install rapidocr-onnxruntime")
            return
        area = self.ocr_area
        if not (isinstance(area, (list, tuple)) and len(area) == 4):
            messagebox.showinfo(
                APP_NAME,
                "AREA NAMA BARIS 1 belum dipilih.\n\nKlik 'PILIH AREA "
                "NAMA...' lalu SERET kotak di atas tulisan nama video "
                "baris paling atas di situs.")
            return
        kandidat = [os.path.basename(p) for p in self.video_terpilih]
        self._set_status("Tes OCR baca nama (area baris 1)...", C_ORANGE)

        def kerja():
            teks, pesan = baca_teks_area(*area)

            def lapor():
                if not teks:
                    self._set_status("TES GAGAL: {}".format(pesan), C_RED)
                    messagebox.showwarning(
                        APP_NAME,
                        "OCR gagal membaca apa pun di area itu.\n\n{}"
                        "\n\nCoba perlebar kotak area atau perbesar zoom "
                        "browser.".format(pesan))
                    return
                nama = rapikan_nama_terbaca(teks)
                asli, skor = cocokkan_nama_terdekat(nama, kandidat)
                if asli:
                    pendek = os.path.splitext(os.path.basename(
                        asli))[0]   # v7.5: tampil TANPA .mp4
                    self._set_status(
                        "TES OK: terbaca '{}' -> video '{}' ({:.0%})."
                        .format(nama, pendek, skor),
                        C_GREEN)
                    messagebox.showinfo(
                        APP_NAME,
                        "TES OK!\n\nTulisan terbaca : {}\nVideo padanan  : "
                        "{}\nKemiripan        : {:.0%}\n\nCaption nanti "
                        "akan memakai nama video ini.".format(
                            nama, pendek, skor))
                else:
                    self._set_status(
                        "TES: terbaca '{}' (tanpa padanan di daftar "
                        "video - akan dipakai apa adanya).".format(nama),
                        C_ORANGE)
                    messagebox.showinfo(
                        APP_NAME,
                        "Tulisan terbaca : {}\n\nTidak ada padanan di "
                        "daftar video (kemiripan tertinggi {:.0%}) - "
                        "teks terbaca akan dipakai apa adanya.\n\nKalau "
                        "rasanya kurang tepat, rapikan kotak areanya "
                        "(hanya tulisan nama videonya saja).".format(
                            nama, skor))

            self.root.after(0, lapor)

        threading.Thread(target=kerja, daemon=True).start()

    def _tes_cari_studio(self, ek):
        """Tes pencarian gambar langkah CARI GAMBAR gaya Studio."""
        if not PYNPUT_OK:
            messagebox.showerror(APP_NAME, "Library pynput belum "
                                           "terpasang.")
            return
        if not CV_OK:
            messagebox.showwarning(
                APP_NAME,
                "opencv-python belum terpasang - pencarian gambar tidak "
                "bisa dipakai.\n\nBuka CMD lalu jalankan:\n"
                "  pip install opencv-python\n\n"
                "Atau pakai CutUploaderPro.exe (OpenCV sudah menyatu).")
            return
        g = ek.get("gambar") or {}
        path = str(g.get("path") or "").strip()
        nama = str(ek.get("label") or "") or LABEL_JENIS["GAMBAR"]
        if not path or not os.path.isfile(path):
            messagebox.showinfo(
                APP_NAME,
                "Pilih dulu gambar referensi langkah {}.\n\nCara "
                "termudah: klik 'POTONG GAMBAR...', lalu seret kotak "
                "di atas tulisan/tombolnya.".format(nama))
            return
        mirip = _angka(g.get("mirip"), 0.8, 0.5, 0.99)
        area = area_dari_langkah(ek)
        if area:
            desk = "area fokus ({},{})-({},{})".format(area[0], area[1],
                                                       area[2], area[3])
        else:
            desk = "seluruh layar"

        def kerja():
            self.root.after(0, lambda: self._set_status(
                "Mencari '{}' di {} (multi-skala)...".format(
                    os.path.basename(path), desk), C_ORANGE))
            hasil, pesan = cari_di_layar_area(path, area, mirip)

            def lapor():
                if hasil:
                    x, y, skor = hasil
                    try:
                        self.mouse.position = (x, y)
                    except Exception:
                        pass
                    mode_t = ("pindah saja"
                              if g.get("aksi") == "Pindah saja"
                              else "akan diklik")
                    self._set_status(
                        "TES OK: gambar KETEMU di ({}, {}) - kemiripan "
                        "{:.0%}. Mouse dipindah ke sana (tidak diklik; "
                        "mode langkah ini: {}).".format(x, y, skor,
                                                        mode_t), C_GREEN)
                    self._tampilkan_info(
                        "TES OK: ketemu di ({}, {}), kemiripan {:.0%}."
                        .format(x, y, skor), C_GREEN)
                else:
                    self._set_status("TES GAGAL: " + pesan, C_RED)
                    self._tampilkan_info("TES GAGAL: " + pesan, C_RED)
                    messagebox.showwarning(APP_NAME,
                                           "Gambar tidak ketemu.\n\n"
                                           + pesan)

            self.root.after(0, lapor)

        threading.Thread(target=kerja, daemon=True).start()

    # ================== PILIH VIDEO (v6.1, tanpa folder) ==================
    def _pilih_video(self):
        """Pilih satu/banyak file video LANGSUNG (tanpa pilih folder).

        Nama + path lengkap setiap file yang dipilih LANGSUNG
        TERSIMPAN di daftar (urutan pilihan dipertahankan), lalu
        dipakai PERSIS untuk typing di dialog & caption. Daftar
        lama DIGANTI dengan pilihan baru.
        """
        filetypes = [("File video", " ".join("*" + e for e in VIDEO_EXTS)),
                     ("Semua file", "*.*")]
        awal = self.video_dir_ingat or os.path.expanduser("~")
        paths = filedialog.askopenfilenames(
            title="Pilih video yang mau diupload",
            initialdir=awal if os.path.isdir(awal) else None,
            filetypes=filetypes)
        if not paths:
            return
        self._set_video_list([os.path.normpath(p) for p in paths])

    def _tambah_video(self):
        """v6.1: TAMBAH video ke daftar tanpa menghapus yang lama
        (bisa dari folder lain; yang sudah ada tidak diduplikat)."""
        filetypes = [("File video", " ".join("*" + e for e in VIDEO_EXTS)),
                     ("Semua file", "*.*")]
        awal = self.video_dir_ingat or os.path.expanduser("~")
        paths = filedialog.askopenfilenames(
            title="Tambah video ke daftar",
            initialdir=awal if os.path.isdir(awal) else None,
            filetypes=filetypes)
        if not paths:
            return
        baru = list(self.video_terpilih)
        n_ditambah = 0
        for p in (os.path.normpath(x) for x in paths):
            if p not in baru:
                baru.append(p)
                n_ditambah += 1
        if n_ditambah:
            self._set_video_list(baru)
            self._set_status("{} video ditambahkan ke daftar.".format(
                n_ditambah), C_GREEN)
        else:
            self._set_status("Tidak ada video baru (semua sudah di "
                             "daftar).", C_ORANGE)

    def _hapus_video_pilihan(self):
        """v6.1: hapus baris-baris yang sedang disorot di daftar."""
        if not hasattr(self, "lb_video"):
            return
        idxs = list(self.lb_video.curselection())
        if not idxs:
            messagebox.showinfo(
                APP_NAME, "Sorot dulu video di daftar yang mau dihapus, "
                          "lalu klik HAPUS TERPILIH.")
            return
        sisa = [p for i, p in enumerate(self.video_terpilih)
                if i not in set(idxs)]
        self._set_video_list(sisa)
        self._set_status("{} video dibuang dari daftar.".format(
            len(idxs)), C_ORANGE)

    def _kosongkan_video(self):
        """v6.1: kosongkan seluruh daftar video terpilih."""
        if not self.video_terpilih:
            return
        if messagebox.askyesno(
                APP_NAME,
                "Kosongkan daftar {} video terpilih?\n\n"
                "(riwayat upload tidak ikut terhapus)".format(
                    len(self.video_terpilih))):
            self._set_video_list([])
            self._set_status("Daftar video dikosongkan.", C_ORANGE)

    def _set_video_list(self, paths):
        """Pasang daftar video terpilih baru + rapikan UI & jumlah."""
        self.video_terpilih = list(paths or [])
        # ingat folder terakhir supaya dialog pilih berikutnya terbuka
        # di tempat yang sama
        for p in reversed(self.video_terpilih):
            d = os.path.dirname(p)
            if os.path.isdir(d):
                self.video_dir_ingat = d
                break
        # jumlah video ikut terisi otomatis sesuai banyaknya pilihan
        if self.video_terpilih:
            self.vars["jumlah"].set(str(len(self.video_terpilih)))
        self._refresh_video_list()
        self._update_count()
        self._update_preview()
        self._save_settings()

    def _refresh_video_list(self):
        """Tampilkan ulang daftar nama video tersimpan di kartu."""
        if not hasattr(self, "lb_video"):
            return
        self.lb_video.delete(0, "end")
        for i, p in enumerate(self.video_terpilih, 1):
            self.lb_video.insert("end", "{}. {}".format(
                i, os.path.basename(p)))
        if hasattr(self, "lbl_video_status"):
            if not self.video_terpilih:
                self.lbl_video_status.config(
                    text="Belum ada video - klik PILIH VIDEO...",
                    fg=C_ORANGE)
            else:
                self.lbl_video_status.config(
                    text="{} video tersimpan (urutan pilihan)".format(
                        len(self.video_terpilih)), fg=C_GREEN)

    def _video_terpakai(self):
        """Daftar video yang akan dipakai alur: hormati centang
        'lewati yang sudah terupload' dengan mencocokkan NAMA file
        di riwayat (v6.1: riwayat tidak lagi terikat folder)."""
        semua = list(self.video_terpilih)
        if self.vars["skip_uploaded"].get():
            sudah = self._riwayat_video()
            semua = [p for p in semua
                     if os.path.basename(p) not in sudah]
        return semua

    def _kunci_riwayat(self):
        return "(video terpilih)"

    def _riwayat_video(self):
        return set(self.riwayat.get(self._kunci_riwayat(), []))

    def _update_count(self, *_):
        if not hasattr(self, "lbl_count"):
            return
        semua = self._video_terpakai()
        total = len(self.video_terpilih)
        if not total:
            self.lbl_count.config(
                text="Pilih videonya dulu di atas.", fg=C_MUTED)
        elif self.vars["skip_uploaded"].get():
            self.lbl_count.config(
                text="{} video terpilih - {} akan diproses."
                     .format(total, len(semua)), fg=C_BLUE)
        else:
            self.lbl_count.config(
                text="{} video terpilih (urutan pilihan).".format(
                    total), fg=C_BLUE)

    def _update_preview(self, *_):
        if not hasattr(self, "lbl_preview"):
            return
        semua = self._video_terpakai()
        if semua:
            contoh = os.path.basename(semua[0])
        else:
            contoh = "melati"
        # v7.3: urutan ikut pilihan URUTAN CAPTION di kartu ini
        teks = compose_caption(
            self.vars["caption"].get(), contoh,
            video_dulu=(self.vars["urutan_caption"].get()
                        == CAPTION_URUTAN_OPSI[1]))
        n = len(teks)
        self.lbl_preview.config(
            text="Pratinjau caption:  {}   ({}{}/{} kar)".format(
                teks, n, "!" if n > JUDUL_MAX else "", JUDUL_MAX),
            fg=C_RED if n > JUDUL_MAX else C_GREEN)

    # ================== RIWAYAT & ALAT ==================
    def _lihat_riwayat(self):
        dlg = tk.Toplevel(self.root)
        dlg.title("Riwayat Upload")
        dlg.configure(bg=C_BG)
        dlg.geometry("560x420")
        dlg.transient(self.root)
        lb = tk.Listbox(dlg, bg=C_PANEL, fg=C_TEXT, font=F_N,
                        relief="solid", bd=1)
        lb.pack(fill="both", expand=True, padx=10, pady=(10, 4))
        kunci = self._kunci_riwayat()
        isi = self.riwayat.get(kunci, [])
        lb.insert("end", "Sumber: video terpilih (v6.1 - tanpa folder)")
        lb.insert("end", "Total {} video tercatat terupload "
                         "(urut baris situs):".format(len(isi)))
        lb.insert("end", "")
        for i, nama in enumerate(isi, 1):
            lb.insert("end", "{}. {}".format(i, nama))
        tk.Button(dlg, text="TUTUP", command=dlg.destroy, bg=C_BLUE,
                  fg="white", font=F_S, relief="flat", cursor="hand2",
                  activebackground=C_BLUE_D).pack(pady=(0, 10), ipadx=10,
                                                  ipady=4)

    def _bersihkan_riwayat(self):
        kunci = self._kunci_riwayat()
        n = len(self.riwayat.get(kunci, []))
        if n == 0:
            messagebox.showinfo(APP_NAME,
                                "Riwayat masih kosong.")
            return
        if messagebox.askyesno(
                APP_NAME,
                "Hapus catatan {} video yang sudah terupload?\n\n"
                "Setelah dihapus, video yang sama bisa diupload ulang "
                "dari awal.".format(n)):
            self.riwayat.pop(kunci, None)
            self._save_riwayat()
            self._update_count()
            self._set_status("Riwayat upload dibersihkan.", C_GREEN)

    def _reset_posisi(self):
        if messagebox.askyesno(APP_NAME,
                               "Hapus SEMUA posisi klik (A-J)?\n"
                               "Pengaturan lain tidak ikut terhapus."):
            self._undo_push()   # v7.3: reset posisi bisa di-undo
            self.posisi = {k: None for k in POS_KUNCI}
            self._refresh_tabel()
            self._render_properti()
            self._save_settings()
            self._set_status("Semua posisi dikosongkan.", C_ORANGE)

    def _cek_lengkap(self):
        import importlib
        def cek(nama):
            try:
                importlib.import_module(nama)
                return "OK"
            except Exception as e:
                return "BELUM ({})".format(e)
        pesan = (
            "Kondisi library di komputer ini:\n\n"
            "pynput        : {}\n"
            "Pillow (PIL)  : {}\n"
            "opencv-python: {}\n\n"
            "Pencarian gambar (bisa diaktifkan pada langkah mana pun) "
            "butuh opencv-python + Pillow.\n"
            "Catatan: versi EXE/Setup sudah menyatukan semuanya, jadi "
            "tidak perlu install apa pun.".format(
                cek("pynput"), cek("PIL"), cek("cv2")))
        messagebox.showinfo(APP_NAME, pesan)

    def _buka_panduan(self):
        path = os.path.join(app_dir(), "PANDUAN.txt")
        try:
            if sys.platform == "win32":
                os.startfile(path)
            elif sys.platform == "darwin":
                os.system('open "{}"'.format(path))
            else:
                os.system('xdg-open "{}"'.format(path))
        except Exception:
            messagebox.showinfo(APP_NAME,
                                "Buka file ini secara manual:\n" + path)

    def _tentang(self):
        messagebox.showinfo(
            APP_NAME,
            "{} v{} - Macro Studio Edition\n\n"
            "DUA MODE dalam satu aplikasi:\n\n"
            "1. STUDIO MAKRO (baru v5.0) - editor alur kerja bebas\n"
            "ala Jitbit Macro Recorder: semua jenis aksi jadi menu\n"
            "tersendiri di atas (+ Klik, + Jeda, + Cari Gambar,\n"
            "+ Ketik Teks, + Tekan Tombol, + Scroll, + Ulangi) dan\n"
            "tabel kosong di bawahnya untuk menyusun alur sendiri.\n\n"
            "2. ALUR CUTMOTIONS (A-J) - uploader batch CutMotions:\n"
            "PILIH VIDEO (v6.1, tanpa pilih folder - nama tersimpan\n"
            "otomatis, dipakai di caption, lalu daftarnya hilang\n"
            "sendiri setelah selesai) > Jadwal (A-E) > Tambah video\n"
            "(F-H2) > Caption per baris (I) > Submit (J).\n\n"
            "v6.2: tab STUDIO MAKRO kini punya kartu VIDEO & CAPTION\n"
            "sendiri (pilih video, caption dasar, tanggal-jam rilis)\n"
            "sebagai sumber langkah ISI TANGGAL-JAM & ISI VIDEO &\n"
            "CAPTION - pilih sumbernya: Otomatis / Studio / CutMotions.\n\n"
            "Maksimal {} video sekali jalan (aturan situs).\n"
            "Login dilakukan manual - tidak ada data akun yang disimpan."
            .format(APP_NAME, APP_VERSION, MAX_BATCH))

    # ================== SIMPAN / BUKA PROFIL ==================
    def _simpan_profil(self):
        self._simpan_sebagai()

    def _buka_profil(self):
        f = filedialog.askopenfilename(
            title="Buka profil makro",
            filetypes=[("Profil makro", "*.json"), ("Semua file", "*.*")])
        if not f:
            return
        try:
            with open(f, "r", encoding="utf-8") as s:
                data = json.load(s)
        except Exception as e:
            messagebox.showerror(APP_NAME,
                                 "Gagal membaca profil:\n" + str(e))
            return
        self._undo_push()   # v7.3: isi lama bisa di-undo bila beda
        self._terapkan_data(data)
        self._save_settings()
        self.profil_terakhir = f   # v7.3: ingat path utk SIMPAN (Ctrl+S)
        self._set_status("Profil dimuat: {}".format(f), C_GREEN)

    # ================== SIMPAN / SIMPAN SEBAGAI v7.3 ==================
    def _simpan_cepat(self):
        """v7.3: SIMPAN (Ctrl+S) - tulis langsung ke file profil
        terakhir tanpa dialog; bila belum pernah simpan/buka, otomatis
        beralih ke SIMPAN SEBAGAI."""
        if not self.profil_terakhir:
            return self._simpan_sebagai()
        try:
            with open(self.profil_terakhir, "w", encoding="utf-8") as d:
                json.dump(self._kumpulkan_data(), d, indent=2,
                          ensure_ascii=False)
            self._set_status("Profil tersimpan: {}".format(
                self.profil_terakhir), C_GREEN)
        except Exception as e:
            messagebox.showerror(APP_NAME,
                                 "Gagal menyimpan profil:\n" + str(e))

    def _simpan_sebagai(self):
        """v7.3: SIMPAN SEBAGAI (Ctrl+Shift+S) - pilih file baru lalu
        tulis seluruh pengaturan + langkah tab ini ke sana."""
        self._save_settings()
        f = filedialog.asksaveasfilename(
            title="Simpan profil makro (posisi + pengaturan)",
            defaultextension=".json",
            initialfile="profil_{}.json".format(
                datetime.datetime.now().strftime("%Y%m%d")),
            filetypes=[("Profil makro", "*.json")])
        if f:
            try:
                with open(SETTINGS_FILE, "r", encoding="utf-8") as s:
                    data = json.load(s)
                with open(f, "w", encoding="utf-8") as d:
                    json.dump(data, d, indent=2, ensure_ascii=False)
                self.profil_terakhir = f   # v7.3: ingat utk Ctrl+S
                self._set_status("Profil tersimpan: {}".format(f),
                                 C_GREEN)
            except Exception as e:
                messagebox.showerror(APP_NAME,
                                     "Gagal menyimpan profil:\n" + str(e))

    # ================== BANTUAN UI (THREAD-SAFE) ==================
    def _set_status(self, msg, color=C_GREEN):
        def do():
            try:
                self.lbl_status.config(text=msg, fg=color)
            except Exception:
                pass
        self.root.after(0, do)

    def _set_progress(self, msg):
        def do():
            try:
                self.lbl_status.config(text=msg, fg=C_BLUE)
            except Exception:
                pass
        self.root.after(0, do)

    def _sleep(self, seconds):
        """Tidur yang bisa dibatalkan kapan saja lewat tombol stop."""
        end = time.time() + seconds
        while not self.stop_event.is_set():
            remain = end - time.time()
            if remain <= 0:
                break
            time.sleep(min(0.05, remain))

    # ================== MULAI / BERHENTI ==================
    def _snapshot(self):
        """Ambil seluruh pengaturan sekarang untuk dipakai worker."""
        V = self.vars
        return {
            "videos": list(self.video_terpilih),   # v6.1: path lengkap
            "jumlah": V["jumlah"].get().strip(),
            "caption": V["caption"].get(),
            # v7.3: URUTAN CAPTION ikut snapshot (True = Video - Caption)
            "caption_video_dulu": (V["urutan_caption"].get()
                                   == CAPTION_URUTAN_OPSI[1]),
            "mundur": V["mundur"].get().strip(),
            "jeda_dialog": V["jeda_dialog"].get().strip(),
            "jeda_langkah": V["jeda_langkah"].get().strip(),
            "tunggu": V["tunggu"].get().strip(),
            "putaran": V["putaran"].get().strip(),   # v6.7
            "skip": bool(V["skip_uploaded"].get()),
            "skip_jadwal": bool(V["skip_jadwal"].get()),
            "pakai_gambar": bool(V["pakai_gambar"].get()),
            "gambar": V["gambar_ref"].get().strip(),
            "radius": int(_angka(V["radius"].get(), 300, 50, 2000)),
            "kemiripan": _angka(V["kemiripan"].get(), 0.8, 0.5, 0.99),
            "tanggal": V["tanggal"].get().strip(),
            "klik_bebas1": V["klik_bebas1"].get().strip(),
            "scroll_bebas1": V["scroll_bebas1"].get().strip(),
            "arah_scroll": V["arah_scroll"].get(),
            "klik_bebas2": V["klik_bebas2"].get().strip(),
            "jarak_baris": V["jarak_baris"].get().strip(),
            "klik_submit": V["klik_submit"].get().strip(),
            "auto_kirim": bool(V["auto_kirim"].get()),
            "ketik_nama": bool(V["ketik_nama"].get()),   # v6.0
            "klik_ocr": bool(V["klik_ocr"].get()),       # v8.0
            "baca_ocr": bool(V["baca_ocr"].get()),       # v6.3
            "ocr_area": (list(self.ocr_area) if self.ocr_area else None),
            "posisi": {k: (list(v) if v else None)
                       for k, v in self.posisi.items()},
            "slot_mati": set(self.slot_mati),   # v5.9: A-J yang dihapus
            "jeda_per": dict(self.jeda_per),
            "jeda_klik_per": dict(self.jeda_klik_per),
            "gambar_langkah": {k: dict(v)
                               for k, v in self.gambar_langkah.items()},
            "langkah_extra": [
                json.loads(json.dumps(e)) if isinstance(e, dict) else e
                for e in self.langkah_extra],
            "caption_only": False,
        }

    def _start(self):
        if self.running:
            return
        if not PYNPUT_OK:
            messagebox.showerror(
                APP_NAME, "Library pynput belum terpasang.\n\n"
                          "Buka CMD lalu jalankan:\n  pip install pynput")
            return
        if self.shell is not self:
            lain = self.shell.tab_lain(self)
            if lain is not None and lain.running:
                messagebox.showwarning(
                    APP_NAME,
                    "STUDIO MAKRO sedang menjalankan alurnya.\n\n"
                    "Tunggu sampai selesai atau tekan F7 dulu.")
                return
        snap = self._snapshot()
        # v8.3.9: reset penanda anti-pilih-ulang di runner CUTMOTIONS
        # juga (dulu hanya runner Studio - penanda basi run sebelumnya
        # bisa melewati PILIH+OCR & membuat caption video pertama
        # kosong - laporan user v8.3.8).
        self.pilih_ocr_titik_terakhir = None
        self.pilih_ocr_dialog_terakhir = None
        # v8.4.0: cache nama terpakai DIRESET tiap run baru (laporan
        # user: caption proses kedua masih memakai nama proses
        # pertama) - tiap F6 mulai dari nama pertama box lagi.
        self.nama_video_terpakai = set()
        # v7.3: pasang URUTAN CAPTION utk mesin (dari snapshot tab ini)
        set_urutan_caption(bool(snap.get("caption_video_dulu")))
        # v5.9: validasi PER KOLOM - pesan error menunjuk kolom yang
        # salah; kolom kosong otomatis dipakai nilai standarnya; koma
        # diterima sebagai desimal. Dulu: 1 kolom salah/kosong (mis.
        # MUNDUR) langsung dilaporkan sebagai "JUMLAH VIDEO dan
        # pengaturan WAKTU harus diisi dengan angka" walau kolom itu
        # sudah diisi - user bingung.
        try:
            jumlah = _baca_angka("JUMLAH VIDEO",
                                 snap["jumlah"], None, bulat=True)
            mundur = _baca_angka("MUNDUR SEBELUM MULAI",
                                 snap["mundur"], 5, bulat=True)
            jeda_dialog = _baca_angka("JEDA BUKA DIALOG/EDITOR",
                                      snap["jeda_dialog"], 2)
            jeda_langkah = _baca_angka("JEDA ANTAR LANGKAH (default)",
                                       snap["jeda_langkah"], 1)
            tunggu = _baca_angka("TUNGGU UPLOAD PER VIDEO",
                                 snap["tunggu"], 60)
            putaran = _baca_angka("ULANGI SEMUA (PUTARAN)",
                                  snap["putaran"], 1, bulat=True)
        except ValueError as e:
            nama, isian = e.args[0]
            messagebox.showwarning(
                APP_NAME,
                "Kolom {} berisi \"{}\" - bukan angka yang benar.\n\n"
                "Perbaiki kolom itu di kartu WAKTU & UNGGAH (angka "
                "boleh pakai koma, mis. 1,5). Kolom yang dibiarkan "
                "kosong otomatis dipakai nilai standarnya.".format(
                    nama, isian))
            return
        if jumlah is None:
            messagebox.showwarning(
                APP_NAME,
                "JUMLAH VIDEO belum diisi.\n\nIsi angkanya dulu di "
                "kartu VIDEO & CAPTION (mis. 5).")
            return
        if jumlah < 1:
            messagebox.showwarning(APP_NAME, "Jumlah video minimal 1.")
            return
        if jumlah > MAX_BATCH:
            if not messagebox.askyesno(
                    APP_NAME,
                    "Jumlah {} melebihi batas situs CutMotions "
                    "(maksimal {} video sekali jalan).\n\n"
                    "Lanjut dengan {} video pertama saja?".format(
                        jumlah, MAX_BATCH, MAX_BATCH)):
                return
            jumlah = MAX_BATCH
        videos = list(snap.get("videos") or [])
        # v8.1: KLIK + OCR - kartu boleh KOSONG (nama diambil dari
        # dialog lewat klik + OCR), asal checkbox KLIK + OCR aktif
        klik_kosong = bool(snap.get("klik_ocr")) and not videos
        if not videos and not klik_kosong:
            messagebox.showwarning(
                APP_NAME,
                "Belum ada video dipilih.\n\nKlik PILIH VIDEO... di "
                "kartu VIDEO & CAPTION, lalu pilih satu atau banyak "
                "file videonya (tidak perlu memilih folder lagi). "
                "Atau aktifkan KLIK + OCR supaya kartu boleh kosong.")
            return
        hilang = [p for p in videos if not os.path.isfile(p)]
        if hilang:
            if not messagebox.askyesno(
                    APP_NAME,
                    "{} file video tidak ketemu (dipindah/diganti "
                    "nama?):\n- {}\n\n"
                    "Buang dari daftar dan lanjut dengan sisanya?"
                    .format(len(hilang),
                            "\n- ".join(os.path.basename(p)
                                        for p in hilang[:10]))):
                return
            videos = [p for p in videos if p not in hilang]
            if not videos:
                messagebox.showwarning(
                    APP_NAME,
                    "Semua video terpilih tidak ketemu. Pilih ulang "
                    "videonya lewat PILIH VIDEO...")
                return
            self._set_video_list(videos)
        # ---- posisi wajib sesuai alur A-J ----
        lewati_jadwal = snap["skip_jadwal"]
        slot_mati = snap.get("slot_mati") or set()
        for kunci, label, wajib, _ket in POSISI_DEF:
            if not wajib:
                continue
            if lewati_jadwal and kunci in SLOT_JADWAL:
                continue
            if kunci == "pos_submit" and not snap["auto_kirim"]:
                continue
            if kunci in slot_mati:      # v5.9: langkah yang dihapus
                continue                # tidak lagi mewajibkan posisi
            # v6.0: bila KETIK NAMA FILE aktif, posisi H (video
            # pertama) tidak dipakai - aplikasi mengetik nama file
            # langsung di kotak 'Nama file' dialog
            if kunci == "pos_video" and snap.get("ketik_nama"):
                continue
            if not snap["posisi"].get(kunci):
                messagebox.showwarning(
                    APP_NAME,
                    "Posisi {} belum diatur.\n\n"
                    "Klik barisnya di tabel LANGKAH MAKRO, lalu klik "
                    "AMBIL (atau isi X,Y manual).".format(label))
                return
        # ---- v4.2: validasi salinan langkah (posisi boleh kosong) ----
        # v5.5: langkah gaya Studio dilewati dengan pesan bila tak lengkap
        kosong = [str(e.get("label") or e.get("uid"))
                  for e in snap["langkah_extra"]
                  if not e.get("jenis") and not e.get("posisi")]
        if kosong:
            if not messagebox.askyesno(
                    APP_NAME,
                    "Ada salinan langkah yang posisinya belum diatur:\n- "
                    + "\n- ".join(kosong)
                    + "\n\nLanjut saja? (salinan itu dilewati saat jalan)"):
                return
        # ---- v4.2: validasi pencarian gambar per langkah ----
        def _aktif_gambar(cfg):
            return bool(cfg and cfg.get("aktif"))
        ada_gambar = any(_aktif_gambar(c)
                         for c in snap["gambar_langkah"].values())
        ada_gambar = ada_gambar or any(
            _aktif_gambar(e.get("gambar"))
            for e in snap["langkah_extra"] if not e.get("jenis"))
        # v5.5: langkah CARI GAMBAR gaya Studio juga butuh opencv
        ada_gambar = ada_gambar or any(
            e.get("jenis") == "GAMBAR"
            for e in snap["langkah_extra"])
        if ada_gambar:
            if not CV_OK:
                if not messagebox.askyesno(
                        APP_NAME,
                        "opencv-python belum terpasang sehingga pencarian "
                        "gambar tidak bisa dipakai.\n\n"
                        "Lanjut dengan KLIK BIASA di semua titik?"):
                    return
                for c in snap["gambar_langkah"].values():
                    c["aktif"] = False
                for e in snap["langkah_extra"]:
                    if e.get("gambar"):
                        e["gambar"]["aktif"] = False
            else:
                rusak = []
                for k, c in snap["gambar_langkah"].items():
                    if _aktif_gambar(c):
                        p = str(c.get("path") or "")
                        if not p or not os.path.isfile(p):
                            rusak.append(LABEL_POSISI.get(k, k))
                for e in snap["langkah_extra"]:
                    if e.get("jenis") == "GAMBAR":
                        p = str((e.get("gambar") or {}).get("path") or "")
                        if not p or not os.path.isfile(p):
                            rusak.append(str(e.get("label")
                                             or e.get("uid")))
                    elif _aktif_gambar(e.get("gambar")):
                        p = str((e.get("gambar") or {}).get("path") or "")
                        if not p or not os.path.isfile(p):
                            rusak.append(str(e.get("label")
                                             or e.get("uid")))
                if rusak:
                    messagebox.showwarning(
                        APP_NAME,
                        "Pencarian gambar aktif tapi file gambarnya tidak "
                        "ditemukan pada langkah:\n- "
                        + "\n- ".join(rusak)
                        + "\n\nPilih ulang gambar (PILIH/POTONG GAMBAR) "
                          "pada langkah itu.")
                    return
        # ---- tanggal-jam rilis (D) ----
        tgl = parse_tanggal(snap["tanggal"])
        if tgl is None:
            messagebox.showwarning(
                APP_NAME, "Format TANGGAL & JAM salah.\n\nContoh yang "
                          "benar:\n  2026-09-10 02:05:01")
            return
        snap["tanggal"] = tgl
        # ---- angka pelengkap alur ----
        klik_b1 = int(_angka(snap["klik_bebas1"], 0, 0, 500))
        scroll_b1 = int(_angka(snap["scroll_bebas1"], 0, 0, 50))
        klik_b2 = int(_angka(snap["klik_bebas2"], 0, 0, 20))
        jarak = int(_angka(snap["jarak_baris"], 85, 10, 2000))
        klik_sub = int(_angka(snap["klik_submit"], 1, 1, 10))
        snap["klik_bebas1"] = klik_b1
        snap["scroll_bebas1"] = scroll_b1
        snap["klik_bebas2"] = klik_b2
        snap["jarak_baris"] = jarak
        snap["klik_submit"] = klik_sub
        if mundur < 0 or mundur > 60:
            messagebox.showwarning(APP_NAME,
                                   "MUNDUR SEBELUM MULAI harus 0-60 detik.")
            return
        if jeda_dialog < 0.5:
            messagebox.showwarning(
                APP_NAME, "JEDA BUKA DIALOG/EDITOR minimal 0.5 detik "
                          "supaya dialog/editor sempat terbuka.")
            return
        if tunggu < 0:
            tunggu = 0
        # v6.7: ULANGI SEMUA (PUTARAN) harus 1-999
        if putaran < 1 or putaran > 999:
            messagebox.showwarning(
                APP_NAME,
                "ULANGI SEMUA (PUTARAN) harus diisi angka 1-999.\n\n"
                "Isi 1 = jalan sekali seperti biasa. Isi 3 = setelah "
                "langkah terakhir selesai, semua proses otomatis "
                "diulang dari langkah pertama sampai 3 putaran.")
            return
        # ---- susun daftar video yang mau diupload (v6.1: dari
        #      daftar video TERPILIH, urutan = urutan pilihan) ----
        semua = list(videos)
        if snap["skip"]:
            sudah = self._riwayat_video()
            semua = [p for p in semua
                     if os.path.basename(p) not in sudah]
        if not semua and not klik_kosong:
            riw = self.riwayat.get(self._kunci_riwayat(), [])
            if riw and messagebox.askyesno(
                    APP_NAME,
                    "Semua video terpilih sudah terupload.\n\n"
                    "Mau lanjut LANGSUNG KE FASE CAPTION untuk {} video "
                    "terakhir? (jadwal & tambah video dilewati)".format(
                        min(jumlah, len(riw)))):
                jumlah = min(jumlah, len(riw))
                snap["caption_only"] = True
            else:
                return
        elif klik_kosong:
            # v8.1: kartu kosong - antrian diisi NANTI oleh hasil
            # bacaan KLIK + OCR di langkah H
            snap["antrian"] = []
        else:
            snap["antrian"] = semua[:jumlah]
        # ---- cek panjang caption ----
        if snap["caption_only"]:
            riw = self.riwayat.get(self._kunci_riwayat(), [])
            cek_caption = list(riw[-jumlah:])
        else:
            cek_caption = snap.get("antrian", [])
        terpanjang = 0
        for f in cek_caption:
            terpanjang = max(terpanjang,
                             len(compose_caption(snap["caption"], f)))
        if terpanjang > JUDUL_MAX:
            if not messagebox.askyesno(
                    APP_NAME,
                    "Ada caption melebihi {} karakter (batas judul video "
                    "situs).\nTerpanjang: {} karakter.\n\n"
                    "Lanjut saja? (situs bisa memotong / menolak)".format(
                        JUDUL_MAX, terpanjang)):
                return
        # ---- v6.3: validasi BACA NAMA VIDEO DI LAYAR (OCR) ----
        if bool(snap.get("baca_ocr")):
            if not (isinstance(snap.get("ocr_area"), (list, tuple))
                    and len(snap.get("ocr_area") or ()) == 4):
                messagebox.showwarning(
                    APP_NAME,
                    "BACA NAMA VIDEO DI LAYAR aktif tapi AREA NAMA BARIS 1 "
                    "belum dipilih.\n\nKlik tombol 'PILIH AREA NAMA...' di "
                    "kartu VIDEO & CAPTION, lalu SERET kotak TEPAT di atas "
                    "TULISAN NAMA video baris paling atas di situs.")
                return
            if ocr_engine_aktif() is None:
                if not messagebox.askyesno(
                        APP_NAME,
                        "Mesin OCR belum terpasang sehingga BACA NAMA DI "
                        "LAYAR tidak bisa jalan (caption akan memakai "
                        "urutan daftar video seperti biasa).\n\n"
                        "Install sekali saja lewat CMD:\n"
                        "  pip install rapidocr-onnxruntime\n\n"
                        "Lanjut tanpa OCR?"):
                    return
        self._save_settings()
        self.stop_event.clear()
        self.running = True
        self.btn_start.config(state="disabled")
        self.btn_stop.config(state="normal")
        threading.Thread(target=self._worker,
                         args=(snap, jumlah, mundur, jeda_dialog,
                               jeda_langkah, tunggu, putaran),
                         daemon=True).start()

    # ================== BANTUAN SCROLL & KLIK ==================
    def _scroll_top(self):
        try:
            self.mouse.scroll(0, 40)
        except Exception:
            pass

    def _scroll_bottom(self):
        try:
            self.mouse.scroll(0, -80)
        except Exception:
            pass

    def _klik(self, pos):
        self.mouse.position = (pos[0], pos[1])
        time.sleep(0.2)
        self.mouse.click(Button.left, 1)

    def _klik_off(self, pos, dy=0):
        """Klik pada posisi (x, y + dy) - untuk baris video ke-n."""
        self._klik((int(pos[0]), int(pos[1]) + int(dy)))

    def _jeda_sebelum(self, snap, kunci):
        """Jeda sebelum langkah: per langkah (kolom JEDA) jika diubah,
        kalau tidak pakai JEDA ANTAR LANGKAH global."""
        return max(0.0, float(snap["jeda_per"].get(
            kunci, _angka(snap["jeda_langkah"], 1.0))))

    # ================== MESIN OTOMATIS ==================
    def _cari_gambar_langkah(self, snap, cfg, titik, jeda_dialog, nama=""):
        """Dukungan pencarian gambar opsional untuk SATU langkah.

        Kembalikan (aksi, nilai):
          ("klik", titik)  -> klik titik itu (pusat gambar ketemu /
                              fallback titik X,Y langkah)
          ("pindah", None) -> mouse sudah DIPINDAH ke gambar, TANPA klik
          ("skip", None)   -> langkah ini dilewati
          ("stop", pesan)  -> alur harus dihentikan
        """
        if not cfg or not cfg.get("aktif"):
            return "klik", titik
        if not titik:
            self._set_status("Titik acuan {} belum diatur - langkah "
                             "dilewati.".format(nama), C_ORANGE)
            return "skip", None
        path = str(cfg.get("path") or "").strip()
        if not path or not os.path.isfile(path) or not CV_OK:
            self._set_status("Cari gambar {} tidak bisa jalan (file "
                             "gambar/opencv tidak ada) - pakai klik "
                             "titik biasa.".format(nama), C_ORANGE)
            return "klik", titik
        radius = snap["radius"]
        if str(cfg.get("radius") or "").strip():
            radius = int(_angka(cfg.get("radius"), snap["radius"],
                                50, 2000))
        mirip = snap["kemiripan"]
        if str(cfg.get("mirip") or "").strip():
            mirip = _angka(cfg.get("mirip"), snap["kemiripan"], 0.5, 0.99)
        hasil = None
        pesan = ""
        # v6.8: mode "Tunggu sampai ketemu" - pencarian TANPA batas
        # waktu (tidak lagi 3x percobaan); tetap bisa dihentikan
        # lewat tombol/hotkey stop (stop_event dicek tiap putaran).
        pilihan = str(cfg.get("gagal") or "Klik titik X,Y")
        tunggu = pilihan == "Tunggu sampai ketemu"
        percobaan = 0
        while True:
            percobaan += 1
            if tunggu and self.stop_event.is_set():
                return "stop", ("Dihentikan saat MENUNGGU gambar {} "
                                "(tidak pernah ketemu). {}".format(
                                    nama, pesan))
            if tunggu:
                self._set_status(
                    "MENUNGGU gambar '{}' dalam radius {} px "
                    "(percobaan {}, TANPA batas waktu - tekan STOP "
                    "untuk berhenti)...".format(
                        os.path.basename(path), radius, percobaan),
                    C_ORANGE)
            else:
                self._set_status(
                    "Cari gambar '{}' dalam radius {} px (percobaan "
                    "{}/3, multi-skala)...".format(
                        os.path.basename(path), radius, percobaan),
                    C_GREEN)
            hasil, pesan = cari_di_layar(path, titik[0], titik[1],
                                         radius, mirip)
            if hasil:
                break
            if not tunggu and percobaan >= 3:
                break
            self._sleep(jeda_dialog)
        if hasil:
            x, y, skor = hasil
            if str(cfg.get("aksi")) == "Pindah saja":
                try:
                    self.mouse.position = (x, y)
                except Exception:
                    pass
                self._set_status(
                    "Gambar {} KETEMU di ({}, {}) - kemiripan {:.0%} - "
                    "mouse DIPINDAH tanpa klik.".format(nama, x, y, skor),
                    C_GREEN)
                return "pindah", None
            self._set_status(
                "Gambar {} KETEMU di ({}, {}) - kemiripan {:.0%} - "
                "diklik.".format(nama, x, y, skor), C_GREEN)
            return "klik", (x, y)
        # ---- gambar tidak ketemu (mode NON-tunggu, 3 percobaan) ----
        # (mode "Tunggu sampai ketemu" hanya keluar loop saat ketemu /
        # dihentikan user, jadi tidak pernah sampai ke sini)
        if pilihan == "Stop alur":
            return "stop", ("Dihentikan: gambar referensi {} tidak ketemu "
                            "3x. {}".format(nama, pesan))
        if pilihan == "Lewati langkah":
            self._set_status("Gambar {} tidak ketemu - langkah dilewati "
                             "({}).".format(nama, pesan), C_ORANGE)
            return "skip", None
        self._set_status("Gambar {} tidak ketemu - pakai klik titik X,Y "
                         "({}).".format(nama, pesan), C_ORANGE)
        return "klik", titik

    def _langkah_klik(self, snap, kunci, titik, jeda_dialog, geser=0,
                      cfg=None, nama=""):
        """Klik satu titik dengan pencarian gambar opsional.

        Kembalikan (aksi, nilai):
          ("klik", titik)  - titik sudah DIKLIK (bila titik valid)
          ("pindah", None) - mouse dipindah, TIDAK diklik
          ("skip", None)   - langkah dilewati
          ("stop", pesan)  - alur dihentikan (status sudah diset)
        """
        # v5.9: langkah bawaan yang DIHAPUS user (slot_mati) dilewati
        # tanpa diklik - aksi lanjutan blok itu (ketik tanggal, Shift+
        # panah, dll) ikut aman karena semuanya menunggu aksi "klik"
        if kunci in (snap.get("slot_mati") or ()):
            self._set_status("Langkah {} DILEWATI (sudah dihapus dari "
                             "alur).".format(nama or kunci), C_ORANGE)
            return "skip", None
        if cfg is None:
            cfg = snap["gambar_langkah"].get(kunci)
        aksi, nilai = self._cari_gambar_langkah(snap, cfg, titik,
                                                jeda_dialog, nama)
        if aksi == "stop":
            self._finish(str(nilai), warn=True)
            return "stop", nilai
        if aksi in ("pindah", "skip"):
            return aksi, None
        if nilai is None:
            return "skip", None
        self._klik_off(nilai, geser)
        return "klik", nilai

    def _ekstra_setelah(self, ekstra_all, anchor):
        """Salinan langkah yang menempel setelah `anchor` (berantai)."""
        hasil = []

        def walk(a):
            for e in ekstra_all:
                if e.get("setelah") == a and e not in hasil:
                    hasil.append(e)
                    walk(e.get("uid"))

        walk(anchor)
        return hasil

    def _jalankan_ekstra(self, snap, daftar, jumlah, jeda_dialog,
                         jeda_langkah, geser=0, caption_final=None,
                         idx_caption=0, daftar_caption=None):
        """Jalankan salinan langkah + LANGKAH STUDIO (v5.5) sesuai jenis.

        v5.5: rantai bisa berisi langkah gaya Studio Makro (KLIK,
        JEDA, CARI GAMBAR, KETIK, TANGGAL-JAM, VIDEO+CAPTION, TOMBOL,
        SCROLL, CATATAN) dan blok ULANGI-MULAI ... ULANGI-AKHIR yang
        mengulang sepotong rantai di antaranya.
        """
        if not daftar:
            return
        ctx = {
            "caption": snap.get("caption", ""),
            "videos": list(daftar_caption or []),
            "jumlah": int(jumlah),
            "tanggal": str(snap.get("tanggal") or ""),
            "caption_final": caption_final,
            "geser": int(geser or 0),
            "idx_caption": int(idx_caption or 0),
        }
        loop_stack = []
        i = 0
        aman = 0
        n = len(daftar)
        while i < n:
            if self.stop_event.is_set():
                return
            aman += 1
            if aman > 200000:
                self.stop_event.set()
                self._finish("Dihentikan: rantai langkah tambahan terlalu "
                             "panjang (kemungkinan ULANGI tanpa akhir).",
                             warn=True)
                return
            ek = daftar[i]
            jenis = str(ek.get("jenis") or "")
            if jenis == "LOOP_MULAI":
                if ek.get("ikut_video"):
                    n_loop = len(ctx["videos"]) or int(ctx["jumlah"])
                else:
                    n_loop = int(_angka(ek.get("jumlah_loop"), 2, 0,
                                        100000))
                if n_loop <= 0:
                    j = cari_akhir_loop(daftar, i)
                    i = (j + 1) if j >= 0 else i + 1
                    continue
                loop_stack.append({"mulai": i, "sisa": n_loop, "idx": 0})
                i += 1
                continue
            if jenis == "LOOP_AKHIR":
                if loop_stack:
                    top = loop_stack[-1]
                    top["sisa"] -= 1
                    top["idx"] += 1
                    if top["sisa"] > 0:
                        i = top["mulai"] + 1
                        continue
                    loop_stack.pop()
                i += 1
                continue
            if jenis in JENIS_STUDIO:
                self._eksekusi_studio(ek, ctx, loop_stack)
                i += 1
                continue
            # ---- salinan lama (posisi + aksi per jenis slot) ----
            nama = str(ek.get("label") or ek.get("uid"))
            kind = str(ek.get("sumber") or "")
            titik = ek.get("posisi")
            if not titik:
                self._set_status("{} dilewati (posisi belum diatur)."
                                 .format(nama), C_ORANGE)
                i += 1
                continue
            self._sleep(max(0.0, float(ek.get("jeda", 1.0))))
            params = ek.get("params") or {}
            aksi, _nil = self._langkah_klik(
                snap, None, titik, jeda_dialog, geser=geser,
                cfg=ek.get("gambar") or {}, nama=nama)
            if aksi == "stop":
                self.stop_event.set()
                return
            if aksi in ("pindah", "skip"):
                i += 1
                continue
            jk_e = max(0.05, float(ek.get("jeda_klik", 0.3)))
            # klik pertama sudah dilakukan -> aksi tambahan per jenis:
            if kind == "pos_tanggal":
                time.sleep(0.3)
                with self.kb.pressed(Key.ctrl):
                    self.kb.press("a")
                    self.kb.release("a")
                time.sleep(0.15)
                self.kb.type(str(params.get("teks") or snap["tanggal"]))
            elif kind == "pos_bebas1":
                sisa = int(_angka(params.get("klik"), 1, 0, 500)) - 1
                for _ in range(max(0, sisa)):
                    if self.stop_event.is_set():
                        break
                    self._klik(titik)
                    time.sleep(jk_e)
                n_scroll = int(_angka(params.get("scroll"), 0, 0, 50))
                arah = -3 if snap["arah_scroll"] == "Naik" else 3
                for _ in range(n_scroll):
                    if self.stop_event.is_set():
                        break
                    try:
                        self.mouse.scroll(0, arah)
                    except Exception:
                        pass
                    time.sleep(jk_e)
            elif kind == "pos_video":
                if jumlah > 1:
                    time.sleep(0.3)
                    jeda_panah = max(0.05, jk_e)
                    with self.kb.pressed(Key.shift):
                        for _ in range(jumlah - 1):
                            self.kb.press(Key.down)
                            self.kb.release(Key.down)
                            time.sleep(jeda_panah)
            elif kind == "pos_bebas2":
                sisa = int(_angka(params.get("klik"), 1, 0, 20)) - 1
                for _ in range(max(0, sisa)):
                    if self.stop_event.is_set():
                        break
                    self._klik(titik)
                    time.sleep(jk_e)
            elif kind == "pos_submit":
                sisa = int(_angka(params.get("klik"), 1, 1, 10)) - 1
                for _ in range(max(0, sisa)):
                    if self.stop_event.is_set():
                        break
                    self._klik(titik)
                    time.sleep(jk_e)
            elif kind == "pos_judul" and caption_final:
                time.sleep(0.3)
                with self.kb.pressed(Key.ctrl):
                    self.kb.press("a")
                    self.kb.release("a")
                time.sleep(0.15)
                self.kb.type(caption_final)
            self._sleep(jeda_langkah)
            i += 1

    def _eksekusi_studio(self, l, ctx, loop_stack):
        """v5.5: jalankan satu langkah gaya Studio dalam alur A-J."""
        if not l.get("aktif", True):
            return
        idx = loop_stack[-1]["idx"] if loop_stack \
            else int(ctx.get("idx_caption") or 0)
        # v6.2: langkah ISI TANGGAL-JAM dengan sumber 'Studio Makro
        # (tab ini)' mengambil nilai dari kartu VIDEO & CAPTION Studio
        st = self.shell.tab_studio if self.shell is not self else None
        tanggal_studio = st.vars["tanggal"].get().strip() \
            if st is not None else ""
        hasil = studio_jalankan_langkah(
            self, l, idx, ctx.get("videos") or [],
            ctx.get("caption") or "", ctx.get("jumlah") or 0,
            ctx.get("tanggal") or "",
            geser_baris=int(ctx.get("geser") or 0),
            tanggal_studio=tanggal_studio)
        if hasil == "stop":
            # pastikan alur utama ikut berhenti (CARI GAMBAR gagal)
            self.stop_event.set()

    def _worker(self, snap, jumlah, mundur, jeda_dialog, jeda_langkah,
                tunggu, putaran=1):
        """v6.7: pembungkus ULANGI SEMUA (PUTARAN).

        Alur penuh (FASE 1-3 + Submit) dijalankan `putaran` kali
        berturut-turut; tiap putaran mulai LAGI dari langkah
        pertama. F7 tetap bisa menghentikan kapan saja.
        """
        total = putaran_bersih(putaran, 1)
        for ke in range(1, total + 1):
            hasil = self._jalankan_sekali(snap, jumlah, mundur,
                                          jeda_dialog, jeda_langkah,
                                          tunggu, ke, total)
            if hasil is None:
                return        # dihentikan/error - pesan sudah tampil
            pesan, n_cap = hasil
            if ke < total:
                self._set_status(
                    "PUTARAN {}/{} SELESAI ({} video) - mengulang semua "
                    "proses dari langkah pertama...".format(
                        ke, total, n_cap), C_ORANGE)
                self._sleep(1.0)
                if self.stop_event.is_set():
                    self._finish(
                        "{} putaran selesai (dihentikan sebelum "
                        "putaran berikutnya).".format(ke), warn=True)
                    return
                continue
            if total > 1:
                pesan += " Semua proses sudah diulang {} putaran " \
                         "penuh.".format(total)
            self._finish(pesan)

    def _jalankan_sekali(self, snap, jumlah, mundur, jeda_dialog,
                         jeda_langkah, tunggu, putaran_ke=1,
                         putaran_total=1):
        """Menjalankan SATU putaran alur penuh (v6.7 dipisah dari
        _worker supaya bisa diulang). Kembalikan (pesan_akhir,
        jumlah_video) kalau putaran selesai sampai tuntas, atau
        None kalau dihentikan/error (pesan sudah ditampilkan)."""
        try:
            pos = {k: tuple(v) for k, v in snap["posisi"].items() if v}
            caption_dasar = snap["caption"]
            kunci = self._kunci_riwayat()
            caption_only = bool(snap.get("caption_only"))
            antrian = snap.get("antrian", [])
            jk = snap["jeda_klik_per"]      # jeda antar klik per slot
            jp = snap["jeda_per"]           # jeda sebelum langkah per slot
            ekstra_all = [e for e in (snap.get("langkah_extra") or [])
                          if isinstance(e, dict)]

            def ekstra_setelah(anchor):
                return self._ekstra_setelah(ekstra_all, anchor)

            # ---- hitung mundur sebelum mulai ----
            # v6.7: putaran > 1 memakai MUNDUR sebagai jeda antar
            # putaran juga ("PUTARAN 2/3 - mulai lagi dari awal...")
            if mundur > 0:
                for s in range(mundur, 0, -1):
                    if self.stop_event.is_set():
                        self._finish("Dibatalkan sebelum mulai.", warn=True)
                        return
                    if putaran_total > 1:
                        pesan = ("PUTARAN {}/{} - mulai lagi dari "
                                 "langkah pertama dalam {{}} "
                                 "detik...".format(putaran_ke,
                                                  putaran_total))
                    elif caption_only:
                        pesan = ("Lanjut CAPTION dalam {} detik - buka "
                                 "halaman Rilis karya sekarang...")
                    else:
                        pesan = ("Mulai dalam {} detik - buka halaman "
                                 "Rilis karya CutMotions sekarang...")
                    self._set_status(pesan.format(s), C_ORANGE)
                    self._sleep(1.0)
            if putaran_total > 1:
                self._set_status(
                    "=== PUTARAN {} dari {} - semua proses diulang dari "
                    "langkah pertama ===".format(putaran_ke,
                                                 putaran_total), C_ORANGE)
                self._sleep(0.8)

            # =================================================
            # FASE 1 - JADWAL RILIS (A - E)
            # =================================================
            if not caption_only:
                if snap["skip_jadwal"]:
                    self._set_status("Langkah JADWAL (A-E) dilewati "
                                     "sesuai pengaturan.", C_ORANGE)
                else:
                    self._set_status(
                        "FASE 1/3 JADWAL RILIS - klik tombol 'Jadwal "
                        "rilis'... (jangan sentuh mouse/keyboard!)",
                        C_GREEN)
                    self._sleep(self._jeda_sebelum(snap, "pos_jadwal"))
                    aksi, _nil = self._langkah_klik(
                        snap, "pos_jadwal", pos["pos_jadwal"], jeda_dialog,
                        nama="A (jadwal rilis)")
                    if aksi == "stop":
                        return
                    self._jalankan_ekstra(snap, ekstra_setelah("pos_jadwal"),
                                          jumlah, jeda_dialog, jeda_langkah)
                    self._sleep(jeda_dialog)

                    if self.stop_event.is_set():
                        self._finish("Dihentikan saat fase jadwal.",
                                     warn=True)
                        return
                    self._set_status("Klik dropdown 'NEGARA'...", C_GREEN)
                    aksi, _nil = self._langkah_klik(
                        snap, "pos_negara", pos["pos_negara"], jeda_dialog,
                        nama="B (dropdown negara)")
                    if aksi == "stop":
                        return
                    self._jalankan_ekstra(snap, ekstra_setelah("pos_negara"),
                                          jumlah, jeda_dialog, jeda_langkah)
                    self._sleep(jeda_dialog)

                    # ---- C: pilih negara ----
                    if self.stop_event.is_set():
                        self._finish("Dihentikan sebelum memilih negara.",
                                     warn=True)
                        return
                    aksi, _nil = self._langkah_klik(
                        snap, "pos_pilih_neg", pos["pos_pilih_neg"],
                        jeda_dialog, nama="C (pilih negara)")
                    if aksi == "stop":
                        return
                    self._jalankan_ekstra(
                        snap, ekstra_setelah("pos_pilih_neg"),
                        jumlah, jeda_dialog, jeda_langkah)
                    self._sleep(max(0.0, jp.get(
                        "pos_pilih_neg", jeda_langkah)))

                    # ---- D: kolom tanggal + ketik tanggal-jam ----
                    if self.stop_event.is_set():
                        self._finish("Dihentikan sebelum mengisi tanggal.",
                                     warn=True)
                        return
                    self._set_status(
                        "Ketik tanggal-jam rilis: {}...".format(
                            snap["tanggal"]), C_GREEN)
                    aksi, _nil = self._langkah_klik(
                        snap, "pos_tanggal", pos["pos_tanggal"], jeda_dialog,
                        nama="D (kolom tanggal)")
                    if aksi == "stop":
                        return
                    if aksi == "klik":
                        time.sleep(0.3)
                        with self.kb.pressed(Key.ctrl):
                            self.kb.press("a")
                            self.kb.release("a")
                        time.sleep(0.15)
                        self.kb.type(snap["tanggal"])
                    self._jalankan_ekstra(snap, ekstra_setelah("pos_tanggal"),
                                          jumlah, jeda_dialog, jeda_langkah)
                    self._sleep(max(0.0, jp.get("pos_tanggal",
                                                jeda_langkah)))

                    # ---- E: OKE ----
                    if self.stop_event.is_set():
                        self._finish("Dihentikan sebelum klik OKE.",
                                     warn=True)
                        return
                    self._set_status("Klik 'OKE'...", C_GREEN)
                    aksi, _nil = self._langkah_klik(
                        snap, "pos_oke", pos["pos_oke"], jeda_dialog,
                        nama="E (tombol OKE)")
                    if aksi == "stop":
                        return
                    self._jalankan_ekstra(snap, ekstra_setelah("pos_oke"),
                                          jumlah, jeda_dialog, jeda_langkah)
                    self._sleep(max(0.0, jp.get("pos_oke", jeda_langkah))
                                + 0.5)

            # =================================================
            # FASE 2 - TAMBAH & PILIH VIDEO (F - H2)
            # =================================================
            if not caption_only:
                if self.stop_event.is_set():
                    self._finish("Dihentikan.", warn=True)
                    return
                self._set_status(
                    "FASE 2/3 TAMBAH VIDEO - klik '+ Tambah video'...",
                    C_GREEN)
                self._sleep(self._jeda_sebelum(snap, "pos_tambah"))
                aksi, _nil = self._langkah_klik(
                    snap, "pos_tambah", pos["pos_tambah"], jeda_dialog,
                    nama="F (tambah video)")
                if aksi == "stop":
                    return
                self._jalankan_ekstra(snap, ekstra_setelah("pos_tambah"),
                                      jumlah, jeda_dialog, jeda_langkah)
                self._sleep(jeda_dialog)

                # ---- G: klik bebas 1 + scroll ----
                if self.stop_event.is_set():
                    self._finish(
                        "Dihentikan setelah 'Tambah video'. Video belum "
                        "masuk - aman diulang dari awal.", warn=True)
                    return
                n_klik1 = snap["klik_bebas1"]
                n_scroll = snap["scroll_bebas1"]
                # v5.9: langkah G dihapus -> klik DAN scroll-nya skip
                if "pos_bebas1" in (snap.get("slot_mati") or ()):
                    n_klik1 = 0
                    n_scroll = 0
                if n_klik1 or n_scroll:
                    self._set_status(
                        "Klik bebas {}x + scroll {}x ({})...".format(
                            n_klik1, n_scroll, snap["arah_scroll"]),
                        C_GREEN)
                    arah = -3 if snap["arah_scroll"] == "Naik" else 3
                    sisa1 = 0
                    if n_klik1:
                        aksi, _nil = self._langkah_klik(
                            snap, "pos_bebas1", pos["pos_bebas1"],
                            jeda_dialog, nama="G (klik bebas 1)")
                        if aksi == "stop":
                            return
                        if aksi == "klik":
                            sisa1 = n_klik1 - 1
                    for _ in range(sisa1):
                        if self.stop_event.is_set():
                            break
                        self._klik(pos["pos_bebas1"])
                        time.sleep(max(0.05, jk.get("pos_bebas1", 0.3)))
                    for _ in range(n_scroll):
                        if self.stop_event.is_set():
                            break
                        try:
                            self.mouse.scroll(0, arah)
                        except Exception:
                            pass
                        time.sleep(max(0.05, jk.get("pos_bebas1", 0.3)))
                # v5.5: langkah tambahan setelah G tetap jalan walau
                # jumlah klik/scroll G = 0
                self._jalankan_ekstra(
                    snap, ekstra_setelah("pos_bebas1"), jumlah,
                    jeda_dialog, jeda_langkah)
                self._sleep(max(0.0, jp.get("pos_bebas1",
                                            jeda_langkah)))

                # ---- H: pilih video di dialog ----
                # v6.0: mode KETIK NAMA FILE (bawaan) - aplikasi
                # mengetik "nama1.mp4" "nama2.mp4" ... PERSIS sesuai
                # daftar caption ke kotak 'Nama file' dialog, jadi
                # video yang diupload PASTI sama dengan caption
                # (dulu: klik video pertama + Shift+panah - urutannya
                #  tergantung tampilan dialog & riwayat, sering BEDA
                #  dari daftar caption)
                if self.stop_event.is_set():
                    self._finish("Dihentikan di dialog pilih file.",
                                 warn=True)
                    return
                ketik_ok = bool(snap.get("ketik_nama")) and bool(antrian)
                if ketik_ok:
                    teks_dialog = nama_file_dialog(antrian)
                    self._set_status(
                        "Mengetik NAMA FILE {} video persis di kotak "
                        "'Nama file': {}".format(len(antrian),
                                                 teks_dialog), C_GREEN)
                    time.sleep(0.3)
                    try:
                        # Alt+N = fokus kotak 'Nama file' dialog
                        with self.kb.pressed(Key.alt):
                            self.kb.press("n")
                            self.kb.release("n")
                        time.sleep(0.35)
                        with self.kb.pressed(Key.ctrl):
                            self.kb.press("a")
                            self.kb.release("a")
                        time.sleep(0.15)
                        self.kb.type(teks_dialog)
                    except Exception as e:
                        self._set_status(
                            "Gagal mengetik nama file ({}). Lanjut "
                            "tombol Buka...".format(e), C_ORANGE)
                    # konfirmasi sendiri BILA H2 tidak akan mengklik
                    # tombol Buka (klik bebas 2 = 0 atau langkah H2
                    # sudah dihapus)
                    buka_sendiri = (int(snap["klik_bebas2"] or 0) <= 0
                                    or "pos_bebas2" in
                                    (snap.get("slot_mati") or ()))
                    if buka_sendiri:
                        time.sleep(0.3)
                        self.kb.press(Key.enter)
                        self.kb.release(Key.enter)
                        self._set_status(
                            "Enter dikirim - {} video sesuai daftar "
                            "caption dipilih.".format(len(antrian)),
                            C_GREEN)
                else:
                    # v8.0: KLIK + OCR - klik video pertama + SHIFT +
                    # panah bawah seperti biasa, LALU nama-nama video
                    # terselek dibaca otomatis (kotak 'File name'
                    # dialog via WM_GETTEXT, atau OCR baris biru
                    # terselek) dan dipakai sebagai nama video sesuai
                    # urutan pilihan - masuk antrean kartu, dipakai
                    # caption, lalu dilepas (aturan v6.1 di _finish).
                    self._set_status(
                        "Klik video pertama + tahan SHIFT + panah bawah "
                        "{}x (memilih {} video dari atas)...".format(
                            max(0, jumlah - 1), jumlah), C_GREEN)
                    aksi, _nil = self._langkah_klik(
                        snap, "pos_video", pos.get("pos_video"),
                        jeda_dialog, nama="H (video pertama)")
                    if aksi == "stop":
                        return
                    if aksi == "klik" and jumlah > 1:
                        time.sleep(0.3)
                        jeda_panah = max(0.05, jk.get("pos_video", 0.15))
                        with self.kb.pressed(Key.shift):
                            for _ in range(jumlah - 1):
                                self.kb.press(Key.down)
                                self.kb.release(Key.down)
                                time.sleep(jeda_panah)
                    # v8.0: tangkap NAMA video terselek -> antrean kartu
                    tangkap = []
                    cara_tangkap = ""
                    if snap.get("klik_ocr", True):
                        time.sleep(0.6)
                        tangkap = urai_nama_dialog(
                            baca_teks_kotak_dialog())
                        cara_tangkap = "kotak File name"
                        if not tangkap:
                            tangkap = ocr_baris_terselek_dialog()
                            cara_tangkap = "OCR baris terselek"
                    if tangkap:
                        antrian = list(tangkap)
                        jumlah = len(antrian)
                        self.video_terpilih = list(tangkap)
                        self._save_settings()
                        tampil = ", ".join(antrian[:5])
                        if len(antrian) > 5:
                            tampil += ", ... (total {} video)".format(
                                len(antrian))
                        self._set_status(
                            "KLIK + OCR ({}): {} video terselek masuk "
                            "otomatis ke daftar kartu VIDEO & CAPTION: "
                            "{}. Dipakai caption berurutan lalu "
                            "otomatis dilepas setelah selesai.".format(
                                cara_tangkap, len(antrian), tampil),
                            C_GREEN)
                        self.root.after(0, self._segarkan_kartu)
                    else:
                        if not antrian:
                            # v8.1: kartu kosong + tangkapan gagal ->
                            # tidak ada nama sama sekali, hentikan
                            self._finish(
                                "KLIK + OCR gagal membaca nama video "
                                "terselek dan kartu VIDEO & CAPTION "
                                "kosong - alur dihentikan. DIAGNOSA: "
                                "{}. Coba lagi dgn dialog tampilan "
                                "List/Details, atau isi kartu lewat "
                                "PILIH VIDEO.".format(diag_klik_ocr()),
                                warn=True)
                            return
                        self._set_status(
                            "KLIK + OCR: nama tidak terbaca ({}) - "
                            "caption memakai antrean kartu (cara "
                            "lama).".format(diag_klik_ocr()), C_ORANGE)
                self._jalankan_ekstra(snap, ekstra_setelah("pos_video"),
                                      jumlah, jeda_dialog, jeda_langkah)
                self._sleep(max(0.0, jp.get("pos_video", jeda_langkah)))

                # ---- H2: klik bebas 2 (tombol Buka) ----
                if self.stop_event.is_set():
                    self._finish("Dihentikan sebelum klik Buka.",
                                 warn=True)
                    return
                self._set_status(
                    "Klik bebas {}x (tombol 'Buka')...".format(
                        snap["klik_bebas2"]), C_GREEN)
                sisa2 = 0
                if snap["klik_bebas2"]:
                    aksi, _nil = self._langkah_klik(
                        snap, "pos_bebas2", pos["pos_bebas2"], jeda_dialog,
                        nama="H2 (klik bebas 2)")
                    if aksi == "stop":
                        return
                    if aksi == "klik":
                        sisa2 = snap["klik_bebas2"] - 1
                for _ in range(sisa2):
                    if self.stop_event.is_set():
                        break
                    self._klik(pos["pos_bebas2"])
                    time.sleep(max(0.05, jk.get("pos_bebas2", 0.3)))
                self._jalankan_ekstra(snap, ekstra_setelah("pos_bebas2"),
                                      jumlah, jeda_dialog, jeda_langkah)
                self._sleep(max(0.0, jp.get("pos_bebas2", jeda_langkah)))

                # ---- tunggu semua video selesai terupload ----
                total_tunggu = max(0.0, tunggu * jumlah)
                akhir = time.time() + total_tunggu
                while not self.stop_event.is_set():
                    sisa = akhir - time.time()
                    if sisa <= 0:
                        break
                    self._set_progress(
                        "FASE 2 UPLOAD {} video   |   menunggu: "
                        "{:.0f} dtk".format(jumlah, sisa))
                    time.sleep(min(0.5, sisa))
                if self.stop_event.is_set():
                    self._finish(
                        "Dihentikan saat menunggu upload. Cek dulu di "
                        "situs: kalau video sudah masuk semua, jalankan "
                        "F6 lagi - aplikasi menawarkan lanjut ke fase "
                        "caption.", warn=True)
                    return

                # ---- catat riwayat (tersimpan instan) ----
                # v6.1: riwayat menyimpan NAMA file (tanpa path) karena
                # video boleh berasal dari folder mana pun
                self.riwayat.setdefault(kunci, [])
                for nama_file in antrian:
                    nama_pendek = os.path.basename(nama_file)
                    if nama_pendek not in self.riwayat[kunci]:
                        self.riwayat[kunci].append(nama_pendek)
                self._save_riwayat()

            # =================================================
            # FASE 3 - CAPTION per baris (I) lalu SUBMIT (J)
            # =================================================
            self._set_status("FASE 3/3 CAPTION - menggulir ke atas...",
                             C_GREEN)
            self._scroll_top()
            self._sleep(jeda_langkah)

            # urutan caption = urutan video di daftar situs (atas-bawah);
            # pakai riwayat supaya aman bila dijalankan ulang setelah stop.
            riw = self.riwayat.get(kunci, [])
            if len(riw) >= jumlah:
                daftar_caption = list(riw[-jumlah:])
            else:
                # v6.1: antrian berisi PATH LENGKAP -> caption pakai
                # nama pendeknya saja
                daftar_caption = [os.path.basename(p) for p in antrian]
            n_cap = len(daftar_caption)
            jarak = max(1, int(snap["jarak_baris"]))
            i = 0

            for i, nama_file in enumerate(daftar_caption):
                if self.stop_event.is_set():
                    break
                # ---- v6.3: BACA NAMA VIDEO DI LAYAR (OCR) ----
                # bila aktif, nama video baris ke-i DIBACA langsung dari
                # layar (area nama baris-1 digeser turun i x jarak), lalu
                # dicocokkan ke daftar video utk koreksi salah baca kecil.
                # Gagal baca -> jatuh ke urutan daftar seperti biasa.
                nama_baris = os.path.basename(nama_file)
                if bool(snap.get("baca_ocr")) and \
                        isinstance(snap.get("ocr_area"), (list, tuple)) \
                        and len(snap["ocr_area"]) == 4:
                    a0 = snap["ocr_area"]
                    area_i = [int(a0[0]), int(a0[1]) + i * jarak,
                              int(a0[2]), int(a0[3]) + i * jarak]
                    teks_layar, pes_ocr = baca_teks_area(*area_i)
                    if teks_layar:
                        nama_baca = rapikan_nama_terbaca(teks_layar)
                        # v7.5: lapisan kedua - jamin TANPA ekstensi
                        # walau OCR menempel sampah ('melati.mp4.')
                        nama_baca = buang_ekstensi_akhir(nama_baca)
                        if nama_baca:
                            asli, skor = cocokkan_nama_terdekat(
                                nama_baca, daftar_caption)
                            if asli:
                                nama_baris = os.path.basename(asli)
                                self._set_status(
                                    "Baris {}: layar terbaca '{}' -> "
                                    "video '{}' ({:.0%}).".format(
                                        i + 1, nama_baca, os.path.splitext(
                                            nama_baris)[0],
                                        skor), C_GREEN)
                            else:
                                nama_baris = nama_baca
                                self._set_status(
                                    "Baris {}: nama di layar '{}' "
                                    "(tanpa padanan daftar - dipakai apa "
                                    "adanya).".format(i + 1, nama_baca),
                                    C_GREEN)
                        else:
                            self._set_status(
                                "Baris {}: OCR kosong ({}) - caption "
                                "pakai urutan daftar.".format(
                                    i + 1, pes_ocr), C_ORANGE)
                    else:
                        self._set_status(
                            "Baris {}: OCR gagal ({}) - caption pakai "
                            "urutan daftar.".format(i + 1, pes_ocr),
                            C_ORANGE)
                caption_final = compose_caption(caption_dasar, nama_baris)
                geser = i * jarak  # baris ke-i turun sejauh i x jarak
                self._set_progress(
                    "FASE 3 CAPTION {}/{} (baris {} | geser {} px)   |   "
                    "{}".format(i + 1, n_cap, i + 1, geser, caption_final))

                # klik tombol Edit pada baris video ke-i
                self._set_status(
                    "[{}/{}] Klik tombol Edit (baris {})...".format(
                        i + 1, n_cap, i + 1), C_GREEN)
                self._sleep(self._jeda_sebelum(snap, "pos_edit"))
                aksi, _nil = self._langkah_klik(
                    snap, "pos_edit", pos["pos_edit"], jeda_dialog,
                    geser=geser, nama="I1 (Edit)")
                if aksi == "stop":
                    return
                self._jalankan_ekstra(snap, ekstra_setelah("pos_edit"),
                                      jumlah, jeda_dialog, jeda_langkah,
                                      geser=geser,
                                      idx_caption=i,
                                      daftar_caption=daftar_caption)
                self._sleep(jeda_dialog)

                # klik kotak caption baris ke-i + ketik caption
                if self.stop_event.is_set():
                    break
                self._set_status(
                    "[{}/{}] Menulis caption: {}".format(
                        i + 1, n_cap, caption_final), C_GREEN)
                aksi, _nil = self._langkah_klik(
                    snap, "pos_judul", pos["pos_judul"], jeda_dialog,
                    geser=geser, nama="I2 (kotak caption)")
                if aksi == "stop":
                    return
                if aksi == "klik":
                    time.sleep(0.3)
                    with self.kb.pressed(Key.ctrl):
                        self.kb.press("a")
                        self.kb.release("a")
                    time.sleep(0.15)
                    self.kb.type(caption_final)
                self._jalankan_ekstra(snap, ekstra_setelah("pos_judul"),
                                      jumlah, jeda_dialog, jeda_langkah,
                                      geser=geser,
                                      caption_final=caption_final,
                                      idx_caption=i,
                                      daftar_caption=daftar_caption)
                self._sleep(max(0.0, jp.get("pos_judul", jeda_langkah)))

                # klik tombol Konfirmasi baris ke-i
                # (kalau I3 tidak diatur, klik lagi titik Edit -
                #  letaknya sama persis dengan tombol Konfirmasi)
                if self.stop_event.is_set():
                    break
                titik_ok = pos.get("pos_konfirmasi", pos["pos_edit"])
                self._set_status(
                    "[{}/{}] Klik Konfirmasi...".format(i + 1, n_cap),
                    C_GREEN)
                aksi, _nil = self._langkah_klik(
                    snap, "pos_konfirmasi", titik_ok, jeda_dialog,
                    geser=geser, nama="I3 (Konfirmasi)")
                if aksi == "stop":
                    return
                self._jalankan_ekstra(snap, ekstra_setelah("pos_konfirmasi"),
                                      jumlah, jeda_dialog, jeda_langkah,
                                      geser=geser,
                                      idx_caption=i,
                                      daftar_caption=daftar_caption)
                self._sleep(max(0.0, jp.get("pos_konfirmasi",
                                            jeda_langkah)) + 0.5)

            if self.stop_event.is_set():
                self._finish(
                    "Dihentikan saat FASE CAPTION ({}/{} caption selesai). "
                    "Jalankan F6 lagi dan pilih 'lanjut ke fase caption' "
                    "- caption diulang dari baris atas dan yang sudah "
                    "jadi otomatis ditimpa sama.".format(i + 1, n_cap),
                    warn=True)
                return

            # =================================================
            # J - SUBMIT
            # =================================================
            if snap["auto_kirim"] and "pos_submit" in pos:
                self._set_status(
                    "Klik SUBMIT {}x (halaman digulir ke bawah)...".format(
                        snap["klik_submit"]), C_GREEN)
                self._scroll_bottom()
                self._sleep(jeda_langkah + 0.5)
                aksi, titik_j = self._langkah_klik(
                    snap, "pos_submit", pos["pos_submit"], jeda_dialog,
                    nama="J (Submit)")
                if aksi == "stop":
                    return
                if aksi == "klik":
                    for _ in range(snap["klik_submit"] - 1):
                        if self.stop_event.is_set():
                            break
                        self._klik(titik_j)
                        time.sleep(max(0.05, jk.get("pos_submit", 0.3)))
                self._jalankan_ekstra(snap, ekstra_setelah("pos_submit"),
                                      jumlah, jeda_dialog, jeda_langkah)
                cara_pilih = ("nama file DIKETIK persis sesuai daftar "
                              "caption"
                              if bool(snap.get("ketik_nama"))
                              else "Shift+turun")
                # v6.7: sukses TIDAK langsung _finish - laporan
                # dikembalikan ke pembungkus putaran untuk mengulang
                # bila ULANGI SEMUA masih ada sisa putaran
                return ("Selesai! {} video: jadwal diatur, video "
                        "ditambahkan ({}), caption ditulis per baris, "
                        "dan SUBMIT sudah diklik. Cek status rilis di "
                        "situs.".format(n_cap, cara_pilih), n_cap)
            else:
                return ("Caption {} video selesai! Cek dulu di browser, "
                        "lalu klik tombol 'Submit' secara manual."
                        .format(n_cap), n_cap)
        except Exception as e:
            self._finish("Terjadi error: {}".format(e), warn=True)

    def _finish(self, msg, warn=False):
        def do():
            self.running = False
            self.btn_start.config(state="normal")
            self.btn_stop.config(state="disabled")
            self.lbl_status.config(text=msg,
                                   fg=C_RED if warn else C_GREEN)
            if not warn and self.video_terpilih:
                # v6.1: daftar nama video yang barusan diproses sampai
                # caption OTOMATIS DIHAPUS - data tidak menumpuk dan
                # batch berikutnya tinggal pilih video baru
                n = len(self.video_terpilih)
                self.video_terpilih = []
                self._refresh_video_list()
                self._update_count()
                self._update_preview()
                self._save_settings()
                self.lbl_status.config(
                    text=msg + "  |  Daftar {} video terpakai sudah "
                               "otomatis dikosongkan.".format(n),
                    fg=C_GREEN)
            self._update_count()
        self.root.after(0, do)

    def _segarkan_kartu(self):
        """v7.9: segarkan daftar & kartu video (dipanggil via
        root.after dari thread alur setelah tangkapan nama dari
        dialog situs - update Tk wajib di thread utama)."""
        try:
            self._refresh_video_list()
            self._update_count()
            self._update_preview()
        except Exception:
            pass

    def _stop(self):
        if self.running:
            self.stop_event.set()
            self._set_status("Menghentikan...", C_ORANGE)

    # ================== HOTKEY GLOBAL ==================
    def _on_key(self, key):
        try:
            if key == kb_mod.Key.f6:
                self.root.after(0, self._start)
            elif key in (kb_mod.Key.f7, kb_mod.Key.esc):
                self.root.after(0, self._stop)
        except Exception:
            pass

    # ================== SIMPAN / MUAT ==================
    def _kumpulkan_data(self):
        V = self.vars
        data = {
            "video_terpilih": list(self.video_terpilih),   # v6.1
            "video_dir": self.video_dir_ingat,             # v6.1
            "jumlah": V["jumlah"].get(),
            "caption": V["caption"].get(),
            # v7.3: URUTAN CAPTION ikut tersimpan di profil/settings
            "urutan_caption": V["urutan_caption"].get(),
            "mundur": V["mundur"].get(),
            "jeda_dialog": V["jeda_dialog"].get(),
            "jeda_langkah": V["jeda_langkah"].get(),
            "tunggu_upload": V["tunggu"].get(),
            "putaran": V["putaran"].get(),               # v6.7
            "skip_uploaded": bool(V["skip_uploaded"].get()),
            "skip_jadwal": bool(V["skip_jadwal"].get()),
            "pakai_gambar": bool(V["pakai_gambar"].get()),
            "gambar_ref": V["gambar_ref"].get(),
            "radius_cari": V["radius"].get(),
            "kemiripan_cari": V["kemiripan"].get(),
            "tanggal_jam": V["tanggal"].get(),
            "klik_bebas1": V["klik_bebas1"].get(),
            "scroll_bebas1": V["scroll_bebas1"].get(),
            "arah_scroll": V["arah_scroll"].get(),
            "klik_bebas2": V["klik_bebas2"].get(),
            "jarak_baris": V["jarak_baris"].get(),
            "klik_submit": V["klik_submit"].get(),
            "auto_kirim": bool(V["auto_kirim"].get()),
            "ketik_nama": bool(V["ketik_nama"].get()),   # v6.0
            "klik_ocr": bool(V["klik_ocr"].get()),       # v8.0
            "baca_ocr": bool(V["baca_ocr"].get()),       # v6.3
            "ocr_area": (list(self.ocr_area) if self.ocr_area else None),
            "posisi": {k: v for k, v in self.posisi.items()},
            "slot_mati": sorted(self.slot_mati),   # v5.9: A-J dihapus
            "jeda_per": {k: float(v) for k, v in self.jeda_per.items()},
            "jeda_klik_per": {k: float(v)
                              for k, v in self.jeda_klik_per.items()},
            "gambar_langkah": {k: dict(v)
                               for k, v in self.gambar_langkah.items()},
            "langkah_extra": [
                json.loads(json.dumps(e)) if isinstance(e, dict) else e
                for e in self.langkah_extra],
            "versi": APP_VERSION,
        }
        return data

    def _save_settings(self):
        try:
            with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
                json.dump(self._kumpulkan_data(), f, indent=2,
                          ensure_ascii=False)
        except Exception:
            pass

    def _terapkan_data(self, data):
        """Isi seluruh UI dari dict profil (dengan sanitasi)."""
        if not isinstance(data, dict):
            return
        V = self.vars
        posisi_baru = {k: None for k in POS_KUNCI}
        for kunci in POS_KUNCI:
            p = data.get("posisi", {}).get(kunci)
            try:
                posisi_baru[kunci] = [int(p[0]), int(p[1])] if p else None
            except Exception:
                posisi_baru[kunci] = None
        # Migrasi otomatis dari v3.0 (browsers[aktif] -> posisi datar)
        if not any(posisi_baru.values()):
            bs = data.get("browsers")
            if isinstance(bs, list) and bs and isinstance(bs[0], dict):
                src = bs[min(max(0, int(data.get("aktif", 0))
                                  if str(data.get("versi", "")).startswith(
                                      "3") else 0), len(bs) - 1)]
                dari_v3 = str(data.get("versi", "")).startswith("3")
                if dari_v3:
                    for kunci in POS_KUNCI:
                        p = src.get(kunci)
                        try:
                            posisi_baru[kunci] = ([int(p[0]), int(p[1])]
                                                  if p else None)
                        except Exception:
                            posisi_baru[kunci] = None
        self.posisi = posisi_baru
        jp_baru = jeda_default_per()
        for k, v in (data.get("jeda_per") or {}).items():
            if k in jp_baru:
                jp_baru[k] = _angka(v, 1.0, 0.0, 3600)
        self.jeda_per = jp_baru
        jk_baru = jeda_klik_default_per()
        for k, v in (data.get("jeda_klik_per") or {}).items():
            if k in jk_baru:
                jk_baru[k] = _angka(v, 0.3, 0.05, 60)
        self.jeda_klik_per = jk_baru
        # ---- v4.2: config pencarian gambar per langkah ----
        gl_baru = {k: gambar_langkah_default() for k in POS_KUNCI}
        simpan_gl = data.get("gambar_langkah")
        for k, v in (simpan_gl or {}).items():
            if k in gl_baru and isinstance(v, dict):
                c = gl_baru[k]
                c["aktif"] = bool(v.get("aktif"))
                c["path"] = str(v.get("path") or "")
                c["aksi"] = (str(v.get("aksi"))
                             if str(v.get("aksi")) in GAMBAR_AKSI_OPSI
                             else "Klik di gambar")
                c["gagal"] = (str(v.get("gagal"))
                              if str(v.get("gagal")) in GAMBAR_GAGAL_OPSI
                              else "Klik titik X,Y")
                c["radius"] = str(v.get("radius") or "")
                c["mirip"] = str(v.get("mirip") or "")
        # migrasi v4.1 -> v4.2: checkbox C global jadi config langkah C
        if data.get("pakai_gambar") and not simpan_gl:
            gl_baru["pos_pilih_neg"].update(
                {"aktif": True,
                 "path": str(data.get("gambar_ref") or "")})
        self.gambar_langkah = gl_baru
        # ---- v4.2: salinan langkah + v5.5: langkah gaya Studio ----
        ekstra_baru = []
        for e in (data.get("langkah_extra") or []):
            if not isinstance(e, dict):
                continue
            jenis_e = str(e.get("jenis") or "")
            if jenis_e in JENIS_STUDIO:
                # v5.5: langkah gaya Studio - sanitasi via studio_bersihkan
                bersih = studio_bersihkan([e])
                if not bersih:
                    continue
                st = bersih[0]
                st["uid"] = str(e.get("uid") or "x{}".format(
                    len(ekstra_baru) + 1))
                st["setelah"] = str(e.get("setelah") or "pos_jadwal")
                st["label"] = str(e.get("label") or st.get("nama")
                                  or LABEL_JENIS[jenis_e])
                ekstra_baru.append(st)
                continue
            sumber = str(e.get("sumber") or "")
            if sumber not in POS_KUNCI:
                continue
            p = e.get("posisi")
            try:
                pos_e = [int(p[0]), int(p[1])] if p else None
            except Exception:
                pos_e = None
            gambar_e = gambar_langkah_default()
            g = e.get("gambar")
            if isinstance(g, dict):
                gambar_e["aktif"] = bool(g.get("aktif"))
                gambar_e["path"] = str(g.get("path") or "")
                gambar_e["aksi"] = (str(g.get("aksi"))
                                    if str(g.get("aksi"))
                                    in GAMBAR_AKSI_OPSI
                                    else "Klik di gambar")
                gambar_e["gagal"] = (str(g.get("gagal"))
                                     if str(g.get("gagal"))
                                     in GAMBAR_GAGAL_OPSI
                                     else "Klik titik X,Y")
                gambar_e["radius"] = str(g.get("radius") or "")
                gambar_e["mirip"] = str(g.get("mirip") or "")
            params_e = {}
            for nama_p, _l, _w in PARAM_DEF.get(sumber, []):
                v_p = (e.get("params") or {}).get(nama_p)
                params_e[nama_p] = (str(v_p) if v_p is not None
                                    else PARAM_BAWAAN.get(nama_p, ""))
            uid = str(e.get("uid") or "x{}".format(len(ekstra_baru) + 1))
            ekstra_baru.append({
                "uid": uid,
                "sumber": sumber,
                "setelah": str(e.get("setelah") or sumber),
                "label": str(e.get("label") or (SLOT_KODE.get(
                    sumber, sumber) + " - salinan")),
                "posisi": pos_e,
                "jeda": _angka(e.get("jeda"), 1.0, 0.0, 3600),
                "jeda_klik": _angka(e.get("jeda_klik"), 0.3, 0.05, 60),
                "params": params_e,
                "gambar": gambar_e,
            })
        self.langkah_extra = ekstra_baru
        # v5.8: sembuhkan profil lama ber-uid DOBEL lalu lanjutkan
        # nomor dari uid TERBESAR. Dulu: _extra_counter = jumlah
        # langkah - setelah hapus langkah (apalagi hapus massal v5.7)
        # lalu buka ulang aplikasi, nomor langkah baru bisa MENABRAK
        # uid lama sehingga CARI GAMBAR / langkah tambahan baru tidak
        # muncul di tabel (kelihatannya "hanya bisa ditambah 2x").
        terlihat = set()
        for x in ekstra_baru:
            u = str(x.get("uid") or "")
            if not u or u in terlihat:
                while True:
                    self._extra_counter += 1
                    u = "x{}".format(self._extra_counter)
                    if not any(str(y.get("uid")) == u
                               for y in ekstra_baru):
                        break
                x["uid"] = u
            terlihat.add(u)
        maks_x = len(ekstra_baru)
        for x in ekstra_baru:
            u = str(x.get("uid") or "")
            if u[:1] == "x" and u[1:].isdigit():
                maks_x = max(maks_x, int(u[1:]))
        self._extra_counter = maks_x
        self._studio_counter = sum(
            1 for x in ekstra_baru if x.get("jenis") in JENIS_STUDIO)
        self._loading = True
        # v6.1: daftar video terpilih (path lengkap) + folder ingatan
        vt = data.get("video_terpilih")
        if isinstance(vt, list):
            self.video_terpilih = [str(p) for p in vt if str(p).strip()]
        vd = str(data.get("video_dir") or "")
        if os.path.isdir(vd):
            self.video_dir_ingat = vd
        # v7.3: URUTAN CAPTION dipulihkan (nilai tak dikenal -> diabaikan)
        uc = data.get("urutan_caption")
        if uc is not None and str(uc) in CAPTION_URUTAN_OPSI:
            V["urutan_caption"].set(str(uc))
        pasangan = [
            ("jumlah", V["jumlah"]),
            ("caption", V["caption"]), ("mundur", V["mundur"]),
            ("jeda_dialog", V["jeda_dialog"]),
            ("jeda_langkah", V["jeda_langkah"]),
            ("tunggu_upload", V["tunggu"]), ("tunggu", V["tunggu"]),
            ("tanggal_jam", V["tanggal"]),
            ("radius_cari", V["radius"]),
            ("kemiripan_cari", V["kemiripan"]),
            ("klik_bebas1", V["klik_bebas1"]),
            ("scroll_bebas1", V["scroll_bebas1"]),
            ("klik_bebas2", V["klik_bebas2"]),
            ("jarak_baris", V["jarak_baris"]),
            ("klik_submit", V["klik_submit"]),
            ("gambar_ref", V["gambar_ref"]),
            ("putaran", V["putaran"]),                  # v6.7
        ]
        # v5.9: kolom angka disanitasi saat dimuat - nilai rusak dari
        # profil lama dibuang (kembali ke bawaan) sehingga F6 tidak
        # lagi menabrak error "harus diisi angka" tanpa sebab jelas
        ANGKA_VAR = ("jumlah", "mundur", "jeda_dialog", "jeda_langkah",
                     "tunggu", "radius", "kemiripan", "klik_bebas1",
                     "scroll_bebas1", "klik_bebas2", "jarak_baris",
                     "klik_submit", "putaran")
        for key, var in pasangan:
            val = data.get(key)
            if val is None:
                continue
            val = str(val)
            if key in ANGKA_VAR and val.strip():
                try:
                    float(val.strip().replace(",", "."))
                except ValueError:
                    continue        # nilai rusak -> pakai bawaan saja
            var.set(val)
        # v5.9: langkah bawaan A-J yang sempat dihapus (bisa jalan lagi)
        self.slot_mati = set(
            str(k) for k in (data.get("slot_mati") or ())
            if str(k) in POS_KUNCI)
        V["skip_uploaded"].set(bool(data.get("skip_uploaded", True)))
        V["skip_jadwal"].set(bool(data.get("skip_jadwal", False)))
        V["pakai_gambar"].set(bool(data.get("pakai_gambar", False)))
        V["auto_kirim"].set(bool(data.get("auto_kirim", True)))
        # v6.0: bawaan AKTIF - profil lama yang belum punya kunci ini
        # langsung menikmati nama file yang diketik persis di dialog
        V["ketik_nama"].set(bool(data.get("ketik_nama", True)))
        # v8.0: KLIK + OCR - bawaan AKTIF utk profil lama
        V["klik_ocr"].set(bool(data.get("klik_ocr", True)))
        # v6.3: BACA NAMA VIDEO DI LAYAR (OCR) + area pilihannya
        V["baca_ocr"].set(bool(data.get("baca_ocr", False)))
        oa = data.get("ocr_area")
        try:
            self.ocr_area = ([int(oa[0]), int(oa[1]), int(oa[2]),
                              int(oa[3])] if oa and len(oa) == 4 else None)
        except (ValueError, TypeError, IndexError):
            self.ocr_area = None
        self._refresh_area_ocr()
        arah = str(data.get("arah_scroll") or "Turun")
        V["arah_scroll"].set(arah if arah in ("Turun", "Naik") else "Turun")
        self._loading = False
        self._refresh_tabel()
        self._render_properti()
        self._refresh_video_list()
        self._update_count()
        self._update_preview()

    def _load_settings(self):
        if not os.path.exists(SETTINGS_FILE):
            return
        try:
            with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception:
            return
        self._terapkan_data(data)

    def _load_riwayat(self):
        if not os.path.exists(RIWAYAT_FILE):
            return
        try:
            with open(RIWAYAT_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict):
                for k, v in data.items():
                    if isinstance(v, list):
                        self.riwayat[str(k)] = [str(x) for x in v]
                        # migrasi kunci lama "nama||folder" -> "folder"
                        if "||" in k:
                            p = k.split("||", 1)[1]
                            self.riwayat.setdefault(p,
                                                    [str(x) for x in v])
        except Exception:
            pass

    def _save_riwayat(self):
        try:
            with open(RIWAYAT_FILE, "w", encoding="utf-8") as f:
                json.dump(self.riwayat, f, indent=2, ensure_ascii=False)
        except Exception:
            pass

    def _on_close(self):
        try:
            self._save_settings()
            self._save_riwayat()
            if self.running:
                self.stop_event.set()
            if self.shell is self:
                if PYNPUT_OK and hasattr(self, "_listener"):
                    self._listener.stop()
                self.root.destroy()
        except Exception:
            pass

    def antrian_video_studio(self):
        """v6.1: daftar NAMA video terpilih (hormati skip & jumlah)
        untuk Studio.

        Dipakai placeholder {caption}/{video} pada blok ULANGI di
        STUDIO MAKRO - urutannya sama dengan urutan pilihan = baris
        video di situs.
        """
        semua = [os.path.basename(p) for p in self._video_terpakai()]
        try:
            jumlah = max(1, int(self.vars["jumlah"].get()))
        except ValueError:
            jumlah = len(semua) or 1
        return semua[:jumlah]


# ============================================================
# v5.0 - TAB STUDIO MAKRO (editor alur kerja bebas ala Jitbit)
# ============================================================


# ------------------------------------------------------------
# v5.4: jendela kecil melayang penanda REKAM berlangsung.
# Selalu paling atas di pojok kanan bawah, menampilkan hitungan
# aksi yang sudah terekam, bisa digeser (seretan di jendela ini
# TIDAK direkam sebagai langkah).
# ------------------------------------------------------------
class BannerRekam(tk.Toplevel):
    def __init__(self, induk):
        super().__init__(induk)
        self.overrideredirect(True)
        try:
            self.attributes("-topmost", True)
        except Exception:
            pass
        self.configure(bg="#7F1D1D")
        sw = max(1, self.winfo_screenwidth())
        sh = max(1, self.winfo_screenheight())
        self.w, self.h = 316, 116
        self.geometry("{}x{}+{}+{}".format(
            self.w, self.h, max(0, sw - self.w - 16),
            max(0, sh - self.h - 64)))
        f = tk.Frame(self, bg="#7F1D1D")
        f.pack(fill="both", expand=True, padx=10, pady=6)
        l1 = tk.Label(f, text="●  MEREKAM AKSI...", bg="#7F1D1D",
                      fg="#FCA5A5", font=("Segoe UI", 13, "bold"))
        l1.pack(anchor="w")
        self.lbl_hitung = tk.Label(
            f, text="Klik: 0   Teks/tombol: 0   Scroll: 0",
            bg="#7F1D1D", fg="white", font=("Segoe UI", 10, "bold"))
        self.lbl_hitung.pack(anchor="w", pady=(2, 0))
        l3 = tk.Label(f, text="Tekan F8 (atau ESC) untuk BERHENTI.\n"
                              "Seret jendela ini bila menghalangi.",
                      bg="#7F1D1D", fg="#FECACA", font=("Segoe UI", 8),
                      justify="left", anchor="w")
        l3.pack(anchor="w", pady=(2, 0))
        # seret jendela (seretan di sini tidak dihitung sebagai aksi)
        self._geser_awal = None
        for wdg in (self, f, l1, self.lbl_hitung, l3):
            wdg.bind("<ButtonPress-1>", self._tekan)
            wdg.bind("<B1-Motion>", self._geser)

    def _tekan(self, ev):
        self._geser_awal = (ev.x_root, ev.y_root,
                            self.winfo_x(), self.winfo_y())

    def _geser(self, ev):
        if not self._geser_awal:
            return
        dx = ev.x_root - self._geser_awal[0]
        dy = ev.y_root - self._geser_awal[1]
        self.geometry("+{}+{}".format(self._geser_awal[2] + dx,
                                      self._geser_awal[3] + dy))

    def perbarui(self, n_klik, n_teks, n_scroll):
        self.lbl_hitung.config(
            text="Klik: {}   Teks/tombol: {}   Scroll: {}".format(
                n_klik, n_teks, n_scroll))

    def tutup(self):
        try:
            self.destroy()
        except Exception:
            pass


class StudioMakroTab(PerekamAksiMixin):
    """Tab STUDIO MAKRO - susun alur kerja klik sendiri satu per satu.

    Bagian atas  : toolbar semua jenis langkah (menu aksi).
    Bagian bawah : tabel ALUR KERJA (awalnya kosong) + panel
                   PROPERTI LANGKAH sesuai jenis langkah terpilih.
    """

    def __init__(self, wadah, shell):
        self.wadah = wadah
        self.root = wadah          # untuk .after() & pemilik dialog
        self.shell = shell
        self.stop_event = threading.Event()
        self.running = False
        self.langkah = []          # daftar langkah generik (dict)
        self.papan_klip = None
        # v7.3: UNDO (Ctrl+Z) - tumpukan keadaan alur + path SIMPAN
        self._tumpukan_undo = []
        self._tumpukan_redo = []
        self.makro_terakhir = ""      # file makro terakhir SIMPAN/BUKA
        self._uid = 0
        self.sel = None
        self.makro_path = os.path.join(data_dir(), "makro_terakhir.json")
        self.pv = {}
        self._loading_prop = False
        self.lbl_ambil = None
        # v6.2: kartu VIDEO & CAPTION milik tab Studio sendiri
        # (mirip kartu di tab CutMotions) - sumber data langkah
        # ISI TANGGAL-JAM & ISI VIDEO & CAPTION
        self.video_terpilih = []   # daftar path lengkap (urut pilih)
        self.video_dir_ingat = None
        # v5.6: state REKAM AKSI (mesin bersama, lihat PerekamAksiMixin)
        self.perekam_init_state()

        self.vars = {
            "mundur": tk.StringVar(value="5"),
            # v6.7: ULANGI SEMUA (PUTARAN) - seluruh alur Studio
            # diulang dari langkah pertama sebanyak N putaran
            "putaran": tk.StringVar(value="1"),
            # v6.2: kartu VIDEO & CAPTION
            "jumlah": tk.StringVar(value=""),
            "caption": tk.StringVar(value=""),
            # v7.3: URUTAN CAPTION kartu Studio (Caption - Video / Video)
            "urutan_caption": tk.StringVar(value=CAPTION_URUTAN_OPSI[0]),
            "tanggal": tk.StringVar(value=""),
            "sumber_data": tk.StringVar(value=SUMBER_DATA_OPSI[0]),
        }

        if PYNPUT_OK:
            self.kb = shell.kb
            self.mouse = shell.mouse
        else:
            self.kb = None
            self.mouse = None

        self._build_ui()
        self._muat_otomatis()

    # ================== PEMBANGUNAN TAMPILAN ==================
    def _build_ui(self):
        # ----- v6.6: TATA LETAK 2 KOLOM (sama seperti tab CutMotions)
        #  kiri  = kolom pengaturan BISA DIGULIR: kartu VIDEO &
        #          CAPTION STUDIO lalu kartu MUNDUR
        #  kanan = toolbar + tabel alur kerja + PROPERTI
        kiri = KolomGulir(self.wadah, lebar=LEBAR_KIRI)
        kiri.pack(side="left", fill="y", padx=(8, 4), pady=(4, 8))
        # v7.6: strip SEMBUNYI/TAMPILKAN kolom kartu (tombol panah
        # ke kiri/kanan) - saat tersembunyi tersisa area tabel +
        # PROPERTI saja (pratinjau tata letak ramping user)
        self.strip_sembunyi = StripSembunyiKiri(self.wadah, kiri)
        self.strip_sembunyi.pack(side="left", fill="y")
        kanan = tk.Frame(self.wadah, bg=C_BG)
        kanan.pack(side="left", fill="both", expand=True)
        self.kolom_kiri = kiri
        self.area_kanan = kanan

        # ----- Toolbar 1 (area kanan atas) -----
        # v7.6.1: MAKSIMAL 5 TOMBOL PER BARIS (permintaan user,
        # gambar referensi) - dulu baris 1 memuat 7 tombol:
        # JALANKAN/BERHENTI/REKAM AKSI + KLIK/JEDA/GAMBAR/KETIK.
        # Kini tombol tambah-langkah dirata rata:
        #   baris 1 = JALANKAN, BERHENTI, REKAM AKSI, + KLIK, + JEDA
        #   baris 2 = + CARI GAMBAR, + KETIK, + TANGGAL-JAM,
        #             + VIDEO+CAPTION, + TOMBOL
        #   baris 3 = + SCROLL, + CATATAN, + ULANGI-MULAI,
        #             + ULANGI-AKHIR
        tb1 = KartuBulat(kanan, radius=14, padding=(10, 7, 10, 8))
        tb1.pack(side="top", fill="x", padx=6, pady=(6, 2))
        tb1_r1 = tk.Frame(tb1.badan, bg=C_BG)
        tb1_r1.pack(side="top", fill="x")
        tb1_r2 = tk.Frame(tb1.badan, bg=C_BG)
        tb1_r2.pack(side="top", fill="x")
        self.btn_start = self._tb_btn(tb1_r1, "JALANKAN  (F6)",
                                      self._start,
                                      bg=C_BLUE, fg="white",
                                      aktif=C_BLUE_D)
        self.btn_stop = self._tb_btn(tb1_r1, "BERHENTI  (F7)", self._stop,
                                     bg=C_RED, fg="white",
                                     aktif=C_RED_D)
        self.btn_stop.config(state="disabled",
                             disabledforeground="#FECACA")
        # v5.4: tombol REKAM AKSI (rekam klik/ketik/scroll jadi langkah)
        self.btn_rekam = self._tb_btn(tb1_r1, "● REKAM AKSI",
                                      self._rekam_mulai,
                                      bg="#DC2626", fg="white",
                                      aktif="#EF4444")
        self._tb_pemisah(tb1_r1)
        # v6.6: tombol tambah-langkah pakai font kecil agar muat
        for jenis in ("KLIK", "JEDA"):
            self._tb_btn(tb1_r1, LABEL_TB[jenis],
                         lambda j=jenis: self._tambah(j), font=F_XS)
        for jenis in ("GAMBAR", "KETIK", "TANGGAL_JAM",
                      "VIDEO_CAPTION", "TOMBOL"):
            self._tb_btn(tb1_r2, LABEL_TB[jenis],
                         lambda j=jenis: self._tambah(j), font=F_XS)
        tb1_r3 = tk.Frame(tb1.badan, bg=C_BG)
        tb1_r3.pack(side="top", fill="x")
        for jenis in ("SCROLL", "CATATAN"):
            self._tb_btn(tb1_r3, LABEL_TB[jenis],
                         lambda j=jenis: self._tambah(j), font=F_XS)
        # v8.3: PILIH+OCR VIDEO DIALOG - klik+Shift+OCR langsung di
        # makro Studio (tanpa pindah ke ALUR CUTMOTIONS)
        self._tb_btn(tb1_r3, LABEL_TB["PILIHOCR"],
                     lambda: self._tambah("PILIHOCR"), font=F_XS)
        self._tb_btn(tb1_r3, "+ ULANGI - MULAI",
                     lambda: self._tambah("LOOP_MULAI"), font=F_XS)
        self._tb_btn(tb1_r3, "+ ULANGI - AKHIR",
                     lambda: self._tambah("LOOP_AKHIR"), font=F_XS)
        # v7.6.1: simpan rujukan baris utk selftest (maks 5 tombol)
        self.tb1_rows = (tb1_r1, tb1_r2, tb1_r3)

        # ----- Toolbar 2: sunting + file + alat gambar (kartu) -----
        # v7.6.1: MAKSIMAL 5 TOMBOL PER BARIS - dulu baris 1 memuat
        # 7 tombol (SALIN..SIMPAN MAKRO); kini:
        #   baris 1 = SALIN, TEMPEL, HAPUS, NAIK, TURUN
        #   baris 2 = AKTIF/MATI, SIMPAN MAKRO, BUKA MAKRO,
        #             MAKRO BARU, TEMPLATE CUTMOTIONS
        #   baris 3 = POTONG GAMBAR, TES CARI
        # (pemisah vertikal lama dibuang - pergantian baris sudah
        # memisahkan kelompok)
        tb2 = KartuBulat(kanan, radius=14, padding=(10, 7, 10, 8))
        tb2.pack(side="top", fill="x", padx=6, pady=(2, 2))
        tb2_r1 = tk.Frame(tb2.badan, bg=C_BG)
        tb2_r1.pack(side="top", fill="x")
        tb2_r2 = tk.Frame(tb2.badan, bg=C_BG)
        tb2_r2.pack(side="top", fill="x")
        tb2_r3 = tk.Frame(tb2.badan, bg=C_BG)
        tb2_r3.pack(side="top", fill="x")
        self._tb_btn(tb2_r1, "SALIN", self._salin)
        self._tb_btn(tb2_r1, "TEMPEL", self._tempel)
        self._tb_btn(tb2_r1, "HAPUS", self._hapus)
        self._tb_btn(tb2_r1, "NAIK", self._naik)
        self._tb_btn(tb2_r1, "TURUN", self._turun)
        self._tb_btn(tb2_r2, "AKTIF / MATI", self._toggle_aktif)
        self._tb_btn(tb2_r2, "SIMPAN MAKRO", self._simpan_makro)
        self._tb_btn(tb2_r2, "BUKA MAKRO", self._buka_makro)
        self._tb_btn(tb2_r2, "MAKRO BARU", self._makro_baru)
        self._tb_btn(tb2_r2, "TEMPLATE CUTMOTIONS",
                     self._template_cutmotions)
        self._tb_btn(tb2_r3, "POTONG GAMBAR", self._potong_dari_menu)
        self._tb_btn(tb2_r3, "TES CARI", self._tes_cari)
        # v7.6.1: simpan rujukan baris utk selftest (maks 5 tombol)
        self.tb2_rows = (tb2_r1, tb2_r2, tb2_r3)
        # v7.7: strip SEMBUNYIKAN/TAMPILKAN kartu toolbar ini di
        # bawahnya (permintaan user, gambar referensi) - dipack
        # SEKARANG supaya urutan tb1 - tb2 - strip - area bawah
        # selalu benar; klik \u25b2 = kartu melipat, klik \u25bc =
        # kartu muncul persis di posisi semula
        self.tb2 = tb2
        self.strip_tb2 = StripSembunyiAtas(
            kanan, tb2,
            opsi_pack={"side": "top", "fill": "x", "padx": 6,
                       "pady": (2, 2)})
        self.strip_tb2.pack(side="top", fill="x", padx=6,
                            pady=(0, 2))

        # ----- Kartu MUNDUR & ULANGI (kolom kiri, di bawah kartu
        #       VIDEO) ----- v6.7: + box ULANGI SEMUA (PUTARAN)
        kartu_m = KartuBulat(kiri.badan,
                             judul="MUNDUR & ULANGI SEMUA",
                             padding=(10, 6, 10, 8))
        kartu_m.pack(side="top", fill="x", pady=(0, 6))
        self.kartu_mundur = kartu_m
        m = kartu_m.badan
        m_row = tk.Frame(m, bg=C_BG)
        m_row.pack(fill="x")
        m_c1 = tk.Frame(m_row, bg=C_BG)
        m_c1.pack(side="left", fill="x", expand=True, padx=(0, 8))
        tk.Label(m_c1, text="MUNDUR (detik)", bg=C_BG, fg=C_MUTED,
                 font=F_XS, anchor="w").pack(anchor="w")
        tk.Entry(m_c1, textvariable=self.vars["mundur"], width=6,
                 bg=C_PANEL, fg=C_TEXT, relief="solid", bd=1, font=F_N,
                 justify="center",
                 highlightthickness=0).pack(anchor="w", ipady=3)
        m_c2 = tk.Frame(m_row, bg=C_BG)
        m_c2.pack(side="left", fill="x", expand=True)
        tk.Label(m_c2, text="ULANGI SEMUA (PUTARAN)", bg=C_BG,
                 fg=C_MUTED, font=F_XS, anchor="w").pack(anchor="w")
        tk.Entry(m_c2, textvariable=self.vars["putaran"], width=6,
                 bg=C_PANEL, fg=C_TEXT, relief="solid", bd=1, font=F_N,
                 justify="center",
                 highlightthickness=0).pack(anchor="w", ipady=3)
        tk.Label(m, text="ULANGI SEMUA = setelah langkah TERAKHIR "
                         "selesai, seluruh alur dimulai LAGI dari "
                         "langkah pertama (mis. isi 3 = diulang 3 "
                         "putaran; isi 1 / kosong = sekali jalan). "
                         "Jeda antar putaran memakai MUNDUR.  Jeda "
                         "setiap langkah diatur lewat kolom JEDA / "
                         "panel PROPERTI.  Klik kanan baris = "
                         "salin/tempel/hapus/urutkan.  Tahan "
                         "CTRL/SHIFT saat klik = PILIH BANYAK "
                         "langkah (Ctrl+A = semua).  "
                         "● REKAM AKSI = klik/ketikan/scrollmu "
                         "direkam otomatis jadi langkah (F8 = "
                         "berhenti).",
                 bg=C_BG, fg=C_MUTED, font=F_XS, anchor="w",
                 justify="left", wraplength=352).pack(fill="x",
                                                      pady=(3, 2))

        # ----- Kartu VIDEO & CAPTION STUDIO (kolom kiri, atas) -----
        # v6.2: sumber data langkah ISI TANGGAL-JAM & ISI VIDEO &
        # CAPTION.
        kartu_v = KartuBulat(kiri.badan, judul="VIDEO & CAPTION STUDIO",
                             padding=(10, 6, 10, 8))
        # before=kartu_m: VIDEO & CAPTION tampil di ATAS kartu MUNDUR
        kartu_v.pack(side="top", fill="x", before=kartu_m)
        self.kartu_video = kartu_v
        v = kartu_v.badan
        tk.Label(v, text="VIDEO TERPILIH", bg=C_BG, fg=C_MUTED,
                 font=F_XS, anchor="w").pack(fill="x", pady=(2, 0))
        self.lbl_video_status = tk.Label(
            v, text="Belum ada video - klik PILIH VIDEO... (kosong = "
                    "data diambil dari tab CutMotions bila ada)",
            bg=C_BG, fg=C_ORANGE, font=F_XS, anchor="w",
            wraplength=352, justify="left")
        self.lbl_video_status.pack(fill="x", pady=(0, 3))
        # v6.6: tombol video tersusun rapi 2x2 (pas kolom sempit)
        rv1 = tk.Frame(v, bg=C_BG)
        rv1.pack(fill="x")
        tk.Button(rv1, text="PILIH VIDEO...", command=self._pilih_video,
                  bg=C_BLUE, fg="white", font=F_XS, relief="raised",
                  bd=1, cursor="hand2",
                  activebackground=C_BLUE_D).pack(side="left", padx=(0, 4),
                                                  ipadx=4, ipady=2)
        tk.Button(rv1, text="TAMBAH VIDEO...", command=self._tambah_video,
                  bg=C_BLUE_L, fg=C_BLUE_D, font=F_XS, relief="raised",
                  bd=1, cursor="hand2",
                  activebackground=C_SELROW).pack(side="left", ipadx=4,
                                                  ipady=2)
        rv2 = tk.Frame(v, bg=C_BG)
        rv2.pack(fill="x", pady=(3, 3))
        tk.Button(rv2, text="HAPUS TERPILIH",
                  command=self._hapus_video_pilihan,
                  bg=C_PANEL2, fg=C_TEXT, font=F_XS, relief="raised",
                  bd=1, cursor="hand2",
                  activebackground=C_SELROW).pack(side="left", padx=(0, 4),
                                                  ipadx=4, ipady=2)
        tk.Button(rv2, text="KOSONGKAN", command=self._kosongkan_video,
                  bg=C_PANEL2, fg=C_TEXT, font=F_XS, relief="raised",
                  bd=1, cursor="hand2",
                  activebackground=C_SELROW).pack(side="left", ipadx=4,
                                                  ipady=2)
        f_daftar = tk.Frame(v, bg=C_BG)
        f_daftar.pack(fill="x", pady=(0, 3))
        self.lb_video = tk.Listbox(
            f_daftar, bg=C_PANEL, fg=C_TEXT, font=F_MONO,
            relief="solid", bd=1, height=20, exportselection=False,
            selectmode="extended", activestyle="none")
        self.lb_video.pack(side="left", fill="both", expand=True)
        vsb_v = ttk.Scrollbar(f_daftar, orient="vertical",
                              command=self.lb_video.yview)
        self.lb_video.configure(yscrollcommand=vsb_v.set)
        vsb_v.pack(side="left", fill="y")
        # ---- baris tanggal-jam rilis (sumber ISI TANGGAL-JAM) ----
        r_t = tk.Frame(v, bg=C_BG)
        r_t.pack(fill="x", pady=(0, 2))
        tk.Label(r_t, text="TANGGAL & JAM RILIS:", bg=C_BG, fg=C_MUTED,
                 font=F_XS).pack(side="left")
        tk.Entry(r_t, textvariable=self.vars["tanggal"], width=21,
                 bg=C_PANEL, fg=C_TEXT, relief="solid", bd=1, font=F_N,
                 highlightthickness=0).pack(side="left", padx=(4, 0),
                                            ipady=3)
        tk.Label(v, text="format 2026-09-10 02:05:01 (detik boleh "
                         "dilewat) - dipakai langkah ISI TANGGAL-JAM "
                         "yang sumbernya 'Studio Makro (tab ini)'",
                 bg=C_BG, fg=C_MUTED, font=F_XS, anchor="w",
                 justify="left", wraplength=352).pack(fill="x",
                                                      pady=(0, 2))
        # ---- baris jumlah + caption ----
        r2 = tk.Frame(v, bg=C_BG)
        r2.pack(fill="x", pady=(0, 2))
        tk.Label(r2, text="JUMLAH VIDEO (maks {}):".format(MAX_BATCH),
                 bg=C_BG, fg=C_MUTED, font=F_XS).pack(side="left")
        tk.Entry(r2, textvariable=self.vars["jumlah"], width=5,
                 bg=C_PANEL, fg=C_TEXT, relief="solid", bd=1, font=F_N,
                 justify="center",
                 highlightthickness=0).pack(side="left", padx=(4, 0),
                                            ipady=3)
        self.lbl_count = tk.Label(r2, text="-", bg=C_BG, fg=C_BLUE,
                                  font=F_XS, anchor="e",
                                  wraplength=130, justify="right")
        self.lbl_count.pack(side="right")
        rc = tk.Frame(v, bg=C_BG)
        rc.pack(fill="x", pady=(0, 2))
        tk.Label(rc, text="CAPTION DASAR:", bg=C_BG, fg=C_MUTED,
                 font=F_XS).pack(side="left")
        tk.Entry(rc, textvariable=self.vars["caption"], width=24,
                 bg=C_PANEL, fg=C_TEXT, relief="solid", bd=1, font=F_N,
                 highlightthickness=0).pack(side="left", padx=(4, 0),
                                            ipady=3)
        # v7.3: URUTAN CAPTION - bisa dibalik: judul video dulu,
        # spasi, minus, spasi, lalu caption (contoh: melati - #dangdut)
        ru = tk.Frame(v, bg=C_BG)
        ru.pack(fill="x", pady=(0, 2))
        tk.Label(ru, text="URUTAN CAPTION:", bg=C_BG, fg=C_MUTED,
                 font=F_XS).pack(side="left")
        om_u = tk.OptionMenu(ru, self.vars["urutan_caption"],
                             *CAPTION_URUTAN_OPSI)
        om_u.configure(bg=C_PANEL2, fg=C_TEXT, font=F_XS,
                       activebackground=C_SELROW, relief="raised", bd=1,
                       highlightthickness=0)
        om_u.pack(side="left", padx=(4, 0))
        tk.Label(
            v, text="'Caption - Video' = #dangdut - melati (cara lama) "
                    "| 'Video - Caption' = melati - #dangdut (judul di "
                    "depan). Nama video diambil dari daftar/OCR nama "
                    "di layar.",
            bg=C_BG, fg=C_MUTED, font=F_XS, anchor="w",
            justify="left", wraplength=352).pack(fill="x", pady=(0, 2))
        self.lbl_preview = tk.Label(v, text="-", bg=C_BG, fg=C_GREEN,
                                    font=F_MONO, anchor="w",
                                    wraplength=352, justify="left")
        self.lbl_preview.pack(fill="x", pady=(0, 2))
        # ---- pilihan sumber data saat F6 ----
        r_s = tk.Frame(v, bg=C_BG)
        r_s.pack(fill="x", pady=(0, 2))
        tk.Label(r_s, text="AMBIL DATA DARI:", bg=C_BG, fg=C_MUTED,
                 font=F_XS).pack(side="left")
        om = tk.OptionMenu(r_s, self.vars["sumber_data"],
                           *SUMBER_DATA_OPSI)
        om.configure(bg=C_PANEL2, fg=C_TEXT, font=F_XS,
                     activebackground=C_SELROW, relief="raised", bd=1,
                     highlightthickness=0)
        om.pack(side="left", padx=(6, 0))
        tk.Label(v, text="Otomatis = kartu Studio yang dipakai lebih "
                         "dulu; kolom yang kosong diambil dari tab "
                         "CutMotions (cara lama tetap jalan).",
                 bg=C_BG, fg=C_MUTED, font=F_XS, anchor="w",
                 justify="left", wraplength=352).pack(fill="x",
                                                      pady=(0, 4))
        self.vars["caption"].trace_add("write", self._update_preview)
        # v7.3: ganti URUTAN CAPTION -> pratinjau ikut berubah
        self.vars["urutan_caption"].trace_add("write",
                                              self._update_preview)
        self.vars["jumlah"].trace_add("write", self._update_count)

        # ----- Area tengah: tabel alur kerja + panel properti -----
        paned = tk.PanedWindow(kanan, orient="vertical",
                               sashwidth=5, bg=C_LINE, bd=0)
        paned.pack(side="top", fill="both", expand=True, padx=6, pady=4)

        # ---- tabel alur kerja (v5.7: kartu membulat + MULTI-PILIH:
        #      Ctrl+Klik / Shift+Klik / Ctrl+A) ----
        f_tb = KartuBulat(
            paned,
            judul="ALUR KERJA MAKRO - tahan CTRL/SHIFT saat klik "
                  "untuk PILIH BANYAK langkah sekaligus",
            padding=(8, 5, 8, 6))
        paned.add(f_tb, minsize=260, height=340, stretch="always")
        kolom = ("no", "nama", "detail", "jeda", "ulang")
        self.tree = ttk.Treeview(f_tb.badan, columns=kolom,
                                 show="headings",
                                 style="Makro.Treeview",
                                 selectmode="extended")
        for k, t, w_, a in [
            ("no", "#", 38, "center"),
            ("nama", "LANGKAH", 180, "w"),
            ("detail", "PARAMETER", 240, "w"),
            ("jeda", "JEDA", 50, "center"),
            ("ulang", "ULANGI", 140, "w"),
        ]:
            self.tree.heading(k, text=t)
            self.tree.column(k, width=w_, anchor=a,
                             stretch=(k == "detail"))
        # v7.2: kolom PARAMETER tidak boleh menyempit di bawah 240 -
        # di jendela sempit tabel jadi lebih lebar dari kartunya
        # sehingga scrollbar HORIZONTAL (geser kiri/kanan) aktif;
        # di jendela lebar kolom tetap meregang seperti biasa
        self.tree.column("detail", minwidth=240)
        # v7.1: scrollbar tabel ALUR KERJA MAKRO gaya obrolan -
        # dibuat TERSEMBUNYI dulu, otomatis MUNCUL di sisi kanan
        # begitu baris melebihi tinggi kartu & HILANG sendiri saat
        # isinya muat. (Dulu scrollbar dibuat tapi tak pernah
        # dipack sehingga tidak pernah tampil di box ini.)
        vsb = ttk.Scrollbar(f_tb.badan, orient="vertical",
                            command=self.tree.yview)
        self._vsb_tb = vsb
        self._vsb_tb_tampil = False
        self.tree.configure(yscrollcommand=self._sinkron_vsb_tb)
        # v6.9: tombol GULIR CEPAT (klik & tahan) + lompat LANGKAH 1
        # / TERAKHIR - dipack SEBELUM tabel agar slot bawah kartunya
        # pasti (tabel + scrollbar mengisi ruang di atas strip ini)
        self.strip_gulir = buat_strip_gulir(f_tb.badan, self.tree)
        self.tree.pack(side="left", fill="both", expand=True)
        # v7.2: scrollbar HORIZONTAL gaya obrolan - muncul saat
        # kolom tabel lebih lebar dari kartunya (mis. jendela
        # disempitkan), bisa digeser ke kiri/kanan, hilang saat muat
        hsb = ttk.Scrollbar(f_tb.badan, orient="horizontal",
                            command=self.tree.xview)
        self._hsb_tb = hsb
        self._hsb_tb_tampil = False
        self.tree.configure(xscrollcommand=self._sinkron_hsb_tb)
        # warna per jenis langkah
        self.tree.tag_configure("genap", background=C_STRIPE)
        self.tree.tag_configure("ganjil", background=C_PANEL)
        self.tree.tag_configure("tklik", foreground=C_TEXT)
        self.tree.tag_configure("tjeda", foreground=C_ORANGE)
        self.tree.tag_configure("tgambar", foreground=C_BLUE)
        self.tree.tag_configure("tketik", foreground=C_GREEN)
        self.tree.tag_configure("ttombol", foreground=C_UNGU)
        self.tree.tag_configure("tscroll", foreground=C_TEAL)
        self.tree.tag_configure("tcatatan", foreground=C_MUTED)
        self.tree.tag_configure("tloop", foreground=C_UNGU, font=F_H)
        self.tree.tag_configure("off", foreground="#A4A8AE")
        self.tree.bind("<<TreeviewSelect>>", self._on_pilih_baris)
        # v7.3: Ctrl+C/V di tabel kini "break" - diproses di sini SAJA
        # (di luar tabel otomatis oleh penangan global ShellApp,
        # jadi tidak pernah dobel tempel)
        self.tree.bind("<Control-c>",
                       lambda _e: (self._salin(), "break")[1])
        self.tree.bind("<Control-v>",
                       lambda _e: (self._tempel(), "break")[1])
        self.tree.bind("<Delete>", lambda _e: self._hapus())
        self.tree.bind("<Control-a>", self._pilih_semua)
        self.tree.bind("<Button-3>", self._menu_klik_kanan)

        self.f_prop = KartuBulat(paned, judul="PROPERTI LANGKAH",
                                 padding=(8, 5, 8, 6))
        paned.add(self.f_prop, minsize=220, height=250, stretch="always")
        # v7.0: isi panel properti BISA DIGULIR (lihat CutMotions)
        self.panel_prop = PanelGulir(self.f_prop.badan)
        self.panel_prop.pack(fill="both", expand=True)
        self.prop_body = tk.Frame(self.panel_prop.badan, bg=C_BG)
        self.prop_body.pack(fill="both", expand=True)

    # ---------- pembantu tampilan ----------
    def _sinkron_vsb_tb(self, awal, akhir):
        """v7.1: bilah gulir tabel ALUR KERJA MAKRO gaya obrolan -
        muncul otomatis saat baris melebihi tinggi kartunya dan
        menghilang sendiri saat semua baris sudah muat (pola sama
        dengan PanelGulir di panel properti)."""
        vsb = self._vsb_tb
        try:
            vsb.set(awal, akhir)
            muat = (float(akhir) - float(awal)) >= 0.999
        except Exception:
            return
        if muat and self._vsb_tb_tampil:
            # semua baris muat -> scrollbar menghilang sendiri
            vsb.pack_forget()
            self._vsb_tb_tampil = False
        elif not muat and not self._vsb_tb_tampil:
            # baris penuh -> muncul lagi di sisi kanan tabel
            try:
                if self.tree.winfo_manager() == "pack":
                    vsb.pack(side="right", fill="y", before=self.tree)
                    self._vsb_tb_tampil = True
            except Exception:
                pass

    def _sinkron_hsb_tb(self, awal, akhir):
        """v7.2: scrollbar HORIZONTAL tabel gaya obrolan - muncul
        saat kolom lebih lebar dari kartunya (geser ke kiri/kanan),
        hilang sendiri saat semua kolom muat."""
        hsb = self._hsb_tb
        try:
            hsb.set(awal, akhir)
            muat = (float(akhir) - float(awal)) >= 0.999
        except Exception:
            return
        if muat and self._hsb_tb_tampil:
            hsb.pack_forget()
            self._hsb_tb_tampil = False
        elif not muat and not self._hsb_tb_tampil:
            try:
                if self.tree.winfo_manager() == "pack":
                    hsb.pack(side="bottom", fill="x",
                             before=self.tree)
                    self._hsb_tb_tampil = True
            except Exception:
                pass

    def _tb_btn(self, parent, teks, cmd, bg=None, fg=None, aktif=None,
                font=None):
        # v5.7: tombol kapsul membulat menggantikan tk.Button datar
        b = TombolKapsul(parent, teks=teks, perintah=cmd,
                         bg=bg or C_PANEL2, fg=fg or C_TEXT, font=font)
        b.pack(side="left", padx=3, pady=2)
        return b

    def _pilih_semua(self, _ev=None):
        """v5.7: Ctrl+A - pilih semua baris di tabel."""
        semua = self.tree.get_children()
        if semua:
            self.tree.selection_set(semua)
        return "break"

    def _tb_pemisah(self, parent):
        tk.Frame(parent, bg=C_LINE, width=2).pack(side="left", fill="y",
                                                  padx=4, pady=4)

    def _baris_prop(self, label, lebar_label=30):
        row = tk.Frame(self.prop_body, bg=C_BG)
        row.pack(fill="x", pady=1)
        tk.Label(row, text=label, bg=C_BG, fg=C_MUTED, font=F_XS,
                 width=lebar_label, anchor="e").pack(side="left",
                                                     padx=(0, 6))
        return row

    def _ent_prop(self, row, var, lebar=8, tengah=True):
        e = tk.Entry(row, textvariable=var, width=lebar, bg=C_PANEL,
                     fg=C_TEXT, relief="solid", bd=1, font=F_N,
                     justify="center" if tengah else "left",
                     highlightthickness=0)
        e.pack(side="left", ipady=3)
        return e

    def _btn_prop(self, row, teks, cmd, bg=C_BLUE_L, fg=C_BLUE_D):
        b = tk.Button(row, text=teks, command=cmd, bg=bg, fg=fg,
                      font=F_XS, relief="raised", bd=1, cursor="hand2",
                      activebackground=C_SELROW, activeforeground=fg)
        b.pack(side="left", padx=(6, 0), ipadx=6, ipady=2)
        return b

    def _tampilkan_info(self, teks, warna=C_ORANGE):
        if self.lbl_ambil is not None and self.lbl_ambil.winfo_exists():
            self.lbl_ambil.config(text=teks, fg=warna)

    # ================== BANTUAN STATUS (thread-safe) ==================
    def _set_status(self, msg, color=C_GREEN):
        def do():
            try:
                self.shell.lbl_status.config(text=msg, fg=color)
            except Exception:
                pass
        self.root.after(0, do)

    def _set_progress(self, msg):
        self._set_status(msg, C_BLUE)

    def _sleep(self, seconds):
        """Tidur yang bisa dibatalkan kapan saja lewat tombol stop."""
        end = time.time() + seconds
        while not self.stop_event.is_set():
            remain = end - time.time()
            if remain <= 0:
                break
            time.sleep(min(0.05, remain))

    # ================== TABEL ALUR KERJA ==================
    def _uid_baru(self):
        self._uid += 1
        return self._uid

    def _get(self, uid):
        if not uid:
            return None
        for l in self.langkah:
            if l.get("uid") == uid:
                return l
        return None

    def _idx_of(self, uid):
        for i, l in enumerate(self.langkah):
            if l.get("uid") == uid:
                return i
        return None

    def _detail_langkah(self, l):
        return studio_detail_teks(l)

    def _ulang_langkah(self, l):
        return studio_ulang_teks(l)

    def _refresh_tabel(self):
        if not hasattr(self, "tree"):
            return
        anak = self.tree.get_children()
        if anak:
            self.tree.delete(*anak)
        for i, l in enumerate(self.langkah):
            jenis = l["jenis"]
            nama = str(l.get("nama") or "") or LABEL_JENIS[jenis]
            if jenis == "CATATAN" and not l.get("nama"):
                nama = "CATATAN"
            aktif = bool(l.get("aktif", True))
            if not aktif:
                nama = "(nonaktif) " + nama
            detail = self._detail_langkah(l)
            jeda_t = "{:.1f}s".format(_angka(l.get("jeda"), 0.5, 0,
                                             86400))
            tag = {"KLIK": "tklik", "GAMBAR": "tgambar", "KETIK": "tketik",
                   "TANGGAL_JAM": "tketik", "VIDEO_CAPTION": "tketik",
                   "TOMBOL": "ttombol", "SCROLL": "tscroll",
                   "CATATAN": "tcatatan", "JEDA": "tjeda",
                   "PILIHOCR": "tklik",
                   "LOOP_MULAI": "tloop", "LOOP_AKHIR": "tloop"}.get(
                       jenis, "tklik")
            if not aktif:
                tag = "off"
            zebra = "genap" if i % 2 == 0 else "ganjil"
            self.tree.insert("", "end", iid=l["uid"], tags=(tag, zebra),
                             values=(i + 1, nama, detail, jeda_t,
                                     self._ulang_langkah(l)))
        if self.sel and self.tree.exists(self.sel):
            try:
                # v6.5: pulihkan seleksi SECARA SENYAP - bila dipulihkan
                # biasa, event <<TreeviewSelect>> memicu _render_properti
                # yang MENGHANCURKAN panel properti di tengah user
                # mengetik -> fokus box hilang setelah 1 huruf (bug UX:
                # "ketik 1 huruf langsung keluar")
                if tuple(self.tree.selection()) != (self.sel,):
                    self._senyap_pilih = True
                    try:
                        self.tree.selection_set(self.sel)
                        self.tree.see(self.sel)
                    finally:
                        self._senyap_pilih = False
                else:
                    self.tree.see(self.sel)
            except Exception:
                pass
        self._simpan_auto()

    def _on_pilih_baris(self, _ev=None):
        # v6.5: lihat penjelasan di _on_pilih_baris tab CutMotions -
        # seleksi sama = panel sudah benar, jangan render ulang
        if getattr(self, "_senyap_pilih", False):
            return
        sel = self.tree.selection()
        if not sel:
            return
        if tuple(sel) == getattr(self, "_render_sel", None):
            return
        self.sel = sel[0]
        self._render_properti()

    # ================== TAMBAH / SUNTING LANGKAH ==================
    def _tambah(self, jenis):
        self._undo_push()   # v7.3: tambah langkah bisa di-undo
        l = studio_langkah_baru(jenis, self._uid_baru())
        # v6.2: langkah ISI TANGGAL-JAM yang dibuat di tab Studio
        # bawaan mengambil nilai dari kartu VIDEO & CAPTION tab ini
        if jenis == "TANGGAL_JAM":
            l["sumber"] = "Studio Makro (tab ini)"
        i = self._idx_of(self.sel)
        if i is None:
            self.langkah.append(l)
        else:
            self.langkah.insert(i + 1, l)
        self.sel = l["uid"]
        self._refresh_tabel()
        try:
            self.tree.selection_set(l["uid"])
            self.tree.see(l["uid"])
        except Exception:
            pass
        self._render_properti()
        self._set_status("Langkah {} ditambahkan - atur di panel "
                         "PROPERTI LANGKAH di bawah.".format(
                             LABEL_JENIS[jenis]), C_GREEN)

    # ================== v6.2: KARTU VIDEO & CAPTION ==================
    def _pilih_video(self):
        """Pilih video untuk kartu Studio (ganti daftar lama)."""
        filetypes = [("File video", " ".join("*" + e for e in VIDEO_EXTS)),
                     ("Semua file", "*.*")]
        awal = self.video_dir_ingat or os.path.expanduser("~")
        paths = filedialog.askopenfilenames(
            title="Pilih video untuk makro Studio",
            initialdir=awal if os.path.isdir(awal) else None,
            filetypes=filetypes)
        if not paths:
            return
        self._set_video_list([os.path.normpath(p) for p in paths])

    def _tambah_video(self):
        """TAMBAH video ke daftar kartu Studio (anti-duplikat)."""
        filetypes = [("File video", " ".join("*" + e for e in VIDEO_EXTS)),
                     ("Semua file", "*.*")]
        awal = self.video_dir_ingat or os.path.expanduser("~")
        paths = filedialog.askopenfilenames(
            title="Tambah video ke daftar Studio",
            initialdir=awal if os.path.isdir(awal) else None,
            filetypes=filetypes)
        if not paths:
            return
        baru = list(self.video_terpilih)
        n_ditambah = 0
        for p in (os.path.normpath(x) for x in paths):
            if p not in baru:
                baru.append(p)
                n_ditambah += 1
        if n_ditambah:
            self._set_video_list(baru)
            self._set_status("{} video ditambahkan ke daftar Studio."
                             .format(n_ditambah), C_GREEN)
        else:
            self._set_status("Tidak ada video baru (semua sudah di "
                             "daftar).", C_ORANGE)

    def _hapus_video_pilihan(self):
        """Hapus baris-baris yang disorot di daftar kartu Studio."""
        if not hasattr(self, "lb_video"):
            return
        idxs = list(self.lb_video.curselection())
        if not idxs:
            messagebox.showinfo(
                APP_NAME, "Sorot dulu video di daftar yang mau dihapus, "
                          "lalu klik HAPUS TERPILIH.")
            return
        sisa = [p for i, p in enumerate(self.video_terpilih)
                if i not in set(idxs)]
        self._set_video_list(sisa)
        self._set_status("{} video dibuang dari daftar Studio.".format(
            len(idxs)), C_ORANGE)

    def _kosongkan_video(self):
        """Kosongkan seluruh daftar video kartu Studio."""
        if not self.video_terpilih:
            return
        if messagebox.askyesno(
                APP_NAME,
                "Kosongkan daftar {} video di kartu VIDEO & CAPTION "
                "Studio?".format(len(self.video_terpilih))):
            self._set_video_list([])
            self._set_status("Daftar video Studio dikosongkan.", C_ORANGE)

    def _set_video_list(self, paths):
        """Pasang daftar video kartu Studio + rapikan UI & jumlah."""
        self.video_terpilih = list(paths or [])
        for p in reversed(self.video_terpilih):
            d = os.path.dirname(p)
            if os.path.isdir(d):
                self.video_dir_ingat = d
                break
        # jumlah ikut terisi otomatis sesuai banyaknya pilihan
        if self.video_terpilih:
            self.vars["jumlah"].set(str(len(self.video_terpilih)))
        self._refresh_video_list()
        self._update_count()
        self._update_preview()
        self._simpan_auto()

    def _refresh_video_list(self):
        """Tampilkan ulang daftar nama video di kartu Studio."""
        if not hasattr(self, "lb_video"):
            return
        self.lb_video.delete(0, "end")
        for i, p in enumerate(self.video_terpilih, 1):
            self.lb_video.insert("end", "{}. {}".format(
                i, os.path.basename(p)))
        if hasattr(self, "lbl_video_status"):
            if not self.video_terpilih:
                self.lbl_video_status.config(
                    text="Belum ada video - klik PILIH VIDEO... (kosong = "
                         "data diambil dari tab CutMotions bila ada)",
                    fg=C_ORANGE)
            else:
                self.lbl_video_status.config(
                    text="{} video tersimpan di Studio (urutan pilihan)"
                         .format(len(self.video_terpilih)), fg=C_GREEN)

    def _nama_video_studio(self):
        """Daftar NAMA video kartu Studio (urutan pilihan)."""
        return [os.path.basename(p) for p in self.video_terpilih]

    def _update_count(self, *_):
        if not hasattr(self, "lbl_count"):
            return
        n = len(self.video_terpilih)
        if n:
            self.lbl_count.config(
                text="{} video terpilih (urutan pilihan).".format(n),
                fg=C_BLUE)
        else:
            self.lbl_count.config(
                text="Kartu Studio masih kosong.", fg=C_MUTED)

    def _update_preview(self, *_):
        if not hasattr(self, "lbl_preview"):
            return
        if self.video_terpilih:
            contoh = os.path.basename(self.video_terpilih[0])
        else:
            contoh = "melati"
        # v7.3: urutan ikut pilihan URUTAN CAPTION di kartu ini
        teks = compose_caption(
            self.vars["caption"].get(), contoh,
            video_dulu=(self.vars["urutan_caption"].get()
                        == CAPTION_URUTAN_OPSI[1]))
        n = len(teks)
        self.lbl_preview.config(
            text="Pratinjau caption Studio:  {}   ({}{}/{} kar)".format(
                teks, n, "!" if n > JUDUL_MAX else "", JUDUL_MAX),
            fg=C_RED if n > JUDUL_MAX else C_GREEN)

    def _data_sumber(self):
        """v6.2: kumpulkan data videos/caption/tanggal/jumlah sesuai
        pilihan AMBIL DATA DARI di kartu VIDEO & CAPTION Studio.

        Kembalikan dict {videos, caption, tanggal, jumlah, sumber}.
        Dipisah dari _start supaya bisa diuji lewat selftest.
        """
        cut = self.shell.tab_cut if self.shell is not self else None
        pilihan = self.vars["sumber_data"].get()
        if pilihan not in SUMBER_DATA_OPSI:
            pilihan = SUMBER_DATA_OPSI[0]
        s_videos = self._nama_video_studio()
        s_caption = self.vars["caption"].get().strip()
        s_tanggal = self.vars["tanggal"].get().strip()
        # v7.3: URUTAN CAPTION kartu Studio (True = Video - Caption)
        s_video_dulu = (self.vars["urutan_caption"].get()
                        == CAPTION_URUTAN_OPSI[1])
        try:
            s_jumlah = int(_angka(self.vars["jumlah"].get(), 0, 0,
                                  MAX_BATCH))
        except Exception:
            s_jumlah = 0
        c_videos = cut.antrian_video_studio() if cut is not None else []
        c_caption = cut.vars["caption"].get() if cut is not None else ""
        c_tanggal = cut.vars["tanggal"].get().strip() \
            if cut is not None else ""
        c_video_dulu = (cut.vars["urutan_caption"].get()
                        == CAPTION_URUTAN_OPSI[1]) if cut is not None \
            else False
        c_jumlah = int(_angka(cut.vars["jumlah"].get(), 0, 0, MAX_BATCH)) \
            if cut is not None else 0
        if pilihan == "Studio Makro (tab ini)":
            videos, caption, tanggal, jumlah = (
                s_videos, s_caption, s_tanggal, s_jumlah)
            video_dulu = s_video_dulu
        elif pilihan == "Tab CutMotions":
            videos, caption, tanggal, jumlah = (
                c_videos, c_caption, c_tanggal, c_jumlah)
            video_dulu = c_video_dulu
        else:  # Otomatis: Studio dulu, CutMotions untuk yang kosong
            videos = s_videos or c_videos
            caption = s_caption or c_caption
            tanggal = s_tanggal or c_tanggal
            jumlah = s_jumlah or c_jumlah
            # v7.3: urutan ikut caption yang terpilih (yang tidak kosong)
            video_dulu = s_video_dulu if s_caption else c_video_dulu
        return {"videos": list(videos), "caption": caption,
                "tanggal": tanggal, "jumlah": jumlah,
                "video_dulu": bool(video_dulu),
                "sumber": pilihan}

    # ================== UNDO v7.3 ==================
    def _keadaan_langkah(self):
        """v7.3: salinan seluruh alur kerja tab Studio."""
        return {"langkah": json.loads(json.dumps(self.langkah)),
                "sel": self.sel}

    def _undo_push(self):
        """v7.3: simpan keadaan SEKARANG sebelum operasi yang mengubah
        alur (tambah/tempel/hapus/geser/template/buka/makro baru)."""
        try:
            self._tumpukan_undo.append(self._keadaan_langkah())
            if len(self._tumpukan_undo) > 60:
                self._tumpukan_undo.pop(0)
            self._tumpukan_redo.clear()
        except Exception:
            pass

    def _undo_pulihkan(self, keadaan):
        """v7.3: pasang kembali alur lama lalu segarkan UI."""
        if not keadaan:
            return
        self.langkah = keadaan["langkah"]
        self.sel = keadaan["sel"]
        self._refresh_tabel()
        self._render_properti()

    def _undo(self):
        """v7.3: Ctrl+Z - batalkan operasi alur terakhir."""
        if not self._tumpukan_undo:
            self._set_status("Tidak ada yang bisa di-undo.", C_MUTED)
            return
        self._tumpukan_redo.append(self._keadaan_langkah())
        keadaan = self._tumpukan_undo.pop()
        self._undo_pulihkan(keadaan)
        self._set_status("UNDO berhasil - alur kembali seperti "
                         "sebelumnya (Ctrl+Y = ulangi lagi).", C_GREEN)

    def _undo_redo(self):
        """v7.3: Ctrl+Y - pasang lagi yang tadi di-undo."""
        if not self._tumpukan_redo:
            self._set_status("Tidak ada yang bisa di-ulangi (redo).",
                             C_MUTED)
            return
        self._tumpukan_undo.append(self._keadaan_langkah())
        keadaan = self._tumpukan_redo.pop()
        self._undo_pulihkan(keadaan)
        self._set_status("REDO berhasil - perubahan undo dipasang lagi.",
                         C_GREEN)

    def _salin(self, diam=False):
        """v5.7: salin SEMUA langkah terpilih (urut tampil).
        v7.3: `diam=True` (panggilan global Ctrl+C) -> tanpa jendela
        pesan, cukup status bar."""
        pilih = [self._get(u) for u in self.tree.selection()]
        pilih = [l for l in pilih if l]
        if not pilih:
            l = self._get(self.sel)
            pilih = [l] if l else []
        if not pilih:
            if diam:   # v7.3: panggilan global -> cukup status bar
                self._set_status(
                    "Klik dulu baris langkah yang mau disalin "
                    "(Ctrl/SHIFT = banyak, Ctrl+A = semua).", C_ORANGE)
                return
            messagebox.showinfo(
                APP_NAME,
                "Klik dulu satu baris langkah yang mau disalin.\n\n"
                "Tahan CTRL atau SHIFT saat mengklik untuk memilih "
                "BANYAK langkah sekaligus (Ctrl+A = semua).")
            return
        self.papan_klip = {"banyak": [json.loads(json.dumps(l))
                                      for l in pilih]}
        self._set_status("{} langkah disalin - klik baris tujuan lalu "
                         "TEMPEL (Ctrl+V).".format(len(pilih)), C_GREEN)

    def _tempel(self, diam=False):
        """v5.7: tempel 1 ATAU BANYAK salinan berurutan setelah acuan.
        v7.3: `diam=True` (panggilan global Ctrl+V) -> tanpa jendela
        pesan; keadaan lama disimpan dulu utk undo (Ctrl+Z)."""
        klip = self.papan_klip
        if not klip:
            if diam:   # v7.3: panggilan global -> cukup status bar
                self._set_status(
                    "Belum ada langkah yang disalin - tekan Ctrl+C "
                    "dulu di tabel.", C_ORANGE)
                return
            messagebox.showinfo(APP_NAME, "Belum ada langkah yang "
                                          "disalin.\n\nKlik satu baris "
                                          "lalu SALIN (Ctrl+C) dulu.")
            return
        self._undo_push()   # v7.3: tempel bisa di-undo (Ctrl+Z)
        items = klip.get("banyak") or [klip]
        i = self._idx_of(self.sel)
        dipaste = []
        for it in items:
            baru = json.loads(json.dumps(it))
            baru["uid"] = "s{}".format(self._uid_baru())
            if i is None:
                self.langkah.append(baru)
            else:
                self.langkah.insert(i + 1, baru)
                i += 1
            dipaste.append(baru["uid"])
        self.sel = dipaste[-1]
        self._refresh_tabel()
        try:
            self.tree.selection_set(*dipaste)
            self.tree.see(self.sel)
        except Exception:
            pass
        self._render_properti()
        self._set_status("{} langkah ditempel berurutan - semua "
                         "parameternya ikut tersalin, silakan "
                         "disunting.".format(len(dipaste)), C_GREEN)

    def _hapus(self):
        """v5.7: hapus SEMUA langkah terpilih sekaligus."""
        pilih = [self._get(u) for u in self.tree.selection()]
        pilih = [l for l in pilih if l]
        if not pilih:
            l = self._get(self.sel)
            pilih = [l] if l else []
        if not pilih:
            messagebox.showinfo(
                APP_NAME,
                "Pilih dulu baris langkah yang mau dihapus.\n\n"
                "Tahan CTRL/SHIFT saat mengklik untuk menghapus "
                "BANYAK langkah sekaligus.")
            return
        if len(pilih) == 1:
            pesan = "Hapus langkah '{}'?".format(
                pilih[0].get("nama") or LABEL_JENIS[pilih[0]["jenis"]])
        else:
            pesan = ("Hapus {} langkah terpilih sekaligus?".format(
                len(pilih)))
        if not messagebox.askyesno(APP_NAME, pesan):
            return
        self._undo_push()   # v7.3: hapus bisa di-undo (Ctrl+Z)
        i0 = self._idx_of(pilih[0]["uid"])
        for l in pilih:
            try:
                self.langkah.remove(l)
            except ValueError:
                pass
        self.sel = None
        if i0 is not None and 0 <= i0 < len(self.langkah):
            self.sel = self.langkah[i0]["uid"]
        elif self.langkah:
            self.sel = self.langkah[-1]["uid"]
        self._refresh_tabel()
        self._render_properti()
        self._set_status("{} langkah dihapus.".format(len(pilih)),
                         C_ORANGE)

    def _geser_langkah(self, delta):
        i = self._idx_of(self.sel)
        if i is None:
            return
        j = i + delta
        if j < 0 or j >= len(self.langkah):
            return
        self._undo_push()   # v7.3: geser bisa di-undo (Ctrl+Z)
        self.langkah[i], self.langkah[j] = self.langkah[j], \
            self.langkah[i]
        self._refresh_tabel()
        try:
            self.tree.selection_set(self.sel)
            self.tree.see(self.sel)
        except Exception:
            pass

    def _naik(self):
        self._geser_langkah(-1)

    def _turun(self):
        self._geser_langkah(1)

    def _toggle_aktif(self):
        """v5.7: nyalakan/matikan SEMUA langkah terpilih sekaligus."""
        pilih = [self._get(u) for u in self.tree.selection()]
        pilih = [l for l in pilih if l]
        if not pilih:
            l = self._get(self.sel)
            pilih = [l] if l else []
        if not pilih:
            return
        target = not bool(pilih[0].get("aktif", True))
        for l in pilih:
            l["aktif"] = target
        self._refresh_tabel()
        self._set_status("{} langkah {}.".format(
            len(pilih),
            "DINYALAKAN" if target else "DIMATIKAN (dilewati saat "
                                        "jalan)"),
            C_GREEN if target else C_ORANGE)

    def _menu_klik_kanan(self, ev):
        iid = self.tree.identify_row(ev.y)
        # v5.7: klik kanan pada baris yang SUDAH terpilih bersama
        # tidak boleh merusak pilihan banyak
        if iid and iid not in self.tree.selection():
            self.tree.selection_set(iid)
        n = len(self.tree.selection())
        m = tk.Menu(self.wadah, tearoff=0)
        menu_gelap(m)
        m.add_command(label="Tahan CTRL / SHIFT saat klik = pilih "
                            "banyak langkah",
                      state="disabled")
        m.add_separator()
        m.add_command(label="Salin {}  (Ctrl+C)".format(
                          "{} langkah terpilih".format(n) if n > 1
                          else "langkah ini"),
                      command=self._salin)
        m.add_command(label="Tempel salinan di sini  (Ctrl+V)",
                      command=self._tempel)
        # v7.3: undo/redo juga bisa dari klik kanan
        m.add_command(label="Undo (batalkan perubahan terakhir)  "
                            "(Ctrl+Z)", command=self._undo)
        m.add_command(label="Ulangi yang di-undo  (Ctrl+Y)",
                      command=self._undo_redo)
        m.add_separator()
        m.add_command(label="Naikkan", command=self._naik)
        m.add_command(label="Turunkan", command=self._turun)
        m.add_command(label="Nyalakan / Matikan (semua yang terpilih)",
                      command=self._toggle_aktif)
        m.add_separator()
        m.add_command(label="Hapus {}  (Del)".format(
                          "langkah terpilih" if n > 1
                          else "langkah ini"),
                      command=self._hapus)
        try:
            m.tk_popup(ev.x_root, ev.y_root)
        finally:
            m.grab_release()

    # ================== PANEL PROPERTI ==================
    def _render_properti(self):
        self._loading_prop = True
        try:
            self.panel_prop.ke_atas()  # v7.0: mulai selalu dari atas
        except Exception:
            pass
        try:
            self._render_sel = tuple(self.tree.selection())  # v6.5
        except Exception:
            pass
        # v5.7: BANYAK baris terpilih -> panel aksi massal
        pilihan = self.tree.selection()
        if len(pilihan) > 1:
            render_properti_multi(
                self, pilihan,
                "\n  -  AKTIF/MATI menyalakan / mematikan semua yang "
                "terpilih\n")
            return
        self._loading_prop = True
        for wdg in self.prop_body.winfo_children():
            wdg.destroy()
        try:
            self.panel_prop.mulai_isi()  # v7.0: reset tinggi konten
        except Exception:
            pass
        self.lbl_ambil = None
        l = self._get(self.sel)
        if not l:
            tk.Label(
                self.prop_body,
                text="ALUR KERJA MASIH KOSONG / BELUM ADA BARIS "
                     "TERPILIH.\n\n"
                     "Cara pakai:\n"
                     "1. Klik salah satu tombol + di toolbar atas "
                     "(mis. + KLIK TITIK, + JEDA, + CARI GAMBAR, "
                     "+ KETIK TEKS, + TANGGAL-JAM, + VIDEO+CAPTION).\n"
                     "2. Klik barisnya di tabel ALUR KERJA.\n"
                     "3. Atur propertinya di panel ini (posisi, teks, "
                     "jeda, jumlah klik, gambar referensi, dll).\n"
                     "4. Ulangi sampai alur selesai, lalu JALANKAN "
                     "(F6).\n\n"
                     "CARA LEBIH CEPAT: klik tombol ● REKAM AKSI di "
                     "atas - kerjakan aksimu langsung di layar (klik, "
                     "ketik, scroll) dan semuanya terekam otomatis "
                     "menjadi langkah di tabel ini. Tekan F8 untuk "
                     "berhenti merekam.\n\n"
                     "Contoh alur sederhana:\n"
                     "+ CARI GAMBAR (klik tombol login)  >  + KETIK "
                     "TEKS (email)  >  + TEKAN TOMBOL (Tab)  >  "
                     "+ KETIK TEKS (kata sandi)  >  + TEKAN TOMBOL "
                     "(Enter).",
                bg=C_BG, fg=C_MUTED, font=F_S, anchor="w",
                justify="left", wraplength=880).pack(fill="x",
                                                     pady=(4, 0))
            self._loading_prop = False
            return
        jenis = l["jenis"]
        judul = str(l.get("nama") or "") or LABEL_JENIS[jenis]
        self.pv = {
            "nama": tk.StringVar(value=str(l.get("nama") or "")),
            "jeda": tk.StringVar(value="{:.1f}".format(
                _angka(l.get("jeda"), 0.5, 0, 86400))),
        }
        kepala = tk.Frame(self.prop_body, bg=C_BG)
        kepala.pack(fill="x", pady=(0, 4))
        tk.Label(kepala, text="{}   -   {}".format(judul,
                                                   LABEL_JENIS[jenis]),
                 bg=C_BG, fg=C_TEXT, font=F_H, anchor="w",
                 wraplength=860, justify="left").pack(fill="x")

        # ---- nama + jeda (semua jenis) ----
        r = self._baris_prop("NAMA LANGKAH (opsional)")
        self._ent_prop(r, self.pv["nama"], 30, tengah=False)
        r = self._baris_prop("JEDA SEBELUM LANGKAH (detik)")
        self._ent_prop(r, self.pv["jeda"], 6)

        pos = l.get("posisi")
        if jenis in ("KLIK", "TANGGAL_JAM", "VIDEO_CAPTION", "PILIHOCR"):
            self.pv["x"] = tk.StringVar(value=str(pos[0]) if pos else "")
            self.pv["y"] = tk.StringVar(value=str(pos[1]) if pos else "")
            r = self._baris_prop("POSISI KLIK DULU (opsional) X , Y")
            self._ent_prop(r, self.pv["x"], 6)
            tk.Label(r, text=",", bg=C_BG, fg=C_MUTED,
                     font=F_N).pack(side="left", padx=2)
            self._ent_prop(r, self.pv["y"], 6)
            self._btn_prop(r, "AMBIL (5 dtk)",
                           lambda: self._ambil_posisi(l["uid"]))
            self._btn_prop(r, "LIHAT",
                           lambda: self._lihat_posisi(l["uid"]), bg=C_BG)
            tk.Label(r, text="dikosongkan = ketik di posisi kursor "
                             "sekarang", bg=C_BG, fg=C_MUTED,
                     font=F_XS).pack(side="left", padx=6)

        if jenis == "KLIK":
            self.pv["tombol_mouse"] = tk.StringVar(
                value=l.get("tombol_mouse")
                if l.get("tombol_mouse") in MOUSE_OPSI else "Klik kiri")
            self.pv["klik"] = tk.StringVar(value=str(
                int(_angka(l.get("klik"), 1, 0, 500))))
            self.pv["jeda_klik"] = tk.StringVar(value="{:.2f}".format(
                _angka(l.get("jeda_klik"), 0.3, 0.05, 60)))
            self.pv["geser"] = tk.StringVar(value=str(
                int(_angka(l.get("geser"), 0, 0, 100000))))
            r = self._baris_prop("JENIS KLIK")
            tk.OptionMenu(r, self.pv["tombol_mouse"],
                          *MOUSE_OPSI).pack(side="left")
            tk.Label(r, text="JUMLAH KLIK:", bg=C_BG, fg=C_MUTED,
                     font=F_XS).pack(side="left", padx=(12, 4))
            self._ent_prop(r, self.pv["klik"], 6)
            tk.Label(r, text="JEDA ANTAR KLIK (detik):", bg=C_BG,
                     fg=C_MUTED, font=F_XS).pack(side="left",
                                                 padx=(12, 4))
            self._ent_prop(r, self.pv["jeda_klik"], 6)
            r = self._baris_prop("GESER PER PUTARAN ULANGI (px)")
            self._ent_prop(r, self.pv["geser"], 7)
            tk.Label(r, text="0 = tanpa geser. Untuk klik per baris "
                             "video dalam blok ULANGI: isi jarak antar "
                             "baris (Y turun sejauh nilai ini x nomor "
                             "putaran).",
                     bg=C_BG, fg=C_MUTED, font=F_XS, wraplength=520,
                     justify="left").pack(side="left", padx=6)
        elif jenis == "PILIHOCR":
            self.pv["jumlah_ocr"] = tk.StringVar(value=str(
                int(_angka(l.get("jumlah_ocr"), 0, 0, 100000))))
            self.pv["jeda_klik"] = tk.StringVar(value="{:.2f}".format(
                _angka(l.get("jeda_klik"), 0.5, 0.05, 60)))
            tk.Label(
                self.prop_body,
                text="PILIH+OCR VIDEO DIALOG (v8.3.2): TITIK X,Y "
                     "di atas = video PERTAMA di dialog pilih file. "
                     "Saat jalan: klik titik itu, blok seleksi "
                     "DITUMBUHKAN PENUH dengan SHIFT+panah bawah "
                     "(cepat, tanpa OCR antar langkah), lalu SEMUA "
                     "nama dibaca OCR SEKALI - urutan hasil = "
                     "URUTAN KLIK; jumlah tidak pas -> dipakai "
                     "apa adanya (tidak memilih ulang); langkah "
                     "PILIH+OCR dgn titik sama saat dialog masih "
                     "terbuka dilewati (anti pilih ulang); jeda "
                     "klik & antar tekanan dibatasi otomatis "
                     "(<=1/0.5 detik) walau kolom JEDA besar. "
                     "Nama masuk DAFTAR VIDEO (URUTAN) kartu; caption "
                     "maju urut per putaran dan NAMA YANG SUDAH "
                     "DIPAKAI OTOMATIS DIHAPUS dari box. Tip: taruh "
                     "langkah ini SEKALI di awal (di luar ULANGI "
                     "SEMUA) supaya cepat. Pakai dialog buka file "
                     "Windows standar (Ctrl+C menyalin nama file).",
                bg=C_BG, fg=C_BLUE, font=F_XS, anchor="w",
                wraplength=860, justify="left").pack(fill="x")
            r = self._baris_prop("JUMLAH VIDEO DISELEK (0 = ikut kartu)")
            self._ent_prop(r, self.pv["jumlah_ocr"], 6)
            tk.Label(r, text="JEDA ANTAR NAMA (detik):",
                     bg=C_BG, fg=C_MUTED, font=F_XS).pack(
                         side="left", padx=(12, 4))
            self._ent_prop(r, self.pv["jeda_klik"], 6)
        elif jenis == "JEDA":
            self.pv["detik"] = tk.StringVar(value="{:.1f}".format(
                _angka(l.get("detik"), 1.0, 0, 86400)))
            r = self._baris_prop("TUNGGU BERAPA DETIK")
            self._ent_prop(r, self.pv["detik"], 8)
            tk.Label(r, text="mis. 2.5 (boleh koma atau titik)",
                     bg=C_BG, fg=C_MUTED, font=F_XS).pack(side="left",
                                                          padx=6)
        elif jenis == "GAMBAR":
            g = l.get("gambar") or \
                studio_langkah_baru("GAMBAR", 0)["gambar"]
            self.pv["g_path"] = tk.StringVar(
                value=str(g.get("path") or ""))
            self.pv["g_aksi"] = tk.StringVar(
                value=g.get("aksi") if g.get("aksi") in GAMBAR_AKSI_OPSI
                else "Klik di gambar")
            self.pv["g_gagal"] = tk.StringVar(
                value=g.get("gagal") if g.get("gagal")
                in GAMBAR_GAGAL_OPSI_STUDIO else "Lewati langkah")
            self.pv["g_mirip"] = tk.StringVar(
                value=str(g.get("mirip") or "0.80"))
            f = g.get("fokus")
            if isinstance(f, (list, tuple)) and len(f) == 4:
                fokus_teks = "({},{}) - ({},{})".format(
                    f[0], f[1], f[2], f[3])
            else:
                fokus_teks = "Seluruh layar (tidak dibatasi)"
            self.pv["g_fokus"] = tk.StringVar(value=fokus_teks)
            tk.Label(self.prop_body,
                     text="TANPA perlu mengisi X,Y lagi: gambar referensi "
                          "dicari lalu LANGSUNG DIKLIK (atau hanya "
                          "dipindah). AREA FOKUS opsional untuk "
                          "membatasi daerah pencariannya.",
                     bg=C_BG, fg=C_BLUE, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(fill="x")
            r = self._baris_prop("GAMBAR REFERENSI")
            self._ent_prop(r, self.pv["g_path"], 42, tengah=False)
            self._btn_prop(r, "PILIH GAMBAR...",
                           lambda: self._pilih_gambar(l["uid"]))
            self._btn_prop(r, "POTONG GAMBAR...",
                           lambda: self._potong_gambar(l["uid"]))
            # v5.1: pratinjau gambar referensi langkah ini
            self.pv["g_thumb"] = tk.Label(self.prop_body, bg=C_PANEL,
                                          relief="solid", bd=1, anchor="w")
            self.pv["g_thumb"].pack(anchor="w", padx=18, pady=(3, 2))
            _thumb = muat_thumbnail(str(g.get("path") or ""))
            if _thumb is not None:
                self.pv["g_thumb"].configure(image=_thumb)
                self.pv["g_thumb"].image = _thumb
            else:
                self.pv["g_thumb"].configure(
                    text="  Belum ada gambar - klik POTONG GAMBAR, lalu "
                         "SERET kotak langsung di layar  ",
                    fg=C_MUTED, font=F_XS)
            # v5.3: AREA FOKUS (opsional) - dipilih dengan menyeret
            r = self._baris_prop("AREA FOKUS (opsional)")
            self._ent_prop(r, self.pv["g_fokus"], 26, tengah=False)
            self._btn_prop(r, "PILIH AREA FOKUS...",
                           lambda: self._pilih_area_fokus(l["uid"]))
            self._btn_prop(r, "KOSONGKAN",
                           lambda: self._fokus_kosongkan(l["uid"]),
                           bg=C_BG)
            tk.Label(r, text="diisi dengan MENYERET kotak di layar",
                     bg=C_BG, fg=C_MUTED, font=F_XS).pack(side="left",
                                                          padx=6)
            r = self._baris_prop("SAAT KETEMU:")
            tk.OptionMenu(r, self.pv["g_aksi"],
                          *GAMBAR_AKSI_OPSI).pack(side="left")
            tk.Label(r, text="SAAT TIDAK KETEMU:", bg=C_BG, fg=C_MUTED,
                     font=F_XS).pack(side="left", padx=(12, 4))
            tk.OptionMenu(r, self.pv["g_gagal"],
                          *GAMBAR_GAGAL_OPSI_STUDIO).pack(side="left")
            r = self._baris_prop("KEMIRIPAN:")
            self._ent_prop(r, self.pv["g_mirip"], 6)
            self._btn_prop(r, "TES CARI LANGKAH INI", self._tes_cari)
            tk.Label(self.prop_body,
                     text="v5.3: tidak perlu POSISI X,Y lagi - gambar "
                          "dicari di AREA FOKUS (atau seluruh layar bila "
                          "kosong) lalu diklik tepat di gambarnya. PILIH "
                          "AREA FOKUS = layar dibekukan, SERET kotak di "
                          "daerah tempat gambar biasanya muncul (mis. "
                          "daftar negara saja, bukan seluruh halaman) - "
                          "pencarian lebih cepat & lebih akurat. Potongan "
                          "jadi file BARU di folder data\\referensi; "
                          "zoom browser jangan diubah setelah dipotong.",
                     bg=C_BG, fg=C_ORANGE, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(
                         fill="x", pady=(4, 0))
            # v6.8: penjelasan pilihan SAAT TIDAK KETEMU
            tk.Label(self.prop_body,
                     text="v6.8 SAAT TIDAK KETEMU: Lewati langkah = "
                          "langsung ke langkah berikutnya | Klik tengah "
                          "area = klik tengah AREA FOKUS | Stop alur = "
                          "alur berhenti | Tunggu sampai ketemu = dicari "
                          "TERUS tanpa batas waktu sampai gambarnya "
                          "muncul, baru lanjut (bisa dihentikan lewat "
                          "tombol/hotkey STOP kapan saja).",
                     bg=C_BG, fg=C_BLUE, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(
                         fill="x", pady=(2, 0))
        elif jenis == "KETIK":
            self.pv["teks"] = tk.StringVar(value=str(l.get("teks") or ""))
            self.pv["ctrl_a"] = tk.BooleanVar(
                value=bool(l.get("ctrl_a")))
            self.pv["enter"] = tk.BooleanVar(value=bool(l.get("enter")))
            r = self._baris_prop("TEKS YANG DIKETIK")
            self._ent_prop(r, self.pv["teks"], 46, tengah=False)
            tk.Label(self.prop_body,
                     text="Placeholder: {caption} = caption dasar + nama "
                          "video ke-i  |  {video} = nama video ke-i  |  "
                          "{no} = nomor putaran ULANGI (1, 2, 3, ...)  |  "
                          "{jumlah} = jumlah video. Menu ISI VIDEO & "
                          "CAPTION di atas lebih praktis untuk hal ini.",
                     bg=C_BG, fg=C_BLUE, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(fill="x")
            tk.Checkbutton(self.prop_body,
                           text="Ctrl+A dulu (timpa isi kotak yang lama)",
                           variable=self.pv["ctrl_a"], bg=C_BG, fg=C_TEXT,
                           font=F_XS, anchor="w").pack(fill="x")
            tk.Checkbutton(self.prop_body,
                           text="Tekan Enter setelah selesai mengetik",
                           variable=self.pv["enter"], bg=C_BG, fg=C_TEXT,
                           font=F_XS, anchor="w").pack(fill="x")
        elif jenis == "TANGGAL_JAM":
            self.pv["sumber"] = tk.StringVar(
                value=l.get("sumber")
                if l.get("sumber") in SUMBER_TANGGAL_OPSI
                else "Tab CutMotions")
            self.pv["teks"] = tk.StringVar(value=str(l.get("teks") or ""))
            self.pv["ctrl_a"] = tk.BooleanVar(
                value=bool(l.get("ctrl_a", True)))
            self.pv["enter"] = tk.BooleanVar(value=bool(l.get("enter")))
            r = self._baris_prop("AMBIL NILAI TANGGAL-JAM DARI:")
            tk.OptionMenu(r, self.pv["sumber"],
                          *SUMBER_TANGGAL_OPSI).pack(side="left")
            tk.Label(self.prop_body,
                     text="'Studio Makro (tab ini)' = pakai kolom TANGGAL "
                          "& JAM RILIS di kartu VIDEO & CAPTION STUDIO di "
                          "atas (ubah sekali, semua makro ikut).  "
                          "'Tab CutMotions' = pakai kolom di tab Alur "
                          "CutMotions.  'Tetap' = pakai nilai di bawah "
                          "ini.",
                     bg=C_BG, fg=C_BLUE, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(fill="x")
            r = self._baris_prop("TANGGAL & JAM RILIS")
            self._ent_prop(r, self.pv["teks"], 22, tengah=False)
            tk.Label(r, text="format 2026-09-10 02:05:01",
                     bg=C_BG, fg=C_MUTED, font=F_XS).pack(side="left",
                                                          padx=6)
            tk.Checkbutton(self.prop_body,
                           text="Ctrl+A dulu (timpa isi kolom yang lama)",
                           variable=self.pv["ctrl_a"], bg=C_BG, fg=C_TEXT,
                           font=F_XS, anchor="w").pack(fill="x")
            tk.Checkbutton(self.prop_body,
                           text="Tekan Enter setelah selesai mengetik",
                           variable=self.pv["enter"], bg=C_BG, fg=C_TEXT,
                           font=F_XS, anchor="w").pack(fill="x")
            tk.Label(self.prop_body,
                     text="Alur tipikal: + KLIK (kolom tanggal) lalu + "
                          "TANGGAL-JAM - ATAU isi POSISI KLIK DULU di atas "
                          "agar langkah ini klik sendiri kolomnya.",
                     bg=C_BG, fg=C_MUTED, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(fill="x",
                                                          pady=(2, 0))
        elif jenis == "VIDEO_CAPTION":
            self.pv["isi"] = tk.StringVar(
                value=l.get("isi") if l.get("isi") in ISI_VIDEO_OPSI
                else "Caption dasar + nama video")
            self.pv["teks"] = tk.StringVar(value=str(l.get("teks") or ""))
            self.pv["ctrl_a"] = tk.BooleanVar(
                value=bool(l.get("ctrl_a", True)))
            self.pv["enter"] = tk.BooleanVar(value=bool(l.get("enter")))
            # v6.3: asal nama video (urutan daftar ATAU baca layar)
            self.pv["sumber_nama"] = tk.StringVar(
                value=l.get("sumber_nama")
                if l.get("sumber_nama") in SUMBER_NAMA_OPSI
                else SUMBER_NAMA_OPSI[0])
            oa = l.get("ocr_area")
            if isinstance(oa, (list, tuple)) and len(oa) == 4:
                ocr_teks = "({},{}) - ({},{})".format(*oa)
            else:
                ocr_teks = "belum dipilih"
            # v7.8: CAPTION 1 (template {angka}) & CAPTION 2
            self.pv["cap1"] = tk.StringVar(value=str(l.get("cap1") or ""))
            self.pv["cap2"] = tk.StringVar(value=str(l.get("cap2") or ""))
            self.pv["ocr_txt"] = tk.StringVar(value=ocr_teks)
            r = self._baris_prop("YANG DIKETIK OTOMATIS:")
            tk.OptionMenu(r, self.pv["isi"],
                          *ISI_VIDEO_OPSI).pack(side="left")
            tk.Label(self.prop_body,
                     text="Data diambil sesuai pilihan AMBIL DATA DARI di "
                          "kartu VIDEO & CAPTION STUDIO di atas (Studio / "
                          "CutMotions / Otomatis).  Jumlah video = angka "
                          "di kolom JUMLAH VIDEO sumbernya.  Caption dasar "
                          "+ nama video = mis. '#dangdut - melati' (nama "
                          "video ke-i kalau di dalam blok ULANGI).  Nama "
                          "video + caption dasar = sebaliknya, mis. "
                          "'melati - #dangdut' (judul DI DEPAN, spasi - "
                          "minus - spasi, lalu caption; tetap begitu walau "
                          "kartu pilih urutan lain).  Nama video saja = "
                          "mis. 'melati'.  Caption 1 + Nama video + "
                          "Caption 2 (v7.8) = isi kolom CAPTION 1 & "
                          "CAPTION 2 di bawah.",
                     bg=C_BG, fg=C_BLUE, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(fill="x")
            # v7.8: CAPTION 1 ({angka}) - nama video - CAPTION 2
            r = self._baris_prop("CAPTION 1 (v7.8 - pakai {angka})")
            self._ent_prop(r, self.pv["cap1"], 40, tengah=False)
            tk.Label(self.prop_body,
                     text="Dipakai kalau pilihan di atas = 'Caption 1 + "
                          "Nama video + Caption 2'. Urutannya: CAPTION 1 "
                          "dulu, lalu NAMA VIDEO tanpa angka akhirnya, "
                          "lalu CAPTION 2. {angka} = angka di AKHIR nama "
                          "video: 'putri kerajaan (3)' -> '3'; boleh "
                          "ditulis BEBERAPA KALI (semuanya diganti "
                          "angka yang sama). Contoh: CAPTION 1 'EP "
                          "{angka} | Episode {angka}' + video 'putri "
                          "kerajaan (3)' + CAPTION 2 '#alamgaib "
                          "#snackfamily #Drama' = 'EP 3 | Episode 3 - "
                          "putri kerajaan #alamgaib #snackfamily "
                          "#Drama'. Nama video dari antrean dipakai "
                          "SEKALI untuk caption lalu dilepas - begitu "
                          "pula video berikutnya.",
                     bg=C_BG, fg=C_BLUE, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(fill="x")
            r = self._baris_prop("CAPTION 2 (penutup, mis. hashtag)")
            self._ent_prop(r, self.pv["cap2"], 40, tengah=False)
            # v6.3: ASAL NAMA VIDEO - urutan daftar ATAU baca layar (OCR)
            r = self._baris_prop("ASAL NAMA VIDEO (v6.3)")
            tk.OptionMenu(r, self.pv["sumber_nama"],
                          *SUMBER_NAMA_OPSI).pack(side="left")
            tk.Label(r, text="OCR = anti salah urutan",
                     bg=C_BG, fg=C_MUTED, font=F_XS).pack(side="left",
                                                          padx=6)
            r = self._baris_prop("AREA NAMA DI LAYAR (mode OCR)")
            self._ent_prop(r, self.pv["ocr_txt"], 26, tengah=False)
            self._btn_prop(r, "PILIH AREA NAMA DI LAYAR...",
                           lambda: self._pilih_area_nama(l["uid"]))
            self._btn_prop(r, "KOSONGKAN",
                           lambda: self._area_nama_kosongkan(l["uid"]),
                           bg=C_BG)
            self._btn_prop(r, "TES BACA NAMA", self._tes_baca_nama)
            tk.Label(self.prop_body,
                     text="v6.3 - MASALAH 'caption tidak sama dengan "
                          "video' SOLUSI: pilih 'Baca nama di layar "
                          "(OCR)', lalu klik PILIH AREA NAMA DI LAYAR - "
                          "layar dibekukan, SERET kotak TEPAT di atas "
                          "TULISAN NAMA VIDEO baris paling atas di situs. "
                          "Saat alur jalan, tiap putaran ULANGI aplikasi "
                          "MEMBACA nama video baris yang sedang diedit "
                          "(kotak area otomatis bergeser mengikuti baris) "
                          "lalu mengetik caption dari nama itu - urutan "
                          "upload tidak berpengaruh lagi. TES BACA NAMA = "
                          "uji area tanpa menjalankan alur. Bila hasil "
                          "bacaan sedikit salah, otomatis dicocokkan ke "
                          "nama video di daftar yang paling mirip.",
                     bg=C_BG, fg=C_ORANGE, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(fill="x",
                                                          pady=(2, 0))
            r = self._baris_prop("TEKS SENDIRI + PLACEHOLDER")
            self._ent_prop(r, self.pv["teks"], 46, tengah=False)
            tk.Label(self.prop_body,
                     text="Dipakai kalau pilihan di atas = 'Teks sendiri'. "
                          "Placeholder: {caption} = caption dasar + nama "
                          "video ke-i  |  {video} = nama video ke-i  |  "
                          "{no} = nomor putaran ULANGI  |  {jumlah} = "
                          "jumlah video total.  Mode OCR: {video} = nama "
                          "HASIL BACAAN LAYAR.",
                     bg=C_BG, fg=C_MUTED, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(fill="x")
            tk.Checkbutton(self.prop_body,
                           text="Ctrl+A dulu (timpa isi kolom yang lama)",
                           variable=self.pv["ctrl_a"], bg=C_BG, fg=C_TEXT,
                           font=F_XS, anchor="w").pack(fill="x")
            tk.Checkbutton(self.prop_body,
                           text="Tekan Enter setelah selesai mengetik",
                           variable=self.pv["enter"], bg=C_BG, fg=C_TEXT,
                           font=F_XS, anchor="w").pack(fill="x")
        elif jenis == "TOMBOL":
            self.pv["tombol_kb"] = tk.StringVar(
                value=str(l.get("tombol_kb") or "Enter"))
            self.pv["jumlah_kb"] = tk.StringVar(value=str(
                int(_angka(l.get("jumlah_kb"), 1, 1, 500))))
            self.pv["jeda_klik"] = tk.StringVar(value="{:.2f}".format(
                _angka(l.get("jeda_klik"), 0.3, 0.05, 60)))
            r = self._baris_prop("TOMBOL YANG DITEKAN")
            ttk.Combobox(r, textvariable=self.pv["tombol_kb"],
                         values=list(TOMBOL_KB_OPSI), width=20,
                         font=F_N).pack(side="left", ipady=2)
            tk.Label(r, text="  (bisa ketik 1 huruf sendiri, mis. a)",
                     bg=C_BG, fg=C_MUTED, font=F_XS).pack(side="left",
                                                          padx=4)
            r = self._baris_prop("JUMLAH TEKAN")
            self._ent_prop(r, self.pv["jumlah_kb"], 6)
            tk.Label(r, text="JEDA ANTAR TEKAN (detik):", bg=C_BG,
                     fg=C_MUTED, font=F_XS).pack(side="left",
                                                 padx=(12, 4))
            self._ent_prop(r, self.pv["jeda_klik"], 6)
        elif jenis == "SCROLL":
            self.pv["arah"] = tk.StringVar(
                value=l.get("arah")
                if l.get("arah") in ("Turun", "Naik") else "Turun")
            self.pv["jumlah_scroll"] = tk.StringVar(value=str(
                int(_angka(l.get("jumlah_scroll"), 3, 0, 1000))))
            r = self._baris_prop("ARAH SCROLL")
            tk.OptionMenu(r, self.pv["arah"], "Turun",
                          "Naik").pack(side="left")
            tk.Label(r, text="JUMLAH GULUNGAN:", bg=C_BG, fg=C_MUTED,
                     font=F_XS).pack(side="left", padx=(12, 4))
            self._ent_prop(r, self.pv["jumlah_scroll"], 6)
        elif jenis == "CATATAN":
            self.pv["catatan"] = tk.StringVar(
                value=str(l.get("catatan") or ""))
            r = self._baris_prop("ISI CATATAN")
            self._ent_prop(r, self.pv["catatan"], 46, tengah=False)
            tk.Label(self.prop_body,
                     text="Catatan hanya penanda di tabel - tidak ada "
                          "aksi yang dijalankan.",
                     bg=C_BG, fg=C_MUTED, font=F_XS,
                     anchor="w").pack(fill="x")
        elif jenis == "LOOP_MULAI":
            self.pv["jumlah_loop"] = tk.StringVar(value=str(
                int(_angka(l.get("jumlah_loop"), 2, 0, 100000))))
            self.pv["ikut_video"] = tk.BooleanVar(
                value=bool(l.get("ikut_video")))
            r = self._baris_prop("JUMLAH ULANGAN")
            self._ent_prop(r, self.pv["jumlah_loop"], 7)
            tk.Checkbutton(self.prop_body,
                           text="Ikut JUMLAH VIDEO di tab Alur CutMotions "
                                "(angka di sini diabaikan) - dipakai "
                                "untuk caption per baris video",
                           variable=self.pv["ikut_video"], bg=C_BG,
                           fg=C_TEXT, font=F_XS,
                           anchor="w").pack(fill="x")
            tk.Label(self.prop_body,
                     text="Semua langkah di ANTARA 'ULANGI-MULAI' dan "
                          "'ULANGI-AKHIR' diulang sesuai jumlah di atas. "
                          "Gunakan GESER TURUN pada langkah KLIK di "
                          "dalamnya agar klik turun ke baris berikutnya.",
                     bg=C_BG, fg=C_MUTED, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(
                         fill="x", pady=(4, 0))
        else:  # LOOP_AKHIR
            tk.Label(self.prop_body,
                     text="Akhir blok ULANGI - alur kembali ke "
                          "ULANGI-MULAI di atas selama jumlah ulangan "
                          "belum habis.",
                     bg=C_BG, fg=C_MUTED, font=F_XS, anchor="w",
                     wraplength=860, justify="left").pack(
                         fill="x", pady=(4, 0))

        # ---- aktif + info ----
        self.pv["aktif"] = tk.BooleanVar(value=bool(l.get("aktif", True)))
        tk.Checkbutton(self.prop_body,
                       text="LANGKAH AKTIF (lepas centang = dilewati "
                            "saat jalan)",
                       variable=self.pv["aktif"], bg=C_BG, fg=C_TEXT,
                       font=F_XS, anchor="w").pack(fill="x", pady=(4, 0))
        self.lbl_ambil = tk.Label(self.prop_body, text="", bg=C_BG,
                                  fg=C_ORANGE, font=F_XS, anchor="w",
                                  wraplength=860, justify="left")
        self.lbl_ambil.pack(fill="x", pady=(4, 0))
        # (v5.1: lewati widget non-variable seperti pv["g_thumb"])
        for var in self.pv.values():
            if isinstance(var, tk.Variable):
                var.trace_add("write", self._terapkan_prop)
        self._loading_prop = False

    def _terapkan_prop(self, *_):
        if self._loading_prop:
            return
        l = self._get(self.sel)
        if not l:
            return
        try:
            x = int(float(str(self.pv["x"].get()).strip() or "nan"))
            y = int(float(str(self.pv["y"].get()).strip() or "nan"))
            l["posisi"] = [x, y]
        except (KeyError, ValueError, TypeError):
            pass
        try:
            l["jeda"] = max(0.0, float(
                str(self.pv["jeda"].get()).replace(",", ".")))
        except (ValueError, TypeError):
            pass
        l["nama"] = self.pv["nama"].get()
        jenis = l["jenis"]
        if jenis == "KLIK":
            l["tombol_mouse"] = self.pv["tombol_mouse"].get()
            l["klik"] = int(_angka(self.pv["klik"].get(), 1, 0, 500))
            l["jeda_klik"] = _angka(self.pv["jeda_klik"].get(), 0.3,
                                    0.05, 60)
            l["geser"] = int(_angka(self.pv["geser"].get(), 0, 0,
                                    100000))
        elif jenis == "PILIHOCR":
            l["jumlah_ocr"] = int(_angka(self.pv["jumlah_ocr"].get(),
                                         0, 0, 100000))
            l["jeda_klik"] = _angka(self.pv["jeda_klik"].get(), 0.5,
                                    0.05, 60)
        elif jenis == "JEDA":
            l["detik"] = _angka(self.pv["detik"].get(), 1.0, 0, 86400)
        elif jenis == "GAMBAR":
            g = l.setdefault("gambar", {})
            g["path"] = self.pv["g_path"].get().strip()
            aksi = self.pv["g_aksi"].get()
            g["aksi"] = (aksi if aksi in GAMBAR_AKSI_OPSI
                         else "Klik di gambar")
            gagal = self.pv["g_gagal"].get()
            g["gagal"] = (gagal if gagal in GAMBAR_GAGAL_OPSI_STUDIO
                          else "Lewati langkah")
            g["mirip"] = self.pv["g_mirip"].get().strip()
            # fokus diatur lewat tombol PILIH AREA FOKUS / KOSONGKAN
        elif jenis == "KETIK":
            l["teks"] = self.pv["teks"].get()
            l["ctrl_a"] = bool(self.pv["ctrl_a"].get())
            l["enter"] = bool(self.pv["enter"].get())
        elif jenis == "TANGGAL_JAM":
            sumber = self.pv["sumber"].get()
            l["sumber"] = (sumber if sumber in SUMBER_TANGGAL_OPSI
                           else "Tab CutMotions")
            l["teks"] = self.pv["teks"].get()
            l["ctrl_a"] = bool(self.pv["ctrl_a"].get())
            l["enter"] = bool(self.pv["enter"].get())
        elif jenis == "VIDEO_CAPTION":
            isi = self.pv["isi"].get()
            l["isi"] = (isi if isi in ISI_VIDEO_OPSI
                        else "Caption dasar + nama video")
            # v6.3: asal nama video (area OCR diatur lewat tombol)
            if "sumber_nama" in self.pv:
                sn = self.pv["sumber_nama"].get()
                l["sumber_nama"] = (sn if sn in SUMBER_NAMA_OPSI
                                    else SUMBER_NAMA_OPSI[0])
            l["teks"] = self.pv["teks"].get()
            # v7.8: CAPTION 1 & CAPTION 2
            l["cap1"] = self.pv["cap1"].get()
            l["cap2"] = self.pv["cap2"].get()
            l["ctrl_a"] = bool(self.pv["ctrl_a"].get())
            l["enter"] = bool(self.pv["enter"].get())
        elif jenis == "TOMBOL":
            l["tombol_kb"] = (self.pv["tombol_kb"].get().strip()
                              or "Enter")
            l["jumlah_kb"] = int(_angka(self.pv["jumlah_kb"].get(), 1,
                                        1, 500))
            l["jeda_klik"] = _angka(self.pv["jeda_klik"].get(), 0.3,
                                    0.05, 60)
        elif jenis == "SCROLL":
            l["arah"] = self.pv["arah"].get()
            l["jumlah_scroll"] = int(_angka(
                self.pv["jumlah_scroll"].get(), 3, 0, 1000))
        elif jenis == "CATATAN":
            l["catatan"] = self.pv["catatan"].get()
        elif jenis == "LOOP_MULAI":
            l["jumlah_loop"] = int(_angka(
                self.pv["jumlah_loop"].get(), 2, 0, 100000))
            l["ikut_video"] = bool(self.pv["ikut_video"].get())
        l["aktif"] = bool(self.pv["aktif"].get())
        self._refresh_tabel()

    # ================== AMBIL / LIHAT POSISI ==================
    def _ambil_posisi(self, uid):
        if not PYNPUT_OK:
            messagebox.showerror(APP_NAME,
                                 "Library pynput belum terpasang.\n\n"
                                 "Buka CMD lalu jalankan:\n"
                                 "  pip install pynput")
            return
        l = self._get(uid)
        if not l:
            return
        judul = str(l.get("nama") or "") or LABEL_JENIS[l["jenis"]]

        def kerja():
            try:
                for s in range(5, 0, -1):
                    self.root.after(0, lambda s=s: self._tampilkan_info(
                        "Arahkan mouse ke titik '{}' dan diamkan... {}"
                        .format(judul, s)))
                    self.root.after(0, lambda s=s: self._set_status(
                        "Ambil posisi '{}' ... {}".format(judul, s),
                        C_ORANGE))
                    time.sleep(1)
                px, py = self.mouse.position

                def isi():
                    l["posisi"] = [int(px), int(py)]
                    self._refresh_tabel()
                    if self.sel == uid:
                        self._render_properti()
                    self._tampilkan_info(
                        "Posisi tersimpan: X={}, Y={}".format(int(px),
                                                              int(py)),
                        C_GREEN)
                    self._set_status("'{}' = ({}, {}) tersimpan."
                                     .format(judul, int(px), int(py)),
                                     C_GREEN)

                self.root.after(0, isi)
            except Exception:
                self.root.after(0, lambda: self._tampilkan_info(
                    "Gagal mengambil posisi.", C_RED))

        threading.Thread(target=kerja, daemon=True).start()

    def _lihat_posisi(self, uid):
        if not PYNPUT_OK:
            return
        l = self._get(uid)
        if not l or not l.get("posisi"):
            messagebox.showinfo(APP_NAME, "Posisi ini belum diatur. Klik "
                                          "dulu AMBIL (atau isi X,Y "
                                          "manual).")
            return
        try:
            self.mouse.position = (l["posisi"][0], l["posisi"][1])
        except Exception:
            pass

    # ================== GAMBAR REFERENSI ==================
    def _pilih_gambar(self, uid=None):
        uid = uid or self.sel
        l = self._get(uid)
        if not l or l["jenis"] != "GAMBAR":
            messagebox.showinfo(APP_NAME, "Pilih dulu baris CARI GAMBAR "
                                          "di tabel.")
            return
        f = filedialog.askopenfilename(
            title="Pilih gambar referensi (potongan layar)",
            filetypes=[("Gambar", "*.png *.jpg *.jpeg *.bmp"),
                       ("Semua file", "*.*")])
        if f:
            l.setdefault("gambar", {})["path"] = f
            self._refresh_tabel()
            if self.sel == uid:
                self._render_properti()
            self._set_status("Gambar referensi terpasang: {}".format(f),
                             C_GREEN)

    def _potong_dari_menu(self):
        self._potong_gambar(None)

    def _potong_gambar(self, uid=None):
        """v5.1: potong gambar referensi LANGSUNG DI LAYAR.

        Aplikasi disembunyikan sejenak, layar dibekukan fullscreen,
        lalu user MENYERET kotak langsung di area yang diinginkan -
        hanya area yang diseret yang disimpan (bukan seluruh layar).

        - Bila langkah CARI GAMBAR terpilih: gambar dipasang pada
          langkah itu (gambar langkah lain TIDAK tertimpa).
        - Bila TIDAK ada langkah CARI GAMBAR terpilih: ditawarkan
          membuat LANGKAH CARI GAMBAR BARU dari hasil potongan -
          sehingga menu ini bisa dipakai berkali-kali dengan
          referensi berbeda-beda.
        """
        if not PIL_OK or not CV_OK:
            messagebox.showwarning(
                APP_NAME,
                "Fitur potong gambar butuh Pillow + OpenCV.\n\n"
                "Buka CMD lalu jalankan:\n"
                "  pip install pillow opencv-python")
            return
        uid = uid or self.sel
        l = self._get(uid)
        if not l or l["jenis"] != "GAMBAR":
            if not messagebox.askyesno(
                    APP_NAME,
                    "Tidak ada langkah CARI GAMBAR yang terpilih.\n\n"
                    "Setelah kamu MENYERET kotak di layar, buat LANGKAH "
                    "CARI GAMBAR BARU dengan gambar hasil potongan "
                    "itu?\n\nYes = buat langkah baru\nNo = batal"):
                return
            self._potong_uid = None   # mode: buat langkah CARI GAMBAR baru
        else:
            self._potong_uid = uid

        def kerja():
            try:
                for s in range(3, 0, -1):
                    self.root.after(0, lambda s=s: self._set_status(
                        "Layar akan DIBEKUKAN dalam {} detik - pastikan "
                        "area yang mau dipotong terlihat...".format(s),
                        C_ORANGE))
                    time.sleep(1)
                # v5.1: sembunyikan jendela aplikasi dulu supaya area
                # di baliknya juga bisa dipotong
                induk = self.root.winfo_toplevel()
                self.root.after(0, induk.withdraw)
                time.sleep(0.4)
                img = ImageGrab.grab()
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror(
                    APP_NAME,
                    "Gagal mengambil screenshot:\n{}".format(e)))
                self.root.after(0, self._tampil_lagi)
                return

            def tampil():
                try:
                    OverlayPotong(self.wadah, img, self._gambar_terpotong,
                                  on_batal=self._potong_batal)
                except Exception as e:
                    messagebox.showerror(
                        APP_NAME,
                        "Gagal membuka layar potong:\n{}".format(e))
                finally:
                    self._tampil_lagi()

            self.root.after(0, tampil)

        threading.Thread(target=kerja, daemon=True).start()

    def _tampil_lagi(self):
        """Tampilkan kembali jendela utama setelah potong selesai."""
        try:
            self.root.winfo_toplevel().deiconify()
        except Exception:
            pass

    def _potong_batal(self):
        self._set_status("Potong gambar dibatalkan (ESC).", C_MUTED)

    def _gambar_terpotong(self, path):
        uid = getattr(self, "_potong_uid", None)
        l = self._get(uid)
        if l:
            # mode: pasang pada langkah CARI GAMBAR terpilih
            l.setdefault("gambar", {})["path"] = path
            self._refresh_tabel()
            if self.sel == l["uid"]:
                self._render_properti()
            self._set_status("Gambar referensi baru tersimpan: {}  (langkah "
                             "lain tidak tertimpa)".format(path), C_GREEN)
            return
        # v5.1: mode tanpa langkah terpilih -> buat langkah CARI
        # GAMBAR baru otomatis dari hasil potongan
        l = studio_langkah_baru("GAMBAR", self._uid_baru())
        l["gambar"]["path"] = path
        self.langkah.append(l)
        self.sel = l["uid"]
        self._refresh_tabel()
        try:
            self.tree.selection_set(l["uid"])
            self.tree.see(l["uid"])
        except Exception:
            pass
        self._render_properti()
        self._set_status("Langkah CARI GAMBAR baru dibuat dengan gambar: "
                         "{}".format(path), C_GREEN)

    # ---------- v5.3: AREA FOKUS pencarian gambar ----------
    def _pilih_area_fokus(self, uid=None):
        """Pilih AREA FOKUS pencarian dengan MENYERET kotak di layar.

        Layar dibekukan fullscreen (teknik sama dengan POTONG GAMBAR),
        tapi hasilnya KOORDINAT [x1,y1,x2,y2] - bukan file gambar.
        """
        if not PIL_OK:
            messagebox.showwarning(
                APP_NAME,
                "Fitur area fokus butuh Pillow.\n\nBuka CMD lalu jalankan:\n"
                "  pip install pillow")
            return
        uid = uid or self.sel
        l = self._get(uid)
        if not l or l["jenis"] != "GAMBAR":
            messagebox.showinfo(
                APP_NAME,
                "Pilih dulu baris CARI GAMBAR yang mau diberi AREA "
                "FOKUS.")
            return
        self._fokus_uid = uid

        def kerja():
            try:
                for s in range(3, 0, -1):
                    self.root.after(0, lambda s=s: self._set_status(
                        "Layar akan DIBEKUKAN dalam {} detik - siapkan "
                        "halaman tempat gambar biasanya muncul...".format(
                            s), C_ORANGE))
                    time.sleep(1)
                induk = self.root.winfo_toplevel()
                self.root.after(0, induk.withdraw)
                time.sleep(0.4)
                img = ImageGrab.grab()
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror(
                    APP_NAME,
                    "Gagal mengambil screenshot:\n{}".format(e)))
                self.root.after(0, self._tampil_lagi)
                return

            def tampil():
                try:
                    OverlayPotong(self.wadah, img, None,
                                  on_batal=self._potong_batal,
                                  mode="area",
                                  on_area=self._area_terpilih)
                except Exception as e:
                    messagebox.showerror(
                        APP_NAME,
                        "Gagal membuka layar pilih area:\n{}".format(e))
                finally:
                    self._tampil_lagi()

            self.root.after(0, tampil)

        threading.Thread(target=kerja, daemon=True).start()

    def _area_terpilih(self, koord):
        l = self._get(getattr(self, "_fokus_uid", None))
        if not l:
            return
        l.setdefault("gambar", {})["fokus"] = list(koord)
        self._refresh_tabel()
        if self.sel == l["uid"]:
            self._render_properti()
        self._set_status(
            "AREA FOKUS tersimpan: ({},{}) - ({},{})  - gambar dicari "
            "hanya di dalam kotak itu.".format(koord[0], koord[1],
                                               koord[2], koord[3]),
            C_GREEN)

    def _fokus_kosongkan(self, uid):
        l = self._get(uid)
        if not l:
            return
        l.setdefault("gambar", {})["fokus"] = None
        self._refresh_tabel()
        if self.sel == uid:
            self._render_properti()
        self._set_status("Area fokus dikosongkan - gambar dicari di "
                         "seluruh layar.", C_GREEN)

    # ---------- v6.3: AREA NAMA DI LAYAR (OCR) langkah
    # ISI VIDEO & CAPTION di STUDIO MAKRO ----------
    def _pilih_area_nama(self, uid=None):
        """Pilih area tulisan NAMA VIDEO baris teratas di layar.

        Layar dibekukan, user MENYERET kotak di atas tulisan nama
        video baris paling atas di situs. Hasil = [x1,y1,x2,y2]
        disimpan di langkah ISI VIDEO & CAPTION terpilih (kunci
        "ocr_area"); saat makro jalan, kotak ini otomatis bergeser
        turun mengikuti baris yang sedang diproses (loop ULANGI).
        """
        if not PIL_OK:
            messagebox.showwarning(
                APP_NAME,
                "Fitur area nama butuh Pillow.\n\nBuka CMD lalu jalankan:\n"
                "  pip install pillow")
            return
        uid = uid or self.sel
        l = self._get(uid)
        if not l or l["jenis"] != "VIDEO_CAPTION":
            messagebox.showinfo(
                APP_NAME,
                "Pilih dulu baris ISI VIDEO & CAPTION yang mau diberi "
                "AREA NAMA.")
            return
        self._area_nama_uid = uid

        def kerja():
            try:
                for s in range(3, 0, -1):
                    self.root.after(0, lambda s=s: self._set_status(
                        "Layar akan DIBEKUKAN dalam {} detik - pastikan "
                        "TULISAN NAMA video baris teratas terlihat..."
                        .format(s), C_ORANGE))
                    time.sleep(1)
                induk = self.root.winfo_toplevel()
                self.root.after(0, induk.withdraw)
                time.sleep(0.4)
                img = ImageGrab.grab()
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror(
                    APP_NAME,
                    "Gagal mengambil screenshot:\n{}".format(e)))
                self.root.after(0, self._tampil_lagi)
                return

            def tampil():
                try:
                    OverlayPotong(self.wadah, img, None,
                                  on_batal=self._potong_batal,
                                  mode="area",
                                  on_area=self._area_nama_terpilih)
                except Exception as e:
                    messagebox.showerror(
                        APP_NAME,
                        "Gagal membuka layar pilih area:\n{}".format(e))
                finally:
                    self._tampil_lagi()

            self.root.after(0, tampil)

        threading.Thread(target=kerja, daemon=True).start()

    def _area_nama_terpilih(self, koord):
        l = self._get(getattr(self, "_area_nama_uid", None))
        if not l:
            return
        l["ocr_area"] = list(koord)
        self._refresh_tabel()
        self._simpan_auto()
        if self.sel == l["uid"]:
            self._render_properti()
        self._set_status(
            "AREA NAMA tersimpan: ({},{}) - ({},{})  - saat makro jalan, "
            "nama video tiap baris DIBACA (OCR) di kotak itu (ikut "
            "bergeser per baris).".format(koord[0], koord[1],
                                          koord[2], koord[3]), C_GREEN)

    def _area_nama_kosongkan(self, uid):
        l = self._get(uid)
        if not l:
            return
        l["ocr_area"] = None
        self._refresh_tabel()
        self._simpan_auto()
        if self.sel == uid:
            self._render_properti()
        self._set_status("Area nama dikosongkan - mode OCR akan memakai "
                         "area perkiraan di kiri titik klik langkah.",
                         C_GREEN)

    def _tes_baca_nama(self):
        """TES BACA NAMA langkah ISI VIDEO & CAPTION terpilih.

        Screenshot area nama lalu OCR - hasilnya DITAMPILKAN saja
        (tidak mengetik apa pun) supaya user bisa memastikan kotak
        area sudah tepat sebelum makro dijalankan.
        """
        l = self._get(self.sel)
        if not l or l["jenis"] != "VIDEO_CAPTION":
            messagebox.showinfo(APP_NAME,
                                "Pilih dulu baris ISI VIDEO & CAPTION.")
            return
        if ocr_engine_aktif() is None:
            messagebox.showwarning(
                APP_NAME,
                "Mesin OCR belum terpasang.\n\nBuka CMD lalu jalankan "
                "(sekali saja):\n"
                "  pip install rapidocr-onnxruntime")
            return
        area = l.get("ocr_area")
        if not (isinstance(area, (list, tuple)) and len(area) == 4):
            if l.get("posisi"):
                px, py = int(l["posisi"][0]), int(l["posisi"][1])
                area = [max(0, px - 700), max(0, py - 30),
                        max(0, px - 24), py + 30]
                pesan_area = "area PERKIRAAN di kiri titik klik (belum " \
                             "ada pilihan manual)"
            else:
                messagebox.showinfo(
                    APP_NAME,
                    "AREA NAMA belum dipilih dan langkah belum punya "
                    "titik klik.\n\nKlik PILIH AREA NAMA DI LAYAR dulu, "
                    "lalu seret kotak di atas tulisan nama videonya.")
                return
        else:
            pesan_area = "area pilihan"
        # kandidat pencocokan = daftar video kartu Studio (+ kartu
        # CutMotions bila ada) supaya salah baca kecil terkoreksi
        kandidat = list(self._nama_video_studio())
        lain = self.shell.tab_lain(self) if self.shell is not self \
            else None
        if lain is not None:
            kandidat += [os.path.basename(p)
                         for p in getattr(lain, "video_terpilih", [])]
        self._set_status("Tes OCR baca nama ({})...".format(pesan_area),
                         C_ORANGE)

        def kerja():
            teks, pesan = baca_teks_area(*area)

            def lapor():
                if not teks:
                    self._set_status("TES GAGAL: {}".format(pesan), C_RED)
                    messagebox.showwarning(
                        APP_NAME,
                        "OCR gagal membaca apa pun di area itu.\n\n{}"
                        "\n\nCoba perlebar kotak area atau perbesar zoom "
                        "browser.".format(pesan))
                    return
                nama = rapikan_nama_terbaca(teks)
                asli, skor = cocokkan_nama_terdekat(nama, kandidat)
                if asli:
                    pendek = os.path.splitext(os.path.basename(
                        asli))[0]   # v7.5: tampil TANPA .mp4
                    self._set_status(
                        "TES OK: terbaca '{}' -> video '{}' ({:.0%})."
                        .format(nama, pendek, skor),
                        C_GREEN)
                    messagebox.showinfo(
                        APP_NAME,
                        "TES OK!\n\nTulisan terbaca : {}\nVideo padanan  : "
                        "{}\nKemiripan        : {:.0%}\n\nCaption nanti "
                        "akan memakai nama video ini.".format(
                            nama, pendek, skor))
                else:
                    self._set_status(
                        "TES: terbaca '{}' (tanpa padanan di daftar "
                        "video - akan dipakai apa adanya).".format(nama),
                        C_ORANGE)
                    messagebox.showinfo(
                        APP_NAME,
                        "Tulisan terbaca : {}\n\nTidak ada padanan di "
                        "daftar video (kemiripan tertinggi {:.0%}) - "
                        "teks terbaca akan dipakai apa adanya.\n\nKalau "
                        "rasanya kurang tepat, rapikan kotak areanya "
                        "(hanya tulisan nama videonya saja).".format(
                            nama, skor))

            self.root.after(0, lapor)

        threading.Thread(target=kerja, daemon=True).start()

    def _tes_cari(self):
        if not PYNPUT_OK:
            messagebox.showerror(APP_NAME, "Library pynput belum "
                                           "terpasang.")
            return
        if not CV_OK:
            messagebox.showwarning(
                APP_NAME,
                "opencv-python belum terpasang - pencarian gambar tidak "
                "bisa dipakai.\n\nBuka CMD lalu jalankan:\n"
                "  pip install opencv-python\n\n"
                "Atau pakai CutUploaderPro.exe (OpenCV sudah menyatu).")
            return
        l = self._get(self.sel)
        if not l or l["jenis"] != "GAMBAR":
            messagebox.showinfo(APP_NAME, "Pilih dulu baris CARI GAMBAR "
                                          "yang mau dites.")
            return
        g = l.get("gambar") or {}
        path = str(g.get("path") or "").strip()
        nama = str(l.get("nama") or "") or LABEL_JENIS["GAMBAR"]
        if not path or not os.path.isfile(path):
            messagebox.showinfo(
                APP_NAME,
                "Pilih dulu gambar referensi langkah {}.\n\nCara "
                "termudah: klik 'POTONG GAMBAR...', lalu seret kotak "
                "di atas tulisan/tombolnya.".format(nama))
            return
        mirip = _angka(g.get("mirip"), 0.8, 0.5, 0.99)
        area = area_dari_langkah(l)
        if area:
            desk = "area fokus ({},{})-({},{})".format(area[0], area[1],
                                                       area[2], area[3])
        else:
            desk = "seluruh layar"

        def kerja():
            self.root.after(0, lambda: self._set_status(
                "Mencari '{}' di {} (multi-skala)...".format(
                    os.path.basename(path), desk), C_ORANGE))
            hasil, pesan = cari_di_layar_area(path, area, mirip)

            def lapor():
                if hasil:
                    x, y, skor = hasil
                    try:
                        self.mouse.position = (x, y)
                    except Exception:
                        pass
                    mode_t = ("pindah saja"
                              if g.get("aksi") == "Pindah saja"
                              else "akan diklik")
                    self._set_status(
                        "TES OK: gambar KETEMU di ({}, {}) - kemiripan "
                        "{:.0%}. Mouse dipindah ke sana (tidak diklik; "
                        "mode langkah ini: {}).".format(x, y, skor,
                                                        mode_t), C_GREEN)
                    self._tampilkan_info(
                        "TES OK: ketemu di ({}, {}), kemiripan {:.0%}."
                        .format(x, y, skor), C_GREEN)
                else:
                    self._set_status("TES GAGAL: " + pesan, C_RED)
                    self._tampilkan_info("TES GAGAL: " + pesan, C_RED)
                    messagebox.showwarning(APP_NAME,
                                           "Gambar tidak ketemu.\n\n"
                                           + pesan)

            self.root.after(0, lapor)

        threading.Thread(target=kerja, daemon=True).start()

    # ================== v5.6: hook REKAM AKSI (mixin) ==================
    def perekam_uid_mulai(self):
        return self._uid        # langkah Studio memakai uid angka

    def perekam_sisipkan(self, baru, uid_akhir):
        """Masukkan langkah hasil rekaman ke ALUR KERJA Studio.

        Disisipkan SETELAH baris terpilih (atau di akhir bila
        tidak ada yang terpilih) - sama seperti perilaku v5.4.
        """
        mulai_i = len(self.langkah)
        i_sel = self._idx_of(self.sel)
        if i_sel is not None:
            mulai_i = i_sel + 1
        self._uid = max(self._uid, uid_akhir)
        self.langkah[mulai_i:mulai_i] = baru
        self.sel = baru[0]["uid"]
        self._refresh_tabel()
        try:
            self.tree.selection_set(self.sel)
            self.tree.see(self.sel)
        except Exception:
            pass
        self._render_properti()
        n_klik = sum(1 for l in baru if l["jenis"] == "KLIK")
        n_ketik = sum(1 for l in baru if l["jenis"] in
                      ("KETIK", "TOMBOL"))
        n_scroll = sum(1 for l in baru if l["jenis"] == "SCROLL")
        self._set_status(
            "REKAMAN SELESAI: {} langkah ditambahkan ({} klik, {} "
            "ketikan/tombol, {} scroll) - cek & sunting lalu JALANKAN "
            "(F6).".format(len(baru), n_klik, n_ketik, n_scroll), C_GREEN)
    # ================== SIMPAN / BUKA MAKRO ==================
    def _simpan_auto(self):
        """Auto-save makro aktif ke folder data (diam-diam)."""
        try:
            with open(self.makro_path, "w", encoding="utf-8") as f:
                json.dump({"app": APP_NAME, "versi": APP_VERSION,
                           "jenis": "studio", "langkah": self.langkah,
                           # v6.2: kartu VIDEO & CAPTION ikut tersimpan
                           "kartu": self._kartu_data(),
                           # v6.7: ULANGI SEMUA (PUTARAN) ikut auto-save
                           "putaran": self.vars["putaran"].get()},
                          f, indent=2, ensure_ascii=False)
        except Exception:
            pass

    def _pasang_putaran(self, teks):
        """v6.7: pasang nilai ULANGI SEMUA (PUTARAN) dengan sanitasi."""
        self.vars["putaran"].set(str(putaran_bersih(teks, 1)))

    def _kartu_data(self):
        """v6.2: isi kartu VIDEO & CAPTION Studio sbg dict JSON."""
        return {"videos": list(self.video_terpilih),
                "jumlah": self.vars["jumlah"].get(),
                "caption": self.vars["caption"].get(),
                # v7.3: URUTAN CAPTION ikut kartu tersimpan
                "urutan_caption": self.vars["urutan_caption"].get(),
                "tanggal": self.vars["tanggal"].get(),
                "sumber_data": self.vars["sumber_data"].get()}

    def _pasang_kartu(self, kartu):
        """v6.2: pulihkan isi kartu VIDEO & CAPTION dari dict JSON."""
        if not isinstance(kartu, dict):
            return
        videos = kartu.get("videos")
        if isinstance(videos, list):
            self.video_terpilih = [os.path.normpath(str(p))
                                   for p in videos if str(p).strip()]
        for kunci, var in (("jumlah", "jumlah"), ("caption", "caption"),
                           ("tanggal", "tanggal"),
                           ("sumber_data", "sumber_data")):
            val = kartu.get(kunci)
            if val is None:
                continue
            if kunci == "sumber_data" and \
                    str(val) not in SUMBER_DATA_OPSI:
                continue
            self.vars[var].set(str(val))
        # v7.3: URUTAN CAPTION dipulihkan (nilai tak dikenal -> diabaikan)
        ucap = kartu.get("urutan_caption")
        if ucap is not None and str(ucap) in CAPTION_URUTAN_OPSI:
            self.vars["urutan_caption"].set(str(ucap))
        self._refresh_video_list()
        self._update_count()
        self._update_preview()

    def _muat_otomatis(self):
        if not os.path.exists(self.makro_path):
            return
        try:
            with open(self.makro_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            # v6.2: kartu VIDEO & CAPTION dipulihkan WALAU langkah
            # kosong (dulu return cepat membuat kartu hilang)
            self._pasang_kartu(data.get("kartu"))
            # v6.7: ULANGI SEMUA (PUTARAN) dipulihkan dari auto-save
            if data.get("putaran") is not None:
                self._pasang_putaran(data.get("putaran"))
            ls = studio_bersihkan(data.get("langkah"))
            if not ls:
                return
            self.langkah = ls
            maks = 0
            for l in ls:
                try:
                    maks = max(maks, int(str(l["uid"]).lstrip("s")))
                except ValueError:
                    pass
            self._uid = maks
            self.sel = ls[0]["uid"]
            self._refresh_tabel()
            self._render_properti()
        except Exception:
            pass

    def _makro_baru(self):
        if self.langkah and not messagebox.askyesno(
                APP_NAME,
                "Kosongkan alur kerja sekarang?\n\nAlur saat ini akan "
                "hilang - simpan dulu (SIMPAN MAKRO) bila perlu."):
            return
        self._undo_push()   # v7.3: kosongkan bisa di-undo (Ctrl+Z)
        self.langkah = []
        self.sel = None
        self._refresh_tabel()
        self._render_properti()
        self._set_status("Makro baru dibuat - alur kerja kosong. Pilih "
                         "tombol + untuk menambah langkah.", C_GREEN)

    # ================== SIMPAN / SIMPAN SEBAGAI v7.3 ==================
    def _simpan_cepat(self):
        """v7.3: SIMPAN (Ctrl+S) - tulis langsung ke file makro
        terakhir tanpa dialog; bila belum pernah simpan/buka, otomatis
        beralih ke SIMPAN SEBAGAI."""
        if not self.makro_terakhir:
            return self._simpan_makro()
        try:
            with open(self.makro_terakhir, "w", encoding="utf-8") as d:
                json.dump({"app": APP_NAME, "versi": APP_VERSION,
                           "jenis": "studio", "langkah": self.langkah,
                           "kartu": self._kartu_data(),
                           "putaran": self.vars["putaran"].get()},
                          d, indent=2, ensure_ascii=False)
            self._set_status("Makro tersimpan: {}".format(
                self.makro_terakhir), C_GREEN)
        except Exception as e:
            messagebox.showerror(APP_NAME,
                                 "Gagal menyimpan makro:\n" + str(e))

    def _simpan_makro(self):
        """v7.3: SIMPAN SEBAGAI (Ctrl+Shift+S) - pilih file baru untuk
        alur kerja Studio; path diingat utk SIMPAN (Ctrl+S)."""
        f = filedialog.asksaveasfilename(
            title="Simpan makro Studio",
            defaultextension=".json",
            initialfile="makro_{}.json".format(
                datetime.datetime.now().strftime("%Y%m%d")),
            filetypes=[("Makro Studio", "*.json")])
        if not f:
            return
        try:
            with open(f, "w", encoding="utf-8") as d:
                json.dump({"app": APP_NAME, "versi": APP_VERSION,
                           "jenis": "studio", "langkah": self.langkah,
                           # v6.2: kartu VIDEO & CAPTION ikut file makro
                           "kartu": self._kartu_data(),
                           # v6.7: ULANGI SEMUA (PUTARAN) ikut makro
                           "putaran": self.vars["putaran"].get()},
                          d, indent=2, ensure_ascii=False)
            self.makro_terakhir = f   # v7.3: ingat utk Ctrl+S
            self._set_status("Makro tersimpan: {}".format(f), C_GREEN)
        except Exception as e:
            messagebox.showerror(APP_NAME,
                                 "Gagal menyimpan makro:\n" + str(e))

    def _buka_makro(self):
        f = filedialog.askopenfilename(
            title="Buka makro Studio",
            filetypes=[("Makro Studio", "*.json"),
                       ("Semua file", "*.*")])
        if not f:
            return
        try:
            with open(f, "r", encoding="utf-8") as s:
                data = json.load(s)
        except Exception as e:
            messagebox.showerror(APP_NAME,
                                 "Gagal membaca makro:\n" + str(e))
            return
        ls = studio_bersihkan(data.get("langkah"))
        if not ls:
            messagebox.showwarning(APP_NAME, "File makro tidak berisi "
                                             "langkah yang sah.")
            return
        self._undo_push()   # v7.3: alur lama bisa di-undo (Ctrl+Z)
        self.langkah = ls
        maks = 0
        for l in ls:
            try:
                maks = max(maks, int(str(l["uid"]).lstrip("s")))
            except ValueError:
                pass
        self._uid = maks
        self.sel = ls[0]["uid"]
        self._refresh_tabel()
        self._render_properti()
        # v6.2: kartu VIDEO & CAPTION ikut dimuat (file lama tanpa
        # kartu -> isi kartu sekarang dipertahankan)
        self._pasang_kartu(data.get("kartu"))
        # v6.7: ULANGI SEMUA (PUTARAN) ikut file makro (kalau ada;
        # file lama tanpa kunci ini -> nilai sekarang dipertahankan)
        if data.get("putaran") is not None:
            self._pasang_putaran(data.get("putaran"))
        self.makro_terakhir = f   # v7.3: ingat path utk SIMPAN (Ctrl+S)
        self._set_status("Makro dimuat: {} langkah dari {}".format(
            len(ls), f), C_GREEN)

    # ================== TEMPLATE CUTMOTIONS ==================
    def _template_cutmotions(self):
        cut = self.shell.tab_cut if self.shell is not self else None
        if cut is None:
            messagebox.showinfo(APP_NAME, "Mode mandiri tidak punya tab "
                                          "CutMotions.")
            return
        if not messagebox.askyesno(
                APP_NAME,
                "Muat TEMPLATE ALUR CUTMOTIONS (A-J) ke Studio?\n\n"
                "Alur kerja Studio saat ini akan DIGANTI dengan versi "
                "bebasnya: A jadwal, C cari gambar negara, D tanggal, "
                "F tambah video, H Shift+turun, I caption per baris "
                "(blok ULANGI), J submit.\n\nSetelah jadi template, "
                "semua langkah bebas disunting, disalin, dihapus, atau "
                "ditambah."):
            return
        self._undo_push()   # v7.3: alur lama bisa di-undo (Ctrl+Z)
        V = cut.vars
        cfg = {
            "posisi": cut.posisi,
            "skip_jadwal": bool(V["skip_jadwal"].get()),
            "tanggal": V["tanggal"].get().strip(),
            "klik_bebas1": V["klik_bebas1"].get(),
            "scroll_bebas1": V["scroll_bebas1"].get(),
            "arah_scroll": V["arah_scroll"].get(),
            "klik_bebas2": V["klik_bebas2"].get(),
            "klik_submit": V["klik_submit"].get(),
            "jumlah": V["jumlah"].get(),
            "tunggu": V["tunggu"].get(),
            "jarak_baris": V["jarak_baris"].get(),
            "auto_kirim": bool(V["auto_kirim"].get()),
            "gambar_c": dict(cut.gambar_langkah.get("pos_pilih_neg")
                             or {}),
        }
        self.langkah = template_cutmotions_steps(cfg,
                                                 mulai_uid=self._uid)
        self._uid += len(self.langkah)
        self.sel = self.langkah[0]["uid"] if self.langkah else None
        self._refresh_tabel()
        self._render_properti()
        self._set_status("Template CutMotions dimuat: {} langkah - klik "
                         "barisnya untuk menyunting.".format(
                             len(self.langkah)), C_GREEN)

    # ================== JALANKAN / BERHENTI ==================
    def _start(self):
        if self.running:
            return
        if not PYNPUT_OK:
            messagebox.showerror(
                APP_NAME, "Library pynput belum terpasang.\n\n"
                          "Buka CMD lalu jalankan:\n  pip install pynput")
            return
        lain = self.shell.tab_lain(self) if self.shell is not self \
            else None
        if lain is not None and lain.running:
            messagebox.showwarning(
                APP_NAME,
                "ALUR CUTMOTIONS sedang berjalan.\n\nTunggu sampai "
                "selesai atau tekan F7 dulu.")
            return
        if not self.langkah:
            messagebox.showinfo(
                APP_NAME,
                "Alur kerja masih KOSONG.\n\nKlik salah satu tombol + di "
                "toolbar (mis. + KLIK TITIK, + JEDA, + CARI GAMBAR) "
                "untuk menambah langkah pertama.\n\nAtau klik TEMPLATE "
                "CUTMOTIONS untuk mengisi alur CutMotions otomatis.")
            return
        # v8.3.8: reset penanda anti-pilih-ulang (PILIH+OCR dgn
        # titik sama & dialog masih terbuka dilewati) - tiap run
        # baru boleh memilih ulang dari awal.
        self.pilih_ocr_titik_terakhir = None
        self.pilih_ocr_dialog_terakhir = None
        # v8.4.0: cache nama terpakai DIRESET tiap run baru (laporan
        # user: caption proses kedua masih memakai nama proses
        # pertama) - tiap F6 mulai dari nama pertama box lagi.
        self.nama_video_terpakai = set()
        # ---- validasi blok ULANGI ----
        buka = 0
        for l in self.langkah:
            if not l.get("aktif", True):
                continue
            if l["jenis"] == "LOOP_MULAI":
                buka += 1
            elif l["jenis"] == "LOOP_AKHIR":
                if buka == 0:
                    if not messagebox.askyesno(
                            APP_NAME,
                            "Ada ULANGI-AKHIR tanpa ULANGI-MULAI di "
                            "atasnya. Baris itu akan diabaikan. "
                            "Lanjut?"):
                        return
                    break
                buka -= 1
        if buka > 0:
            if not messagebox.askyesno(
                    APP_NAME,
                    "Ada {} blok ULANGI-MULAI tanpa ULANGI-AKHIR. "
                    "Blok itu dijalankan satu kali saja. Lanjut?".format(
                        buka)):
                return
        # ---- validasi gambar langkah CARI GAMBAR ----
        butuh_cv = False
        for l in self.langkah:
            if l["jenis"] == "GAMBAR" and l.get("aktif", True):
                butuh_cv = True
                p = str((l.get("gambar") or {}).get("path") or "")
                if not p or not os.path.isfile(p):
                    messagebox.showwarning(
                        APP_NAME,
                        "Langkah CARI GAMBAR '{}' belum punya file "
                        "gambar.\n\nKlik barisnya lalu POTONG GAMBAR / "
                        "PILIH GAMBAR.".format(
                            l.get("nama") or LABEL_JENIS["GAMBAR"]))
                    return
        if butuh_cv and not CV_OK:
            if not messagebox.askyesno(
                    APP_NAME,
                    "opencv-python belum terpasang sehingga langkah CARI "
                    "GAMBAR akan DILEWATI (yang lain tetap jalan).\n\n"
                    "Lanjut?"):
                return
        # v6.2: sumber data sesuai pilihan AMBIL DATA DARI di kartu
        # VIDEO & CAPTION Studio (Otomatis / Studio / CutMotions)
        d = self._data_sumber()
        videos = d["videos"]
        caption = d["caption"]
        tanggal = d["tanggal"]
        jumlah_total = len(videos) or d["jumlah"]
        sumber_data = d["sumber"]
        # v7.3: pasang URUTAN CAPTION utk mesin (dari sumber data kartu)
        set_urutan_caption(bool(d.get("video_dulu")))
        # v6.3: langkah ISI VIDEO & CAPTION mode BACA NAMA DI LAYAR
        ada_ocr = any(
            l.get("aktif", True) and l["jenis"] == "VIDEO_CAPTION"
            and str(l.get("sumber_nama") or "")
            == "Baca nama di layar (OCR)"
            for l in self.langkah)
        if ada_ocr and ocr_engine_aktif() is None:
            if not messagebox.askyesno(
                    APP_NAME,
                    "Ada langkah ISI VIDEO & CAPTION mode BACA NAMA DI "
                    "LAYAR (OCR) tapi mesin OCR belum terpasang - "
                    "langkah itu akan memakai urutan daftar video "
                    "seperti biasa.\n\nInstall sekali saja lewat CMD:\n"
                    "  pip install rapidocr-onnxruntime\n\nLanjut?"):
                return
        try:
            mundur = int(_angka(self.vars["mundur"].get(), 5, 0, 60))
        except Exception:
            mundur = 5
        snap = {
            "mundur": mundur,
            # v6.7: ULANGI SEMUA (PUTARAN)
            "putaran": putaran_bersih(self.vars["putaran"].get(), 1),
            "langkah": json.loads(json.dumps(self.langkah)),
            "videos": list(videos),
            "caption": caption,
            "tanggal": tanggal,
            "jumlah": jumlah_total,
            # v6.2: nilai kartu Studio utk langkah dengan sumber
            # 'Studio Makro (tab ini)'
            "tanggal_studio": self.vars["tanggal"].get().strip(),
            "sumber_data": sumber_data,
            # v7.3: urutan caption (True = Video - Caption) utk catatan
            "caption_video_dulu": bool(d.get("video_dulu")),
        }
        self._simpan_auto()
        self.stop_event.clear()
        self.running = True
        self.btn_start.config(state="disabled")
        self.btn_stop.config(state="normal")
        threading.Thread(target=self._worker, args=(snap,),
                         daemon=True).start()

    def _stop(self):
        if self.running:
            self.stop_event.set()
            self._set_status("Menghentikan makro...", C_ORANGE)

    def _finish(self, msg, warn=False):
        def do():
            self.running = False
            self.btn_start.config(state="normal")
            self.btn_stop.config(state="disabled")
            try:
                self.shell.lbl_status.config(
                    text=msg, fg=C_RED if warn else C_GREEN)
            except Exception:
                pass
        self.root.after(0, do)

    def _worker(self, snap):
        try:
            langkah = snap["langkah"]
            n = len(langkah)
            if n == 0:
                self._finish("Tidak ada langkah yang dijalankan.",
                             warn=True)
                return
            # v6.7: ULANGI SEMUA (PUTARAN) - seluruh alur dijalankan
            # berulang dari langkah pertama sampai putaran habis
            total = putaran_bersih(snap.get("putaran", 1), 1)
            if snap["mundur"] > 0:
                for s in range(snap["mundur"], 0, -1):
                    if self.stop_event.is_set():
                        self._finish("Dibatalkan sebelum mulai.",
                                     warn=True)
                        return
                    self._set_status(
                        "Makro mulai dalam {} detik - siapkan "
                        "halaman/aplikasi tujuan...".format(s), C_ORANGE)
                    self._sleep(1.0)
            videos = snap.get("videos") or []
            caption = snap.get("caption") or ""
            aman = 0
            for putaran in range(1, total + 1):
                if putaran > 1:
                    # jeda antar putaran memakai nilai MUNDUR juga
                    # (0 = langsung jalan ke langkah pertama lagi)
                    for s in range(int(snap["mundur"]), 0, -1):
                        if self.stop_event.is_set():
                            self._finish(
                                "Makro dihentikan sebelum putaran "
                                "{}/{}.".format(putaran, total),
                                warn=True)
                            return
                        self._set_status(
                            "PUTARAN {}/{} - mulai lagi dari langkah 1 "
                            "dalam {} detik...".format(putaran, total, s),
                            C_ORANGE)
                        self._sleep(1.0)
                loop_stack = []
                i = 0
                while i < n:
                    if self.stop_event.is_set():
                        self._finish("Makro dihentikan (F7) di langkah "
                                     "{}/{}{}.".format(
                                         i + 1, n,
                                         " (putaran {}/{})".format(
                                             putaran, total)
                                         if total > 1 else ""),
                                     warn=True)
                        return
                    aman += 1
                    if aman > 500000:
                        self._finish("Dihentikan: alur ULANGI terlalu "
                                     "panjang (kemungkinan loop tanpa "
                                     "akhir).", warn=True)
                        return
                    l = langkah[i]
                    if not l.get("aktif", True):
                        i += 1
                        continue
                    nama_l = (str(l.get("nama") or "")
                              or LABEL_JENIS[l["jenis"]])
                    if total > 1:
                        self._set_progress(
                            "PUTARAN {}/{} - LANGKAH {}/{} - {}".format(
                                putaran, total, i + 1, n, nama_l))
                    else:
                        self._set_progress("LANGKAH {}/{} - {}".format(
                            i + 1, n, nama_l))
                    self._sleep(max(0.0, _angka(l.get("jeda"), 0.5, 0,
                                                86400)))
                    jenis = l["jenis"]
                    if jenis == "LOOP_MULAI":
                        if l.get("ikut_video"):
                            jumlah = len(videos)
                        else:
                            jumlah = int(_angka(l.get("jumlah_loop"), 2,
                                                0, 100000))
                        if jumlah <= 0:
                            j = cari_akhir_loop(langkah, i)
                            i = (j + 1) if j >= 0 else i + 1
                            continue
                        loop_stack.append({"mulai": i, "sisa": jumlah,
                                           "idx": 0})
                    elif jenis == "LOOP_AKHIR":
                        if loop_stack:
                            top = loop_stack[-1]
                            top["sisa"] -= 1
                            top["idx"] += 1
                            if top["sisa"] > 0:
                                i = top["mulai"] + 1
                                continue
                            loop_stack.pop()
                    elif jenis in JENIS_STUDIO:
                        # v5.5: mesin langkah Studio kini fungsi modul
                        # bersama - dipakai juga oleh alur CutMotions
                        # v8.3.2: tanpa blok ULANGI, idx = putaran-1
                        idx = idx_langkah_studio(loop_stack, putaran)
                        if studio_jalankan_langkah(
                                self, l, idx, videos, caption,
                                len(videos) or int(_angka(
                                    snap.get("jumlah"), 0, 0, 100000)),
                                str(snap.get("tanggal") or ""),
                                tanggal_studio=str(
                                    snap.get("tanggal_studio")
                                    or "")) == "stop":
                            return
                    i += 1
            if total > 1:
                self._finish("Makro selesai! {} langkah x {} putaran "
                             "sudah dijalankan.".format(n, total))
            else:
                self._finish("Makro selesai! {} langkah sudah dijalankan."
                             .format(n))
        except Exception as e:
            self._finish("Terjadi error: {}".format(e), warn=True)


# ------------------------------------------------------------
# v5.1: potong gambar referensi LANGSUNG DI LAYAR (fullscreen).
# Layar dibekukan memenuhi seluruh monitor, lalu user MENYERET
# kotak langsung di area yang diinginkan - hanya area yang
# diseret yang disimpan (bukan seluruh layar). ESC / klik kanan
# = batal. Pengganti JendelaPotong lama (screenshot diperkecil
# dalam jendela, lalu harus tekan SIMPAN AREA).
# ------------------------------------------------------------
class OverlayPotong(tk.Toplevel):
    def __init__(self, induk, img, on_simpan, on_batal=None,
                 mode="gambar", on_area=None):
        super().__init__(induk)
        self.img = img
        self.on_simpan = on_simpan
        self.on_batal = on_batal
        self.mode = mode          # "gambar" = simpan PNG;
                                  # "area" = kembalikan koordinat
        self.on_area = on_area
        self.mulai = None
        self.akhir = (0, 0)
        self.kotak_id = None
        self.buka_id = None
        self.info_id = None

        sw = max(1, self.winfo_screenwidth())
        sh = max(1, self.winfo_screenheight())
        # Peta koordinat tampilan -> koordinat gambar asli
        # (mengatasi High-DPI / layar berbeda resolusi)
        self.skala = min(1.0, float(sw) / max(1, img.width),
                         float(sh) / max(1, img.height))
        w = max(1, int(round(img.width * self.skala)))
        h = max(1, int(round(img.height * self.skala)))

        self.overrideredirect(True)
        self.geometry("{}x{}+0+0".format(sw, sh))
        self.attributes("-topmost", True)
        self.configure(bg="black")

        # Layar gelap: seluruh screenshot diredupkan; area yang
        # diseret akan DITAMPILKAN TERANG kembali (efek snipping)
        try:
            gelap = ImageEnhance.Brightness(
                img.convert("RGB")).enhance(0.45)
        except Exception:
            gelap = img.convert("RGB")
        if self.skala != 1.0:
            gelap = gelap.resize((w, h))
        self.ph_gelap = ImageTk.PhotoImage(gelap)

        self.cv = tk.Canvas(self, width=sw, height=sh, bg="black",
                            highlightthickness=0, cursor="crosshair")
        self.cv.pack(fill="both", expand=True)
        self.cv.create_image(0, 0, image=self.ph_gelap, anchor="nw")
        self.cv.create_rectangle(0, 0, sw, 46, fill="#1C1C1C",
                                 outline="#1C1C1C")
        self.banner_id = self.cv.create_text(
            sw // 2, 23,
            text=("SERET kotak = AREA FOKUS pencarian gambar  -  gambar "
                  "referensi dicari DI DALAM kotak ini  |  ESC = batal"
                  if self.mode == "area" else
                  "SERET kotak LANGSUNG di area yang diinginkan  -  "
                  "hanya area yang diseret yang disimpan  |  "
                  "ESC = batal"),
            fill="#FFD34D", font=("Segoe UI", 13, "bold"))

        self.cv.bind("<ButtonPress-1>", self._tekan)
        self.cv.bind("<B1-Motion>", self._geser)
        self.cv.bind("<ButtonRelease-1>", self._lepas)
        self.bind("<Escape>", lambda e: self._batal())
        self.cv.bind("<Button-3>", lambda e: self._batal())

        self.deiconify()
        self.lift()
        try:
            self.focus_force()
            self.grab_set()
        except Exception:
            pass
        OVERLAY_POTONG_AKTIF.append(self)

    # ---------- util ----------
    def _peta(self, a, b):
        """Kotak koordinat tampilan -> kotak koordinat gambar asli."""
        s = self.skala
        x1 = max(0, int(round(min(a[0], b[0]) / s)))
        y1 = max(0, int(round(min(a[1], b[1]) / s)))
        x2 = min(self.img.width, int(round(max(a[0], b[0]) / s)))
        y2 = min(self.img.height, int(round(max(a[1], b[1]) / s)))
        x2 = max(x1 + 1, x2)
        y2 = max(y1 + 1, y2)
        return x1, y1, x2, y2

    def _pulihkan_banner(self):
        try:
            self.cv.itemconfigure(
                self.banner_id,
                text=("SERET kotak = AREA FOKUS pencarian gambar  -  "
                      "gambar referensi dicari DI DALAM kotak ini  |  "
                      "ESC = batal"
                      if self.mode == "area" else
                      "SERET kotak LANGSUNG di area yang diinginkan  -  "
                      "hanya area yang diseret yang disimpan  |  "
                      "ESC = batal"),
                fill="#FFD34D")
        except Exception:
            pass

    def _bersihkan_kotak(self):
        if self.kotak_id:
            self.cv.delete(self.kotak_id)
            self.kotak_id = None
        if self.buka_id:
            self.cv.delete(self.buka_id)
            self.buka_id = None
        if self.info_id:
            self.cv.delete(self.info_id)
            self.info_id = None

    def _tutup(self):
        self.mulai = None
        try:
            self.grab_release()
        except Exception:
            pass
        if self in OVERLAY_POTONG_AKTIF:
            OVERLAY_POTONG_AKTIF.remove(self)
        self.destroy()

    # ---------- event seret ----------
    def _tekan(self, ev):
        self.mulai = (ev.x, ev.y)
        self.akhir = (ev.x, ev.y)
        self._gambar_kotak()

    def _geser(self, ev):
        if not self.mulai:
            return
        self.akhir = (ev.x, ev.y)
        self._gambar_kotak()

    def _gambar_kotak(self):
        if not self.mulai:
            return
        self._bersihkan_kotak()
        d1, d2 = self.mulai, self.akhir
        dx1, dy1 = min(d1[0], d2[0]), min(d1[1], d2[1])
        dx2, dy2 = max(d1[0], d2[0]), max(d1[1], d2[1])
        self.kotak_id = self.cv.create_rectangle(
            dx1, dy1, dx2, dy2, outline="#00E676", width=2)
        # tampilkan kembali area terpilih dalam warna asli (terang)
        try:
            ix1, iy1, ix2, iy2 = self._peta(d1, d2)
            pot = self.img.convert("RGB").crop((ix1, iy1, ix2, iy2))
            if self.skala != 1.0:
                pot = pot.resize((max(1, dx2 - dx1),
                                  max(1, dy2 - dy1)))
            self.ph_buka = ImageTk.PhotoImage(pot)
            self.buka_id = self.cv.create_image(dx1, dy1,
                                                image=self.ph_buka,
                                                anchor="nw")
        except Exception:
            self.buka_id = None
        self.info_id = self.cv.create_text(
            dx1 + 4, max(52, dy1 - 12), anchor="w", fill="#00E676",
            font=("Segoe UI", 10, "bold"),
            text="{} x {} px".format(dx2 - dx1, dy2 - dy1))

    def _lepas(self, ev):
        if not self.mulai:
            return
        a, b = self.mulai, (ev.x, ev.y)
        self.mulai = None
        if abs(b[0] - a[0]) < 6 or abs(b[1] - a[1]) < 6:
            # seretan terlalu kecil - jangan simpan, beri tahu user
            self._bersihkan_kotak()
            try:
                self.cv.itemconfigure(
                    self.banner_id,
                    text="Kotak terlalu kecil - SERET dari satu titik ke "
                         "titik lain, lalu lepas  |  ESC = batal",
                    fill="#FF6B6B")
                self.after(3000, self._pulihkan_banner)
            except Exception:
                pass
            return
        self._simpan_area(a, b)

    # ---------- simpan / batal ----------
    def _simpan_area(self, a, b):
        ix1, iy1, ix2, iy2 = self._peta(a, b)
        if self.mode == "area":
            # v5.3: mode AREA FOKUS - hasil koordinat, bukan file
            koord = [ix1, iy1, ix2, iy2]
            self._tutup()
            if self.on_area:
                self.on_area(koord)
            return
        try:
            pot = self.img.crop((ix1, iy1, ix2, iy2))
        except Exception as e:
            self._tutup()
            messagebox.showerror(APP_NAME,
                                 "Gagal memotong gambar:\n{}".format(e))
            return
        nama = nama_referensi_unik()
        path = os.path.join(folder_referensi(), nama)
        gagal = False
        try:
            pot.save(path)
        except Exception:
            # fallback (warisan v4.1): biarkan user memilih lokasi
            # sendiri (Documents / Desktop, dll)
            path = filedialog.asksaveasfilename(
                title="Simpan gambar referensi",
                initialfile=nama,
                defaultextension=".png",
                filetypes=[("Gambar PNG", "*.png"),
                           ("Semua file", "*.*")])
            if not path:
                self._tutup()
                return
            try:
                pot.save(path)
            except Exception as e:
                gagal = True
                self._tutup()
                messagebox.showerror(
                    APP_NAME,
                    "Gagal menyimpan:\n{}\n\nCoba simpan ke folder lain "
                    "(mis. Documents atau Desktop).".format(e))
        if not gagal:
            self._tutup()
            if self.on_simpan:
                self.on_simpan(path)

    def _batal(self):
        cb = self.on_batal
        self._tutup()
        if cb:
            cb()


# ============================================================
# v5.0 - KERANGKA UTAMA: menubar + 2 tab + statusbar + hotkey
# ============================================================
class ShellApp:
    """Kerangka aplikasi v5.0 Macro Studio Edition.

    - Tab 1: STUDIO MAKRO (editor alur bebas ala Jitbit)
    - Tab 2: ALUR CUTMOTIONS (A-J, seperti versi sebelumnya)
    - Menubar & statusbar bersama, hotkey F6/F7 mengikuti tab aktif.
    """

    def __init__(self, root):
        self.root = root
        root.title("{} v{} - Macro Studio".format(APP_NAME, APP_VERSION))
        root.configure(bg=C_BG)
        root.geometry("1280x880")
        # v7.6: jendela BISA DIKECILKAN MANUAL sampai ukuran paling
        # kecil (dulu mentok 1160x760) - kolom kartu kiri bisa
        # disembunyikan lewat strip panah kiri/kanan dan semua
        # tabel memakai scrollbar v7.1/v7.2 supaya tetap terpakai
        root.minsize(220, 140)
        if sys.platform == "win32":
            try:
                root.iconbitmap(os.path.join(app_dir(), "icon.ico"))
            except Exception:
                pass

        if PYNPUT_OK:
            self.kb = KeyboardController()
            self.mouse = MouseController()
            self._listener = kb_mod.Listener(on_press=self._on_key)
            self._listener.daemon = True
            self._listener.start()
        else:
            self.kb = None
            self.mouse = None

        # ----- header gradien DIHAPUS v6.6: ruang vertikal diberikan
        #       ke konten; identitas merek pindah ke sidebar merah -----

        # ----- statusbar bersama (paling bawah) -----
        status = tk.Frame(root, bg=C_PANEL, bd=0,
                          highlightthickness=1,
                          highlightbackground=C_LINE)
        status.pack(side="bottom", fill="x")
        self.lbl_status = tk.Label(
            status, anchor="w", bg=C_PANEL, fg=C_GREEN, font=F_S,
            text="Tahan CTRL/SHIFT saat klik baris di tabel = PILIH "
                 "BANYAK langkah sekaligus (Ctrl+A = semua)  |  "
                 "STUDIO MAKRO: susun alur bebas  |  ALUR CUTMOTIONS: "
                 "login manual dulu di situs, lalu tekan F6")
        self.lbl_status.pack(side="left", fill="x", expand=True,
                             padx=6, pady=3)
        tk.Label(status, anchor="e", bg=C_PANEL, fg=C_MUTED, font=F_XS,
                 text="v{}  |  F6 = Mulai   F7/ESC = Berhenti".format(
                     APP_VERSION)).pack(side="right", padx=6)

        # ----- v6.6: gaya ttk untuk widget pelengkap -----
        gaya = ttk.Style()
        try:
            gaya.theme_use("clam")
        except Exception:
            pass
        gaya.configure("Vertical.TScrollbar", background=C_PANEL2,
                       troughcolor=C_BG, bordercolor=C_BG,
                       arrowcolor=C_MUTED)
        gaya.configure("Horizontal.TScrollbar", background=C_PANEL2,
                       troughcolor=C_BG, bordercolor=C_BG,
                       arrowcolor=C_MUTED)
        gaya.configure("TCombobox", fieldbackground=C_PANEL,
                       background=C_PANEL2, foreground=C_TEXT,
                       arrowcolor=C_TEXT)

        # ----- v6.6: SIDEBAR NAVIGASI MERAH + HALAMAN KONTEN
        #       (pengganti Notebook; pindah halaman = tombol kiri) -----
        # ----- v7.6: SIDEBAR MERAH DIHAPUS (permintaan user) -
        #       konten kini MEMENUHI seluruh jendela; pindah halaman
        #       pindah ke MENUBAR - teks STUDIO MAKRO / ALUR
        #       CUTMOTIONS berada DI SEBELAH tombol Bantuan
        #       (lihat _build_menubar + _segarkan_nav_menu) -----
        self._halaman = 0
        self._nav_btns = []   # v7.6: tidak dipakai lagi (kompatibel)

        konten = tk.Frame(root, bg=C_BG)
        konten.pack(side="left", fill="both", expand=True)
        f_studio = tk.Frame(konten, bg=C_BG)
        f_cut = tk.Frame(konten, bg=C_BG)
        self._halaman_frame = [f_studio, f_cut]

        self.tab_studio = StudioMakroTab(f_studio, self)
        self.tab_cut = CutMotionsTab(f_cut, self)
        self._pilih_halaman(0)
        self._pasang_pintasan_global()   # v7.3: Ctrl+C/V/Z + Ctrl+S
        self._build_menubar()
        root.protocol("WM_DELETE_WINDOW", self._on_close)

    # ---------- v7.3: PINTASAN GLOBAL (Ctrl+C/V/Z/X, Ctrl+S) ----------
    def _pasang_pintasan_global(self):
        """v7.3: Ctrl+C / Ctrl+V / Ctrl+Z / Ctrl+Y / Ctrl+S kini berlaku
        DI SEMUA TITIK aplikasi:
        - fokus di kotak isian (Entry/Combobox/Text) -> perilaku bawaan
          (salin/tempel TEKS; Ctrl+Z = kembalikan isi kotak saat
          terakhir difokuskan);
        - fokus di tempat lain (termasuk tabel) -> salin/tempel/undo
          LANGKAH di tab aktif.
        Varian huruf KAPITAL (<Control-C> dll) menutup kondisi
        CAPSLOCK nyala / Shift ditahan yang dulu membuat pintasan
        terasa "tidak bisa dipakai".
        """
        r = self.root
        for urutan, aksi in (("c", "c"), ("C", "c"),
                             ("v", "v"), ("V", "v"),
                             ("z", "z"), ("Z", "y"),
                             ("y", "y"), ("Y", "y")):
            r.bind_all("<Control-{}>".format(urutan),
                       lambda _e, a=aksi: self._klip_global(a), add="+")
        r.bind_all("<Control-s>",
                   lambda _e: self._berkas_simpan() or "break", add="+")
        r.bind_all("<Control-S>",
                   lambda _e: self._berkas_simpan_sebagai() or "break",
                   add="+")
        # pengingat nilai awal kotak isian untuk Ctrl+Z sederhana
        r.bind_all("<FocusIn>", self._fokus_masuk, add="+")

    @staticmethod
    def _field_teks(w):
        """v7.3: True bila widget fokus adalah kotak isian teks."""
        try:
            return isinstance(w, (_EntryAsli, tk.Text, ttk.Combobox,
                                  ttk.Spinbox))
        except Exception:
            return False

    def _fokus_masuk(self, _e=None):
        """v7.3: catat isi kotak Entry saat fokus masuk (bahan Ctrl+Z)."""
        try:
            w = self.root.focus_get()
            if isinstance(w, _EntryAsli) and \
                    str(w.cget("state")) != "readonly" and \
                    str(w.cget("state")) != "disabled":
                w._nilai_fokus_awal = w.get()
        except Exception:
            pass

    def _klip_global(self, aksi, _w=None):
        """v7.3: otak pintasan global (lihat _pasang_pintasan_global).
        `_w` untuk pengujian (bila None = widget fokus sekarang)."""
        try:
            w = self.root.focus_get() if _w is None else _w
        except Exception:
            w = None
        if self._field_teks(w):
            if aksi == "z":
                # Ctrl+Z di kotak isian: kembalikan nilai saat fokus
                # masuk (tk.Entry tidak punya undo bawaan)
                try:
                    awal = getattr(w, "_nilai_fokus_awal", None)
                    if awal is not None and str(w.get()) != str(awal) \
                            and str(w.cget("state")) == "normal":
                        w.delete(0, "end")
                        w.insert(0, awal)
                        return "break"
                except Exception:
                    pass
            return None   # biarkan salin/tempel teks bawaan berjalan
        tab = self.tab_studio if self._halaman == 0 else self.tab_cut
        try:
            if aksi == "c":
                if self._halaman == 0:
                    tab._salin(diam=True)
                else:
                    tab._salin_langkah(diam=True)
            elif aksi == "v":
                if self._halaman == 0:
                    tab._tempel(diam=True)
                else:
                    tab._tempel_langkah(diam=True)
            elif aksi == "z":
                tab._undo()
            elif aksi == "y":
                tab._undo_redo()
        except Exception:
            pass
        return "break"

    # ---------- v7.3: SIMPAN / SIMPAN SEBAGAI tab aktif ----------
    def _berkas_simpan(self):
        """v7.3: menu SIMPAN / Ctrl+S - simpan tab yang sedang aktif."""
        if self._halaman == 0:
            self.tab_studio._simpan_cepat()
        else:
            self.tab_cut._simpan_cepat()

    def _berkas_simpan_sebagai(self):
        """v7.3: menu SIMPAN SEBAGAI / Ctrl+Shift+S - tab aktif."""
        if self._halaman == 0:
            self.tab_studio._simpan_makro()
        else:
            self.tab_cut._simpan_sebagai()

    # ---------- navigasi halaman v6.6 ----------
    def _pilih_halaman(self, i):
        """v6.6: tampilkan halaman ke-i (0 = Studio, 1 = CutMotions).
        v7.6: penanda halaman kini di MENUBAR (teks di sebelah
        tombol Bantuan) - sidebar merah sudah dihapus."""
        self._halaman = 0 if i not in (0, 1) else i
        for j, hal in enumerate(self._halaman_frame):
            if j == self._halaman:
                hal.pack(side="top", fill="both", expand=True)
            else:
                hal.pack_forget()
        # v7.6: segarkan penanda ● / ○ di menu navigasi menubar
        self._segarkan_nav_menu()

    # ---------- menubar ----------
    def _build_menubar(self):
        menubar = tk.Menu(self.root)

        m_berkas = tk.Menu(menubar, tearoff=0)
        # v7.3: SIMPAN & SIMPAN SEBAGAI utk TAB AKTIF (Studio/CutMotions)
        m_berkas.add_command(
            label="SIMPAN - simpan tab aktif (Ctrl+S)",
            accelerator="Ctrl+S", command=self._berkas_simpan)
        m_berkas.add_command(
            label="SIMPAN SEBAGAI - tab aktif, pilih file...",
            accelerator="Ctrl+Shift+S",
            command=self._berkas_simpan_sebagai)
        m_berkas.add_separator()
        m_berkas.add_command(label="Makro Baru (kosongkan Studio)",
                             command=self.tab_studio._makro_baru)
        m_berkas.add_command(label="Buka Makro Studio...",
                             command=self.tab_studio._buka_makro)
        m_berkas.add_command(label="Simpan Makro Studio... (sebagai)",
                             command=self.tab_studio._simpan_makro)
        m_berkas.add_separator()
        m_berkas.add_command(label="Simpan Profil CutMotions... (sebagai)",
                             command=self.tab_cut._simpan_profil)
        m_berkas.add_command(label="Buka Profil CutMotions...",
                             command=self.tab_cut._buka_profil)
        m_berkas.add_separator()
        m_berkas.add_command(label="Keluar", command=self._on_close)
        menubar.add_cascade(label="Berkas", menu=m_berkas)

        m_lang = tk.Menu(menubar, tearoff=0)
        m_lang.add_command(
            label="● Rekam Aksi di TAB AKTIF - klik/ketik/scroll direkam "
                  "jadi langkah (F8 = berhenti)",
            command=lambda: self.tab_aktif()._rekam_mulai())
        m_lang.add_separator()
        for jenis, label in [
            ("KLIK", "Tambah KLIK TITIK"),
            ("JEDA", "Tambah JEDA / TUNGGU"),
            ("GAMBAR", "Tambah CARI GAMBAR (klik / pindah kursor)"),
            ("KETIK", "Tambah KETIK TEKS"),
            ("TANGGAL_JAM", "Tambah ISI TANGGAL-JAM (kolom tanggal rilis)"),
            ("VIDEO_CAPTION",
             "Tambah ISI VIDEO & CAPTION (jumlah + caption + nama video)"),
            ("TOMBOL", "Tambah TEKAN TOMBOL"),
            ("SCROLL", "Tambah SCROLL"),
            ("CATATAN", "Tambah CATATAN"),
        ]:
            m_lang.add_command(
                label=label,
                command=lambda j=jenis: self.tab_studio._tambah(j))
        m_lang.add_separator()
        m_lang.add_command(label="Tambah ULANGI - MULAI",
                           command=lambda: self.tab_studio._tambah(
                               "LOOP_MULAI"))
        m_lang.add_command(label="Tambah ULANGI - AKHIR",
                           command=lambda: self.tab_studio._tambah(
                               "LOOP_AKHIR"))
        m_lang.add_separator()
        m_lang.add_command(label="Salin Langkah  (Ctrl+C)",
                           command=self.tab_studio._salin)
        m_lang.add_command(label="Tempel Langkah  (Ctrl+V)",
                           command=self.tab_studio._tempel)
        m_lang.add_command(label="Hapus Langkah  (Del)",
                           command=self.tab_studio._hapus)
        # v7.3: UNDO/REDO alur kerja
        m_lang.add_command(label="Undo Langkah  (Ctrl+Z)",
                           command=self.tab_studio._undo)
        m_lang.add_command(label="Ulangi yang Di-undo  (Ctrl+Y)",
                           command=self.tab_studio._undo_redo)
        menubar.add_cascade(label="Studio", menu=m_lang)

        m_alat = tk.Menu(menubar, tearoff=0)
        m_alat.add_command(label="Potong Gambar - seret langsung di "
                                 "layar (langkah Studio terpilih)",
                           command=self.tab_studio._potong_dari_menu)
        m_alat.add_command(label="Tes Cari Gambar (langkah Studio "
                                 "terpilih)",
                           command=self.tab_studio._tes_cari)
        m_alat.add_separator()
        # v5.5: semua menu Studio Makro juga bisa masuk alur CutMotions
        m_alat.add_command(
            label="Tambah Langkah Studio ke Alur CutMotions "
                  "(pakai tombol '+ TAMBAH LANGKAH' di tab itu)",
            command=lambda: (self._pilih_halaman(1),
                             self.tab_cut._tambah_studio("KLIK")))
        m_alat.add_command(label="Muat Template Alur CutMotions ke Studio",
                           command=self.tab_studio._template_cutmotions)
        m_alat.add_separator()
        m_alat.add_command(label="Lihat Riwayat Upload...",
                           command=self.tab_cut._lihat_riwayat)
        m_alat.add_command(label="Bersihkan Riwayat Upload",
                           command=self.tab_cut._bersihkan_riwayat)
        m_alat.add_separator()
        m_alat.add_command(label="Reset Semua Posisi CutMotions",
                           command=self.tab_cut._reset_posisi)
        m_alat.add_command(label="Cek Kelengkapan Library",
                           command=self.tab_cut._cek_lengkap)
        menubar.add_cascade(label="Alat", menu=m_alat)

        m_bantu = tk.Menu(menubar, tearoff=0)
        m_bantu.add_command(label="Buka Panduan",
                            command=self.tab_cut._buka_panduan)
        m_bantu.add_command(label="Tentang", command=self._tentang)
        menubar.add_cascade(label="Bantuan", menu=m_bantu)

        # ----- v7.6: NAVIGASI HALAMAN DI MENUBAR - teks STUDIO
        #       MAKRO / ALUR CUTMOTIONS berada DI SEBELAH tombol
        #       Bantuan (pengganti sidebar merah yang dihapus;
        #       permintaan user). Tanda ● = halaman aktif,
        #       ○ = tidak aktif, diputuskan _segarkan_nav_menu.
        menubar.add_command(
            label="\u25cf STUDIO MAKRO",
            command=lambda: self._pilih_halaman(0))
        menubar.add_command(
            label="\u25cb ALUR CUTMOTIONS",
            command=lambda: self._pilih_halaman(1))
        self._menubar = menubar
        idx_akhir = menubar.index("end")
        self._idx_nav = (idx_akhir - 1, idx_akhir)
        self.root.config(menu=menubar)

    def _segarkan_nav_menu(self):
        """v7.6: tandai halaman aktif di menubar (● = aktif,
        ○ = tidak) - menggantikan sorot tombol sidebar lama."""
        menubar = getattr(self, "_menubar", None)
        idx = getattr(self, "_idx_nav", None)
        if menubar is None or idx is None:
            return
        try:
            menubar.entryconfig(
                idx[0], label=("\u25cf " if self._halaman == 0
                               else "\u25cb ") + "STUDIO MAKRO")
            menubar.entryconfig(
                idx[1], label=("\u25cf " if self._halaman == 1
                               else "\u25cb ") + "ALUR CUTMOTIONS")
        except Exception:
            pass

    # ---------- routing halaman & hotkey ----------
    def tab_aktif(self):
        try:
            return (self.tab_studio
                    if getattr(self, "_halaman", 0) == 0
                    else self.tab_cut)
        except Exception:
            return self.tab_studio

    def tab_lain(self, t):
        return self.tab_cut if t is self.tab_studio else self.tab_studio

    def _on_key(self, key):
        try:
            # v5.1: saat layar potong gambar terbuka (fullscreen),
            # abaikan hotkey F6/F7 supaya alur tidak mulai tiba-tiba
            if OVERLAY_POTONG_AKTIF:
                return
            # v5.4: selagi REKAM AKSI berlangsung, F6/F7/ESC diabaikan
            # (F8/ESC ditangani listener perekam sendiri)
            # v5.6: perekam bisa berjalan di tab Studio ATAU tab CutMotions
            if getattr(self.tab_studio, "merekam", False) \
                    or getattr(self.tab_cut, "merekam", False):
                return
            if key == kb_mod.Key.f6:
                self.root.after(0, lambda: self.tab_aktif()._start())
            elif key in (kb_mod.Key.f7, kb_mod.Key.esc):
                self.root.after(0, self._stop_semua)
        except Exception:
            pass

    def _stop_semua(self):
        self.tab_studio._stop()
        self.tab_cut._stop()

    def _tentang(self):
        messagebox.showinfo(
            APP_NAME,
            "{} v{} - Macro Studio Edition\n\n"
            "DUA MODE dalam satu aplikasi:\n\n"
            "1. STUDIO MAKRO (baru v5.0) - editor alur kerja bebas\n"
            "ala Jitbit Macro Recorder: semua jenis aksi jadi menu\n"
            "tersendiri di atas (+ Klik, + Jeda, + Cari Gambar,\n"
            "+ Ketik Teks, + Tekan Tombol, + Scroll, + Ulangi) dan\n"
            "tabel kosong di bawahnya untuk menyusun alur sendiri.\n\n"
            "v5.1: POTONG GAMBAR seret langsung di layar (fullscreen)\n"
            "dan setiap potongan jadi file baru - referensi CARI\n"
            "GAMBAR bisa dipakai berkali-kali, beda-beda gambarnya.\n\n"
            "v5.2: 2 MENU BARU di Studio - ISI TANGGAL-JAM (mengisi\n"
            "kolom tanggal-jam rilis otomatis) dan ISI VIDEO & CAPTION\n"
            "(mengisi jumlah video, atau caption dasar + nama video).\n\n"
            "v5.3: CARI GAMBAR TANPA X,Y - gambar referensi langsung\n"
            "diklik begitu ketemu; daerah pencarian dibatasi AREA\n"
            "FOKUS yang dipilih dengan menyeret kotak di layar.\n\n"
            "v5.4: REKAM AKSI - rekam klik/ketikan/scrollmu LANGSUNG\n"
            "jadi langkah makro: klik ● REKAM AKSI, jendela sembunyi,\n"
            "kerjakan aksimu di aplikasi lain, lalu tekan F8 untuk\n"
            "berhenti - semuanya sudah jadi langkah di tabel Studio.\n\n"
            "v5.5: SEMUA MENU STUDIO MAKRO masuk alur CUTMOTIONS!\n"
            "Di tab Alur CutMotions ada tombol '+ TAMBAH LANGKAH' untuk\n"
            "menyisipkan Klik, Jeda, Cari Gambar, Ketik, Tanggal-Jam,\n"
            "Video+Caption, Tombol, Scroll, Catatan, dan blok ULANGI\n"
            "di posisi mana pun di antara langkah A-J.\n\n"
            "v5.6: TAMPILAN BARU 'DARK GLASS' yang lebih modern &\n"
            "mengkilat - tombol dirapi maksimal 7 per baris, sisanya\n"
            "berurutan di baris bawah. REKAM AKSI kini juga ada di\n"
            "tab ALUR CUTMOTIONS (A-J): hasil rekaman langsung masuk\n"
            "alur A-J tepat setelah langkah yang kamu pilih.\n\n"
            "v5.7: PILIH BANYAK LANGKAH SEKALIGUS - tahan CTRL atau\n"
            "SHIFT saat mengklik baris di tabel (Shift+Klik = rentang,\n"
            "Ctrl+Klik = tambah/kurang, Ctrl+A = semua), lalu SALIN /\n"
            "TEMPEL / HAPUS / AKTIF-MATI berlaku untuk semuanya.\n"
            "Desain makin modern & elegan: tombol kapsul membulat\n"
            "mengkilat, panel bersudut membulat, dan header gradien.\n\n"
            "v6.6: TAMPILAN BARU 'MERAH-PUTIH MODERN' - tema putih "
            "bersih "
            "dengan aksen merah, SIDEBAR NAVIGASI merah di kiri "
            "(pengganti tab di atas), dan tata letak 2 KOLOM: kartu "
            "VIDEO & CAPTION + WAKTU rapi di kolom kiri, tabel "
            "langkah + panel PROPERTI makin lega di kanan.\n\n"
            "2. ALUR CUTMOTIONS (A-J) - uploader batch CutMotions.\n\n"
            "Maksimal {} video sekali jalan (aturan situs).\n"
            "Login dilakukan manual - tidak ada data akun yang disimpan."
            .format(APP_NAME, APP_VERSION, MAX_BATCH))

    def _on_close(self):
        try:
            self.tab_studio._rekam_berhenti()
        except Exception:
            pass
        try:
            self.tab_cut._rekam_berhenti()
        except Exception:
            pass
        try:
            self.tab_studio._simpan_auto()
            self.tab_cut._save_settings()
            self.tab_cut._save_riwayat()
            self._stop_semua()
            if PYNPUT_OK and hasattr(self, "_listener"):
                self._listener.stop()
        finally:
            self.root.destroy()


def main():
    root = tk.Tk()
    app = ShellApp(root)
    if "--selftest" in sys.argv:
        def _ok():
            print("SELFTEST_OK")
            root.destroy()
        root.after(1800, _ok)
    if "--selftest-prop" in sys.argv:
        def _pilih():
            app.tab_cut.tree.selection_set("pos_pilih_neg")
            app.tab_cut.tree.event_generate("<<TreeviewSelect>>")
        root.after(800, _pilih)

        def _ok2():
            print("SELFTEST_PROP_OK")
            root.destroy()
        root.after(3000, _ok2)
    if "--selftest-studio" in sys.argv:
        def _isi():
            st = app.tab_studio
            st._tambah("KLIK")
            st._tambah("JEDA")
            st._tambah("KETIK")
            st._tambah("TANGGAL_JAM")
            st._tambah("VIDEO_CAPTION")
            st._tambah("LOOP_MULAI")
            st._tambah("KLIK")
            st._tambah("LOOP_AKHIR")
            st._naik()
            st._turun()
            print("STUDIO_STEPS_OK", len(st.langkah))
        root.after(700, _isi)

        def _ok3():
            print("SELFTEST_STUDIO_OK")
            root.destroy()
        root.after(2800, _ok3)
    if "--selftest-rekam" in sys.argv:
        def _rekam_uji():
            st = app.tab_studio
            ev = [
                {"tipe": "klik", "x": 100, "y": 200, "tombol": "kiri",
                 "waktu": 1000.0},
                {"tipe": "char", "teks": "h", "waktu": 1000.6},
                {"tipe": "char", "teks": "a", "waktu": 1000.7},
                {"tipe": "char", "teks": "l", "waktu": 1000.8},
                {"tipe": "tombol", "nama": "Enter", "waktu": 1001.2},
                {"tipe": "scroll", "arah": "Turun", "waktu": 1001.6},
                {"tipe": "scroll", "arah": "Turun", "waktu": 1001.8},
                {"tipe": "klik", "x": 300, "y": 400, "tombol": "kiri",
                 "waktu": 1002.5},
                {"tipe": "klik", "x": 301, "y": 401, "tombol": "kiri",
                 "waktu": 1002.7},
                {"tipe": "klik", "x": 500, "y": 500, "tombol": "kanan",
                 "waktu": 1003.4},
            ]
            baru, uid_akhir = perekam_bangun_langkah(ev, st._uid)
            st._uid = max(st._uid, uid_akhir)
            st.langkah.extend(baru)
            st.sel = baru[0]["uid"] if baru else None
            st._refresh_tabel()
            print("REKAM_LANGKAH_OK", len(baru))
        root.after(700, _rekam_uji)

        def _ok4():
            print("SELFTEST_REKAM_OK")
            root.destroy()
        root.after(2500, _ok4)
    if "--selftest-cutstudio" in sys.argv:
        def _isi_cut():
            # v5.5: semua menu Studio dimasukkan ke alur CutMotions
            cut = app.tab_cut
            cut.tree.selection_set("pos_oke")
            cut.tree.event_generate("<<TreeviewSelect>>")

            def isi():
                cut._tambah_studio("CATATAN")
                cut._tambah_studio("KETIK")
                cut._tambah_studio("JEDA")
                cut._tambah_studio("LOOP_MULAI")
                cut._tambah_studio("KLIK")
                cut._tambah_studio("TOMBOL")
                cut._tambah_studio("SCROLL")
                cut._tambah_studio("LOOP_AKHIR")
                cut._tambah_studio("GAMBAR")
                cut._tambah_studio("TANGGAL_JAM")
                cut._tambah_studio("VIDEO_CAPTION")
                n_studio = sum(1 for e in cut.langkah_extra
                               if e.get("jenis") in JENIS_STUDIO)
                print("CUT_STUDIO_LANGKAH_OK", n_studio)
                # salin-tempel langkah Studio di alur CutMotions
                cut._salin_langkah()
                cut._tempel_langkah()
                n2 = sum(1 for e in cut.langkah_extra
                         if e.get("jenis") in JENIS_STUDIO)
                print("CUT_STUDIO_TEMPEL_OK", n2 == n_studio + 1)

            root.after(300, isi)
        root.after(700, _isi_cut)

        def _ok5():
            print("SELFTEST_CUTSTUDIO_OK")
            root.destroy()
        root.after(2500, _ok5)
    if "--selftest-rekam-cut" in sys.argv:
        def _rekam_cut():
            # v5.6: hasil rekaman masuk ALUR CUTMOTIONS (A-J)
            cut = app.tab_cut
            cut.tree.selection_set("pos_oke")
            cut.tree.event_generate("<<TreeviewSelect>>")
            n_awal = len(cut.langkah_extra)
            ev = [
                {"tipe": "klik", "x": 120, "y": 240, "tombol": "kiri",
                 "waktu": 2000.0},
                {"tipe": "char", "teks": "d", "waktu": 2000.5},
                {"tipe": "char", "teks": "a", "waktu": 2000.6},
                {"tipe": "char", "teks": "d", "waktu": 2000.7},
                {"tipe": "char", "teks": "a", "waktu": 2000.75},
                {"tipe": "char", "teks": "n", "waktu": 2000.8},
                {"tipe": "tombol", "nama": "Tab", "waktu": 2001.1},
                {"tipe": "scroll", "arah": "Turun", "waktu": 2001.5},
                {"tipe": "scroll", "arah": "Turun", "waktu": 2001.7},
                {"tipe": "klik", "x": 420, "y": 520, "tombol": "kiri",
                 "waktu": 2002.4},
                {"tipe": "klik", "x": 560, "y": 520, "tombol": "kanan",
                 "waktu": 2003.2},
            ]
            baru, uid_akhir = perekam_bangun_langkah(ev, 0)
            cut.perekam_sisipkan(baru, uid_akhir)
            n_baru = len(cut.langkah_extra) - n_awal
            print("CUT_REKAM_LANGKAH_OK", len(baru))
            print("CUT_REKAM_EXTRA_OK", n_baru == len(baru))
            print("CUT_REKAM_SEL_OK", cut.sel == baru[0]["uid"])
            # antrean setelah harus berantai urut seperti hasil rekam
            rantai = all(baru[i + 1]["setelah"] == baru[i]["uid"]
                         for i in range(len(baru) - 1))
            print("CUT_REKAM_RANTAI_OK", rantai)

        root.after(700, _rekam_cut)

        def _ok6():
            print("SELFTEST_REKAMCUT_OK")
            root.destroy()
        root.after(2500, _ok6)
    if "--selftest-multi" in sys.argv:
        def _uji_multi():
            # v5.7: pilih banyak -> salin / tempel / hapus massal
            asli_ask = messagebox.askyesno
            messagebox.askyesno = lambda *a, **k: True
            try:
                # ---- tab STUDIO ----
                st = app.tab_studio
                for j in ("KLIK", "JEDA", "KETIK", "TOMBOL"):
                    st._tambah(j)
                uids = [l["uid"] for l in st.langkah]
                st.tree.selection_set(uids[0], uids[1], uids[2])
                st._salin()
                print("MULTI_SALIN_OK",
                      len(st.papan_klip.get("banyak", ())) == 3)
                st.sel = uids[-1]
                st.tree.selection_set(uids[-1])
                st._tempel()
                print("MULTI_TEMPEL_OK", len(st.langkah) == 7)
                st.tree.selection_set(*[l["uid"] for l in st.langkah[2:5]])
                st._hapus()
                print("MULTI_HAPUS_OK", len(st.langkah) == 4)
                st.tree.selection_set(*[l["uid"] for l in st.langkah])
                st._toggle_aktif()
                print("MULTI_AKTIF_OK",
                      all(not l.get("aktif", True) for l in st.langkah))
                # ---- tab CUTMOTIONS ----
                cut = app.tab_cut
                cut.tree.selection_set("pos_oke")
                cut.tree.event_generate("<<TreeviewSelect>>")
                cut._tambah_studio("KLIK")
                cut._tambah_studio("JEDA")
                n_awal = len(cut.langkah_extra)
                dua = [e["uid"] for e in cut.langkah_extra[-2:]]
                cut.tree.selection_set("pos_tanggal", *dua)
                cut._salin_langkah()
                print("CUT_MULTI_SALIN_OK",
                      len(cut.papan_klip.get("banyak", ())) == 3)
                cut.sel = "pos_oke"
                cut.tree.selection_set("pos_oke")
                cut._tempel_langkah()
                print("CUT_MULTI_TEMPEL_OK",
                      len(cut.langkah_extra) == n_awal + 3)
                tiga = [e["uid"] for e in cut.langkah_extra[-3:]]
                cut.tree.selection_set(*tiga)
                cut._hapus_langkah()
                print("CUT_MULTI_HAPUS_OK",
                      len(cut.langkah_extra) == n_awal)
            finally:
                messagebox.askyesno = asli_ask
            print("MULTI_DONE")
        root.after(700, _uji_multi)

        def _ok7():
            print("SELFTEST_MULTI_OK")
            root.destroy()
        root.after(3200, _ok7)
    if "--selftest-uid" in sys.argv:
        def _uji_uid():
            # v5.8: CARI GAMBAR bisa ditambah BERAPAPUN kalinya -
            # uid langkah baru tidak boleh MENABRAK uid langkah lama
            # (bug lama: setelah hapus langkah + buka ulang aplikasi,
            # nomor lanjut dari JUMLAH langkah lalu menabrak uid lama
            # sehingga langkah baru tak muncul di tabel)
            cut = app.tab_cut
            cut.tree.selection_set("pos_oke")
            cut.tree.event_generate("<<TreeviewSelect>>")
            # ---- replika profil "rusak" deterministik: langkah lama
            #      ber-uid x5 & x9, nomor lanjut = jumlah (kode lama)
            cut.langkah_extra = []
            cut._extra_counter = 0
            lama = []
            for u, nm in (("x5", "LAMA-1"), ("x9", "LAMA-2")):
                e = studio_langkah_baru("GAMBAR", 0)
                e["uid"] = u
                e["setelah"] = "pos_oke" if not lama else lama[-1]["uid"]
                e["label"] = "CARI GAMBAR {}".format(nm)
                lama.append(e)
            cut.langkah_extra.extend(lama)
            cut._extra_counter = len(cut.langkah_extra)  # kode lama
            # ---- tambah 10x CARI GAMBAR: semua harus muncul unik
            for _ in range(10):
                cut._tambah_studio("GAMBAR")
            uids = [e["uid"] for e in cut.langkah_extra]
            print("UID_UNIK_OK", len(uids) == len(set(uids)))
            print("UID_TAMBAH_OK", len(uids) == 12)
            print("UID_LAMA_UTUH_OK",
                  lama[0]["uid"] == "x5" and lama[1]["uid"] == "x9")
            tampil = set(cut._urutan_lengkap())
            print("UID_TAMPIL_OK", all(u in tampil for u in uids))
            # ---- muat ulang profil: uid dobel dipaksa lalu sembuh
            data = json.loads(json.dumps(cut._kumpulkan_data()))
            data["langkah_extra"][-1]["uid"] = \
                data["langkah_extra"][-2]["uid"]
            cut._terapkan_data(data)
            uids2 = [e["uid"] for e in cut.langkah_extra]
            print("UID_SEMBUH_OK", len(uids2) == len(set(uids2)))
            print("UID_LANJUT_OK", cut._extra_counter >= max(
                int(u[1:]) for u in uids2 if u[1:].isdigit()))
            cut._tambah_studio("GAMBAR")
            print("UID_STLH_MUAT_OK",
                  cut.langkah_extra[-1]["uid"] not in uids2)
            print("UID_DONE")
        root.after(700, _uji_uid)

        def _ok8():
            print("SELFTEST_UID_OK")
            root.destroy()
        root.after(3600, _ok8)
    if "--selftest-hapus" in sys.argv:
        def _uji_hapus():
            # v5.9: (1) validasi F6 per kolom - koma & kolom kosong OK;
            # (2) langkah bawaan A-J BISA dihapus & dikembalikan
            print("ANGKA_BULAT_OK",
                  _baca_angka("X", "5", None, bulat=True) == 5)
            print("ANGKA_KOMA_OK", _baca_angka("X", "1,5") == 1.5)
            print("ANGKA_KOMA_BULAT_OK",
                  _baca_angka("X", "2,0", None, bulat=True) == 2)
            print("ANGKA_KOSONG_OK", _baca_angka("X", "", 5) == 5
                  and _baca_angka("X", None, 2.5) == 2.5)
            try:
                _baca_angka("KOLONI UJI", "abc", 1)
                print("ANGKA_JELEK_OK", False)
            except ValueError as e:
                print("ANGKA_JELEK_OK",
                      e.args[0] == ("KOLONI UJI", "abc"))

            cut = app.tab_cut
            asli_ask = messagebox.askyesno
            messagebox.askyesno = lambda *a, **k: True
            try:
                # langkah tambahan menempel di E - harus tetap tampil
                # walau E dihapus
                cut.tree.selection_set("pos_oke")
                cut.tree.event_generate("<<TreeviewSelect>>")
                cut._tambah_studio("GAMBAR")
                uid_ekstra = cut.langkah_extra[-1]["uid"]
                cut.tree.selection_set("pos_oke")
                cut._hapus_langkah()
                print("HAPUS_SLOT_OK", "pos_oke" in cut.slot_mati)
                urut = cut._urutan_lengkap()
                print("HAPUS_TAMPIL_OK", "pos_oke" not in urut)
                print("HAPUS_ANAK_UTUH_OK", uid_ekstra in urut)
                tampil = set(cut.tree.get_children())
                print("HAPUS_BARIS_HILANG_OK", "pos_oke" not in tampil)
                # mesin: langkah mati -> ("skip", None)
                snap = cut._snapshot()
                aksi, nil = cut._langkah_klik(
                    snap, "pos_oke", None, 1.0, nama="E (tombol OKE)")
                print("HAPUS_MESIN_SKIP_OK", aksi == "skip" and nil
                      is None)
                # simpan-muat: slot_mati ikut tersimpan & dipulihkan
                data = json.loads(json.dumps(cut._kumpulkan_data()))
                print("HAPUS_SIMPAN_OK",
                      data.get("slot_mati") == ["pos_oke"])
                cut.slot_mati = set()
                cut._terapkan_data(data)
                print("HAPUS_MUAT_OK", cut.slot_mati == {"pos_oke"})
                # kembalikan langkah bawaan
                cut.slot_mati.discard("pos_oke")
                cut._refresh_tabel()
                print("HAPUS_KEMBALI_OK",
                      "pos_oke" in cut._urutan_lengkap())
            finally:
                messagebox.askyesno = asli_ask
            print("HAPUS_DONE")
        root.after(700, _uji_hapus)

        def _ok9():
            print("SELFTEST_HAPUS_OK")
            root.destroy()
        root.after(3600, _ok9)
    if "--selftest-ketik" in sys.argv:
        def _uji_ketik():
            # v6.0: KETIK NAMA FILE - video yang diupload PASTI sama
            # dengan nama yang dipakai di caption
            print("KETIK_TEKS_OK",
                  nama_file_dialog(["a b.mp4", "c.mp4"])
                  == '"a b.mp4" "c.mp4"')
            print("KETIK_KOSONG_OK", nama_file_dialog([]) == "")
            print("KETIK_SPASI_OK",
                  nama_file_dialog(["video 1.mp4"])
                  == '"video 1.mp4"')
            cut = app.tab_cut
            print("KETIK_VAR_BAWAAN_OK",
                  bool(cut.vars["ketik_nama"].get()) is True)
            snap = cut._snapshot()
            print("KETIK_SNAP_OK",
                  snap.get("ketik_nama") is True)
            print("KETIK_SIMPAN_OK",
                  json.loads(json.dumps(
                      cut._kumpulkan_data())).get("ketik_nama") is True)
            # profil lama tanpa kunci ketik_nama -> default AKTIF
            data = json.loads(json.dumps(cut._kumpulkan_data()))
            data.pop("ketik_nama", None)
            cut.vars["ketik_nama"].set(False)
            cut._terapkan_data(data)
            print("KETIK_MUAT_BAWAAN_OK",
                  bool(cut.vars["ketik_nama"].get()) is True)
            # kunci False tetap False (user bisa matikan)
            data["ketik_nama"] = False
            cut._terapkan_data(data)
            print("KETIK_MUAT_FALSE_OK",
                  bool(cut.vars["ketik_nama"].get()) is False)
            # saat False, validasi kembali MENWAJIBKAN posisi H
            cut.posisi["pos_video"] = None
            snap2 = cut._snapshot()
            wajib_h_matikan = (
                not snap2.get("ketik_nama")
                and "pos_video" in POS_WAJIB)
            # saat True (bawaan), snapshot tidak menuntut posisi H
            cut.posisi["pos_video"] = None
            cut.vars["ketik_nama"].set(True)
            snap3 = cut._snapshot()
            print("KETIK_H_OPSIONAL_OK",
                  wajib_h_matikan
                  and snap3.get("ketik_nama") is True
                  and snap3["posisi"]["pos_video"] is None)
            # gabungan antrean -> caption sama persis
            antri = ["lagu_a.mp4", "lagu_b.mp4"]
            cap = [compose_caption("#dangdut", f) for f in antri]
            print("KETIK_CAPTION_COCOK_OK",
                  cap == ["#dangdut - lagu_a", "#dangdut - lagu_b"]
                  and nama_file_dialog(antri)
                  == '"lagu_a.mp4" "lagu_b.mp4"')
            print("KETIK_DONE")
        root.after(700, _uji_ketik)

        def _ok10():
            print("SELFTEST_KETIK_OK")
            root.destroy()
        root.after(3600, _ok10)
    if "--selftest-pilih" in sys.argv:
        def _uji_pilih():
            # v6.1: TANPA PILIH FOLDER - video dipilih langsung,
            # nama tersimpan, dipakai caption, lalu hilang sendiri
            cut = app.tab_cut
            d = os.path.join(tempfile.gettempdir(), "cutup_selftest_pilih")
            try:
                os.makedirs(d, exist_ok=True)
                for n in ("video Satu.mp4", "video Dua.mp4",
                          "video Tiga.mp4"):
                    open(os.path.join(d, n), "wb").close()
                p1 = os.path.join(d, "video Satu.mp4")
                p2 = os.path.join(d, "video Dua.mp4")
                p3 = os.path.join(d, "video Tiga.mp4")
                # 1) set daftar -> urutan pilihan tersimpan
                cut._set_video_list([p1, p2, p3])
                print("PILIH_LIST_OK",
                      cut.video_terpilih == [p1, p2, p3])
                # 2) jumlah ikut terisi otomatis
                print("PILIH_JUMLAH_OK",
                      cut.vars["jumlah"].get() == "3")
                # 3) label status + daftar tampil nama pendek
                print("PILIH_STATUS_OK",
                      "3 video tersimpan"
                      in str(cut.lbl_video_status.cget("text"))
                      and cut.lb_video.get(0) == "1. video Satu.mp4")
                # 4) folder terakhir tercatat untuk dialog berikutnya
                print("PILIH_DIR_OK", cut.video_dir_ingat == d)
                # 5) snapshot & simpan membawa path lengkap
                print("PILIH_SNAPSHOT_OK",
                      cut._snapshot().get("videos") == [p1, p2, p3])
                print("PILIH_SIMPAN_OK",
                      json.loads(json.dumps(cut._kumpulkan_data()))
                      .get("video_terpilih") == [p1, p2, p3])
                # 6) muat ulang profil -> daftar kembali; profil lama
                #    tanpa kunci -> daftar sekarang dipertahankan
                data = json.loads(json.dumps(cut._kumpulkan_data()))
                cut._set_video_list([])
                cut._terapkan_data(data)
                print("PILIH_MUAT_OK",
                      cut.video_terpilih == [p1, p2, p3])
                # 7) typing dialog pakai path lengkap terkutip
                print("PILIH_DIALOG_OK",
                      nama_file_dialog([p1, p2])
                      == '"{}" "{}"'.format(p1, p2))
                # 8) antrean -> caption pakai nama pendek, urut sama
                cap = [compose_caption("#dangdut",
                                       os.path.basename(p))
                       for p in [p1, p2, p3]]
                print("PILIH_CAPTION_OK",
                      cap == ["#dangdut - video Satu",
                              "#dangdut - video Dua",
                              "#dangdut - video Tiga"])
                # 9) riwayat per NAMA: nama sama di folder lain pun
                #    dianggap sudah terupload bila centang aktif
                cut.riwayat[cut._kunci_riwayat()] = ["video Dua.mp4"]
                cut.vars["skip_uploaded"].set(True)
                print("PILIH_RIWAYAT_OK",
                      cut._video_terpakai() == [p1, p3])
                # 10) studio: placeholder {video} dari nama terpilih
                cut.vars["jumlah"].set("2")
                print("PILIH_STUDIO_OK",
                      cut.antrian_video_studio()
                      == ["video Satu.mp4", "video Tiga.mp4"])
                # 11) hapus baris tersorot di daftar
                cut._set_video_list([p1, p2, p3])
                cut.lb_video.selection_clear(0, "end")
                cut.lb_video.selection_set(1)      # video Dua
                cut._hapus_video_pilihan()
                print("PILIH_HAPUS_OK",
                      cut.video_terpilih == [p1, p3])
                # 12) file yang hilang ketahuan (validasi _start)
                ph = os.path.join(d, "hilang.mp4")
                cut._set_video_list([p1, ph, p3])
                print("PILIH_HILANG_OK",
                      [p for p in cut._snapshot()["videos"]
                       if not os.path.isfile(p)] == [ph])
                # 13) _finish sukses -> daftar OTOMATIS kosong
                cut._set_video_list([p1, p3])
                cut.running = True
                cut._finish("Selesai! 2 video diproses.")
                root.update()
                print("PILIH_BERSIH_OK",
                      cut.video_terpilih == []
                      and "otomatis dikosongkan"
                      in str(cut.lbl_status.cget("text")))
                print("PILIH_DONE")
            finally:
                shutil.rmtree(d, ignore_errors=True)
        root.after(700, _uji_pilih)

        def _ok11():
            print("SELFTEST_PILIH_OK")
            root.destroy()
        root.after(3600, _ok11)
    if "--selftest-kartu" in sys.argv:
        def _uji_kartu():
            # v6.2: kartu VIDEO & CAPTION di tab STUDIO MAKRO -
            # sumber data langkah ISI TANGGAL-JAM & ISI VIDEO & CAPTION
            st = app.tab_studio
            cut = app.tab_cut
            d = os.path.join(tempfile.gettempdir(), "cutup_selftest_kartu")
            try:
                os.makedirs(d, exist_ok=True)
                for n in ("studio Satu.mp4", "studio Dua.mp4"):
                    open(os.path.join(d, n), "wb").close()
                p1 = os.path.join(d, "studio Satu.mp4")
                p2 = os.path.join(d, "studio Dua.mp4")
                # 1) daftar video kartu Studio + jumlah otomatis
                st._set_video_list([p1, p2])
                print("KARTU_LIST_OK",
                      st.video_terpilih == [p1, p2]
                      and st.vars["jumlah"].get() == "2")
                print("KARTU_STATUS_OK",
                      "2 video tersimpan di Studio"
                      in str(st.lbl_video_status.cget("text"))
                      and st.lb_video.get(0) == "1. studio Satu.mp4")
                # 2) caption + tanggal kartu Studio
                st.vars["caption"].set("#studio")
                st.vars["tanggal"].set("2026-09-10 02:05:01")
                print("KARTU_PREVIEW_OK",
                      "#studio - studio Satu" in
                      str(st.lbl_preview.cget("text")))
                # 3) mode OTOMATIS: kartu Studio menang
                dts = st._data_sumber()
                print("KARTU_OTOMATIS_STUDIO_OK",
                      dts["videos"] == ["studio Satu.mp4",
                                        "studio Dua.mp4"]
                      and dts["caption"] == "#studio"
                      and dts["tanggal"] == "2026-09-10 02:05:01")
                # 4) mode OTOMATIS: kartu kosong -> ambil dari CutMotions
                st._set_video_list([])
                st.vars["caption"].set("")
                st.vars["tanggal"].set("")
                cp1 = os.path.join(d, "cut Satu.mp4")
                open(cp1, "wb").close()
                cut._set_video_list([cp1])
                cut.vars["caption"].set("#cutmos")
                cut.vars["tanggal"].set("2026-01-01 00:00:00")
                dts = st._data_sumber()
                print("KARTU_OTOMATIS_CUT_OK",
                      dts["videos"] == ["cut Satu.mp4"]
                      and dts["caption"] == "#cutmos"
                      and dts["tanggal"] == "2026-01-01 00:00:00")
                # 5) mode STUDIO saja: tetap pakai kartu Studio (kosong)
                st.vars["sumber_data"].set("Studio Makro (tab ini)")
                dts = st._data_sumber()
                print("KARTU_MODE_STUDIO_OK",
                      dts["videos"] == [] and dts["caption"] == ""
                      and dts["tanggal"] == "")
                # 6) mode CUTMOTIONS: kartu Studio diabaikan
                st._set_video_list([p1])
                st.vars["caption"].set("#studio")
                st.vars["tanggal"].set("2026-09-10 02:05:01")
                st.vars["sumber_data"].set("Tab CutMotions")
                dts = st._data_sumber()
                print("KARTU_MODE_CUT_OK",
                      dts["videos"] == ["cut Satu.mp4"]
                      and dts["tanggal"] == "2026-01-01 00:00:00")
                # 7) langkah TANGGAL-JAM baru di Studio -> sumber Studio
                # (v7.2: ambil lewat uid - _tambah menyisipkan SETELAH
                # baris terpilih, jadi langkah[-1] belum tentu barunya,
                # apalagi saat aplikasi memuat template/makro tersimpan)
                st._tambah("TANGGAL_JAM")
                l_baru = [l for l in st.langkah
                          if l["uid"] == st.sel][0]
                print("KARTU_LANGKAH_STUDIO_OK",
                      l_baru["sumber"] == "Studio Makro (tab ini)")
                # langkah di tab CutMotions tetap sumber CutMotions
                cut._tambah_studio("TANGGAL_JAM")
                l_cut = [l for l in cut.langkah_extra
                         if l.get("jenis") == "TANGGAL_JAM"][-1]
                print("KARTU_LANGKAH_CUT_OK",
                      l_cut.get("sumber") == "Tab CutMotions")
                # 8) detail teks menyebut kartu
                print("KARTU_DETAIL_OK",
                      "kartu VIDEO & CAPTION Studio"
                      in studio_detail_teks(l_baru))
                # 9) mesin: sumber Studio pakai tanggal kartu Studio
                class MesinKartu:
                    stop_event = threading.Event()

                    def __init__(self):
                        self.semua_pesan = []

                    def _sleep(self, _s):
                        pass

                    def _set_status(self, msg, _w=None):
                        self.semua_pesan.append(str(msg))

                    def gabung(self):
                        return " | ".join(self.semua_pesan)
                m = MesinKartu()
                studio_jalankan_langkah(
                    m, dict(l_baru, posisi=None), 0, [], "", 0,
                    "2026-01-01 00:00:00",
                    tanggal_studio="2026-09-10 02:05:01")
                print("KARTU_MESIN_STUDIO_OK",
                      "2026-09-10 02:05:01" in m.gabung()
                      and "2026-01-01" not in m.gabung())
                m2 = MesinKartu()
                l_cms = dict(l_cut, sumber="Tab CutMotions", posisi=None)
                studio_jalankan_langkah(
                    m2, l_cms, 0, [], "", 0, "2026-01-01 00:00:00",
                    tanggal_studio="2026-09-10 02:05:01")
                print("KARTU_MESIN_CUT_OK",
                      "2026-01-01 00:00:00" in m2.gabung()
                      and "2026-09-10" not in m2.gabung())
                # 10) kartu ikut tersimpan & dipulihkan
                kartu = json.loads(json.dumps(st._kartu_data()))
                print("KARTU_SIMPAN_OK",
                  kartu["videos"] == [p1]
                  and kartu["tanggal"] == "2026-09-10 02:05:01"
                  and kartu["sumber_data"] == "Tab CutMotions")
                st._set_video_list([])
                st.vars["tanggal"].set("")
                st.vars["sumber_data"].set(SUMBER_DATA_OPSI[0])
                st._pasang_kartu(kartu)
                print("KARTU_MUAT_OK",
                  st.video_terpilih == [p1]
                  and st.vars["tanggal"].get() == "2026-09-10 02:05:01"
                  and st.vars["sumber_data"].get() == "Tab CutMotions")
                # 11) makro auto-save membawa kartu
                st._simpan_auto()
                with open(st.makro_path, "r", encoding="utf-8") as f:
                    isi = json.load(f)
                print("KARTU_AUTO_OK",
                      isi.get("kartu", {}).get("videos") == [p1])
                # bersih-bersih state untuk selftest lain
                st._set_video_list([])
                st.vars["caption"].set("")
                st.vars["tanggal"].set("")
                st.vars["sumber_data"].set(SUMBER_DATA_OPSI[0])
                cut._set_video_list([])
                cut.vars["caption"].set("")
                cut.vars["tanggal"].set("")
                print("KARTU_DONE")
            finally:
                shutil.rmtree(d, ignore_errors=True)
        root.after(700, _uji_kartu)

        def _ok12():
            print("SELFTEST_KARTU_OK")
            root.destroy()
        root.after(3600, _ok12)
    if "--selftest-ocr" in sys.argv:
        def _uji_ocr():
            # v6.3: BACA NAMA VIDEO DI LAYAR (OCR) - caption mengikuti
            # nama yang terbaca di layar, bukan urutan daftar
            print("OCR_RAPIKAN_OK",
                  rapikan_nama_terbaca("  #nontondisnack -Kls "
                                       "INTERNASIONAL-(22).mp4 \n")
                  == "#nontondisnack -Kls INTERNASIONAL-(22)")
            print("OCR_RAPIKAN2_OK",
                  rapikan_nama_terbaca("melati  ") == "melati"
                  and rapikan_nama_terbaca("") == "")
            # v6.4: hasil OCR dipotong SAMPAI EKSTENSI FILE saja
            print("OCR_POTONG_OK",
                  potong_sampai_ekstensi(
                      "#nontondisnack -Kls INTERNASIONAL-(22).mp4 "
                      "24 September 2026 10:30 - 12 MB")
                  == "#nontondisnack -Kls INTERNASIONAL-(22).mp4")
            print("OCR_POTONG2_OK",
                  potong_sampai_ekstensi("a.mkv b.mp4 c.ts") == "a.mkv"
                  and potong_sampai_ekstensi("rec.ts 08:00") == "rec.ts"
                  and potong_sampai_ekstensi("tanpa ekstensi")
                  == "tanpa ekstensi"
                  and potong_sampai_ekstensi("file.mp4x jauh")
                  == "file.mp4x jauh"
                  and potong_sampai_ekstensi("file.mp42026 sisa")
                  == "file.mp42026 sisa")
            print("OCR_RAPIKAN3_OK",
                  rapikan_nama_terbaca(
                      "#nontondisnack -Kls INTERNASIONAL-(22).mp4 "
                      "24 September 2026")
                  == "#nontondisnack -Kls INTERNASIONAL-(22)"
                  and rapikan_nama_terbaca("melati (2).mkv 12:30")
                  == "melati (2)"
                  and rapikan_nama_terbaca("nontondisnack (22).TS "
                                           "sisa teks")
                  == "nontondisnack (22)")
            # v7.5: ekstensi tetap terbuang walau OCR menempel
            # sampah (.mp4. .mp4.! . mp4) - dulu ikut DITULISKAN
            print("OCR_EKST75_OK",
                  rapikan_nama_terbaca("melati.mp4.") == "melati"
                  and rapikan_nama_terbaca("melati.mp4.!") == "melati"
                  and rapikan_nama_terbaca("melati .mp4") == "melati"
                  and rapikan_nama_terbaca("melati. mp4") == "melati"
                  and rapikan_nama_terbaca("melati.MP4 :") == "melati"
                  and rapikan_nama_terbaca("bunga.mp4, 12:30")
                  == "bunga"
                  and buang_ekstensi_akhir("melati (2).mp4")
                  == "melati (2)"
                  and buang_ekstensi_akhir("file.mp4x") == "file.mp4x"
                  and buang_ekstensi_akhir("file.mp42026")
                  == "file.mp42026"
                  and buang_ekstensi_akhir("file.backup")
                  == "file.backup"
                  and buang_ekstensi_akhir("melati") == "melati"
                  and buang_ekstensi_akhir("") == "")
            # v7.5: caption tidak lagi memuat ekstensi dari nama
            # OCR bersampah ('melati.mp4.' -> '#dangdut - melati')
            print("OCR_CAP75_OK",
                  compose_caption("#dangdut", "melati.mp4.")
                  == "#dangdut - melati"
                  and compose_caption("#dangdut", "melati.mp4",
                                      video_dulu=True)
                  == "melati - #dangdut")
            print("OCR_MIRIP_OK",
                  kemiripan_teks("abc", "abc") == 1.0
                  and kemiripan_teks("abc", "abd") > 0.6
                  and kemiripan_teks("abc", "xyz") < 0.5)
            daftar = ["#nontondisnack -Kls INTERNASIONAL-({}).mp4"
                      .format(n) for n in range(1, 25)]
            # bacaan Lengkap dengan salah baca tengah ('(2z2)' -> (22))
            asli, skor = cocokkan_nama_terdekat(
                "nontondisnack -Kls INTERNASIONAL-(2z2)", daftar)
            print("OCR_COCOK_22_OK",
                  asli == daftar[21] and skor >= 0.6)
            asli, skor = cocokkan_nama_terdekat(
                "nontondisnack-Kls INTERNASIONAL (1)", daftar)
            print("OCR_COCOK_1_OK", asli == daftar[0])
            asli, skor = cocokkan_nama_terdekat(
                "video sama sekali beda xyz", daftar)
            print("OCR_COCOK_TOLAK_OK", asli is None)
            # langkah baru punya kunci v6.3 + sanitasi profil
            l = studio_langkah_baru("VIDEO_CAPTION", 1)
            print("OCR_LANGKAH_OK",
                  l["sumber_nama"] == SUMBER_NAMA_OPSI[0]
                  and l["ocr_area"] is None)
            bersih = studio_bersihkan([
                {"jenis": "VIDEO_CAPTION", "uid": "s1",
                 "sumber_nama": "Baca nama di layar (OCR)",
                 "ocr_area": [10, 5, 210, 45]}])
            print("OCR_BERSIH_OK",
                  bersih[0]["sumber_nama"] == "Baca nama di layar (OCR)"
                  and bersih[0]["ocr_area"] == [10, 5, 210, 45])
            bersih2 = studio_bersihkan([
                {"jenis": "VIDEO_CAPTION", "uid": "s2",
                 "sumber_nama": "nilai aneh",
                 "ocr_area": [1, 2, 3]}])
            print("OCR_BERSIH_RUSAK_OK",
                  bersih2[0]["sumber_nama"] == SUMBER_NAMA_OPSI[0]
                  and bersih2[0]["ocr_area"] is None)
            print("OCR_DETAIL_OK",
                  "BACA LAYAR" in studio_detail_teks(bersih[0]))
            # mesin: nama hasil OCR MENANG atas urutan daftar
            asli_baca = globals()["baca_teks_area"]
            try:
                globals()["baca_teks_area"] = (
                    lambda *a, **k:
                    ("nontondisnack -Kls INTERNASIONAL-(22)", ""))

                class MesinOcr:
                    stop_event = threading.Event()

                    def __init__(self):
                        self.semua_pesan = []

                    def _sleep(self, _s):
                        pass

                    def _set_status(self, msg, _w=None):
                        self.semua_pesan.append(str(msg))

                    def gabung(self):
                        return " | ".join(self.semua_pesan)

                m = MesinOcr()
                l_ocr = dict(bersih[0], posisi=None)
                studio_jalankan_langkah(
                    m, l_ocr, 0, ["video salah.mp4"],
                    "#nontondisnack", 1, "")
                print("OCR_MESIN_OK",
                      "INTERNASIONAL-(22)" in m.gabung()
                      and "video salah" not in m.gabung())
                # mode Nama video saja + OCR
                m3 = MesinOcr()
                l_ocr3 = dict(l_ocr, isi="Nama video saja")
                studio_jalankan_langkah(m3, l_ocr3, 0, ["x.mp4"], "", 1,
                                        "")
                print("OCR_MESIN_NAMA_OK",
                  "INTERNASIONAL-(22)" in m3.gabung())
                # OCR gagal -> jatuh ke urutan daftar (alur tetap jalan)
                globals()["baca_teks_area"] = (
                    lambda *a, **k: ("", "tidak ada tulisan"))
                m2 = MesinOcr()
                studio_jalankan_langkah(
                    m2, l_ocr, 0, ["video benar.mp4"], "#x", 1, "")
                print("OCR_FALBACK_OK",
                      "video benar" in m2.gabung())
            finally:
                globals()["baca_teks_area"] = asli_baca
            print("OCR_DONE")
        root.after(700, _uji_ocr)

        def _ok13():
            print("SELFTEST_OCR_OK")
            root.destroy()
        root.after(3600, _ok13)
    if "--selftest-fokus" in sys.argv:
        # v6.5: BUG UX "ketik 1 huruf langsung keluar" - _refresh_tabel
        # memulihkan seleksi via selection_set yang memicu
        # <<TreeviewSelect>> -> panel properti DIRENDER ULANG di tengah
        # mengetik -> fokus box hilang setelah 1 huruf. Uji: ketik
        # beberapa huruf ke box panel/kartu di kedua tab - widget harus
        # tetap hidup dan fokus TETAP di box itu.
        def _entry_var(parent, var, kumpul):
            for w in parent.winfo_children():
                try:
                    if isinstance(w, tk.Entry) and \
                            str(w.cget("textvariable")) == str(var):
                        kumpul.append(w)
                except Exception:
                    pass
                _entry_var(w, var, kumpul)

        def _ketik(ent, huruf2):
            try:
                ent.focus_set()
                root.update()
                for h in huruf2:
                    ent.insert("end", h)
                    root.update_idletasks()
                # kriteria inti v6.5: widget TIDAK boleh dihancurkan
                # (panel dirender ulang) di tengah mengetik - di Windows
                # itulah yang membuat fokus "keluar otomatis"
                masih = bool(ent.winfo_exists())
                return masih, masih
            except Exception:
                return False, False

        def _uji_fokus():
            cut, st = app.tab_cut, app.tab_studio
            # penghitung render panel - mengetik TIDAK boleh memicu
            # render ulang panel properti (v6.5)
            hitung = {"cut": 0, "studio": 0}
            asli_render_cut = cut._render_properti
            asli_render_st = st._render_properti

            def render_cut_hitung():
                hitung["cut"] += 1
                return asli_render_cut()

            def render_st_hitung():
                hitung["studio"] += 1
                return asli_render_st()

            cut._render_properti = render_cut_hitung
            st._render_properti = render_st_hitung
            # 1) panel properti tab CutMotions - langkah D (tanggal)
            cut.tree.selection_set("pos_tanggal")
            cut.tree.event_generate("<<TreeviewSelect>>")
            root.update()
            hitung["cut"] = 0
            ent = []
            _entry_var(cut.prop_body, cut.pv["jeda"], ent)
            ok1, _m1 = _ketik(ent[0], "35") if ent else (False, False)
            print("FOKUS_PANEL_CUT_OK", bool(ok1),
                  "| render panel saat mengetik:", hitung["cut"])
            # 2) kartu tab CutMotions - caption dasar
            hitung["cut"] = 0
            ent2 = []
            _entry_var(cut.wadah, cut.vars["caption"], ent2)
            ok2, _m2 = _ketik(ent2[0], "XY") if ent2 else (False, False)
            print("FOKUS_KARTU_CUT_OK", bool(ok2),
                  "| render panel saat mengetik:", hitung["cut"])
            # 3) WAKTU tab CutMotions - kolom mundur
            hitung["cut"] = 0
            ent3 = []
            _entry_var(cut.wadah, cut.vars["mundur"], ent3)
            ok3, _m3 = _ketik(ent3[0], "12") if ent3 else (False, False)
            print("FOKUS_WAKTU_CUT_OK", bool(ok3),
                  "| render panel saat mengetik:", hitung["cut"])
            # 4) panel properti tab Studio - langkah KLIK baru
            st._tambah("KLIK")
            uid_baru = st.langkah[-1]["uid"]
            st.tree.selection_set(uid_baru)
            st.tree.event_generate("<<TreeviewSelect>>")
            root.update()
            hitung["studio"] = 0
            ent4 = []
            _entry_var(st.prop_body, st.pv["jeda"], ent4)
            ok4, _m4 = _ketik(ent4[0], "12") if ent4 else (False, False)
            print("FOKUS_PANEL_STUDIO_OK", bool(ok4),
                  "| render panel saat mengetik:", hitung["studio"])
            # 5) kartu tab Studio - caption dasar
            hitung["studio"] = 0
            ent5 = []
            _entry_var(st.wadah, st.vars["caption"], ent5)
            ok5, _m5 = _ketik(ent5[0], "AB") if ent5 else (False, False)
            print("FOKUS_KARTU_STUDIO_OK", bool(ok5),
                  "| render panel saat mengetik:", hitung["studio"])
            print("FOKUS_DONE")
        root.after(1100, _uji_fokus)

        def _ok14():
            print("SELFTEST_FOKUS_OK")
            root.destroy()
        root.after(5200, _ok14)
    if "--selftest-tema" in sys.argv:
        # v6.6: REDESIGN MERAH-PUTIH - uji palet baru, sidebar
        # navigasi, pindah halaman bolak-balik, dan tata letak
        # 2 kolom (kartu pengaturan kiri, tabel/PROPERTI kanan).
        def _uji_tema():
            cek = []
            # 1) palet merah-putih aktif
            cek.append(("TEMA_BG_PUTIH", C_BG == "#FFFFFF"))
            cek.append(("TEMA_AKSEN_MERAH",
                        C_BLUE.lower() == "#dc2626"))
            cek.append(("TEMA_SIDEBAR_MERAH", SIDEBAR_BG == "#B91C1C"))
            # 2) v7.6: navigasi halaman kini DI MENUBAR (di sebelah
            #    tombol Bantuan) - sidebar merah DIHAPUS
            cek.append(("SIDEBAR_HAPUS",
                        getattr(app, "sidebar", None) is None))
            lbl_st = str(app._menubar.entrycget(
                app._idx_nav[0], "label"))
            lbl_ct = str(app._menubar.entrycget(
                app._idx_nav[1], "label"))
            cek.append(("NAV_MENU_STUDIO", "STUDIO MAKRO" in lbl_st))
            cek.append(("NAV_MENU_CUT", "CUTMOTIONS" in lbl_ct))
            cek.append(("NAV_AKTIF_STUDIO",
                        lbl_st.startswith("\u25cf")))
            cek.append(("NAV_NONAKTIF_CUT",
                        lbl_ct.startswith("\u25cb")))
            # 3) pindah halaman bolak-balik tanpa error
            app._pilih_halaman(1)
            root.update()
            cek.append(("PINDAH_CUT", app._halaman == 1))
            cek.append(("CUT_TAMPIL",
                        app.tab_cut.wadah.winfo_ismapped()))
            app._pilih_halaman(0)
            root.update()
            cek.append(("PINDAH_STUDIO", app._halaman == 0))
            # 4) routing tab_aktif ikut halaman
            app._pilih_halaman(1)
            cek.append(("TAB_AKTIF_CUT",
                        app.tab_aktif() is app.tab_cut))
            app._pilih_halaman(0)
            cek.append(("TAB_AKTIF_STUDIO",
                        app.tab_aktif() is app.tab_studio))
            # 5) tata letak 2 kolom di kedua halaman
            for nama, tab in (("CUT", app.tab_cut),
                              ("STUDIO", app.tab_studio)):
                cek.append(("KIRI_" + nama + "_ADA",
                            bool(tab.kolom_kiri.winfo_exists())))
                cek.append(("KANAN_" + nama + "_ADA",
                            bool(tab.area_kanan.winfo_exists())))
                cek.append(("KARTU_VIDEO_DI_KIRI_" + nama,
                            tab.kartu_video.master
                            is tab.kolom_kiri.badan))
            cek.append(("KARTU_WAKTU_DI_KIRI_CUT",
                        app.tab_cut.kartu_waktu.master
                        is app.tab_cut.kolom_kiri.badan))
            cek.append(("KARTU_MUNDUR_DI_KIRI_STUDIO",
                        app.tab_studio.kartu_mundur.master
                        is app.tab_studio.kolom_kiri.badan))
            cek.append(("PANED_DI_KANAN_CUT",
                        app.tab_cut.tree.master.master.master.master
                        is app.tab_cut.area_kanan))
            # 6) tombol JALANKAN memakai aksen merah
            cek.append(("START_MERAH",
                        app.tab_cut.btn_start._bg.lower()
                        == C_BLUE.lower()))
            # 7) v7.6: strip SEMBUNYI/TAMPILKAN kolom kartu di kedua
            #    tab + jendela bisa dikecilkan sampai paling kecil
            app._pilih_halaman(1)
            root.update()
            strip_cut = app.tab_cut.strip_sembunyi
            strip_cut.sembunyikan()
            root.update()
            cek.append(("STRIP_CUT_SEMBUNYI",
                        strip_cut.tersembunyi() and
                        not app.tab_cut.kolom_kiri
                        .winfo_ismapped()))
            strip_cut.tampilkan()
            root.update()
            cek.append(("STRIP_CUT_KEMBALI",
                        not strip_cut.tersembunyi() and
                        app.tab_cut.kolom_kiri.winfo_ismapped()))
            app._pilih_halaman(0)
            root.update()
            strip_st = app.tab_studio.strip_sembunyi
            strip_st.sembunyikan()
            root.update()
            cek.append(("STRIP_STUDIO_SEMBUNYI",
                        strip_st.tersembunyi() and
                        not app.tab_studio.kolom_kiri
                        .winfo_ismapped()))
            strip_st.tampilkan()
            root.update()
            cek.append(("STRIP_STUDIO_KEMBALI",
                        not strip_st.tersembunyi() and
                        app.tab_studio.kolom_kiri
                        .winfo_ismapped()))
            mn_uk = root.minsize()
            cek.append(("MINSIZE_KECIL",
                        mn_uk[0] <= 300 and mn_uk[1] <= 200))
            # 8) v7.6.1: toolbar MAKSIMAL 5 tombol per baris (kedua
            #    tab; tombol = TombolKapsul/TombolMenu, pemisah tidak
            #    dihitung)
            def isi_baris5(baris):
                return sum(1 for c in baris.winfo_children()
                           if isinstance(c, (TombolKapsul,
                                             TombolMenu)))
            for nama_tb, deret in (
                    ("CUT", app.tab_cut.tb_rows),
                    ("STUDIO_TB1", app.tab_studio.tb1_rows),
                    ("STUDIO_TB2", app.tab_studio.tb2_rows)):
                for k, baris in enumerate(deret, 1):
                    cek.append(("BARIS5_{}_{}".format(nama_tb, k),
                                isi_baris5(baris) <= 5))
            # 9) v7.7: strip sembunyikan/tampilkan kartu toolbar
            #    sunting & file (tb2) di tab Studio
            strip_tb2 = app.tab_studio.strip_tb2
            cek.append(("TB2_STRIP_ADA",
                        strip_tb2.winfo_ismapped() == 1 and
                        strip_tb2.tersembunyi() is False and
                        strip_tb2.btn.cget("text") == "\u25b2"))
            strip_tb2.btn.invoke()
            root.update_idletasks()
            cek.append(("TB2_SEMBUNYI",
                        app.tab_studio.tb2.winfo_ismapped() == 0 and
                        strip_tb2.tersembunyi() is True and
                        strip_tb2.winfo_ismapped() == 1 and
                        strip_tb2.btn.cget("text") == "\u25bc"))
            strip_tb2.btn.invoke()
            root.update_idletasks()
            cek.append(("TB2_KEMBALI",
                        app.tab_studio.tb2.winfo_ismapped() == 1 and
                        strip_tb2.tersembunyi() is False and
                        strip_tb2.btn.cget("text") == "\u25b2"))
            # 10) v7.8: opsi 'Caption 1 + Nama video + Caption 2'
            cek.append(("CAP3_OPSI_ADA",
                        "Caption 1 + Nama video + Caption 2"
                        in ISI_VIDEO_OPSI and ISI_VIDEO_OPSI[3]
                        == "Caption 1 + Nama video + Caption 2"))
            cek.append(("CAP3_ANGKA_AKHIR",
                        angka_akhir_video("putri kerajaan (3).mp4")
                        == "3" and angka_akhir_video("film 12.mkv")
                        == "12" and angka_akhir_video("tanpa angka")
                        == ""))
            cek.append(("CAP3_NAMA_TANPA_ANGKA",
                        nama_tanpa_angka_akhir(
                            "putri kerajaan (3).mp4")
                        == "putri kerajaan"
                        and nama_tanpa_angka_akhir("film 12.mkv")
                        == "film"
                        and nama_tanpa_angka_akhir("tanpa angka")
                        == "tanpa angka"))
            cek.append(("CAP3_BANGUN",
                        bangun_caption3("EP {angka} | Episode {angka}",
                                        "#alamgaib #snackfamily #Drama",
                                        "putri kerajaan", "3")
                        == "EP 3 | Episode 3 - putri kerajaan "
                           "#alamgaib #snackfamily #Drama"
                        and bangun_caption3("", "#tag", "nama", "")
                        == "nama #tag"
                        and bangun_caption3("EP {angka}", "", "nama",
                                            "7") == "EP 7 - nama"))
            # eksekutor beneran (pola KLIP v7.4)
            class _Mesin78(object):
                """Mesin palsu: tangkap pesan status saja."""

                def __init__(self):
                    self.pesan = []

                    class _Ev(object):
                        def is_set(self):
                            return False
                    self.stop_event = _Ev()

                def _sleep(self, _s):
                    pass

                def _set_status(self, msg, _w=None):
                    self.pesan.append(str(msg))

                def gabung(self):
                    return " | ".join(self.pesan)

            m78 = _Mesin78()
            l78 = studio_langkah_baru("VIDEO_CAPTION", "u78")
            l78["posisi"] = None
            l78["isi"] = "Caption 1 + Nama video + Caption 2"
            l78["cap1"] = "EP {angka} | Episode {angka}"
            l78["cap2"] = "#alamgaib #snackfamily #Drama"
            studio_jalankan_langkah(m78, l78, 0,
                                    ["putri kerajaan (3).mp4"], "", 1,
                                    "")
            cek.append(("CAP3_JALAN",
                        "EP 3 | Episode 3 - putri kerajaan "
                        "#alamgaib #snackfamily #Drama"
                        in m78.gabung()))
            # ikut OCR: nama dibaca layar, angka tetap dari nama itu
            asli_ocr78 = globals()["baca_nama_video_layar"]
            globals()["baca_nama_video_layar"] = (
                lambda mesin, l, kandidat=None:
                ("putri kerajaan (3)", "ok"))
            try:
                m79 = _Mesin78()
                l79 = dict(l78,
                           sumber_nama="Baca nama di layar (OCR)")
                studio_jalankan_langkah(m79, l79, 0, ["salah.mp4"],
                                        "", 1, "")
                cek.append(("CAP3_OCR",
                            "EP 3 | Episode 3 - putri kerajaan "
                            "#alamgaib #snackfamily #Drama"
                            in m79.gabung()))
            finally:
                globals()["baca_nama_video_layar"] = asli_ocr78
            # sanitasi muat JSON: cap1/cap2 lolos, isi asing ditolak
            _l78a = studio_bersihkan([{
                "jenis": "VIDEO_CAPTION", "uid": "u80",
                "isi": "Caption 1 + Nama video + Caption 2",
                "cap1": "EP {angka} | Episode {angka}",
                "cap2": "#tag"}])
            _l78b = studio_bersihkan([{
                "jenis": "VIDEO_CAPTION", "uid": "u81",
                "isi": "aneh"}])
            cek.append(("CAP3_SANITASI",
                        bool(_l78a) and _l78a[0]["isi"]
                        == "Caption 1 + Nama video + Caption 2"
                        and _l78a[0]["cap1"]
                        == "EP {angka} | Episode {angka}"
                        and _l78a[0]["cap2"] == "#tag"
                        and bool(_l78b) and _l78b[0]["isi"]
                        == "Caption dasar + nama video"))
            # v7.8.1: fallback antrean kartu bila daftar videos kosong
            class _MesinKartu78(_Mesin78):
                video_terpilih = ["putri kerajaan (3).mp4"]

            m80 = _MesinKartu78()
            studio_jalankan_langkah(m80, dict(l78), 0, [], "", 1, "")
            cek.append(("CAP3_FALLBACK_KARTU",
                        "EP 3 | Episode 3 - putri kerajaan "
                        "#alamgaib #snackfamily #Drama" in m80.gabung()
                        and "TIDAK ADA" not in m80.gabung()))
            # kartu tab pasangan lewat shell (_video_terpakai)
            class _Cut78(object):
                def _video_terpakai(self):
                    return ["film 12.mkv"]
            class _Shell78(object):
                tab_cut = _Cut78()
            class _MesinShell78(_Mesin78):
                shell = _Shell78()

            m81 = _MesinShell78()
            studio_jalankan_langkah(m81, dict(l78), 0, [], "", 1, "")
            cek.append(("CAP3_FALLBACK_PASANGAN",
                        "EP 12 | Episode 12 - film "
                        "#alamgaib #snackfamily #Drama"
                        in m81.gabung()))
            # semua kosong -> tetap ketik CAPTION 1+2 + PERINGATAN jelas
            m82 = _Mesin78()
            studio_jalankan_langkah(m82, dict(l78), 0, [], "", 1, "")
            cek.append(("CAP3_WARNING",
                        "EP | Episode #alamgaib #snackfamily #Drama"
                        in m82.gabung()
                        and "PILIH VIDEO" in m82.gabung()))
            # v7.9: TANGKAP DARI DIALOG SITUS - urai isi kotak
            # 'File name' dialog jadi daftar nama video
            cek.append(("DIALOG_URAI_KUTIP",
                        urai_nama_dialog('"a (1).mp4" "b (12).mp4"')
                        == ["a (1).mp4", "b (12).mp4"]
                        and angka_akhir_video("b (12).mp4") == "12"
                        and nama_tanpa_angka_akhir("b (12).mp4") == "b"))
            cek.append(("DIALOG_URAI_TITIK_KOMA",
                        urai_nama_dialog("C:\\vid\\putri kerajaan "
                                         "(3).mp4; film 12.mkv")
                        == ["putri kerajaan (3).mp4", "film 12.mkv"]))
            cek.append(("DIALOG_URAI_TAK_WAJAR",
                        urai_nama_dialog("") == []
                        and urai_nama_dialog("*.mp4") == []
                        and urai_nama_dialog("putri.mp4")
                        == ["putri.mp4"]
                        and baca_teks_kotak_dialog() == ""))
            # v8.0: KLIK + OCR - deteksi warna & pita baris terselek
            cek.append(("KLIKOCR_WARNA",
                        kunci_warna_terselek(0, 120, 215)
                        and kunci_warna_terselek(0, 103, 192)
                        and not kunci_warna_terselek(255, 255, 255)
                        and not kunci_warna_terselek(204, 232, 255)
                        and not kunci_warna_terselek(40, 40, 40)))
            im_uji = Image.new("RGB", (240, 120), (255, 255, 255))
            pxu = im_uji.load()
            for yy in range(15, 34):
                for xx in range(8, 232):
                    pxu[xx, yy] = (0, 120, 215)
            for yy in range(60, 79):
                for xx in range(8, 232):
                    pxu[xx, yy] = (0, 103, 192)
            band_uji = _band_terselek(im_uji.load(), 240, 120)
            cek.append(("KLIKOCR_BAND",
                        len(band_uji) == 2
                        and band_uji[0][0] < band_uji[1][0]
                        and band_uji[0][1] - band_uji[0][0] >= 9
                        and band_uji[1][1] - band_uji[1][0] >= 9))
            cek.append(("KLIKOCR_AMAN",
                        pilih_nama_dari_teks_ocr(
                            "daftar video ku (1).mp4 12/21/2026 8:00 PM")
                        == "(1).mp4"
                        and tangkap_baris_terselek(im_uji) == []
                        and ocr_baris_terselek_dialog() == []
                        and baca_teks_kotak_dialog() == ""
                        and isinstance(diag_klik_ocr(), str)))
            # v8.2: dark mode - pita ABU di latar gelap terdeteksi
            im_gelap = Image.new("RGB", (240, 120), (43, 43, 43))
            pxg = im_gelap.load()
            for yy in range(15, 34):
                for xx in range(8, 232):
                    pxg[xx, yy] = (77, 77, 77)
            for yy in range(60, 79):
                for xx in range(8, 232):
                    pxg[xx, yy] = (77, 77, 77)
            band_gelap = _band_terselek(im_gelap.load(), 240, 120)
            cek.append(("KLIKOCR_BAND_GELAP",
                        len(band_gelap) == 2
                        and band_gelap[0][0] < band_gelap[1][0]))
            # v8.2: DUA sel satu pita (List dua kolom) -> urut x
            im_sel = Image.new("RGB", (240, 60), (255, 255, 255))
            pxs = im_sel.load()
            for yy in range(15, 34):
                for xx in range(10, 111):
                    pxs[xx, yy] = (0, 120, 215)
                for xx in range(130, 231):
                    pxs[xx, yy] = (0, 120, 215)
            sel_uji = _sel_terselek(im_sel.load(), 240, 60)
            cek.append(("KLIKOCR_SEL",
                        len(sel_uji) == 2
                        and sel_uji[0][0] == 10
                        and sel_uji[0][2] == 110
                        and sel_uji[1][0] == 130))
            # v8.2: nama TANPA ekstensi (Details, ekstensi disembunyi)
            cek.append(("KLIKOCR_NAMA",
                        bersihkan_nama_ocr(
                            "testes (1) 12/21/2026 8:00 PM")
                        == "testes (1)"
                        and bersihkan_nama_ocr("testes (22)")
                        == "testes (22)"
                        and bersihkan_nama_ocr("ku (2).mp4")
                        == "(2).mp4"))
            # v8.3: langkah PILIH+OCR VIDEO DIALOG di STUDIO MAKRO
            class MesinUjiV83:
                stop_event = threading.Event()

                def _set_status(self, *_a, **_k):
                    pass

                def _sleep(self, *_a, **_k):
                    pass
            m_uji = MesinUjiV83()
            antrean_uji = []
            # v8.3.2: urai clipboard + idx putaran + lepas nama
            cek.append(("PILIHOCR_CLIPBOARD",
                        urai_nama_dialog("a.mp4; b.mp4")
                        == ["a.mp4", "b.mp4"]
                        and urai_nama_dialog("a.mp4\nb.mp4")
                        == ["a.mp4", "b.mp4"]
                        and urai_nama_dialog('"x/y (1).mp4"')
                        == ["y (1).mp4"]))
            cek.append(("PILIHOCR_IDX_PUTARAN",
                        idx_langkah_studio([], 1) == 0
                        and idx_langkah_studio([], 3) == 2
                        and idx_langkah_studio([{"idx": 4}], 1) == 4))

            class MesinLepas:
                def __init__(self):
                    self.video_terpilih = ["testes.mp4",
                                           "testes (1).mp4",
                                           "testes (2).mp4"]
                    self.segar = 0

                def _refresh_video_list(self):
                    self.segar += 1

            m_lepas = MesinLepas()
            studio_lepas_nama_terpakai(m_lepas, "testes (1)")
            cek.append(("PILIHOCR_LEPAS_NAMA",
                        m_lepas.video_terpilih
                        == ["testes.mp4", "testes (2).mp4"]
                        and m_lepas.segar == 1))
            # v8.3.3: per item 3 cara - clipboard kosong ->
            # kotak nama -> OCR baris terselek
            globals()["baca_teks_kotak_dialog"] = lambda: ""
            globals()["ocr_baris_terselek_dialog"] = (
                lambda: ["fallback.mp4"])
            class MesinBaca:
                pass            # helper hanya butuh .kb (try/except)

            m_fb = MesinBaca()
            nama_fb, cara_fb = baca_satu_nama_terselek(m_fb)
            globals()["ocr_baris_terselek_dialog"] = lambda: []
            m_fb2 = MesinBaca()
            nama_fb2, cara_fb2 = baca_satu_nama_terselek(m_fb2)
            cek.append(("PILIHOCR_FALLBACK",
                        nama_fb == ["fallback.mp4"]
                        and cara_fb == "ocr-sel"
                        and nama_fb2 == []
                        and cara_fb2 == "gagal"))
            # v8.3.4: diff blok - nama baru bebas ekstensi
            cek.append(("PILIHOCR_TUMBUH",
                        nama_baru_dari_blok(
                            ["testes.mp4", "testes (1)"], {"testes"})
                        == ["testes (1)"]
                        and nama_baru_dari_blok([], set()) == []
                        and kunci_nama('"C:/x/Testes (2).MP4"')
                        == "testes (2)"))
            # v8.3.5: nama berikutnya yang belum dipakai +
            # reset saat batch baru (semua sudah terpakai)
            class MesinPakai:
                pass

            m_p = MesinPakai()
            d_p = ["testes (3)", "testes (4)", "testes (5)"]
            n_p1, _ = pilih_nama_video_berikutnya(m_p, d_p)
            n_p2, _ = pilih_nama_video_berikutnya(m_p, d_p)
            n_p3, _ = pilih_nama_video_berikutnya(m_p, d_p)
            # PILIH+OCR mengisi ulang box dgn daftar yang sama...
            n_p4, r_p = pilih_nama_video_berikutnya(m_p, d_p)
            cek.append(("PILIHOCR_NEXT_NAMA",
                        n_p1 == "testes (3)" and n_p2 == "testes (4)"
                        and n_p3 == "testes (5)" and n_p4 == "testes (3)"
                        and r_p is True))
            # v8.3.6: ingatan cara baca - cara sukses dicoba
            # duluan run berikutnya; gagal -> ingatan dihapus
            globals()["kosongkan_clipboard"] = lambda: None
            globals()["baca_clipboard_teks"] = lambda: "C:/x/a.mp4"
            globals()["baca_teks_kotak_dialog"] = lambda: ""
            globals()["ocr_baris_terselek_dialog"] = lambda: ["ocr.mp4"]
            m_mb = MesinBaca()
            n_mb1, c_mb1 = baca_satu_nama_terselek(m_mb)
            globals()["baca_clipboard_teks"] = lambda: None
            globals()["ocr_baris_terselek_dialog"] = lambda: []
            n_mb2, c_mb2 = baca_satu_nama_terselek(m_mb)
            m_baru = MesinBaca()
            cek.append(("PILIHOCR_CEPAT",
                        n_mb1 == ["a.mp4"] and c_mb1 == "clipboard"
                        and n_mb2 == [] and c_mb2 == "gagal"
                        and getattr(m_mb, "cara_baca_dialog", "isi")
                        is None
                        and getattr(m_baru, "cara_baca_dialog", "isi")
                        == "isi"))
            # v8.3.7: blok penuh dulu, OCR SEKALI; jumlah tak
            # pas -> None (fallback); jml 1 -> None langsung
            class KbP:
                def __enter__(self):
                    return self

                def __exit__(self, *a):
                    return False

            class KbCepat:
                def pressed(self, k):
                    return KbP()

                def press(self, k):
                    pass

                def release(self, k):
                    pass

            class MesinCepat:
                def __init__(self):
                    import threading
                    self.stop_event = threading.Event()
                    self.kb = KbCepat()

            hitung_sk = [0]
            isi_stub = ["a (1)", "a (2)", "a (3)"]

            def ocr_blok_stub():
                hitung_sk[0] += 1
                return list(isi_stub)

            globals()["ocr_baris_terselek_dialog"] = ocr_blok_stub
            m_sk = MesinCepat()
            has_sk = tumbuh_dan_baca_blok(m_sk, None, 3, 0.5)
            has_kurang = tumbuh_dan_baca_blok(m_sk, None, 4, 0.5)
            isi_stub[:] = []
            jml_kosong = tumbuh_dan_baca_blok(m_sk, None, 5, 0.5)
            cek.append(("PILIHOCR_SEKALI",
                        has_sk == (["a (1)", "a (2)", "a (3)"], True)
                        and has_kurang
                        == (["a (1)", "a (2)", "a (3)"], False)
                        and jml_kosong is None
                        and hitung_sk[0] == 7
                        and tumbuh_dan_baca_blok(m_sk, None, 1,
                                                  0.5) is None
                        and hitung_sk[0] == 7))
            # v8.3.9: kolom JEDA besar (60) TIDAK memperlambat -
            # tekanan dibatasi 0.5 dtk (dulu 60*0.3=18 dtk/tekanan!)
            isi_stub[:] = ["b (1)", "b (2)", "b (3)"]
            _t0 = time.time()
            tumbuh_dan_baca_blok(m_sk, None, 3, 60.0)
            _dur_sk = time.time() - _t0
            cek.append(("PILIHOCR_JEDA", _dur_sk < 4.0 and _dur_sk > 0.5))
            # v8.4.0: capture+gulir merge + buang baris kacau
            # ('() ejunp japow' / '(61) e!unp apow' - laporan user)
            urut_cap = [["model (7)", "model (8)"], ["model (6)"]]
            hit_cap = [0]

            def cap_stub():
                hit_cap[0] += 1
                return list(urut_cap[min(hit_cap[0] - 1,
                                         len(urut_cap) - 1)])

            globals()["ocr_baris_terselek_dialog"] = cap_stub
            b_cap = baca_blok_dengan_gulir(MesinCepat(), None, 3, 0.1)
            globals()["ocr_baris_terselek_dialog"] = lambda: [
                "() ejunp japow", "model (9)", "(61) e!unp apow"]
            b_bersih = baca_blok_dengan_gulir(MesinCepat(), None, 1,
                                              0.1)
            cek.append(("BLOK_GULIR",
                        b_cap == (["model (6)", "model (7)",
                                   "model (8)"], True)
                        and b_bersih == (["model (9)"], True)))
            # v8.4.1: artefak ASLI laporan user (baris 15 gabung,
            # 'S dunia( (20)' terpotong, '( (6)' kurung ganda,
            # potongan truncat) -> semuanya dibuang/dipecah benar
            globals()["ocr_baris_terselek_dialog"] = lambda: [
                "model BAGUS dunia (15)  model BAGUS dunia a (",
                "S dunia( (20)", "model BAGUS dunia ( (6)",
                "model BAGUS dunia (20)", "model BAGUS duni"]
            b_art = baca_blok_dengan_gulir(MesinCepat(), None, 2,
                                           0.1)
            cek.append(("BLOK_BERSIH2",
                        b_art == (["model BAGUS dunia (15)",
                                   "model BAGUS dunia (20)"],
                                  True)))
            # v8.4.2: sumber pertama = kotak File name (teks PERSIS
            # "a.mp4" "b.mp4" urut pilihan, TANPA OCR - OCR tidak
            # boleh dipanggil bila kotak terbaca)
            globals()["baca_teks_kotak_dialog"] = lambda: (
                '"C:/v/ZZZ a (15).mp4" "C:/v/ZZZ a (16).mp4"')
            hit_kotak = [0]

            def kos_stub():
                hit_kotak[0] += 1
                return []

            globals()["ocr_baris_terselek_dialog"] = kos_stub
            b_kotak = baca_blok_dengan_gulir(MesinCepat(), None, 2,
                                             0.1)
            cek.append(("BLOK_KOTAK",
                        b_kotak == (["ZZZ a (15)", "ZZZ a (16)"],
                                    True)
                        and hit_kotak[0] == 0))
            # v8.4.3: kotak urut fokus-dulu -> urutkan dgn angka
            # akhir ((20) kembali ke bawah - laporan user); nama
            # tanpa angka tetap apa adanya
            globals()["baca_teks_kotak_dialog"] = lambda: (
                '"C:/v/ZZZ (20).mp4" "C:/v/ZZZ (1).mp4" '
                '"C:/v/ZZZ (2).mp4"')
            b_urut = baca_blok_dengan_gulir(MesinCepat(), None, 3,
                                            0.1)
            globals()["baca_teks_kotak_dialog"] = lambda: (
                '"C:/v/alpha.mp4" "C:/v/beta.mp4"')
            b_utuh = baca_blok_dengan_gulir(MesinCepat(), None, 2,
                                            0.1)
            cek.append(("BLOK_URUT",
                        b_urut == (["ZZZ (1)", "ZZZ (2)",
                                    "ZZZ (20)"], True)
                        and b_utuh == (["alpha", "beta"], True)))
            # v8.4.6: urutan alami Explorer utk BEBERAPA kelompok
            # nama (demi 61-63 di atas Gila 1-10 - laporan user)
            globals()["baca_teks_kotak_dialog"] = lambda: (
                '"C:/v/Gila 2.mp4" "C:/v/Gila 10.mp4" '
                '"C:/v/demi 62.mp4" "C:/v/Gila 1.mp4" '
                '"C:/v/demi 61.mp4"')
            b_campur = baca_blok_dengan_gulir(MesinCepat(), None,
                                              5, 0.1)
            cek.append(("BLOK_URUT2",
                        b_campur == (["demi 61", "demi 62",
                                      "Gila 1", "Gila 2",
                                      "Gila 10"], True)))
            # v8.4.4: opsi 'Nama video + Caption 1 + Caption 2'
            # v8.4.5: sesi dialog dibedakan dgn handle jendela
            m_sesi = type("M5", (), {})()
            m_sesi.pilih_ocr_dialog_terakhir = 123
            cek.append(("PILIHOCR_SESI",
                        pilihocr_sesi_sama(m_sesi, None) is False
                        and pilihocr_sesi_sama(m_sesi, 456) is False
                        and pilihocr_sesi_sama(m_sesi, 123) is True))
            cek.append(("CAPTION3_DULU",
                        bangun_caption3("EP {angka} | Episode {angka}",
                                        "#tag", "model dunia", "3",
                                        nama_dulu=True)
                        == "model dunia - EP 3 | Episode 3 #tag"
                        and "Nama video + Caption 1 + Caption 2"
                        in ISI_VIDEO_OPSI
                        and bangun_caption3("EP {angka}", "#tag",
                                            "model", "3")
                        == "EP 3 - model #tag"))
            # v8.3.9: caption sumber terakhir - video_terpilih
            class MesinVT:
                pass
            m_vt = MesinVT()
            m_vt.video_terpilih = ["coba (7)"]
            n_vt, _ = pilih_nama_video_berikutnya(
                m_vt, list(m_vt.video_terpilih))
            cek.append(("CAPTION_VT", n_vt == "coba (7)"))
            cek.append(("STUDIO_PILIHOCR",
                        "PILIHOCR" in JENIS_STUDIO
                        and LABEL_JENIS.get("PILIHOCR")
                        == "PILIH+OCR VIDEO DIALOG"
                        and LABEL_TB.get("PILIHOCR") == "+ PILIH+OCR"
                        and studio_langkah_baru("PILIHOCR", 1)[
                            "jumlah_ocr"] == 0
                        and studio_langkah_baru("PILIHOCR", 1)[
                            "jeda_klik"] == 0.5
                        and studio_bersihkan([
                            {"jenis": "PILIHOCR", "jumlah_ocr": 5,
                             "posisi": [10, 20]}])[0]["jumlah_ocr"] == 5
                        and studio_detail_teks(studio_langkah_baru(
                            "PILIHOCR", 1)).startswith("belum diatur")
                        and tangkap_nama_dialog_terselek()
                        == ([], "bukan-windows")
                        and studio_pilih_ocr_dialog(
                            m_uji, {"jenis": "PILIHOCR"}, antrean_uji,
                            5) is None
                        and antrean_uji == []))
            for tag, ok in cek:
                print(tag, bool(ok))
            print("TEMA_SEMUA_OK",
                  all(ok for _tag, ok in cek))
        root.after(1100, _uji_tema)

        def _ok15():
            print("SELFTEST_TEMA_OK")
            root.destroy()
        root.after(3600, _ok15)
    if "--selftest-putaran" in sys.argv:
        # v6.7: ULANGI SEMUA (PUTARAN) - helper bersih, box di kedua
        # tab, snapshot/profil, dan MESIN: alur penuh diulang dari
        # langkah pertama (simulasi tanpa klik nyata).
        def _uji_putaran():
            cek = []

            def ada_entry(induk, var):
                for c in induk.winfo_children():
                    if isinstance(c, tk.Entry) and \
                            str(c.cget("textvariable")) == str(var):
                        return True
                    if ada_entry(c, var):
                        return True
                return False

            # 1) helper murni
            cek.append(("PUTARAN_HELPER_ANGKA",
                        putaran_bersih("3") == 3))
            cek.append(("PUTARAN_HELPER_KOSONG",
                        putaran_bersih("", 1) == 1))
            cek.append(("PUTARAN_HELPER_NOL",
                        putaran_bersih("0") == 1))
            cek.append(("PUTARAN_HELPER_MIN",
                        putaran_bersih("-5") == 1))
            cek.append(("PUTARAN_HELPER_RUSAK",
                        putaran_bersih("bukan angka", 1) == 1))
            cek.append(("PUTARAN_HELPER_MAKS",
                        putaran_bersih("1000") == 999))
            cek.append(("PUTARAN_HELPER_KOMA",
                        putaran_bersih("2,7") == 2))
            # 2) box ada di kedua tab
            cek.append(("PUTARAN_VAR_CUT",
                        "putaran" in app.tab_cut.vars))
            cek.append(("PUTARAN_VAR_STUDIO",
                        "putaran" in app.tab_studio.vars))
            cek.append(("PUTARAN_BOX_CUT",
                        ada_entry(app.tab_cut.kartu_waktu,
                                  app.tab_cut.vars["putaran"])))
            cek.append(("PUTARAN_BOX_STUDIO",
                        ada_entry(app.tab_studio.kartu_mundur,
                                  app.tab_studio.vars["putaran"])))
            # 3) snapshot & profil CutMotions
            cek.append(("PUTARAN_SNAP_CUT",
                        "putaran" in app.tab_cut._snapshot()))
            app.tab_cut.vars["putaran"].set("4")
            d4 = app.tab_cut._kumpulkan_data()
            app.tab_cut.vars["putaran"].set("1")
            app.tab_cut._terapkan_data(d4)
            cek.append(("PUTARAN_PROFIL_CUT",
                        app.tab_cut.vars["putaran"].get() == "4"))
            # 4) muat Studio dengan sanitasi
            st = app.tab_studio
            st._pasang_putaran("7")
            cek.append(("PUTARAN_MUAT_ST1",
                        st.vars["putaran"].get() == "7"))
            st._pasang_putaran("0")
            cek.append(("PUTARAN_MUAT_ST2",
                        st.vars["putaran"].get() == "1"))
            st._pasang_putaran("abc")
            cek.append(("PUTARAN_MUAT_ST3",
                        st.vars["putaran"].get() == "1"))
            # 5) mesin CutMotions: pembungkus putaran memanggil alur
            #    penuh sebanyak N putaran lalu lapor selesai
            class MesinUji(object):
                def __init__(self, gagal_di=0):
                    self.stop_event = threading.Event()
                    self.log = []
                    self.akhir = None
                    self.gagal_di = gagal_di

                def _sleep(self, _s):
                    pass

                def _set_status(self, _m, _w=None):
                    pass

                def _finish(self, m, warn=False):
                    self.akhir = (m, bool(warn))

                def _jalankan_sekali(self, snap, jumlah, mundur,
                                     jeda_dialog, jeda_langkah, tunggu,
                                     ke, total):
                    self.log.append(ke)
                    if ke == self.gagal_di:
                        self._finish("uji dihentikan", warn=True)
                        return None
                    return ("uji selesai {}".format(ke), 2)

            fk = MesinUji()
            CutMotionsTab._worker(fk, {}, 1, 0, 1, 1, 1, 3)
            cek.append(("PUTARAN_MESIN_3X", fk.log == [1, 2, 3]))
            cek.append(("PUTARAN_MESIN_PESAN",
                        fk.akhir is not None and not fk.akhir[1]
                        and "3 putaran penuh" in fk.akhir[0]))
            fk2 = MesinUji(gagal_di=2)
            CutMotionsTab._worker(fk2, {}, 1, 0, 1, 1, 1, 3)
            cek.append(("PUTARAN_MESIN_STOP",
                        fk2.log == [1, 2] and fk2.akhir is not None
                        and fk2.akhir[1]))
            fk3 = MesinUji()
            CutMotionsTab._worker(fk3, {}, 1, 0, 1, 1, 1, 0)
            cek.append(("PUTARAN_MESIN_JEPIT", fk3.log == [1]))
            # 6) mesin Studio: langkah diulang per putaran
            panggil = []

            def palsu_jalankan(mesin, l, idx=0, videos=None,
                               caption="", jumlah=0, tanggal="",
                               tanggal_studio=""):
                panggil.append(str(l.get("nama")))
                return None

            asli_jalankan = globals()["studio_jalankan_langkah"]
            globals()["studio_jalankan_langkah"] = palsu_jalankan

            class MesinStudioUji(object):
                def __init__(self):
                    self.stop_event = threading.Event()
                    self.akhir = None

                def _sleep(self, _s):
                    pass

                def _set_status(self, _m, _w=None):
                    pass

                def _set_progress(self, _m):
                    pass

                def _finish(self, m, warn=False):
                    self.akhir = (m, bool(warn))

            fk4 = MesinStudioUji()
            snap_st = {"mundur": 0, "putaran": 3, "videos": [],
                       "caption": "", "jumlah": 0, "tanggal": "",
                       "tanggal_studio": "",
                       "langkah": [
                           {"uid": "s1", "jenis": "JEDA",
                            "nama": "uji1", "aktif": True,
                            "jeda": "0"},
                           {"uid": "s2", "jenis": "KLIK",
                            "nama": "uji2", "aktif": True,
                            "jeda": "0", "posisi": [1, 1]}]}
            StudioMakroTab._worker(fk4, snap_st)
            globals()["studio_jalankan_langkah"] = asli_jalankan
            cek.append(("PUTARAN_STUDIO_3X", len(panggil) == 6))
            cek.append(("PUTARAN_STUDIO_AKHIR",
                        fk4.akhir is not None and not fk4.akhir[1]
                        and "x 3 putaran" in fk4.akhir[0]))
            # 7) kembalikan nilai bawaan + snapshot Studio siap putaran
            st._pasang_putaran("1")
            cek.append(("PUTARAN_SNAP_STUDIO",
                        st.vars["putaran"].get() == "1"))
            for tag, ok in cek:
                print(tag, bool(ok))
            print("PUTARAN_SEMUA_OK", all(ok for _t, ok in cek))
        root.after(1100, _uji_putaran)

        def _ok16():
            print("SELFTEST_PUTARAN_OK")
            root.destroy()
        root.after(4200, _ok16)

    if "--selftest-tunggu" in sys.argv:
        # v6.8: opsi SAAT TIDAK KETEMU "Tunggu sampai ketemu" -
        # mesin mencari TANPA batas waktu sampai gambar ketemu lalu
        # lanjut (simulasi tanpa klik nyata), tetap bisa distop.
        def _uji_tunggu():
            cek = []
            # 1) opsi baru ada di kedua daftar pilihan
            cek.append(("TUNGGU_OPSI_CUT",
                        "Tunggu sampai ketemu" in GAMBAR_GAGAL_OPSI))
            cek.append(("TUNGGU_OPSI_STUDIO",
                        "Tunggu sampai ketemu"
                        in GAMBAR_GAGAL_OPSI_STUDIO))
            # 2) sanitasi makro menyimpan opsi baru apa adanya
            bersih = studio_bersihkan([{
                "jenis": "GAMBAR", "uid": "s1",
                "gambar": {"path": "x.png",
                           "gagal": "Tunggu sampai ketemu"}}])
            cek.append(("TUNGGU_SANITASI",
                        bool(bersih) and bersih[0]["gambar"]["gagal"]
                        == "Tunggu sampai ketemu"))
            # file gambar dummy (hanya perlu ADA, isinya tak dibaca)
            fd_, pth = tempfile.mkstemp(suffix=".png")
            os.close(fd_)
            asli_area = globals()["cari_di_layar_area"]
            asli_layar = globals()["cari_di_layar"]
            asli_klik = globals()["studio_klik_titik"]
            asli_cv = globals()["CV_OK"]
            klik_log = []
            globals()["CV_OK"] = True
            globals()["studio_klik_titik"] = (
                lambda m, t: klik_log.append(tuple(t)))

            class MesinUji(object):
                def __init__(self):
                    self.stop_event = threading.Event()
                    self.akhir = None

                def _sleep(self, _s):
                    pass

                def _set_status(self, _m, _w=None):
                    pass

                def _finish(self, m, warn=False):
                    self.akhir = (m, bool(warn))

            try:
                # 3) STUDIO: mode tunggu -> dicari terus sampai ketemu
                #    lalu DIKLIK dan alur lanjut
                panggil = []

                def palsu_area(path, area, mirip):
                    panggil.append(1)
                    if len(panggil) < 3:
                        return None, "belum ada"
                    return (123, 456, 0.92), ""

                globals()["cari_di_layar_area"] = palsu_area
                mu = MesinUji()
                l_uji = {"jenis": "GAMBAR", "nama": "uji",
                         "label": "uji",
                         "gambar": {"path": pth,
                                    "aksi": "Klik di gambar",
                                    "gagal": "Tunggu sampai ketemu",
                                    "mirip": "0.8", "fokus": None}}
                hasil_s = studio_gambar_cari(mu, l_uji)
                cek.append(("TUNGGU_STUDIO_KETEMU",
                            hasil_s is None and len(panggil) == 3
                            and klik_log == [(123, 456)]))
                # 4) STUDIO: mode tunggu + STOP user -> keluar "stop"
                panggil2 = []

                def palsu_area_stop(path, area, mirip):
                    panggil2.append(1)
                    if len(panggil2) >= 2:
                        mu2.stop_event.set()
                    return None, "belum ada"

                globals()["cari_di_layar_area"] = palsu_area_stop
                mu2 = MesinUji()
                hasil_s2 = studio_gambar_cari(mu2, l_uji)
                cek.append(("TUNGGU_STUDIO_STOP",
                            hasil_s2 == "stop" and len(panggil2) == 2
                            and mu2.akhir is not None and mu2.akhir[1]))
                # 5) CUTMOTIONS: mode tunggu -> ketemu lalu klik
                panggil3 = []

                def palsu_layar(path, cx, cy, radius, mirip):
                    panggil3.append(1)
                    if len(panggil3) < 2:
                        return None, "belum ada"
                    return (321, 654, 0.9), ""

                globals()["cari_di_layar"] = palsu_layar
                fk = MesinUji()
                snap = {"radius": 300, "kemiripan": 0.8}
                cfg = {"aktif": True, "path": pth,
                       "gagal": "Tunggu sampai ketemu",
                       "radius": "", "mirip": "",
                       "aksi": "Klik di gambar"}
                aksi_c, nilai_c = CutMotionsTab._cari_gambar_langkah(
                    fk, snap, cfg, [100, 100], 0.5, nama="uji")
                cek.append(("TUNGGU_CUT_KETEMU",
                            aksi_c == "klik" and nilai_c == (321, 654)
                            and len(panggil3) == 2))
                # 6) CUTMOTIONS: mode tunggu + STOP user -> ("stop",...)
                panggil4 = []

                def palsu_layar_stop(path, cx, cy, radius, mirip):
                    panggil4.append(1)
                    if len(panggil4) >= 2:
                        fk2.stop_event.set()
                    return None, "belum ada"

                globals()["cari_di_layar"] = palsu_layar_stop
                fk2 = MesinUji()
                aksi_d, _pesan_d = CutMotionsTab._cari_gambar_langkah(
                    fk2, snap, cfg, [100, 100], 0.5, nama="uji")
                cek.append(("TUNGGU_CUT_STOP",
                            aksi_d == "stop" and len(panggil4) == 2))
                # 7) REGRESI: mode lama (Lewati langkah) tetap 3x
                #    percobaan lalu langkah dilewati
                panggil5 = []

                def palsu_layar_gagal(path, cx, cy, radius, mirip):
                    panggil5.append(1)
                    return None, "tidak ada"

                globals()["cari_di_layar"] = palsu_layar_gagal
                fk3 = MesinUji()
                cfg_lama = dict(cfg)
                cfg_lama["gagal"] = "Lewati langkah"
                aksi_e, _x = CutMotionsTab._cari_gambar_langkah(
                    fk3, snap, cfg_lama, [100, 100], 0.5, nama="uji")
                cek.append(("TUNGGU_REGRESI_3X",
                            aksi_e == "skip" and len(panggil5) == 3))
            finally:
                globals()["cari_di_layar_area"] = asli_area
                globals()["cari_di_layar"] = asli_layar
                globals()["studio_klik_titik"] = asli_klik
                globals()["CV_OK"] = asli_cv
                try:
                    os.remove(pth)
                except OSError:
                    pass
            for tag, ok in cek:
                print(tag, bool(ok))
            print("TUNGGU_SEMUA_OK", all(ok for _t, ok in cek))
        root.after(1100, _uji_tunggu)

        def _ok17():
            print("SELFTEST_TUNGGU_OK")
            root.destroy()
        root.after(4200, _ok17)
    if "--selftest-gulir" in sys.argv:
        # v6.9: tombol GULIR CEPAT (klik & tahan) + lompat LANGKAH
        # 1/TERAKHIR di bawah tabel - terpasang di dua tab, tahan =
        # menggulir sendiri (makin cepat), lepas = berhenti, dan
        # tombol keyboard Home/End ikut lompat.
        def _uji_gulir():
            cek = []
            cut = app.tab_cut
            st = app.tab_studio
            # tabel yang diuji ada di halaman CutMotions - tampilkan
            # dulu (event_generate tidak terkirim ke widget yang
            # tidak ter-map/pack_forget)
            app._pilih_halaman(1)
            root.update()
            tmb_c = getattr(cut.strip_gulir, "_gulir_tombol", None)
            tmb_s = getattr(st.strip_gulir, "_gulir_tombol", None)
            # 1) strip terpasang di kedua tab (4 tombol + state)
            cek.append(("GULIR_STRIP_CUT",
                        tmb_c is not None and len(tmb_c) == 5))
            cek.append(("GULIR_STRIP_STUDIO",
                        tmb_s is not None and len(tmb_s) == 5))
            if not tmb_c:
                for tag, ok in cek:
                    print(tag, bool(ok))
                print("GULIR_SEMUA_OK", False)
                return
            baris_pertama = cut.tree.get_children()[0]
            # 2) isi 60 baris sementara -> tabel bisa digulir
            dummy = []
            for i in range(60):
                iid = "__uji_gulir_{}".format(i)
                cut.tree.insert("", "end", iid=iid,
                                values=(str(i + 14), "UJI {}".format(i),
                                        "", "", ""))
                dummy.append(iid)
            # 3) tombol KE LANGKAH 1 -> baris PERTAMA (asli) terlihat
            #    dan terpilih
            cut.tree.see(dummy[-1])
            cut.tree.update()
            tmb_c["lompat1"].invoke()
            cut.tree.update()
            cek.append(("GULIR_LOMPAT_1",
                        cut.tree.focus() == baris_pertama
                        and baris_pertama in cut.tree.selection()
                        and cut.tree.bbox(baris_pertama) != ""))
            # 4) tombol KE LANGKAH TERAKHIR
            tmb_c["lompatakhir"].invoke()
            cut.tree.update()
            cek.append(("GULIR_LOMPAT_AKHIR",
                        cut.tree.focus() == dummy[-1]
                        and cut.tree.bbox(dummy[-1]) != ""))
            # 5) klik & TAHAN tombol BAWAH -> menggulir sendiri
            cut.tree.see(dummy[0])
            cut.tree.update()
            y0 = cut.tree.yview()[0]
            tmb_c["bawah"].event_generate("<ButtonPress-1>")
            cut.tree.update()

            def _cek_tahan():
                cut.tree.update()
                y1 = cut.tree.yview()[0]
                cek.append(("GULIR_TAHAN_GULIR", y1 > y0))
                tmb_c["bawah"].event_generate("<ButtonRelease-1>")
                cut.tree.update()
                y2 = cut.tree.yview()[0]

                def _cek_stop():
                    cut.tree.update()
                    y3 = cut.tree.yview()[0]
                    cek.append(("GULIR_TAHAN_BERHENTI",
                                abs(y3 - y2) < 1e-9
                                and tmb_c["state"]["id"] is None))
                    # 6) tombol keyboard Home/End lompat juga
                    cut.tree.focus_set()
                    cut.tree.event_generate("<Home>")
                    cut.tree.update()
                    cek.append(("GULIR_HOME",
                                cut.tree.focus() == baris_pertama))
                    cut.tree.event_generate("<End>")
                    cut.tree.update()
                    cek.append(("GULIR_END",
                                cut.tree.focus() == dummy[-1]))
                    for iid in dummy:
                        cut.tree.delete(iid)
                    for tag, ok in cek:
                        print(tag, bool(ok))
                    print("GULIR_SEMUA_OK",
                          all(ok for _t, ok in cek))
                root.after(450, _cek_stop)
            root.after(600, _cek_tahan)
        root.after(900, _uji_gulir)

        def _ok18():
            print("SELFTEST_GULIR_OK")
            root.destroy()
        root.after(6000, _ok18)

    if "--selftest-panel" in sys.argv:
        # v7.0: panel PROPERTI LANGKAH bisa digulir - scrollbar kecil
        # OTOMATIS muncul saat isi melebihi kartu, menghilang saat
        # isinya muat, roda mouse menggulir, ke_atas() kembali ke
        # atas, dan roda di atas tabel/dropdown tidak ikut dipakai.
        def _uji_panel():
            cek = []
            cut = app.tab_cut
            st = app.tab_studio
            app._pilih_halaman(1)
            root.update()
            # 1) terpasang di kedua tab + prop_body menempel di
            #    badan panel gulir
            def _pasang(tab):
                pp = getattr(tab, "panel_prop", None)
                pb = getattr(tab, "prop_body", None)
                return (pp is not None and isinstance(pp, PanelGulir)
                        and pb is not None and pb.master is pp.badan)
            cek.append(("PANEL_PASANG_CUT", _pasang(cut)))
            cek.append(("PANEL_PASANG_STUDIO", _pasang(st)))
            # kosongkan panel properti dulu supaya kondisi awal
            # pasti "muat" (persis pola render: destroy lalu reset)
            for _w in list(cut.prop_body.winfo_children()):
                _w.destroy()
            cut.panel_prop.mulai_isi()
            root.update()
            cek.append(("PANEL_AWAL_MUAT",
                        cut.panel_prop._vsb_tampil is False))
            # 2) isi sangat tinggi -> scrollbar otomatis MUNCUL
            leb = tk.Frame(cut.prop_body, bg=C_BG, height=900)
            leb.pack(fill="x")
            cut.panel_prop.cvs.update_idletasks()
            root.update()
            cek.append(("PANEL_VSB_MUNCUL",
                        cut.panel_prop._vsb_tampil is True
                        and cut.panel_prop.vsb.winfo_ismapped()))
            # 3) isi dikembalikan kecil -> scrollbar HILANG sendiri
            leb.destroy()
            cut.panel_prop.mulai_isi()
            cut.panel_prop.cvs.update_idletasks()
            root.update()
            cek.append(("PANEL_VSB_HILANG",
                        cut.panel_prop._vsb_tampil is False
                        and not cut.panel_prop.vsb.winfo_ismapped()))
            # 4) roda mouse (event uji) menggulir, ke_atas() reset
            leb2 = tk.Frame(cut.prop_body, bg=C_BG, height=900)
            leb2.pack(fill="x")
            root.update()

            class _Ev:
                widget = None
                num = None
                delta = -120

            cut.panel_prop._gulir(_Ev())
            root.update()
            cek.append(("PANEL_RODA_GULIR",
                        cut.panel_prop.cvs.yview()[0] > 0.0))
            cut.panel_prop.ke_atas()
            root.update()
            cek.append(("PANEL_KE_ATAS",
                        cut.panel_prop.cvs.yview()[0] == 0.0))
            # 5) roda di atas tabel (punya guliran sendiri) tidak
            #    memindahkan panel properti
            class _EvTbl:
                widget = cut.tree
                num = None
                delta = -120

            cut.panel_prop._roda(_EvTbl())
            root.update()
            cek.append(("PANEL_RODA_TABEL_AMAN",
                        cut.panel_prop.cvs.yview()[0] == 0.0))
            # 6) pointer di luar panel -> roda global diabaikan
            cut.panel_prop._roda(_Ev())
            root.update()
            cek.append(("PANEL_RODA_LUAR_AMAN",
                        cut.panel_prop.cvs.yview()[0] == 0.0))
            leb2.destroy()
            root.update()
            for tag, ok in cek:
                print(tag, bool(ok))
            print("PANEL_SEMUA_OK", all(ok for _t, ok in cek))
        root.after(900, _uji_panel)

        def _ok19():
            print("SELFTEST_PANEL_OK")
            root.destroy()
        root.after(4500, _ok19)

    if "--selftest-vsbtb" in sys.argv:
        # v7.1: scrollbar tabel ALUR KERJA MAKRO (tab Studio) gaya
        # obrolan - tersembunyi saat kosong/muat, MUNCUL saat baris
        # melebihi tinggi kartu, bisa menggulir, HILANG saat muat.
        def _uji_vsbtb():
            cek = []
            st = app.tab_studio
            app._pilih_halaman(0)
            root.update()
            vsb = getattr(st, "_vsb_tb", None)
            # 1) kosongkan tabel dulu (Studio memuat template ±10
            #    langkah saat mulai - di jendela uji itu bisa
            #    overflow sehingga scrollbar SEMPAT muncul; itu
            #    perilaku benar gaya obrolan) -> harus TERSEMBUNYI
            for iid in list(st.tree.get_children()):
                st.tree.delete(iid)
            root.update()
            cek.append(("VSBTB_PASANG",
                        vsb is not None
                        and isinstance(vsb, ttk.Scrollbar)
                        and st._vsb_tb_tampil is False
                        and not vsb.winfo_ismapped()))
            # 2) isi 60 baris dummy -> scrollbar otomatis MUNCUL
            for i in range(60):
                st.tree.insert("", "end", values=(
                    i + 1, "UJI GULIR %d" % (i + 1), "-", "0", "-"))
            root.update()
            cek.append(("VSBTB_MUNCUL",
                        st._vsb_tb_tampil is True
                        and vsb.winfo_ismapped()))
            # 3) tarik scrollbar (yview) menggulir daftar
            st.tree.yview_moveto(0.5)
            root.update()
            cek.append(("VSBTB_GULIR", st.tree.yview()[0] > 0.0))
            st.tree.yview_moveto(0.0)
            root.update()
            # 4) daftar dikosongkan -> scrollbar HILANG sendiri
            for iid in st.tree.get_children():
                st.tree.delete(iid)
            root.update()
            cek.append(("VSBTB_HILANG",
                        st._vsb_tb_tampil is False
                        and not vsb.winfo_ismapped()))
            # 5) strip GULIR CEPAT v6.9 tetap menempel di kartu
            cek.append(("VSBTB_STRIP_AMAN",
                        getattr(st, "strip_gulir", None) is not None
                        and st.strip_gulir.winfo_exists()))
            for tag, ok in cek:
                print(tag, bool(ok))
            print("VSBTB_SEMUA_OK", all(ok for _t, ok in cek))
        root.after(900, _uji_vsbtb)

        def _ok20():
            print("SELFTEST_VSBTB_OK")
            root.destroy()
        root.after(4500, _ok20)

    if "--selftest-hsb" in sys.argv:
        # v7.2: scrollbar HORIZONTAL (geser kiri/kanan) di panel
        # PROPERTI (PanelGulir, 2 tab) & tabel langkah (2 tab) -
        # muncul saat isi lebih lebar, hilang saat muat.
        def _uji_hsb():
            cek = []
            cut = app.tab_cut
            st = app.tab_studio
            app._pilih_halaman(1)
            root.update()
            # === A. PANEL PROPERTI (PanelGulir) ===
            pp = cut.panel_prop
            hsb = getattr(pp, "hsb", None)
            # kosongkan isi -> muat -> hsb hilang
            for _w in list(cut.prop_body.winfo_children()):
                _w.destroy()
            pp.mulai_isi()
            pp.cvs.update_idletasks()
            root.update()
            cek.append(("HSB_PANEL_PASANG",
                        hsb is not None
                        and isinstance(hsb, ttk.Scrollbar)
                        and pp._hsb_tampil is False))
            # isi lebar 900px -> hsb MUNCUL
            leb = tk.Frame(cut.prop_body, bg=C_BG, width=900,
                           height=40)
            leb.pack(fill="y")
            pp.cvs.update_idletasks()
            root.update()
            cek.append(("HSB_PANEL_MUNCUL",
                        pp._hsb_tampil is True
                        and hsb.winfo_ismapped()))
            # geser ke kanan lewat scrollbar (xview)
            pp.cvs.xview_moveto(0.5)
            root.update()
            cek.append(("HSB_PANEL_GESER",
                        pp.cvs.xview()[0] > 0.0))
            # ke_atas() kembali ke kiri & atas
            pp.ke_atas()
            root.update()
            cek.append(("HSB_KE_ATAS_KIRI",
                        pp.cvs.xview()[0] == 0.0))
            # Shift + roda mouse = geser horizontal
            class _EvH:
                widget = None
                num = None
                delta = -120
                state = 0x0001
            pp._gulir(_EvH())
            root.update()
            cek.append(("HSB_SHIFT_RODA",
                        pp.cvs.xview()[0] > 0.0))
            pp.ke_atas()
            # isi dikembalikan kecil -> hsb HILANG sendiri
            leb.destroy()
            pp.mulai_isi()
            pp.cvs.update_idletasks()
            root.update()
            cek.append(("HSB_PANEL_HILANG",
                        pp._hsb_tampil is False
                        and not hsb.winfo_ismapped()))
            # === B. TABEL STUDIO ===
            app._pilih_halaman(0)
            root.update()
            # paksa overflow: stretch dimatikan sementara (kolom
            # stretch normalnya menyempit sendiri agar muat)
            st.tree.column("detail", width=1400, stretch=False)
            root.update()
            cek.append(("HSB_TABEL_STUDIO_MUNCUL",
                        st._hsb_tb_tampil is True
                        and st._hsb_tb.winfo_ismapped()))
            st.tree.xview_moveto(0.5)
            root.update()
            cek.append(("HSB_TABEL_STUDIO_GESER",
                        st.tree.xview()[0] > 0.0))
            st.tree.column("detail", width=100, minwidth=20,
                           stretch=True)
            root.update()
            cek.append(("HSB_TABEL_STUDIO_HILANG",
                        st._hsb_tb_tampil is False
                        and not st._hsb_tb.winfo_ismapped()))
            st.tree.column("detail", width=240, minwidth=240,
                           stretch=True)
            # === C. TABEL CUTMOTIONS ===
            app._pilih_halaman(1)
            root.update()
            cut.tree.column("detail", width=1400, stretch=False)
            root.update()
            cek.append(("HSB_TABEL_CUT_MUNCUL",
                        cut._hsb_tb_tampil is True
                        and cut._hsb_tb.winfo_ismapped()))
            cut.tree.xview_moveto(0.5)
            root.update()
            cek.append(("HSB_TABEL_CUT_GESER",
                        cut.tree.xview()[0] > 0.0))
            cut.tree.column("detail", width=100, minwidth=20,
                            stretch=True)
            root.update()
            cek.append(("HSB_TABEL_CUT_HILANG",
                        cut._hsb_tb_tampil is False
                        and not cut._hsb_tb.winfo_ismapped()))
            cut.tree.column("detail", width=240, minwidth=240,
                            stretch=True)
            for tag, ok in cek:
                print(tag, bool(ok))
            print("HSB_SEMUA_OK", all(ok for _t, ok in cek))
        root.after(900, _uji_hsb)

        def _ok21():
            print("SELFTEST_HSB_OK")
            root.destroy()
        root.after(4500, _ok21)
    if "--selftest-klip" in sys.argv:
        # v7.3: URUTAN CAPTION (Video - Caption) + Ctrl+C/V GLOBAL +
        # UNDO/REDO langkah + SIMPAN/SIMPAN SEBAGAI tab aktif.
        # v7.4: + ISI 'Nama video + caption dasar' (judul di depan).
        def _uji_klip():
            cek = []
            cut = app.tab_cut
            st = app.tab_studio
            app._pilih_halaman(1)
            root.update()
            # === A. compose_caption urutan ===
            set_urutan_caption(False)
            cek.append(("KLIP_CAPTION_LAMA",
                        compose_caption("#dangdut", "melati.mp4")
                        == "#dangdut - melati"))
            set_urutan_caption(True)
            cek.append(("KLIP_CAPTION_BARU",
                        compose_caption("#dangdut", "melati.mp4")
                        == "melati - #dangdut"))
            cek.append(("KLIP_CAPTION_TANPA_CAP",
                        compose_caption("", "melati.mp4") == "melati"))
            cek.append(("KLIP_CAPSIONAL_PARAM",
                        compose_caption("#dangdut", "melati.mp4",
                                        video_dulu=False)
                        == "#dangdut - melati"))
            set_urutan_caption(False)
            # === B. kartu CutMotions: var + simpan/muat ===
            cek.append(("KLIP_VAR_CUT",
                        cut.vars["urutan_caption"].get()
                        == CAPTION_URUTAN_OPSI[0]))
            cek.append(("KLIP_KUMPUL_CUT",
                        cut._kumpulkan_data().get("urutan_caption")
                        == CAPTION_URUTAN_OPSI[0]))
            cut._loading = True   # matikan trace sambil uji
            cut._terapkan_data({"urutan_caption": "Video - Caption"})
            cek.append(("KLIP_TERAPKAN_CUT",
                        cut.vars["urutan_caption"].get()
                        == CAPTION_URUTAN_OPSI[1]))
            cut._terapkan_data({"urutan_caption": "aneh"})
            cek.append(("KLIP_TERAPKAN_CUT_BUKAN_OPSI",
                        cut.vars["urutan_caption"].get()
                        == CAPTION_URUTAN_OPSI[1]))
            cut.vars["urutan_caption"].set(CAPTION_URUTAN_OPSI[0])
            cut._loading = False
            # === C. kartu Studio: kartu_data/pasang_kartu ===
            cek.append(("KLIP_KARTU_ST",
                        "urutan_caption" in st._kartu_data()))
            st._pasang_kartu({"urutan_caption": "Video - Caption"})
            cek.append(("KLIP_PASANG_KARTU_ST",
                        st.vars["urutan_caption"].get()
                        == CAPTION_URUTAN_OPSI[1]))
            st._pasang_kartu({"urutan_caption": "aneh"})
            cek.append(("KLIP_PASANG_KARTU_ST_BUKAN_OPSI",
                        st.vars["urutan_caption"].get()
                        == CAPTION_URUTAN_OPSI[1]))
            # === D. pratinjau ikut urutan ===
            st.vars["caption"].set("#dangdut")
            st._update_preview()
            cek.append(("KLIP_PREVIEW_ST_VIDEO_DULU",
                        "melati - #dangdut"
                        in st.lbl_preview.cget("text")))
            st.vars["urutan_caption"].set(CAPTION_URUTAN_OPSI[0])
            cek.append(("KLIP_PREVIEW_ST_CAPTION_DULU",
                        "#dangdut - melati"
                        in st.lbl_preview.cget("text")))
            app._pilih_halaman(1)
            root.update()
            cut.vars["urutan_caption"].set(CAPTION_URUTAN_OPSI[1])
            cut._update_preview()
            cek.append(("KLIP_PREVIEW_CUT_VIDEO_DULU",
                        "melati - #dangdut"
                        in cut.lbl_preview.cget("text")))
            cut.vars["urutan_caption"].set(CAPTION_URUTAN_OPSI[0])
            # === E. _data_sumber membawa video_dulu ===
            app._pilih_halaman(0)
            root.update()
            st.vars["sumber_data"].set("Studio Makro (tab ini)")
            st.vars["urutan_caption"].set(CAPTION_URUTAN_OPSI[1])
            cek.append(("KLIP_SUMBER_VIDEO_DULU",
                        st._data_sumber().get("video_dulu") is True))
            st.vars["urutan_caption"].set(CAPTION_URUTAN_OPSI[0])
            st.vars["sumber_data"].set(SUMBER_DATA_OPSI[0])
            # === F. UNDO/REDO Studio ===
            app._pilih_halaman(0)
            root.update()
            n0 = len(st.langkah)
            st._tambah("KLIK")
            root.update()
            cek.append(("KLIP_UNDO_ST_TAMBAH",
                        len(st.langkah) == n0 + 1))
            st._undo()
            root.update()
            cek.append(("KLIP_UNDO_ST_KEMBALI",
                        len(st.langkah) == n0))
            st._undo_redo()
            root.update()
            cek.append(("KLIP_REDO_ST",
                        len(st.langkah) == n0 + 1))
            st._undo()
            root.update()
            # === G. UNDO/REDO CutMotions ===
            app._pilih_halaman(1)
            root.update()
            e0 = len(cut.langkah_extra)
            cut._tambah_studio("KLIK")
            root.update()
            cek.append(("KLIP_UNDO_CUT_TAMBAH",
                        len(cut.langkah_extra) == e0 + 1))
            cut._undo()
            root.update()
            cek.append(("KLIP_UNDO_CUT_KEMBALI",
                        len(cut.langkah_extra) == e0))
            cut._undo_redo()
            root.update()
            cek.append(("KLIP_REDO_CUT",
                        len(cut.langkah_extra) == e0 + 1))
            cut._undo()
            root.update()
            # === H. dispatcher global: salin/tempel/undo langkah ===
            cut.tree.selection_set("pos_jadwal")
            cut.tree.focus_set()
            root.update()
            cek.append(("KLIP_FIELD_TEKS_TREE",
                        app._field_teks(cut.tree) is False))
            hasil = app._klip_global("c")
            cek.append(("KLIP_GLOBAL_SALIN",
                        hasil == "break" and cut.papan_klip is not None
                        and "banyak" in cut.papan_klip))
            hasil_v = app._klip_global("v")
            root.update()
            cek.append(("KLIP_GLOBAL_TEMPEL",
                        hasil_v == "break"
                        and len(cut.langkah_extra) == e0 + 1))
            app._klip_global("z")
            root.update()
            cek.append(("KLIP_GLOBAL_UNDO",
                        len(cut.langkah_extra) == e0))
            # fokus Entry -> salin teks bawaan (handler tidak break)
            ent = tk.Entry(root)
            ent.insert(0, "uji")
            ent.pack()
            ent.focus_set()
            root.update()
            cek.append(("KLIP_FIELD_TEKS_ENTRY",
                        app._field_teks(ent) is True))
            cek.append(("KLIP_GLOBAL_ENTRY_JURU_KACA",
                        app._klip_global("c", _w=ent) is None))
            ent.destroy()
            root.update()
            # === I. SIMPAN / SIMPAN SEBAGAI tanpa dialog ===
            import tempfile
            f_pro = os.path.join(tempfile.gettempdir(),
                                 "cu73_profil_uji.json")
            f_mak = os.path.join(tempfile.gettempdir(),
                                 "cu73_makro_uji.json")
            for hh in (f_pro, f_mak):
                try:
                    if os.path.exists(hh):
                        os.remove(hh)
                except OSError:
                    pass
            cut.profil_terakhir = f_pro
            cut._simpan_cepat()
            ok_pro = False
            try:
                with open(f_pro, "r", encoding="utf-8") as s:
                    ok_pro = "urutan_caption" in json.load(s)
            except Exception:
                pass
            cek.append(("KLIP_SIMPAN_CUT", ok_pro))
            st.makro_terakhir = f_mak
            st._simpan_cepat()
            ok_mak = False
            try:
                with open(f_mak, "r", encoding="utf-8") as s:
                    isi_mak = json.load(s)
                ok_mak = ("kartu" in isi_mak
                          and "urutan_caption" in isi_mak["kartu"])
            except Exception:
                pass
            cek.append(("KLIP_SIMPAN_ST", ok_mak))
            # === J. v7.4: ISI 'Nama video + caption dasar' ===
            cek.append(("KLIP_ISI74_OPSI",
                        "Nama video + caption dasar" in ISI_VIDEO_OPSI
                        and ISI_VIDEO_OPSI[2]
                        == "Nama video + caption dasar"))

            class _Mesin74(object):
                """Mesin palsu: tangkap pesan status saja."""

                def __init__(self):
                    self.pesan = []

                    class _Ev(object):
                        def is_set(self):
                            return False
                    self.stop_event = _Ev()

                def _sleep(self, _s):
                    pass

                def _set_status(self, msg, _w=None):
                    self.pesan.append(str(msg))

                def gabung(self):
                    return " | ".join(self.pesan)

            set_urutan_caption(False)   # kartu = caption dulu
            m74 = _Mesin74()
            l74 = studio_langkah_baru("VIDEO_CAPTION", "u74")
            l74["posisi"] = None
            l74["isi"] = "Nama video + caption dasar"
            studio_jalankan_langkah(m74, l74, 0, ["melati.mp4"],
                                    "#dangdut", 1, "")
            cek.append(("KLIP_ISI74_VIDEO_DULU",
                        "melati - #dangdut" in m74.gabung()))
            # ikut OCR: nama dibaca layar, tetap video di depan
            asli_ocr74 = globals()["baca_nama_video_layar"]
            globals()["baca_nama_video_layar"] = (
                lambda mesin, l, kandidat=None: ("melati dari layar",
                                                 "ok"))
            try:
                m75 = _Mesin74()
                l75 = dict(l74, sumber_nama="Baca nama di layar (OCR)")
                studio_jalankan_langkah(m75, l75, 0, ["salah.mp4"],
                                        "#dangdut", 1, "")
                cek.append(("KLIP_ISI74_OCR",
                            "melati dari layar - #dangdut"
                            in m75.gabung()))
                # caption kosong -> cukup nama video saja
                m76 = _Mesin74()
                studio_jalankan_langkah(m76, dict(l75), 0,
                                        ["salah.mp4"], "", 1, "")
                cek.append(("KLIP_ISI74_TANPA_CAP",
                            "melati dari layar" in m76.gabung()
                            and " - #" not in m76.gabung()))
            finally:
                globals()["baca_nama_video_layar"] = asli_ocr74
            # sanitasi muat JSON (studio_bersihkan): isi asing
            # ditolak, isi baru v7.4 diterima
            _l74a = studio_bersihkan([{"jenis": "VIDEO_CAPTION",
                                       "uid": "u75",
                                       "isi": "Nama video + caption"
                                              " dasar"}])
            _l74b = studio_bersihkan([{"jenis": "VIDEO_CAPTION",
                                       "uid": "u76", "isi": "aneh"}])
            cek.append(("KLIP_ISI74_SANITASI",
                        bool(_l74a) and _l74a[0]["isi"]
                        == "Nama video + caption dasar"
                        and bool(_l74b) and _l74b[0]["isi"]
                        == "Caption dasar + nama video"))
            for tag, ok in cek:
                print(tag, bool(ok))
            print("KLIP_SEMUA_OK", all(ok for _t, ok in cek))
        root.after(900, _uji_klip)

        def _ok22():
            print("SELFTEST_KLIP_OK")
            root.destroy()
        root.after(6000, _ok22)
    root.mainloop()
    if ("--selftest" in sys.argv) or ("--selftest-prop" in sys.argv) \
            or ("--selftest-studio" in sys.argv) \
            or ("--selftest-rekam" in sys.argv) \
            or ("--selftest-cutstudio" in sys.argv) \
            or ("--selftest-rekam-cut" in sys.argv) \
            or ("--selftest-multi" in sys.argv) \
            or ("--selftest-uid" in sys.argv) \
            or ("--selftest-hapus" in sys.argv) \
            or ("--selftest-ketik" in sys.argv) \
            or ("--selftest-pilih" in sys.argv) \
            or ("--selftest-kartu" in sys.argv) \
            or ("--selftest-ocr" in sys.argv) \
            or ("--selftest-fokus" in sys.argv) \
            or ("--selftest-tema" in sys.argv) \
            or ("--selftest-putaran" in sys.argv) \
            or ("--selftest-tunggu" in sys.argv) \
            or ("--selftest-gulir" in sys.argv) \
            or ("--selftest-panel" in sys.argv) \
            or ("--selftest-vsbtb" in sys.argv) \
            or ("--selftest-hsb" in sys.argv) \
            or ("--selftest-klip" in sys.argv):
        print("SELFTEST_DONE")


if __name__ == "__main__":
    main()
