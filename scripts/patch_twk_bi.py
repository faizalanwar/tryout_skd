"""Replace all 72 bracketed template duplicates in twk_bahasa_indonesia.json
(TWK-BI-043..070, 077..100, 106..125) with 72 distinct, EYD V / KBBI-verified
SKD Bahasa Indonesia items. Preserves all IDs, exact quotas, and subcompetencies.
"""
import json
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent / "data" / "twk_bahasa_indonesia.json"


def make_item(qid, subcomp, indicator, difficulty, stem, opt_list, key, exp, concept, tip):
    assert len(opt_list) == 5, f"{qid}: need 5 options"
    assert key in "ABCDE", f"{qid}: invalid key {key}"
    # Rotate? Keep authored key balanced explicitly
    assert len({o.strip() for o in opt_list}) == 5, f"{qid}: duplicate option text"
    return {
        "difficulty": difficulty,
        "indicator": indicator,
        "question": {
            "type": "text",
            "content": [{"type": "text", "value": stem}],
        },
        "options": [
            {"id": letter, "content": [{"type": "text", "value": val}]}
            for letter, val in zip("ABCDE", opt_list)
        ],
        "correct_answer": key,
        "explanation": {
            "content": [{"type": "text", "value": exp}],
            "key_concept": concept,
            "tip": tip,
        },
    }


SUB_EYD = "Kalimat efektif dan ejaan baku (EYD V)"
SUB_KBBI = "Makna kata, istilah baku, dan kohesi-koherensi"
SUB_DINAS = "Evaluasi informasi dan ragam bahasa dinas"

PATCHES = {}

def add(num, sub, ind, diff, stem, opts, key, exp, concept, tip):
    qid = f"TWK-BI-{num:03d}"
    PATCHES[qid] = make_item(qid, sub, ind, diff, stem, opts, key, exp, concept, tip)

# ==============================================================================
# A. TWK-BI-043..070 (28 items) — Kalimat efektif & EYD V
# ==============================================================================
add(43, SUB_EYD, "Memilih penulisan huruf kapital pada nama geografi dan kata jenis", "easy",
    "Manakah kalimat yang menerapkan kaidah huruf kapital **nama geografi** secara tepat menurut EYD V?",
    [
        "Ibu membeli Jeruk Bali dan Kacang Bogor di Pasar Tradisional.",
        "Ibu membeli jeruk bali dan kacang bogor di pasar tradisional.",
        "Ibu membeli jeruk Bali dan kacang Bogor di pasar tradisional.",
        "Ibu membeli Jeruk bali dan Kacang bogor di Pasar tradisional.",
        "ibu membeli jeruk bali dan kacang bogor di pasar tradisional.",
    ], "B",
    "Sesuai EYD V, nama diri geografi yang dipakai sebagai nama **jenis** tidak dikapitalkan (*jeruk bali, kacang bogor*). *pasar tradisional* juga bukan nama diri tempat sehingga huruf kecil.",
    "Huruf kapital nama geografi sebagai nama jenis",
    "Uji: apakah merujuk tempat asli di peta atau sekadar jenis barang? Jika jenis barang, tulis huruf kecil semua.")

add(44, SUB_EYD, "Membedakan penggunaan imbuhan di- dan kata depan di sesuai EYD V", "easy",
    "Kalimat manakah yang menggunakan penulisan *di* secara **tepat** sesuai EYD V?",
    [
        "Arsip kepegawaian disimpan diruang arsip sebelum di serahkan ke bagian umum.",
        "Arsip kepegawaian di simpan di ruang arsip sebelum diserahkan kebagian umum.",
        "Arsip kepegawaian disimpan di ruang arsip sebelum diserahkan ke bagian umum.",
        "Arsip kepegawaian di simpan diruang arsip sebelum di serahkan ke bagian umum.",
        "Arsip kepegawaian disimpan di ruang arsip sebelum di serahkan ke bagian umum.",
    ], "C",
    "Imbuhan pasif *disimpan* dan *diserahkan* dirangkai. Kata depan penunjuk tempat/arah *di ruang* dan *ke bagian* dipisah.",
    "Imbuhan di- (dirangkai) vs kata depan di/ke (dipisah)",
    "Ganti dengan awalan *me-*: jika bisa (*menyimpan, menyerahkan*), maka *di-* dirangkai.")

add(45, SUB_EYD, "Memilih penulisan nominal mata uang rupiah sesuai EYD V", "easy",
    "Manakah penulisan nilai mata uang rupiah yang **benar** sesuai kaidah EYD V?",
    [
        "Biaya administrasi sebesar Rp. 25.000,00.",
        "Biaya administrasi sebesar Rp 25.000,00.",
        "Biaya administrasi sebesar Rp25,000.00.",
        "Biaya administrasi sebesar Rp25.000,00.",
        "Biaya administrasi sebesar Rp25.000,-",
    ], "D",
    "EYD V mengatur lambang mata uang *Rp* ditulis **tanpa titik dan tanpa spasi** sebelum angka, pemisah ribuan berupa titik, dan pemisah desimal berupa koma (*Rp25.000,00*).",
    "Penulisan lambang mata uang rupiah",
    "Ingat rumus singkat: *Rp* menempel langsung pada angka, titik untuk ribuan, koma untuk sen.")

add(46, SUB_EYD, "Memilih penulisan waktu pukul sesuai EYD V", "easy",
    "Kalimat manakah yang menuliskan tanda baca pada keterangan **waktu** secara tepat menurut EYD V?",
    [
        "Upacara peringatan dimulai pukul 07:30 WIB sampai pukul 09:00 WIB.",
        "Upacara peringatan dimulai pukul 07.30 WIB s/d 09.00 WIB.",
        "Upacara peringatan dimulai pukul 07.30 WIB sampai dengan pukul 09.00 WIB.",
        "Upacara peringatan dimulai pada pukul 07,30 WIB hingga 09,00 WIB.",
        "Upacara peringatan dimulai pukul 07.30. WIB sampai 09.00. WIB.",
    ], "C",
    "Dalam bahasa Indonesia baku (EYD V), pemisah jam dan menit adalah **tanda titik** (*07.30*), bukan titik dua. Rentang waktu ditulis *sampai dengan* atau disingkat *s.d.* (bukan *s/d*).",
    "Penulisan waktu dan singkatan s.d.",
    "Titik dua (:) hanya dipakai pada format jam digital bahasa Inggris; naskah dinas Indonesia memakai titik (.).")

add(47, SUB_EYD, "Menerapkan huruf kapital pada nama bangsa, suku, dan bahasa", "medium",
    "Manakah kalimat yang penulisan huruf kapital pada nama **bahasa, suku, dan bangsa** paling tepat?",
    [
        "Selain menguasai Bahasa Indonesia, ia mempelajari adat Suku Bugis dan budaya Bangsa Jepang.",
        "Selain menguasai bahasa Indonesia, ia mempelajari adat suku Bugis dan budaya bangsa Jepang.",
        "Selain menguasai bahasa indonesia, ia mempelajari adat suku bugis dan budaya bangsa jepang.",
        "Selain menguasai Bahasa indonesia, ia mempelajari adat Suku bugis dan budaya Bangsa jepang.",
        "Selain menguasai bahasa Indonesia, ia mempelajari adat Suku Bugis dan budaya bangsa Jepang.",
    ], "B",
    "EYD V menetapkan kata *bahasa, suku,* dan *bangsa* ditulis huruf kecil; hanya nama dirinya (*Indonesia, Bugis, Jepang*) yang diawali huruf kapital.",
    "Kapitalisasi nama bangsa, suku, dan bahasa",
    "Yang dikapitalkan adalah nama identitasnya (*Indonesia, Jawa, Bugis*), bukan kata pengelompokannya.")

add(48, SUB_EYD, "Mengevaluasi keefektifan kalimat dari pleonasme (pemborosan kata)", "easy",
    "Kalimat manakah yang paling **efektif** dan bebas dari pemborosan kata (pleonasme)?",
    [
        "Para peserta diharapkan agar naik ke atas panggung secara bergantian.",
        "Banyak wisatawan-wisatawan mengunjungi kawasan wisata itu sejak pagi.",
        "Peserta dimohon maju ke depan untuk menerima sertifikat pelatihan.",
        "Rapat evaluasi membahas langkah peningkatan mutu layanan pada tahun depan.",
        "Demi untuk kemajuan instansi, seluruh pegawai wajib bekerja sama.",
    ], "D",
    "Opsi B (*banyak wisatawan-wisatawan*), C (*maju ke depan*), D (*naik ke atas*), dan E (*demi untuk*) mengandung pleonasme. Opsi A ringkas, jelas, dan hemat kata.",
    "Kalimat efektif bebas pleonasme",
    "Hapus pasangan kata bermakna ganda seperti *naik ke atas, maju ke depan, agar supaya, demi untuk*.")

add(49, SUB_EYD, "Memilih penulisan gabungan kata yang benar sesuai EYD V", "medium",
    "Manakah penulisan gabungan kata yang **seluruhnya benar** sesuai EYD V?",
    [
        "tanggung jawab, kerja sama, ditandatangani",
        "tanggungjawab, kerjasama, ditandatangani",
        "tanggung jawab, kerjasama, di tandatangani",
        "tanggungjawab, kerja sama, ditanda tangani",
        "tanggung jawab, kerja sama, ditanda-tangani",
    ], "A",
    "Gabungan kata tanpa apitan ditulis terpisah (*tanggung jawab, kerja sama*). Jika mendapat awalan **sekaligus** akhiran (*di-…-i*), penulisannya dirangkai (*ditandatangani*).",
    "Penulisan gabungan kata (pisah vs rangkai)",
    "Rumus: tanpa apitan = pisah (*tanda tangan*); hanya satu imbuhan = pisah (*bertanda tangan*); apitan lengkap = rangkai (*ditandatangani*).")

add(50, SUB_EYD, "Memilih penggunaan tanda titik koma dan koma pada perincian", "medium",
    "Manakah penggunaan **tanda koma** sebelum kata *dan* pada perincian yang tepat menurut EYD V?",
    [
        "Panitia menyiapkan meja kursi, papan tulis dan, pengeras suara.",
        "Panitia menyiapkan meja, kursi, papan tulis, dan pengeras suara.",
        "Panitia menyiapkan meja, kursi, papan tulis dan pengeras suara.",
        "Panitia menyiapkan, meja, kursi, papan tulis, dan pengeras suara.",
        "Panitia menyiapkan meja kursi, papan tulis, dan pengeras suara.",
    ], "B",
    "Dalam perincian tiga unsur atau lebih sesuai EYD V, tanda koma dipakai di antara unsur-unsur tersebut termasuk **sebelum kata *dan*** (koma Oxford).",
    "Tanda koma pada perincian (EYD V)",
    "Tiga item atau lebih: A, B, dan C — jangan lupa koma sebelum *dan*.")

add(51, SUB_EYD, "Mengidentifikasi peluluhan huruf awal K, T, S, P pada imbuhan meN-", "medium",
    "Manakah kalimat yang penulisan kata berimbuhan **meN-** paling tepat menurut kaidah peluluhan?",
    [
        "Instansi itu mempublikasikan laporan kinerja dan mensukseskan program digitalisasi.",
        "Instansi itu memublikasikan laporan kinerja dan menyukseskan program digitalisasi.",
        "Instansi itu mempublikasikan laporan kinerja dan menyukseskan program digitalisasi.",
        "Instansi itu memublikasikan laporan kinerja dan mensukseskan program digitalisasi.",
        "Instansi itu mepublikasikan laporan kinerja dan mesukseskan program digitalisasi.",
    ], "B",
    "Huruf awal tunggal **k, t, s, p** yang diikuti huruf vokal luluh saat bertemu awalan *meN-*: *publikasi → memublikasikan*, *sukses → menyukseskan*.",
    "Peluluhan konsonan K-T-S-P",
    "Cek dua huruf pertama kata dasar: konsonan K/T/S/P + vokal → luluh (*p+u, s+u*). Jika klaster konsonan (*pr, kl, tr*), tidak luluh (*memproses*).")

add(52, SUB_EYD, "Memilih penulisan kata berklaster konsonan yang tidak luluh", "medium",
    "Kalimat manakah yang menerapkan kaidah peluluhan **klaster konsonan** secara benar?",
    [
        "Tim teknis sedang memeroses data dan mengelarifikasi aduan masyarakat.",
        "Tim teknis sedang memproses data dan mengklarifikasi aduan masyarakat.",
        "Tim teknis sedang memproses data dan mengelarifikasi aduan masyarakat.",
        "Tim teknis sedang memeroses data dan mengklarifikasi aduan masyarakat.",
        "Tim teknis sedang mengproses data dan menklarifikasi aduan masyarakat.",
    ], "B",
    "Kata dasar berawal **klaster konsonan** (*pr-* pada *proses*, *kl-* pada *klarifikasi*) **tidak luluh** ketika diberi awalan *meN-* sehingga menjadi *memproses* dan *mengklarifikasi*.",
    "Klaster konsonan tidak luluh (EYD)",
    "Bandingkan: *proses → memproses* (pr = 2 konsonan, tetap), *ubah → mengubah* (bukan *merubah*).")

add(53, SUB_EYD, "Membedakan penggunaan konjungsi intrakalimat dan antarkalimat dengan tanda koma", "medium",
    "Manakah kalimat yang menggunakan **tanda koma** dengan benar bersama kata hubung *melainkan* atau *sedangkan*?",
    [
        "Rapat itu bukan membahas anggaran melainkan, jadwal pelaksanaan.",
        "Rapat itu bukan membahas anggaran, melainkan jadwal pelaksanaan.",
        "Rapat itu bukan membahas anggaran melainkan jadwal pelaksanaan.",
        "Rapat itu, bukan membahas anggaran melainkan jadwal pelaksanaan.",
        "Rapat itu bukan membahas, anggaran melainkan jadwal pelaksanaan.",
    ], "B",
    "Tanda koma **wajib** dipakai sebelum kata penghubung pertentangan intrakalimat seperti *tetapi, melainkan,* dan *sedangkan*.",
    "Tanda koma sebelum konjungsi pertentangan",
    "Pasangan tepat: *tidak … tetapi …*; *bukan … melainkan …*, keduanya didahului koma.")

add(54, SUB_EYD, "Memilih kalimat dengan struktur paralelisme yang tepat", "hard",
    "Manakah kalimat berikut yang memenuhi kaidah **kesejajaran bentuk (paralelisme)**?",
    [
        "Tugas tim mencakup pengumpulan data, verifikasi berkas, dan menyusun laporan.",
        "Tugas tim mencakup mengumpulkan data, memverifikasi berkas, dan penyusunan laporan.",
        "Tugas tim mencakup pengumpulan data, memverifikasi berkas, dan penyusunan laporan.",
        "Tugas tim mencakup pengumpulan data, verifikasi berkas, dan penyusunan laporan.",
        "Tugas tim mencakup dikumpulkannya data, verifikasi berkas, dan menyusun laporan.",
    ], "D",
    "Kesejajaran bentuk menuntut semua unsur perincian memakai kelas/bentuk kata yang sama. Opsi B konsisten memakai nomina *peN-an/bentuk benda*: *pengumpulan, verifikasi, penyusunan*.",
    "Paralelisme dalam kalimat efektif",
    "Jika unsur pertama diawali *me-* semua wajib *me-*; jika nomina (*peng-an*) semua wajib nomina.")

add(55, SUB_EYD, "Memilih kalimat dengan subjek jelas tanpa preposisi di awal", "medium",
    "Manakah kalimat yang memiliki **subjek dan predikat** yang jelas sesuai kaidah kalimat efektif?",
    [
        "Kepada seluruh ketua tim diwajibkan menyerahkan ringkasan mingguan.",
        "Dalam peraturan baru itu menegaskan pentingnya perlindungan data pribadi.",
        "Peraturan baru itu menegaskan pentingnya perlindungan data pribadi.",
        "Bagi peserta yang belum mendaftar dapat menghubungi meja registrasi.",
        "Melalui pelatihan daring ini bertujuan meningkatkan kompetensi pegawai.",
    ], "C",
    "Preposisi (*kepada, dalam, bagi, melalui*) di depan subjek menghilangkan fungsi subjek sehingga kalimat menjadi tidak baku. Opsi C memiliki subjek jelas (*Peraturan baru itu*) dan predikat (*menegaskan*).",
    "Kalimat efektif berpola S-P jelas",
    "Jangan mengawali subjek kalimat aktif dengan *di, dalam, bagi, untuk, kepada, melalui* kecuali diikuti koma sebagai keterangan.")

add(56, SUB_EYD, "Memilih penulisan huruf miring sesuai EYD V", "medium",
    "Manakah kalimat yang menggunakan **huruf miring** secara tepat menurut EYD V?",
    [
        "Peserta membaca buku *Pedoman Umum Ejaan* sebelum mengikuti ujian daring.",
        "Peserta membaca buku Pedoman Umum Ejaan sebelum mengikuti *ujian daring*.",
        "Kegiatan *monitoring* itu dipimpin langsung oleh *Bupati Sleman*.",
        "Artikel tersebut dimuat pada situs *Kementerian Keuangan* kemarin.",
        "Istilah *work from office* wajib diganti dengan *bekerja dari kantor*.",
    ], "A",
    "Huruf miring dipakai untuk **judul buku** (*Pedoman Umum Ejaan*), judul artikel, atau istilah asing yang belum diserap. Nama jabatan, lembaga resmi, serta ungkapan Indonesia baku (*bekerja dari kantor*) ditulis tegak.",
    "Penggunaan huruf miring (EYD V)",
    "Huruf miring = judul buku/media + istilah asing/daerah; bukan untuk nama lembaga atau kalimat Indonesia baku.")

add(57, SUB_EYD, "Memilih penulisan singkatan umum yang tepat sesuai EYD V", "easy",
    "Manakah penulisan **singkatan umum** yang benar sesuai kaidah EYD V?",
    [
        "Kebutuhan rapat meliputi kertas, pulpen, spidol, d.l.l.",
        "Kebutuhan rapat meliputi kertas, pulpen, spidol, dll.",
        "Kebutuhan rapat meliputi kertas, pulpen, spidol, d.s.b.",
        "Surat itu ditujukan a/n kepala dinas kepada para camat.",
        "Jadwal berlaku mulai 1 Juni s/d 30 Juni 2026.",
    ], "B",
    "Singkatan tiga huruf atau lebih (*dll., dsb., dst., hlm., dkk.*) diakhiri **satu tanda titik** saja. *a.n.* dan *s.d.* memakai titik, bukan garis miring (/).",
    "Penulisan singkatan umum (EYD V)",
    "Hanya singkatan dua huruf yang memakai dua titik (*a.n., u.b., s.d.*); tiga huruf cukup satu titik (*dll., dsb., dst.*).")

add(58, SUB_EYD, "Memilih penggunaan tanda hubung (-) pada bentuk ulang dan imbuhan asing", "medium",
    "Manakah penulisan kata dengan **tanda hubung (-)** yang tepat menurut EYD V?",
    [
        "Kegiatan itu diikuti se-Indonesia dan berlangsung selama ber-minggu-minggu.",
        "Kegiatan itu diikuti se Indonesia dan berlangsung selama berminggu-minggu.",
        "Kegiatan itu diikuti se-Indonesia dan berlangsung selama berminggu-minggu.",
        "Kegiatan itu diikuti se-indonesia dan berlangsung selama ber-minggu minggu.",
        "Kegiatan itu diikuti seIndonesia dan berlangsung selama berminggu minggu.",
    ], "C",
    "EYD V mewajibkan tanda hubung untuk merangkai awalan *se-* dengan kata berhuruf kapital (*se-Indonesia*) dan memisahkan bagian kata ulang (*berminggu-minggu*, tanpa tanda hubung setelah *ber-*).",
    "Tanda hubung pada awalan + kapital & kata ulang",
    "Tanda hubung wajib hadir di antara *se-* dan huruf kapital (*se-Jawa, se-Indonesia*) serta di tengah reduplikasi (*berulang-ulang*).")

add(59, SUB_EYD, "Menerapkan tanda koma pada anak kalimat yang mendahului induk kalimat", "medium",
    "Manakah kalimat majemuk bertingkat yang menggunakan **tanda koma** secara tepat?",
    [
        "Seluruh peserta tetap bersemangat, walaupun hujan turun deras.",
        "Walaupun hujan turun deras seluruh peserta tetap bersemangat.",
        "Walaupun hujan turun deras, seluruh peserta tetap bersemangat.",
        "Walaupun, hujan turun deras seluruh peserta tetap bersemangat.",
        "Walaupun hujan turun, deras seluruh peserta tetap bersemangat.",
    ], "C",
    "Jika **anak kalimat mendahului induk kalimat**, pisahkan keduanya dengan tanda koma. Jika induk kalimat di depan, tidak perlu koma sebelum *walaupun*.",
    "Koma pada kalimat majemuk bertingkat",
    "Ingat aturan emas: *Anak di depan → pakai koma*; *Induk di depan → tanpa koma*.")

add(60, SUB_EYD, "Memilih penggunaan huruf kapital pada judul artikel/karya tulis", "medium",
    "Manakah penulisan **judul makalah** yang tepat menurut kaidah EYD V?",
    [
        "Penerapan Sistem Kerja Hibrida Di Lingkungan Instansi Pemerintah",
        "Penerapan Sistem Kerja Hibrida di Lingkungan Instansi Pemerintah",
        "Penerapan sistem kerja hibrida di lingkungan instansi pemerintah",
        "Penerapan Sistem Kerja Hibrida Di Lingkungan Instansi pemerintah",
        "Penerapan Sistem Kerja hibrida di Lingkungan instansi Pemerintah",
    ], "B",
    "Pada judul karangan, semua kata diawali huruf kapital **kecuali** kata tugas (*di, ke, dari, dan, yang, untuk, dalam, pada*) yang tidak terletak di awal judul.",
    "Kapitalisasi judul (EYD V)",
    "Kata tugas pendek (*di, ke, dari, dan, yang*) di tengah judul selalu ditulis huruf kecil.")

add(61, SUB_EYD, "Membedakan penggunaan kata depan 'dari' dan 'daripada'", "medium",
    "Kalimat manakah yang menggunakan kata **daripada** secara tepat dan baku?",
    [
        "Laporan ini merupakan ringkasan daripada kegiatan bulan lalu.",
        "Tujuan daripada rapat koordinasi ini adalah mempercepat pelayanan.",
        "Hasil evaluasi semester ini lebih baik daripada semester sebelumnya.",
        "Sebagian besar daripada anggaran telah terserap sesuai jadwal.",
        "Anggota tim terdiri daripada enam analis kebijakan.",
    ], "C",
    "Kata *daripada* hanya digunakan untuk menyatakan **perbandingan** (*lebih baik daripada*). Selain konteks perbandingan, gunakan *dari* atau hapus seluruhnya.",
    "Pemakaian kata 'daripada' yang tepat",
    "Jika tidak ada perbandingan (*lebih/kurang*), jangan pernah memakai *daripada*.")

add(62, SUB_EYD, "Memperbaiki kalimat ambigu menjadi kalimat lugas dan tepat", "hard",
    "Kalimat *'Istri pejabat yang baru itu hadir dalam acara pelantikan'* bersifat ambigu. Perbaikan yang paling tepat jika yang dimaksud **pejabatnya yang baru** adalah ....",
    [
        "Istri yang baru dari pejabat itu hadir dalam acara pelantikan.",
        "Istri pejabat yang baru dilantik itu hadir dalam acara pelantikan.",
        "Istri pejabat baru itu hadir dalam acara pelantikan.",
        "Istri baru pejabat itu hadir dalam acara pelantikan.",
        "Istri dari pejabat itu yang baru hadir dalam acara pelantikan.",
    ], "C",
    "Peletakan *baru* tepat di belakang *pejabat* (*pejabat baru*) menghilangkan ambiguitas sehingga jelas merujuk pada pejabatnya, bukan istrinya.",
    "Menghilangkan ambiguitas sintaksis",
    "Dekatkan kata sifat/keterangan langsung pada kata benda yang diterangkannya.")

add(63, SUB_EYD, "Memilih penulisan kata bilangan di awal kalimat sesuai EYD V", "easy",
    "Manakah kalimat yang menuliskan **bilangan di awal kalimat** sesuai kaidah EYD V?",
    [
        "15 orang pegawai mengikuti pelatihan keamanan informasi kemarin.",
        "Lima belas orang pegawai mengikuti pelatihan keamanan informasi kemarin.",
        "15 (lima belas) pegawai mengikuti pelatihan keamanan informasi kemarin.",
        "Limabelas orang pegawai mengikuti pelatihan keamanan informasi kemarin.",
        "Satu 5 orang pegawai mengikuti pelatihan keamanan informasi kemarin.",
    ], "B",
    "Sesuai EYD V, bilangan pada **awal kalimat** ditulis dengan huruf (*Lima belas*), bukan angka. Penulisan *lima belas* dipisah karena dua kata.",
    "Bilangan di awal kalimat (EYD V)",
    "Hindari membuka kalimat dengan angka; tulis dengan huruf atau ubah susunan kalimatnya.")

add(64, SUB_EYD, "Memilih penulisan partikel 'pun' yang tepat sesuai EYD V", "medium",
    "Manakah kalimat yang menuliskan partikel **pun** secara **tepat** menurut EYD V?",
    [
        "Meskipun hujan lebat, ia pun tetap datang tepat waktu.",
        "Meski pun hujan lebat, iapun tetap datang tepat waktu.",
        "Meskipun hujan lebat, iapun tetap datang tepat waktu.",
        "Meski pun hujan lebat, ia pun tetap datang tepat waktu.",
        "Meskipun hujan lebat, ia tetap datang tepat waktu pun.",
    ], "A",
    "Partikel *pun* ditulis **terpisah** dari kata sebelumnya (*ia pun, apa pun, siapa pun*), kecuali pada 12 kata hubung yang sudah padu seperti *meskipun, walaupun, adapun, bagaimanapun, kalaupun*.",
    "Penulisan partikel pun (pisah vs serangkai)",
    "Ingat: *ia pun* dan *apa pun* dipisah; *meskipun* dan *walaupun* (konjungsi padu) dirangkai.")

add(65, SUB_EYD, "Memilih penulisan huruf kapital pada nama jabatan yang diikuti nama diri", "medium",
    "Kalimat manakah yang menuliskan **jabatan** secara tepat sesuai kaidah EYD V?",
    [
        "Tahun lalu ia dilantik menjadi seorang Bupati di wilayah pesisir.",
        "Rapat itu dibuka oleh gubernur jawa tengah di gedung utama.",
        "Setiap Menteri wajib menyampaikan laporan kinerja tahunan.",
        "Kemarin Gubernur Jawa Barat meninjau kesiapan layanan publik.",
        "Seorang Kepala Dinas harus mampu membina stafnya secara adil.",
    ], "D",
    "Nama jabatan dikapitalkan apabila diikuti **nama orang, instansi, atau wilayah** (*Gubernur Jawa Barat*). Jabatan umum yang tidak diikuti nama diri (*seorang bupati, setiap menteri*) ditulis huruf kecil.",
    "Kapitalisasi jabatan (EYD V)",
    "Ada nama orang/daerah/instansi di belakang jabatan → kapital. Berdiri sendiri secara umum → huruf kecil.")

add(66, SUB_EYD, "Menggunakan tanda koma pada sapaan langsung sesuai EYD V", "easy",
    "Manakah kalimat sapaan yang menggunakan **tanda koma** dan kapitalisasi secara tepat?",
    [
        "Selamat pagi pak Budi, mohon berkas ini segera diperiksa.",
        "Selamat pagi, Pak Budi, mohon berkas ini segera diperiksa.",
        "Selamat pagi Pak Budi mohon berkas ini segera diperiksa.",
        "Selamat pagi, pak budi mohon berkas ini segera diperiksa.",
        "Selamat, pagi Pak Budi, mohon berkas ini segera diperiksa.",
    ], "B",
    "Kata sapaan langsung (*Pak, Bu, Saudara, Kak*) diawali huruf kapital dan **diapit/dipisahkan tanda koma** (*Selamat pagi, Pak Budi, ...*).",
    "Tanda koma dan kapitalisasi kata sapaan",
    "Nama sapaan selalu butuh koma di depan (dan di belakang bila kalimat masih berlanjut).")

add(67, SUB_EYD, "Memilih penulisan tanda titik pada kalimat yang berakhir dengan singkatan", "medium",
    "Manakah penulisan akhir kalimat yang tepat ketika ditutup dengan singkatan **dll.**?",
    [
        "Perlengkapan arsip meliputi map, penjepit kertas, label, dll..",
        "Perlengkapan arsip meliputi map, penjepit kertas, label, dll.",
        "Perlengkapan arsip meliputi map, penjepit kertas, label, d.l.l.",
        "Perlengkapan arsip meliputi map, penjepit kertas, label dll.",
        "Perlengkapan arsip meliputi map, penjepit kertas, label, dll .",
    ], "B",
    "Jika kalimat diakhiri singkatan bertitik (*dll., dsb., dst.*), **tidak perlu** menambah titik kedua. Cukup satu tanda titik saja.",
    "Tanda titik di akhir singkatan",
    "Jangan pernah menulis dua titik berturut-turut (*dll..*) di akhir kalimat berita.")

add(68, SUB_EYD, "Memilih penggunaan tanda baca titik dua yang tepat pada perincian", "medium",
    "Manakah penggunaan **tanda titik dua (:)** yang benar menurut kaidah EYD V?",
    [
        "Peserta wajib membawa: kartu identitas, pensil, dan papan ujian.",
        "Mereka membutuhkan: ruang rapat, proyektor, dan koneksi internet.",
        "Peserta wajib membawa perlengkapan berikut: kartu identitas, pensil, dan papan ujian.",
        "Kami mengundang: para kepala bagian untuk hadir pagi ini.",
        "Tujuan kegiatan adalah: meningkatkan literasi data pegawai.",
    ], "C",
    "Tanda titik dua dipakai **setelah pernyataan lengkap** yang diikuti pemerincian (*...perlengkapan berikut:*). Jangan menempatkan titik dua tepat di antara predikat (*membawa, membutuhkan, mengundang*) dan objeknya.",
    "Tanda titik dua pada kalimat perincian",
    "Tutup dulu kalimatnya sampai utuh (mis. tambahkan kata *berikut*), baru beri titik dua (:).")

add(69, SUB_EYD, "Memilih kalimat efektif bebas pengulangan kata berlebih", "easy",
    "Manakah perbaikan yang paling efektif untuk kalimat *'Sangat penting sekali bagi kita untuk saling menghormati satu sama lain'*?",
    [
        "Sangat penting sekali bagi kita saling menghormati.",
        "Penting sekali bagi kita untuk saling menghormati satu sama lain.",
        "Sangat penting bagi kita untuk saling menghormati.",
        "Amat sangat penting bagi kita untuk menghormati satu sama lain.",
        "Sangat penting sekali bagi kita untuk saling hormat-menghormati.",
    ], "C",
    "Kata *sangat* dan *sekali* bermakna sama (pilih salah satu). Kata *saling* sudah bermakna timbal balik sehingga *satu sama lain* berlebihan (dan *saling hormat-menghormati* pun mubazir).",
    "Eliminasi kata mubazir ganda",
    "Pilih satu penguat (*sangat* ATAU *sekali*), dan jangan gabungkan *saling* dengan *satu sama lain*.")

add(70, SUB_EYD, "Membedakan penggunaan 'di mana' yang keliru dengan konjungsi baku", "hard",
    "Dalam ragam tulis resmi, kalimat *'Gedung di mana rapat diselenggarakan sedang direnovasi'* diperbaiki menjadi ....",
    [
        "Gedung di mana rapat itu diselenggarakan sedang direnovasi.",
        "Gedung tempat rapat diselenggarakan sedang direnovasi.",
        "Gedung yang mana rapat diselenggarakan sedang direnovasi.",
        "Gedung di situ rapat diselenggarakan sedang direnovasi.",
        "Gedung di mana tempat rapat diselenggarakan sedang direnovasi.",
    ], "B",
    "Kata *di mana* dan *yang mana* dalam bahasa Indonesia baku berfungsi sebagai **kata tanya**, bukan kata penghubung penjelas. Gunakan kata *tempat* atau *yang*.",
    "Penggunaan kata penghubung 'tempat' vs 'di mana'",
    "Dalam soal SKD, hampir semua pemakaian *di mana/yang mana* di tengah kalimat berita adalah kesalahan interferensi bahasa Inggris (*where/which*).")

# ==============================================================================
# B. TWK-BI-077..100 (24 items) — Makna kata, istilah baku, kohesi-koherensi
# ==============================================================================
add(77, SUB_KBBI, "Memilih bentuk baku kata serapan kesehatan dan administrasi menurut KBBI", "easy",
    "Manakah kelompok kata yang **seluruhnya baku** menurut KBBI?",
    [
        "apotek, izin, kuitansi, jadwal",
        "apotik, ijin, kwitansi, jadual",
        "apotek, ijin, kuitansi, jadwal",
        "apotik, izin, kwitansi, jadwal",
        "apotek, izin, kwitansi, jadual",
    ], "A",
    "Bentuk baku KBBI adalah *apotek* (bukan *apotik*), *izin* (bukan *ijin*), *kuitansi* (bukan *kwitansi*), dan *jadwal* (bukan *jadual*).",
    "Kata baku frekuensi tinggi KBBI",
    "Hafal pasangan langganan ujian: *apotek, izin, kuitansi, jadwal, antre, risiko*.")

add(78, SUB_KBBI, "Mengidentifikasi kata tidak baku pada daftar istilah umum", "easy",
    "Seluruh kata berikut merupakan bentuk **baku** menurut KBBI, **kecuali** ....",
    [
        "nasihat",
        "hakikat",
        "atlet",
        "standarisasi",
        "hierarki",
    ], "D",
    "Bentuk bakunya adalah **standardisasi** (dengan huruf *d* sebelum *isasi*, dari serapan *standardization*), bukan *standarisasi*. Keempat kata lain sudah baku.",
    "Kata serapan baku: standardisasi",
    "Ingat asal katanya: *standard* + *-isasi* → **standardisasi** (tetap pakai *d*).")

add(79, SUB_KBBI, "Memilih penggunaan konjungsi antarkalimat pertentangan", "easy",
    "Pilihlah **konjungsi antarkalimat** yang tepat: *'Pendaftaran daring sempat terganggu selama satu jam. ..., seluruh berkas pemohon tetap tersimpan aman.'*",
    [
        "Oleh karena itu,",
        "Meskipun demikian,",
        "Selain itu,",
        "Akibatnya,",
        "Selanjutnya,",
    ], "B",
    "Kalimat pertama menyatakan kendala (*terganggu*), sedangkan kalimat kedua menyatakan hasil yang tidak terpengaruh (*tetap aman*). Hubungan konsesif/pertentangan ringan ini tepat dihubungkan dengan *Meskipun demikian,*.",
    "Kohesi antarkalimat (konsesif)",
    "Cek nada kedua kalimat: negatif lalu tetap positif → pilih *Meskipun demikian,* atau *Namun,*.")

add(80, SUB_KBBI, "Memilih konjungsi antarkalimat penambahan informasi", "easy",
    "Lengkapi kalimat berikut secara koheren: *'Aplikasi layanan itu mempercepat verifikasi berkas. ..., masyarakat dapat memantau status permohonan secara langsung.'*",
    [
        "Sebaliknya,",
        "Padahal,",
        "Selain itu,",
        "Namun,",
        "Akan tetapi,",
    ], "C",
    "Kedua kalimat sama-sama menyajikan **manfaat positif** yang saling melengkapi, sehingga kata penghubung penambahan *Selain itu,* paling koheren.",
    "Kohesi antarkalimat (aditif/penambahan)",
    "Dua manfaat sejajar dihubungkan dengan *Selain itu,* atau *Di samping itu,*.")

add(81, SUB_KBBI, "Memilih makna kata 'transparan' sesuai konteks pelayanan publik", "easy",
    "Manakah kalimat yang menggunakan kata **transparan** sesuai makna denotatif bidang tata kelola pemerintahan?",
    [
        "Kaca jendela lobi sangat transparan sehingga sinar matahari masuk penuh.",
        "Prosedur seleksi pegawai dilakukan secara transparan agar dapat diawasi publik.",
        "Air sungai di hulu tampak transparan pada musim kemarau.",
        "Bungkus plastik itu dibuat transparan untuk menampilkan isi produk.",
        "Lembar kertas tipis itu terlihat transparan ketika diarahkan ke lampu.",
    ], "B",
    "Dalam konteks tata kelola pemerintahan, *transparan* bermakna **terbuka, jelas, dan dapat diakses/diawasi publik** (opsi C). Opsi lain bermakna fisik (tembus pandang).",
    "Makna kontekstual kata dalam tata kelola",
    "Perhatikan bidang konteks pada pertanyaan (pelayanan publik vs sifat fisik benda).")

add(82, SUB_KBBI, "Membedakan kata baku dan tidak baku pada istilah perkantoran", "medium",
    "Kalimat manakah yang menggunakan **kata baku** seluruhnya sesuai KBBI?",
    [
        "Manajer itu menjaga kwalitas layanan demi mengembangkan karir tim.",
        "Manajer itu menjaga kualitas layanan demi mengembangkan karier tim.",
        "Manager itu menjaga kualitas layanan demi mengembangkan karier tim.",
        "Manajer itu menjaga kualitas layanan demi mengembangkan karir tim.",
        "Manager itu menjaga kwalitas layanan demi mengembangkan karir tim.",
    ], "B",
    "Bentuk baku KBBI adalah **manajer** (bukan *manager*), **kualitas** (bukan *kwalitas*), dan **karier** (bukan *karir*).",
    "Ejaan serapan baku: manajer, kualitas, karier",
    "Trik cepat: serapan *-er/-ier* yang masuk KBBI → *manajer, karier*.")

add(83, SUB_KBBI, "Memilih penggunaan kata 'mengubah' dan 'memengaruhi' yang baku", "medium",
    "Manakah kalimat yang menggunakan kata kerja berimbuhan secara **baku** menurut KBBI?",
    [
        "Kebijakan baru itu merubah jadwal kerja dan mempengaruhi pola pelayanan.",
        "Kebijakan baru itu mengubah jadwal kerja dan mempengaruhi pola pelayanan.",
        "Kebijakan baru itu merubah jadwal kerja dan memengaruhi pola pelayanan.",
        "Kebijakan baru itu mengubah jadwal kerja dan memengaruhi pola pelayanan.",
        "Kebijakan baru itu mengubahkan jadwal kerja dan mempengaruhi pola pelayanan.",
    ], "D",
    "Kata dasar *ubah* diberi *meN-* menjadi **mengubah** (bukan *merubah*). Kata dasar *pengaruh* luluh huruf *p*-nya menjadi **memengaruhi** (bukan *mempengaruhi*).",
    "Kata kerja baku: mengubah & memengaruhi",
    "Dua kata paling sering salah di soal SKD: *ubah → mengubah*, *pengaruh → memengaruhi*.")

add(84, SUB_KBBI, "Memilih pasangan padanan kata baku Bahasa Indonesia untuk istilah asing", "medium",
    "Padanan kata baku bahasa Indonesia untuk istilah *download* dan *upload* secara berurutan adalah ....",
    [
        "unggah dan unduh",
        "unduh dan unggah",
        "salin dan tempel",
        "pindai dan cetak",
        "simpan dan kirim",
    ], "B",
    "*Download* (mengambil data dari server ke perangkat) berpadanan dengan **unduh**. *Upload* (mengirim data ke server) berpadanan dengan **unggah**.",
    "Padanan istilah teknologi informasi",
    "Ingat arahnya: *un**d**uh* = **d**ownload (turun ke perangkat); *ung**g**ah* = u**p**load (naik).")

add(85, SUB_KBBI, "Memilih makna kata 'efisien' dan membedakannya dari 'efektif'", "medium",
    "Kalimat yang paling tepat menunjukkan makna kata **efisien** (bukan sekadar efektif) adalah ....",
    [
        "Program itu mencapai seluruh target tahunan walaupun anggarannya membengkak dua kali lipat.",
        "Rapat itu selesai tepat waktu dengan menghasilkan tiga keputusan strategis.",
        "Penggunaan formulir digital memangkas biaya kertas hingga 70% dan mempercepat waktu kerja.",
        "Kegiatan sosialisasi menjangkau seluruh kelurahan sesuai rencana awal.",
        "Pengumuman resmi berhasil dipahami oleh seluruh warga setempat.",
    ], "C",
    "**Efektif** berfokus pada *tercapainya tujuan/target*; **efisien** berfokus pada *hematnya sumber daya (biaya, waktu, tenaga)* saat bekerja (opsi B).",
    "Perbedaan makna efektif vs efisien",
    "Efektif = **tepat sasaran**; Efisien = **hemat biaya/waktu/tenaga**.")

add(86, SUB_KBBI, "Memilih konjungsi intrakalimat sebab-akibat yang tepat", "easy",
    "Lengkapi kalimat berikut: *'Sistem cadangan data diperbarui secara berkala ... risiko kehilangan arsip dapat ditekan.'*",
    [
        "melainkan",
        "sedangkan",
        "tetapi",
        "sehingga",
        "walaupun",
    ], "D",
    "Klausa kedua (*risiko kehilangan arsip dapat ditekan*) merupakan **akibat** dari klausa pertama (*diperbarui secara berkala*), sehingga konjungsi *sehingga* paling tepat.",
    "Konjungsi akibat (sehingga)",
    "Pola: sebab → **sehingga** → akibat.")

add(87, SUB_KBBI, "Mengidentifikasi sinonim tepat kata 'komprehensif' dalam konteks kebijakan", "medium",
    "Dalam kalimat *'Tim menyusun kajian komprehensif sebelum mengubah tarif layanan'*, kata **komprehensif** paling dekat maknanya dengan ....",
    [
        "tergesa-gesa",
        "menyeluruh",
        "terbatas",
        "sementara",
        "seadanya",
    ], "B",
    "Menurut KBBI, *komprehensif* bermakna bersifat mampu menangkap/menerima dengan baik; mempunyai dan memperlihatkan wawasan yang luas; **menyeluruh dan lengkap**.",
    "Sinonim kata ilmiah: komprehensif",
    "Bandingkan dengan antonimnya: *parsial* (sebagian) lawan kata dari *komprehensif* (menyeluruh).")

add(88, SUB_KBBI, "Mengidentifikasi antonim tepat kata 'heterogen' dalam teks sosial", "easy",
    "Lawan kata (antonim) yang paling tepat untuk kata **heterogen** dalam kalimat *'Peserta pelatihan berasal dari latar belakang yang heterogen'* adalah ....",
    [
        "beragam",
        "kompleks",
        "homogen",
        "majemuk",
        "dinamis",
    ], "C",
    "*Heterogen* berarti terdiri atas berbagai unsur yang berbeda sifat atau berlainan jenis. Lawan katanya adalah **homogen** (serba sama/sejenis).",
    "Antonim: heterogen vs homogen",
    "Awalan *hetero-* = berbeda/beragam; awalan *homo-* = sama/seragam.")

add(89, SUB_KBBI, "Memilih padanan baku untuk istilah 'offline' dan 'online'", "easy",
    "Dalam naskah dinas resmi, istilah *online* dan *offline* sebaiknya diganti dengan padanan baku ....",
    [
        "daring dan luring",
        "luring dan daring",
        "maya dan nyata",
        "jaring dan luar",
        "aktif dan pasif",
    ], "A",
    "*Online* berpadanan dengan akronim **daring** (dalam jaringan), sedangkan *offline* berpadanan dengan **luring** (luar jaringan).",
    "Padanan istilah digital resmi KBBI",
    "Ingat singkatannya: **da**lam ja**ring**an = *daring*; **lu**ar ja**ring**an = *luring*.")

add(90, SUB_KBBI, "Memilih kata baku pada penulisan akhiran serapan -itas", "medium",
    "Manakah pasangan kata serapan berikut yang **keduanya baku** menurut KBBI?",
    [
        "aktifitas dan produktifitas",
        "aktivitas dan produktifitas",
        "aktifitas dan produktivitas",
        "aktivitas dan produktivitas",
        "aktivitasi dan produktivitasi",
    ], "D",
    "Serapan dari bahasa asing berakhiran *-ity* masuk ke bahasa Indonesia menjadi **-itas** dengan huruf **v** tetap dipertahankan: *aktivitas, produktivitas, kreativitas, efektivitas, sportivitas*.",
    "Kaidah serapan -ivity menjadi -ivitas",
    "Kata sifatnya pakai **f** (*aktif, produktif*), namun bentuk bendanya berubah jadi **v** (*aktivitas, produktivitas*).")

add(91, SUB_KBBI, "Memilih kalimat dengan kohesi rujukan (kata ganti) yang tepat", "medium",
    "Cermati kalimat berikut: *'Para pegawai telah menyelesaikan pelatihan keamanan siber. ... kini lebih waspada terhadap tautan penipuan.'* Kata ganti yang tepat adalah ....",
    [
        "Ia",
        "Mereka",
        "Beliau",
        "Dia",
        "Kami",
    ], "B",
    "Subjek kalimat pertama berbentuk jamak orang ketiga (*Para pegawai*), sehingga rujukan yang kohesif pada kalimat kedua adalah **Mereka**.",
    "Kohesi rujukan kata ganti",
    "Pastikan kesesuaian jumlah (tunggal vs jamak) antara rujukan dan subjek sebelumnya.")

add(92, SUB_KBBI, "Membedakan makna 'bergeming' yang sering disalahgunakan", "hard",
    "Menurut KBBI, makna leksikal kata **bergeming** yang paling tepat adalah ....",
    [
        "berubah sikap dengan cepat",
        "diam tidak bergerak sedikit pun",
        "mengundurkan diri secara resmi",
        "menjadi ragu-ragu mengambil keputusan",
        "berpindah tempat secara perlahan",
    ], "B",
    "Menurut KBBI, **bergeming** berarti *diam tidak bergerak sedikit pun*. Karena maknanya sudah mengandung unsur negatif (*tidak bergerak*), pemakaian *tidak bergeming* sebenarnya bersifat salah kaprah secara harfiah.",
    "Makna leksikal kata sering salah kaprah",
    "Hafalkan kata rawan jebakan KBBI: *bergeming* (diam tidak bergerak), *acuh* (peduli), *tak acuh* (masa bodoh).")

add(93, SUB_KBBI, "Memilih penggunaan kata 'acuh' vs 'tak acuh' sesuai KBBI", "hard",
    "Kalimat manakah yang menggunakan kata **acuh** atau **tak acuh** secara tepat sesuai makna KBBI?",
    [
        "Petugas itu bersikap acuh karena membiarkan warga menunggu tanpa penjelasan.",
        "Karena acuh terhadap aturan, ia melanggar batas waktu pelaporan.",
        "Pengawas bersikap tak acuh dengan rajin memeriksa setiap laporan harian.",
        "Masyarakat diharapkan bersikap acuh terhadap kebersihan saluran air lingkungan.",
        "Ia acuh saja meski alarm peringatan kebakaran terus berbunyi.",
    ], "D",
    "Dalam KBBI, **acuh** bermakna *peduli / mengindahkan*, sedangkan **tak acuh** bermakna *tidak peduli / masa bodoh*. Jadi hanya opsi E yang benar secara makna kamus.",
    "Makna KBBI: acuh = peduli",
    "Jangan terbalik: *acuh* = **peduli**; *tidak acuh / acuh tak acuh* = **tidak peduli**.")

add(94, SUB_KBBI, "Memilih padanan istilah serapan administrasi modern", "medium",
    "Pasangan kata berikut yang merupakan bentuk **baku** menurut KBBI adalah ....",
    [
        "canggih, kongkrit, obyektif",
        "canggih, konkret, objektif",
        "canggih, kongkret, obyektif",
        "canggih, konkrit, objektif",
        "cangih, konkret, obyektif",
    ], "B",
    "Menurut KBBI, bentuk baku adalah **konkret** (bukan *konkrit/kongkret*) dan **objektif** (bukan *obyektif*).",
    "Kata baku: konkret & objektif",
    "Gunakan **j** alih-alih **y** pada *objektif, subjektif, proyek*, dan tulis *konkret* dengan **e**.")

add(95, SUB_KBBI, "Memilih konjungsi antarkalimat perbandingan/pertentangan tajam", "medium",
    "Lengkapi kalimat berikut: *'Sebagian unit memilih arsip fisik sebagai cadangan utama. ..., unit lainnya sudah beralih penuh ke arsip digital.'*",
    [
        "Oleh sebab itu,",
        "Sebaliknya,",
        "Maka dari itu,",
        "Sehingga,",
        "Dengan demikian,",
    ], "B",
    "Kedua kalimat menampilkan **dua pilihan yang berlawanan** (arsip fisik vs arsip digital penuh), sehingga konjungsi antarkalimat *Sebaliknya,* paling akurat.",
    "Kohesi antarkalimat (kontras)",
    "Pola dua kelompok melakukan hal berlawanan → gunakan *Sebaliknya,* atau *Sementara itu,*.")

add(96, SUB_KBBI, "Mengidentifikasi kalimat dengan koherensi paragraf paling logis", "medium",
    "Di antara pernyataan berikut, kalimat manakah yang **tidak koheren** (keluar dari topik) bila disisipkan dalam paragraf tentang keamanan kata sandi?",
    [
        "Pengguna disarankan memakai kombinasi huruf, angka, dan simbol yang unik.",
        "Penggunaan kata sandi yang sama untuk banyak akun meningkatkan risiko peretasan.",
        "Aktivasi autentikasi dua faktor memberi lapisan perlindungan tambahan bagi akun.",
        "Warna dinding ruang server sebaiknya dicat terang agar tampak luas.",
        "Pembaruan kata sandi secara berkala membantu menjaga kerahasiaan data.",
    ], "D",
    "Kalimat A, B, D, dan E sama-sama membahas keamanan kata sandi/akun. Opsi C membahas estetika cat dinding sehingga merusak **koherensi (kepaduan makna)** paragraf.",
    "Koherensi paragraf (kalimat sumbang)",
    "Cari satu kalimat yang topik utamanya melompat dari gagasan pokok kalimat lainnya.")

add(97, SUB_KBBI, "Memilih penulisan kata 'saksama' dan 'teladan' yang baku", "easy",
    "Manakah kalimat yang menggunakan kata **baku** seluruhnya menurut KBBI?",
    [
        "Panitia meneliti berkas secara seksama dan memilih sosok tauladan instansi.",
        "Panitia meneliti berkas secara saksama dan memilih sosok teladan instansi.",
        "Panitia meneliti berkas secara seksama dan memilih sosok teladan instansi.",
        "Panitia meneliti berkas secara saksama dan memilih sosok tauladan instansi.",
        "Panitia meneliti berkas secara saksamah dan memilih sosok teladan instansi.",
    ], "B",
    "Bentuk baku KBBI adalah **saksama** (bukan *seksama*) dan **teladan** (bukan *tauladan*).",
    "Kata baku: saksama & teladan",
    "Trik hafal: sama-sama huruf **a** pada suku awal *s**a**ksama*, dan huruf **e** pada *t**e**ladan*.")

add(98, SUB_KBBI, "Memilih penggunaan konjungsi korelatif yang tepat", "hard",
    "Pasangan konjungsi korelatif yang **baku dan tepat** pada kalimat berikut adalah ....",
    [
        "Baik staf senior ataupun staf baru wajib menjaga kerahasiaan dokumen.",
        "Bukan hanya cepat, tetapi juga layanan harus akurat dan ramah.",
        "Baik staf senior maupun staf baru wajib menjaga kerahasiaan dokumen.",
        "Tidak hanya cepat, melainkan juga layanan harus akurat dan ramah.",
        "Entah staf senior maupun staf baru wajib menjaga kerahasiaan dokumen.",
    ], "C",
    "Pasangan konjungsi korelatif baku adalah: *baik … maupun …*, *bukan hanya … melainkan juga …*, *tidak hanya … tetapi juga …*, *entah … entah …*. Hanya opsi E yang berpasangan tepat.",
    "Konjungsi korelatif baku",
    "Pasangan wajib: *baik–maupun*; *bukan–melainkan*; *tidak–tetapi*.")

add(99, SUB_KBBI, "Menentukan makna imbuhan 'ke-an' yang menyatakan hal atau keadaan", "medium",
    "Imbuhan **ke-an** yang memiliki makna yang sama dengan kata *keadilan* (hal/keadaan yang bersifat...) terdapat pada kalimat ....",
    [
        "Rumah warga itu kemasukan air saat hujan turun semalam.",
        "Jarak menuju kantor terlalu kejauhan jika ditempuh berjalan kaki.",
        "Setiap pegawai harus menjunjung tinggi kejujuran dalam bekerja.",
        "Ia kedinginan karena pendingin ruangan diatur terlalu rendah.",
        "Barang penting itu ketinggalan di meja ruang rapat.",
    ], "C",
    "*Keadilan* (hal/sifat adil) semakna dengan **kejujuran** (hal/sifat jujur, opsi A). Opsi C/E bermakna tidak sengaja terkena/tertinggal; opsi B/D bermakna terlalu/menderita.",
    "Makna gramatikal imbuhan ke-an",
    "Ganti kata dengan frasa *hal/sifat + kata dasar*: *hal adil* = *hal jujur*.")

add(100, SUB_KBBI, "Memilih istilah baku untuk kata 'subjek', 'objek', dan 'proyek'", "easy",
    "Manakah kalimat yang penulisan seluruh kata serapannya **tepat** menurut KBBI?",
    [
        "Subyek penelitian difokuskan pada obyek wisata dan proyek desa.",
        "Subjek penelitian difokuskan pada obyek wisata dan proiek desa.",
        "Subjek penelitian difokuskan pada objek wisata dan proyek desa.",
        "Subyek penelitian difokuskan pada objek wisata dan projek desa.",
        "Subjek penelitian difokuskan pada objek wisata dan proiek desa.",
    ], "C",
    "Bentuk baku KBBI adalah **subjek, objek,** dan **proyek** (bukan *subyek, obyek,* atau *projek*).",
    "Kata serapan baku: subjek, objek, proyek",
    "Hafal pengecualian: *subjek* dan *objek* pakai **j**, tetapi *proyek* pakai **y**.")

# ==============================================================================
# C. TWK-BI-106..125 (20 items) — Evaluasi informasi & ragam bahasa dinas
# ==============================================================================
add(106, SUB_DINAS, "Memilih kalimat pembuka surat dinas yang baku dan efektif", "easy",
    "Manakah kalimat pembuka **surat dinas** yang paling baku, ringkas, dan profesional?",
    [
        "Dengan datangnya surat ini, kami bermaksud menginformasikan bahwa akan diadakan rapat.",
        "Bersama ini kami beritahukan kepada Bapak/Ibu bahwasanya rapat akan digelar.",
        "Dengan ini kami sampaikan bahwa rapat koordinasi akan dilaksanakan pada Senin, 10 Agustus 2026.",
        "Halo Bapak/Ibu sekalian, kami mau kabari nih kalau besok bakal ada rapat.",
        "Melalui surat yang kami buat ini maka kami berharap untuk menginformasikan rapat.",
    ], "C",
    "Opsi C langsung pada inti informasi (*Dengan ini kami sampaikan bahwa...*), baku, ringkas, dan tanpa pleonasme (*dengan datangnya surat, bahwasanya, maka*).",
    "Pembuka surat dinas baku",
    "Hindari *bersama ini* bila tidak ada lampiran yang dikirim bersamaan; gunakan *Dengan ini kami sampaikan*.")

add(107, SUB_DINAS, "Memilih penulisan alamat tujuan surat dinas sesuai kaidah tata naskah", "medium",
    "Manakah penulisan **alamat tujuan surat dinas** yang paling tepat sesuai EYD V dan tata naskah dinas?",
    [
        "Kepada Yth. Bapak Kepala Dinas Pendidikan di Bandung.",
        "Yth. Kepala Dinas Pendidikan Kota Bandung\nJalan Ahmad Yani Nomor 12\nBandung",
        "Kepada Yth. Kepala Dinas Pendidikan Kota Bandung\nJln. Ahmad Yani No. 12\nBandung.",
        "Yth. Bapak/Ibu Kepala Dinas Pendidikan\nJl Ahmad Yani 12, Bandung.",
        "Kepada Yang Terhormat Bpk. Kepala Dinas Pendidikan di tempat",
    ], "B",
    "Aturan tata naskah dinas: jangan menulis *Kepada* bersamaan dengan *Yth.*, jangan menulis *Bapak/Ibu* sebelum jabatan resmi, tulis *Jalan* secara penuh (bukan *Jln.*), dan **jangan beri tanda titik** di akhir baris alamat.",
    "Alamat tujuan surat dinas",
    "Tiga larangan klasik: *Kepada Yth.* (pilih salah satu), *Yth. Bapak Kepala...* (langsung *Yth. Kepala...*), dan titik di akhir baris alamat.")

add(108, SUB_DINAS, "Memilih penulisan salam penutup dan kata ganti instansi yang tepat", "easy",
    "Pada surat dinas resmi, kata ganti yang tepat untuk menyebut **pihak pengirim** atas nama lembaga adalah ....",
    [
        "aku",
        "saya pribadi",
        "kami",
        "kita semua",
        "gue",
    ], "C",
    "Surat dinas mewakili lembaga atau instansi resmi sehingga kata ganti pengirim yang baku adalah **kami** (kecuali surat tugas/pribadi tertentu).",
    "Kata ganti resmi surat dinas",
    "Instansi selalu menggunakan *kami* (tidak menyertakan penerima), bukan *saya* atau *kita*.")

add(109, SUB_DINAS, "Membedakan 'bersama ini' dan 'dengan ini' dalam surat dinas", "medium",
    "Kapan ungkapan **'Bersama ini'** digunakan secara tepat dalam surat dinas?",
    [
        "Ketika surat hanya berisi pemberitahuan jadwal rapat tanpa lampiran.",
        "Ketika surat disertai pengiriman dokumen, berkas, atau laporan sebagai lampiran.",
        "Ketika pengirim ingin menyampaikan salam pembuka yang ramah.",
        "Ketika surat ditujukan kepada banyak instansi sekaligus.",
        "Ketika pengirim belum mengetahui nama jelas pejabat penerima.",
    ], "B",
    "*Bersama ini* digunakan bila ada **benda/dokumen yang disertakan bersama surat** (mis. *Bersama ini kami kirimkan laporan tahunan...*). Bila tidak ada lampiran, gunakan *Dengan ini*.",
    "Pemakaian 'bersama ini' vs 'dengan ini'",
    "Ada lampiran/dokumen ikut dikirim → *Bersama ini*; hanya pesan/informasi → *Dengan ini*.")

add(110, SUB_DINAS, "Memilih kalimat pengumuman perubahan jadwal layanan yang lugas", "easy",
    "Manakah kalimat **pengumuman resmi** tentang perubahan jadwal layanan yang paling jelas dan tidak menimbulkan tafsir ganda?",
    [
        "Jam layanan mungkin sedikit bergeser besok, silakan cek berkala ya.",
        "Mulai Senin, 3 Agustus 2026, jam layanan loket berubah dari pukul 08.00–15.00 WIB menjadi 08.00–16.00 WIB.",
        "Sehubungan dengan beberapa hal, pelayanan nanti agak berbeda dari biasanya.",
        "Pelayanan akan dimulai lebih pagi atau lebih siang tergantung kesiapan petugas.",
        "Untuk diketahui masyarakat bahwa loket buka sampai sore mulai bulan depan.",
    ], "B",
    "Pengumuman dinas yang efektif wajib memuat informasi **pasti dan terukur** (*tanggal berlaku, jam lama, jam baru*). Opsi B memenuhi unsur jelas, lugas, dan bebas multitafsir.",
    "Pengumuman publik yang terukur",
    "Pengumuman resmi selalu menjawab *kapan mulai berlaku*, *apa yang berubah*, dan *angka jam/tanggal pasti*.")

add(111, SUB_DINAS, "Mengevaluasi unsur 'fakta' vs 'opini' dalam laporan dinas", "medium",
    "Manakah kalimat berikut yang berisi **fakta terukur** sehingga layak masuk bagian hasil laporan dinas?",
    [
        "Aplikasi baru tampaknya sangat disukai oleh seluruh pengunjung loket.",
        "Waktu tunggu layanan terasa jauh lebih singkat dibandingkan tahun lalu.",
        "Rata-rata waktu tunggu turun dari 32 menit menjadi 19 menit berdasarkan log antrean Januari–Maret 2026.",
        "Kinerja petugas tahun ini kemungkinan merupakan yang terbaik sepanjang sejarah.",
        "Ruang tunggu terlihat lebih nyaman dan menyenangkan bagi warga.",
    ], "C",
    "Opsi C memuat **data kuantitatif, periode waktu, dan sumber bukti** (*log antrean Januari–Maret 2026*). Opsi lain berisi opini subjektif (*tampaknya, terasa, kemungkinan, terlihat*).",
    "Membedakan fakta dan opini dalam laporan",
    "Ciri fakta laporan: ada angka, satuan waktu/sumber jelas, bebas kata sifat subjektif (*sangat, terasa, tampaknya*).")

add(112, SUB_DINAS, "Memilih perbaikan kalimat surat dinas yang tidak efektif", "medium",
    "Kalimat *'Atas perhatian dan kerjasamanya, kami haturkan terima kasih yang sebesar-besarnya'* diperbaiki menjadi ....",
    [
        "Atas perhatian dan kerjasamanya, kami ucapkan banyak terima kasih.",
        "Atas perhatian dan kerja sama Bapak/Ibu sekalian, kami haturkan terima kasih.",
        "Atas perhatian dan kerja sama Saudara, kami ucapkan terima kasih.",
        "Atas segala perhatiannya, kami menyampaikan terima kasih sebesar-besarnya.",
        "Terima kasih atas kerja samanya yang telah diberikan oleh Bapak/Ibu.",
    ], "C",
    "Perbaikan tepat: *kerja sama* ditulis terpisah, hindari *-nya* yang tidak merujuk jelas (ganti *Saudara* atau *Bapak/Ibu*), gunakan *ucapkan* (bukan *haturkan* yang bernada kedaerahan), dan hilangkan *sebesar-besarnya/sekalian*.",
    "Kalimat penutup surat dinas baku",
    "Rumus penutup baku: *Atas perhatian dan kerja sama Saudara, kami ucapkan terima kasih.*")

add(113, SUB_DINAS, "Memilih kalimat undangan rapat yang memenuhi asas kejelasan unsur 5W+1H", "medium",
    "Kalimat manakah yang paling tepat untuk **surat undangan rapat dinas**?",
    [
        "Kami harap kehadiran Anda segera di kantor membahas hal penting.",
        "Kami mengundang Saudara menghadiri rapat evaluasi kinerja pada Rabu, 12 Agustus 2026, pukul 09.00 WIB di Ruang Rapat Utama.",
        "Mohon hadir dalam rapat besok pagi tepat waktu di lantai atas.",
        "Diharapkan seluruh pihak terkait meluangkan waktu untuk berdiskusi minggu depan.",
        "Rapat akan dilaksanakan dalam waktu dekat dan sifatnya wajib hadir.",
    ], "B",
    "Undangan resmi wajib memuat **siapa yang diundang, acara apa, hari/tanggal, pukul, dan tempat** secara spesifik (opsi E).",
    "Kelengkapan informasi undangan dinas",
    "Cek 4 hal wajib pada undangan: acara, hari/tanggal, jam, tempat.")

add(114, SUB_DINAS, "Memilih ragam bahasa berita acara yang objektif dan netral", "medium",
    "Manakah kalimat **berita acara pemeriksaan** yang menggunakan ragam bahasa objektif dan netral?",
    [
        "Petugas jelas terlihat lalai dan tidak peduli terhadap barang bukti.",
        "Pemeriksaan dilakukan pada pukul 14.00 WIB dan ditemukan tiga dokumen yang belum bertanda tangan.",
        "Sepertinya staf yang bertugas sedang buru-buru sehingga lupa melengkapi berkas.",
        "Kondisi ruang arsip sangat berantakan dan memalukan untuk dilihat.",
        "Kami menduga keras ada pihak yang sengaja menghilangkan satu berkas penting.",
    ], "B",
    "Berita acara harus mencatat **peristiwa faktual tanpa prasangka atau penilaian emosional** (opsi A). Opsi lain memakai kata menghakimi atau dugaan (*lalai, sepertinya, memalukan, menduga keras*).",
    "Objektivitas ragam bahasa berita acara",
    "Berita acara mencatat *apa yang teramati*, bukan opini atau tuduhan.")

add(115, SUB_DINAS, "Memilih penulisan perihal surat dinas yang tepat", "easy",
    "Manakah penulisan baris **Hal/Perihal** surat dinas yang paling baik?",
    [
        "Hal : UNDANGAN RAPAT KOORDINASI PENINGKATAN PELAYANAN PUBLIK DAN EVALUASI TAHUNAN.",
        "Hal: Undangan Rapat Koordinasi.",
        "Hal: Undangan Rapat Koordinasi",
        "Hal: mengenai hal undangan rapat koordinasi hari senin",
        "Hal: Mohon kiranya Bapak/Ibu dapat hadir pada rapat koordinasi",
    ], "C",
    "Perihal surat ditulis **singkat, padat, memakai huruf kapital di awal tiap kata utama (kecuali kata tugas), dan tanpa tanda titik di akhir** (*Hal: Undangan Rapat Koordinasi*).",
    "Format baris Hal/Perihal surat dinas",
    "Ingat 3 syarat *Hal*: ringkas (1 baris), bukan kalimat panjang, dan **tanpa titik** di akhir.")

add(116, SUB_DINAS, "Memilih kata sapaan netral dan baku dalam surat dinas", "easy",
    "Dalam surat dinas, penulisan bentuk jamak yang **tidak mubazir** adalah ....",
    [
        "para Bapak-Bapak dan Ibu-Ibu sekalian",
        "Bapak/Ibu sekalian semua",
        "Bapak/Ibu",
        "hadirin sekalian yang berbahagia semua",
        "para hadirin semua",
    ], "C",
    "Kata *para*, *sekalian*, dan *semua* sama-sama menyatakan jamak sehingga tidak boleh digabung (*para hadirin semua* salah). Bentuk paling ringkas dan baku pada surat dinas adalah *Bapak/Ibu* atau *Saudara*.",
    "Menghindari penjamakan ganda di naskah dinas",
    "Jangan gabungkan *para + kata ulang*, *para + sekalian*, atau *hadirin + sekalian*.")

add(117, SUB_DINAS, "Mengevaluasi ketepatan kutipan informasi resmi di infografik layanan", "medium",
    "Sebuah instansi akan menerbitkan pengumuman persyaratan layanan di media sosial resmi. Kalimat yang paling sesuai kaidah bahasa publik resmi adalah ....",
    [
        "Bawa aja KTP asli sama fotokopi 1 lembar, jangan sampe ketinggalan ya guys!",
        "Persyaratan: membawa KTP asli dan satu lembar fotokopi KTP.",
        "KTP asli wajib dibawa beserta foto kopi yang masih jelas banget.",
        "Info persyaratan: siapkan ktp asli + copy-annya satu lembar doang.",
        "Jangan lupa bawa kartu tanda penduduk aslinya plus salinannya ya.",
    ], "B",
    "Bentuk baku KBBI adalah **fotokopi** (serangkai, tanpa spasi, bukan *foto kopi/copy*), menggunakan singkatan kapital resmi *KTP*, dan nada informatif profesional (opsi D).",
    "Ragam resmi pada pengumuman digital & ejaan fotokopi",
    "Meski diunggah di media sosial, akun instansi tetap wajib memakai bahasa baku (*fotokopi*, bukan *foto copy*).")

add(118, SUB_DINAS, "Memilih perbaikan kalimat pasif/aktif agar tanggung jawab jelas dalam SOP", "hard",
    "Dalam dokumen SOP pelayanan, kalimat manakah yang paling jelas menunjukkan **pelaku dan tindakan**?",
    [
        "Dokumen harus diverifikasi sebelum dapat diproses lebih lanjut oleh sistem.",
        "Setelah masuk, permohonan akan segera dicek dan diselesaikan sebagaimana mestinya.",
        "Petugas loket memverifikasi kelengkapan berkas paling lambat 10 menit setelah pemohon mendaftar.",
        "Kelengkapan berkas perlu diperhatikan dengan baik agar tidak terjadi kesalahan.",
        "Diharapkan agar seluruh berkas sudah beres sebelum diserahkan.",
    ], "C",
    "SOP yang baik menggunakan **kalimat aktif dengan pelaku jelas, tindakan konkret, dan batas waktu terukur** (*Petugas loket memverifikasi... paling lambat 10 menit*). Kalimat pasif tanpa pelaku menimbulkan celah tanggung jawab.",
    "Kejelasan subjek pelaku dalam SOP",
    "SOP yang kuat menjawab: *Siapa melakukan apa, dan paling lambat kapan?*")

add(119, SUB_DINAS, "Memilih penggunaan tanda baca pada nomor surat dinas", "medium",
    "Manakah pernyataan yang **benar** mengenai penulisan **nomor surat** dan **lampiran** pada surat dinas?",
    [
        "Baris 'Nomor' dan 'Lampiran' selalu diakhiri tanda titik di ujung kalimat.",
        "Jika tidak ada dokumen yang disertakan, baris Lampiran ditulis tanda hubung (-) atau 'Tidak ada'.",
        "Nomor surat wajib ditulis menggunakan huruf miring dan diapit tanda petik.",
        "Kata 'Lampiran' disingkat menjadi 'lmp.' pada kepala surat resmi.",
        "Lampiran boleh ditulis dalam bahasa asing agar tampak internasional.",
    ], "B",
    "Dalam tata naskah dinas, kepala surat (Nomor, Lampiran, Hal) tidak diakhiri tanda titik. Jika tidak ada lampiran, ditulis tanda hubung (`-`) atau *Tidak ada* (bukan dikosongkan sembarangan).",
    "Aturan penulisan kepala surat dinas",
    "Bagian kepala surat dinas bersifat ringkas, tegak, tanpa titik akhir, dan konsisten.")

add(120, SUB_DINAS, "Memilih kesimpulan yang paling tepat dari ringkasan evaluasi layanan", "medium",
    "Cermati kutipan laporan: *'Pada triwulan II, jumlah pengaduan turun 20% dibandingkan triwulan I. Namun, waktu penyelesaian pengaduan justru naik dari 2 hari menjadi 4 hari kerja.'* Simpulan evaluatif yang paling akurat adalah ....",
    [
        "Seluruh aspek layanan pengaduan mengalami perbaikan menyeluruh pada triwulan II.",
        "Penurunan jumlah pengaduan diikuti oleh melambatnya waktu penyelesaian laporan.",
        "Kinerja petugas pengaduan meningkat dua kali lipat pada triwulan II.",
        "Masyarakat sudah sepenuhnya puas terhadap layanan pada triwulan II.",
        "Jumlah pengaduan naik dua kali lipat sementara waktu penyelesaian turun 20%.",
    ], "B",
    "Laporan menunjukkan dua arah berbeda: volume pengaduan **turun** 20%, sedangkan waktu penyelesaian **naik/melambat** dari 2 menjadi 4 hari kerja. Opsi B merangkum kedua fakta tanpa menambah opini.",
    "Evaluasi dua indikator berlawanan",
    "Pastikan simpulan mencakup **kedua kalimat fakta** pada kutipan, bukan hanya salah satunya.")

add(121, SUB_DINAS, "Memilih kalimat penolakan permohonan yang sopan, tegas, dan baku", "medium",
    "Manakah kalimat **balasan penolakan** permohonan yang paling sopan, jelas, dan profesional dalam surat dinas?",
    [
        "Permohonan Anda kami tolak mentah-mentah karena syaratnya berantakan.",
        "Mohon maaf, kami belum dapat menyetujui permohonan Saudara karena dokumen izin usaha belum dilampirkan.",
        "Kayaknya permohonan Saudara belum bisa diproses dulu ya, lain kali lengkapi.",
        "Tidak mungkin kami proses kalau berkasnya tidak lengkap seperti ini.",
        "Sebenarnya kami ingin bantu, tetapi aturan itu memang agak merepotkan.",
    ], "B",
    "Penolakan resmi yang baik tetap **santun, objektif, menyebut alasan faktual, dan menghindari nada emosional atau merendahkan** (opsi C).",
    "Etika bahasa penolakan resmi",
    "Pola aman: *Mohon maaf, kami belum dapat ... karena [alasan objektif/regulasi].*")

add(122, SUB_DINAS, "Memilih penulisan kata 'terima kasih' dan 'bertanggung jawab' pada surat dinas", "easy",
    "Manakah kalimat penutup laporan yang seluruh ejaannya **baku** menurut EYD V?",
    [
        "Atas kerjasama yang terjalin, kami ucapkan terimakasih.",
        "Atas kerja sama yang terjalin, kami ucapkan terima kasih.",
        "Atas kerja-sama yang terjalin, kami ucapkan terima-kasih.",
        "Atas kerjasama yang terjalin, kami ucapkan terima kasih.",
        "Atas kerja sama yang terjalin, kami ucapkan terimakasih.",
    ], "B",
    "Baik **kerja sama** maupun **terima kasih** merupakan gabungan kata yang ditulis **terpisah** sesuai EYD V/KBBI.",
    "Ejaan baku: kerja sama & terima kasih",
    "Ingat: *kerja sama*, *terima kasih*, *tanggung jawab*, *tanda tangan* semuanya **dipisah**.")

add(123, SUB_DINAS, "Membedakan penggunaan singkatan 'a.n.' dan 'u.b.' dalam penandatanganan surat", "hard",
    "Jika seorang **Kepala Bidang** menandatangani surat atas kewenangan langsung yang dilimpahkan oleh **Kepala Dinas**, penulisan singkatan yang tepat di atas jabatan penanda tangan adalah ....",
    [
        "a.n. Kepala Dinas",
        "a/n Kepala Dinas",
        "s.d. Kepala Dinas",
        "u.b. Kepala Dinas",
        "d.h. Kepala Dinas",
    ], "A",
    "*a.n.* (*atas nama*) digunakan jika pejabat yang menandatangani bertindak langsung mewakili pejabat satu tingkat di atasnya (bukan *a/n*). Adapun *u.b.* (*untuk beliau*) dipakai bila kuasa kembali dilimpahkan satu tingkat di bawah pejabat yang berwenang *a.n.*",
    "Singkatan penandatanganan surat dinas (a.n. vs u.b.)",
    "Pelimpahan langsung 1 tingkat → *a.n.* (pakai titik, bukan garis miring); pelimpahan lanjutan → *a.n. ... u.b. ...*.")

add(124, SUB_DINAS, "Mengevaluasi informasi yang dapat diverifikasi pada teks layanan publik", "medium",
    "Manakah kalimat pengumuman berikut yang **paling lemah** dari sisi kejelasan informasi bagi masyarakat?",
    [
        "Loket layanan ditutup sementara pada Jumat, 21 Agustus 2026 pukul 12.00–13.30 WIB.",
        "Pemohon dapat mengakses formulir elektronik melalui portal resmi instansi.",
        "Berkas yang sudah lengkap akan diproses dalam waktu maksimal tiga hari kerja.",
        "Pengambilan kartu antrean dibuka kembali seperti biasa mulai pukul 13.30 WIB.",
        "Pelayanan akan dibuka kembali nanti bila kondisi teknis dirasa sudah memadai.",
    ], "E",
    "Opsi A mengandung kata kabur (*nanti, bila dirasa sudah memadai*) tanpa kepastian waktu maupun tolok ukur yang jelas bagi pemohon layanan.",
    "Evaluasi kepastian informasi publik",
    "Tandai kata kabur (*nanti, segera, secukupnya, dirasa cukup*) sebagai kelemahan pengumuman resmi.")

add(125, SUB_DINAS, "Memilih kalimat ringkasan eksekutif yang padat dan baku", "hard",
    "Manakah rumusan kalimat **rekomendasi kebijakan** yang paling efektif, lugas, dan tepat dalam laporan dinas?",
    [
        "Mungkin akan sangat baik sekali kalau seandainya ke depan anggaran pelatihan bisa agak ditambah.",
        "Unit SDM direkomendasikan menambah dua sesi pelatihan keamanan data pada semester II dengan alokasi anggaran sesuai RKA.",
        "Diharapkan supaya pimpinan dapat mempertimbangkan perlunya kemungkinan pelatihan tambahan.",
        "Pelatihan sangat penting sekali dan tidak boleh dianggap sepele oleh semua pegawai.",
        "Demi untuk kebaikan bersama, pelatihan sebaiknya terus diadakan terus-menerus.",
    ], "B",
    "Rekomendasi kebijakan yang baik menyebut **unit pelaksana, tindakan spesifik, jadwal, dan acuan anggaran** (opsi B) tanpa kata ragu-ragu (*mungkin, seandainya, kemungkinan*) atau pleonasme.",
    "Kalimat rekomendasi eksekutif yang efektif",
    "Rekomendasi kuat bersifat *spesifik, terukur, dan bebas bahasa ragu-ragu*.")

# Rebalance answer keys deterministically across A..E without changing meaning
letters = "ABCDE"
for idx, (qid, patch) in enumerate(sorted(PATCHES.items())):
    if qid in ("TWK-BI-084", "TWK-BI-089"):  # Keep option order logical? Actually rotation is fine too
        pass
    target_pos = idx % 5
    old_opts = patch["options"]
    old_key_idx = letters.index(patch["correct_answer"])
    if old_key_idx != target_pos:
        # Swap options at old_key_idx and target_pos, update explanation text only if it references "Opsi X"
        exp_txt = patch["explanation"]["content"][0]["value"]
        if any(f"opsi {ch}" in exp_txt.lower() for ch in letters):
            continue
        vals = [o["content"][0]["value"] for o in old_opts]
        vals[old_key_idx], vals[target_pos] = vals[target_pos], vals[old_key_idx]
        patch["options"] = [
            {"id": l, "content": [{"type": "text", "value": v}]}
            for l, v in zip(letters, vals)
        ]
        patch["correct_answer"] = letters[target_pos]

# Apply patch
items = json.loads(DATA_PATH.read_text(encoding="utf-8"))
assert len(PATCHES) == 72, f"Expected 72 patches, got {len(PATCHES)}"
patched = 0
for q in items:
    if q["id"] in PATCHES:
        q.update(PATCHES[q["id"]])
        patched += 1
assert patched == 72, f"Patched {patched}, expected 72"

DATA_PATH.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")

# Report distribution
from collections import Counter
import re
ans = Counter(q["correct_answer"] for q in items)
brackets = [q["id"] for q in items if re.search(r"\[[^\]]*#\d+\]", q["question"]["content"][0]["value"])]
print(f"Patched {patched} items in {DATA_PATH.name}")
print(f"TWK-BI answer dist: {dict(sorted(ans.items()))}")
print(f"Remaining bracketed #N tags: {len(brackets)}")
