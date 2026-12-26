"""Replace the 28 duplicate items in scripts/data/twk_bahasa_indonesia.json
with unique, varied reading-comprehension questions (ide pokok, simpulan,
kalimat utama, pernyataan sesuai/tidak sesuai, jenis paragraf, makna istilah).
"""
import json
from collections import Counter
from pathlib import Path

PATH = Path("scripts/data/twk_bahasa_indonesia.json")

# (stem, correct, [d1, d2, d3, d4], exp, key_concept, tip, diff)
ITEMS = [
    (
        'Bacalah paragraf berikut dengan saksama!\n\n"Pengelolaan sampah berbasis rumah tangga dimulai dari pemilahan sederhana antara sampah organik dan anorganik. Sampah organik dapat diolah menjadi kompos untuk menyuburkan tanaman pekarangan, sedangkan sampah anorganik bernilai jual dapat disetor ke bank sampah setempat. Kebiasaan kecil ini secara bertahap mengurangi beban tempat pembuangan akhir sekaligus membuka peluang ekonomi warga."\n\nIde pokok paragraf tersebut adalah ....',
        "Manfaat pemilahan sampah berbasis rumah tangga bagi lingkungan dan ekonomi.",
        [
            "Larangan membuang sampah anorganik ke bank sampah setempat.",
            "Kewajiban setiap warga menanam sayuran organik di pekarangan rumah.",
            "Kegagalan pemerintah kota mengelola tempat pembuangan akhir sampah.",
            "Perbedaan harga jual antara pupuk kompos dan sampah plastik.",
        ],
        "Kalimat pertama memperkenalkan gagasan utama tentang pemilahan sampah rumah tangga, lalu kalimat-kalimat berikutnya menjelaskan manfaatnya bagi lingkungan dan ekonomi warga.",
        "Ide pokok paragraf deduktif",
        "Gabungkan topik utama dengan manfaat atau inti pembahasan yang didukung seluruh kalimat penjelas.",
        "easy",
    ),
    (
        'Cermati paragraf berikut!\n\n"Transparansi anggaran desa memberi ruang bagi masyarakat untuk mengawasi prioritas pembangunan di lingkungannya. Ketika papan informasi belanja desa dipasang secara terbuka dan laporan realisasi diunggah ke situs resmi, potensi penyimpangan dapat ditekan sejak awal. Dengan demikian, akuntabilitas publik tumbuh seiring meningkatnya partisipasi warga."\n\nSimpulan yang paling tepat berdasarkan isi paragraf tersebut adalah ....',
        "Keterbukaan anggaran desa mendorong pengawasan warga sekaligus memperkuat akuntabilitas dan partisipasi publik.",
        [
            "Seluruh kepala desa menolak mengunggah laporan realisasi ke situs resmi.",
            "Papan informasi belanja desa lebih efektif daripada musyawarah perencanaan.",
            "Penyimpangan anggaran hanya mungkin terjadi pada pemerintahan tingkat pusat.",
            "Partisipasi warga akan menurun apabila laporan keuangan diumumkan terbuka.",
        ],
        "Paragraf menghubungkan transparansi anggaran dengan pengawasan warga, pencegahan penyimpangan, dan tumbuhnya akuntabilitas serta partisipasi publik.",
        "Simpulan logis dari paragraf",
        "Simpulan yang baik merangkum sebab-akibat tanpa menambah klaim yang tidak tertulis dalam teks.",
        "easy",
    ),
    (
        'Bacalah teks berikut!\n\n"Banyak pekerja muda kini memilih moda transportasi umum karena biaya perjalanan lebih terjangkau dan waktu tempuh relatif pasti. Selain itu, penggunaan angkutan massal membantu menekan kemacetan di ruas jalan protokol pada jam sibuk. Perubahan pola mobilitas ini menunjukkan bahwa kenyamanan layanan transportasi publik mulai menjadi pertimbangan utama masyarakat perkotaan."\n\nJenis paragraf tersebut berdasarkan letak kalimat utamanya adalah ....',
        "Induktif, karena gagasan utama ditegaskan pada kalimat terakhir.",
        [
            "Deduktif, karena kalimat pertama memuat seluruh simpulan teks.",
            "Ineratif, karena kalimat utama diletakkan tepat di tengah paragraf.",
            "Deskriptif, karena hanya melukiskan bentuk fisik kendaraan umum.",
            "Naratif, karena menceritakan kisah perjalanan seorang pekerja muda.",
        ],
        "Dua kalimat awal menyajikan fakta alasan pemilihan transportasi umum, lalu kalimat terakhir menarik simpulan umum sebagai gagasan utama paragraf.",
        "Identifikasi paragraf induktif",
        "Ciri paragraf induktif: fakta/alasan khusus di awal, ditutup pernyataan umum/simpulan di akhir.",
        "medium",
    ),
    (
        'Cermati paragraf berikut!\n\n"Literasi keuangan perlu diperkenalkan sejak bangku sekolah agar generasi muda terbiasa membedakan kebutuhan dan keinginan. Pemahaman dasar mengenai menabung, menyusun anggaran sederhana, dan mengenali risiko pinjaman ilegal akan melindungi mereka dari jeratan utang konsumtif di masa depan. Bekal ini sama pentingnya dengan kemampuan berhitung dan membaca dalam kehidupan modern."\n\nPernyataan yang **tidak sesuai** dengan isi paragraf tersebut adalah ....',
        "Literasi keuangan baru relevan dipelajari setelah seseorang memiliki penghasilan tetap.",
        [
            "Generasi muda perlu dilatih membedakan kebutuhan dan keinginan.",
            "Menyusun anggaran sederhana merupakan bagian dari pemahaman keuangan dasar.",
            "Pengenalan risiko pinjaman ilegal dapat mencegah jeratan utang konsumtif.",
            "Kemampuan mengelola keuangan dinilai penting dalam kehidupan modern.",
        ],
        "Paragraf jelas menyatakan literasi keuangan perlu diperkenalkan sejak bangku sekolah, bukan menunggu memiliki penghasilan tetap.",
        "Evaluasi pernyataan tidak sesuai",
        "Cek kata kunci waktu dan syarat (sejak sekolah vs setelah berpenghasilan) untuk menangkap opsi yang bertentangan.",
        "easy",
    ),
    (
        'Bacalah paragraf berikut!\n\n"Penerapan jam kerja fleksibel di sejumlah instansi menuntut kematangan manajemen kinerja berbasis hasil. Tanpa indikator capaian yang terukur, kebebasan mengatur waktu kerja justru berpotensi menurunkan disiplin tim. Sebaliknya, apabila target harian disepakati jelas dan evaluasi dilakukan berkala, fleksibilitas kerja mampu meningkatkan produktivitas sekaligus kesejahteraan pegawai."\n\nPesan utama yang ingin disampaikan penulis adalah ....',
        "Jam kerja fleksibel akan efektif meningkatkan produktivitas jika diimbangi target terukur dan evaluasi berkala.",
        [
            "Seluruh instansi wajib menghapus jadwal masuk kantor tanpa evaluasi apa pun.",
            "Pegawai negeri selalu mengalami penurunan disiplin ketika bekerja dari rumah.",
            "Manajemen kinerja berbasis hasil hanya cocok diterapkan pada perusahaan swasta.",
            "Kesejahteraan pegawai tidak berhubungan dengan kejelasan target harian tim.",
        ],
        "Penulis menegaskan syarat keberhasilan jam kerja fleksibel: indikator capaian terukur, target jelas, dan evaluasi rutin.",
        "Menemukan pesan tersurat-utama",
        "Perhatikan pola pertentangan 'tanpa X ... sebaliknya, apabila Y ...' untuk menemukan inti pesan penulis.",
        "medium",
    ),
    (
        'Cermati paragraf berikut!\n\n"Pengembangan wisata bahari di pulau-pulau kecil tidak boleh mengabaikan daya dukung ekosistem terumbu karang. Lonjakan kunjungan tanpa pembatasan kuota dan edukasi wisatawan berisiko memicu kerusakan habitat laut yang menjadi sumber penghidupan nelayan. Oleh sebab itu, prinsip ekowisata berkelanjutan harus menjadi pijakan utama pengelola destinasi."\n\nMakna frasa **daya dukung ekosistem** dalam konteks paragraf tersebut adalah ....',
        "Kemampuan lingkungan laut menopang aktivitas wisata tanpa mengalami kerusakan permanen.",
        [
            "Jumlah perahu wisata cepat yang mampu berlayar dalam sehari.",
            "Besaran retribusi tiket masuk yang ditetapkan pemerintah daerah.",
            "Batas kedalaman laut yang aman bagi penyelam pemula.",
            "Jarak tempuh antara pelabuhan utama dan pulau wisata terdekat.",
        ],
        "Dalam teks disebutkan lonjakan kunjungan tanpa pembatasan berisiko merusak habitat laut, sehingga 'daya dukung ekosistem' merujuk pada kapasitas lingkungan menahan beban pemanfaatan.",
        "Makna istilah sesuai konteks",
        "Tafsirkan istilah teknis berdasarkan kalimat sebelum dan sesudahnya, bukan arti harfiah lepas konteks.",
        "medium",
    ),
    (
        'Bacalah teks berikut!\n\n"Stunting masih menjadi tantangan kesehatan masyarakat karena berdampak panjang pada perkembangan kognitif dan produktivitas anak. Pencegahan tidak cukup dilakukan melalui pemberian makanan tambahan semata, tetapi memerlukan perbaikan sanitasi, pemenuhan gizi ibu hamil, dan pemantauan tumbuh kembang di posyandu. Kolaborasi lintas sektor menjadi kunci agar intervensi berjalan menyeluruh."\n\nGagasan penjelas yang **tidak** disebutkan dalam paragraf tersebut adalah ....',
        "Pembangunan rumah sakit rujukan internasional di setiap ibu kota provinsi.",
        [
            "Perbaikan sanitasi lingkungan sebagai bagian pencegahan stunting.",
            "Pemenuhan gizi bagi ibu hamil sebelum kelahiran anak.",
            "Pemantauan tumbuh kembang anak secara rutin di posyandu.",
            "Pentingnya kerja sama lintas sektor untuk intervensi menyeluruh.",
        ],
        "Teks menyebut makanan tambahan, sanitasi, gizi ibu hamil, posyandu, dan kolaborasi lintas sektor; tidak menyinggung rumah sakit rujukan internasional.",
        "Memilah informasi tersurat",
        "Cocokkan setiap opsi langsung ke kalimat dalam paragraf; satu opsi yang tidak pernah muncul adalah jawabannya.",
        "easy",
    ),
    (
        'Cermati paragraf berikut!\n\n"Penggunaan catatan medis elektronik memudahkan dokter menelusuri riwayat alergi dan pengobatan pasien secara cepat, bahkan saat pasien berpindah fasilitas kesehatan. Selain mengurangi risiko kesalahan pembacaan tulisan tangan pada resep, sistem ini juga memangkas penggunaan kertas arsip. Kendati demikian, perlindungan data pribadi pasien wajib diperkuat melalui pembatasan hak akses dan enkripsi yang memadai."\n\nKalimat tanya yang jawabannya **tersedia** dalam paragraf tersebut adalah ....',
        "Bagaimana cara memperkuat perlindungan data pribadi pasien dalam sistem catatan medis elektronik?",
        [
            "Berapa biaya tahunan pengadaan perangkat lunak catatan medis di puskesmas?",
            "Kapan pemerintah mewajibkan seluruh klinik swasta menghapus arsip kertas?",
            "Siapa pengembang aplikasi rekam medis elektronik yang digunakan nasional?",
            "Mengapa sebagian pasien lanjut usia enggan memeriksakan diri ke dokter?",
        ],
        "Kalimat terakhir menjawab langsung pertanyaan 'bagaimana': melalui pembatasan hak akses dan enkripsi yang memadai.",
        "Kesesuaian pertanyaan dengan teks",
        "Uji setiap pertanyaan terhadap teks; hanya pertanyaan yang memiliki jawaban eksplisit di paragraf yang valid.",
        "easy",
    ),
    (
        'Bacalah paragraf berikut!\n\n"Sertifikasi kompetensi bagi pelaku usaha mikro membantu meningkatkan kepercayaan konsumen terhadap mutu dan keamanan produk lokal. Dengan standar pengolahan dan pengemasan yang teruji, produk UMKM lebih siap bersaing di pasar modern maupun platform perdagangan daring. Pendampingan pemerintah dalam mempermudah prosedur sertifikasi pun sangat dibutuhkan agar biaya tidak menjadi hambatan utama."\n\nSimpulan implisit yang paling tepat dari paragraf tersebut adalah ....',
        "Akses sertifikasi yang mudah dan terjangkau dapat memperluas daya saing produk UMKM.",
        [
            "Produk lokal yang tidak bersertifikat dilarang beredar di seluruh daerah.",
            "Konsumen modern hanya membeli barang bermerek dari luar negeri.",
            "Pengemasan menarik lebih penting daripada keamanan pangan produk.",
            "Pelaku usaha mikro tidak memerlukan pelatihan standar pengolahan barang.",
        ],
        "Paragraf menghubungkan sertifikasi → mutu terpercaya → daya saing pasar daring/modern, dan menekankan perlunya kemudahan biaya dan prosedur.",
        "Inferensi/simpulan implisit",
        "Pilih kesimpulan yang secara logis ditopang premis teks tanpa melompat ke larangan ekstrem.",
        "medium",
    ),
    (
        'Cermati paragraf berikut!\n\n"Hutan kota berfungsi ganda sebagai penyaring polutan udara sekaligus daerah resapan air hujan di tengah padatnya permukiman. Keberadaan ruang terbuka hijau ini juga membantu menurunkan suhu mikro lingkungan sehingga warga merasa lebih nyaman beraktivitas. Oleh karena itu, perluasan taman dan penanaman pohon pelindung layak diprioritaskan dalam perencanaan tata ruang perkotaan."\n\nKalimat utama paragraf tersebut terletak pada ....',
        "Kalimat pertama.",
        [
            "Kalimat kedua saja.",
            "Gabungan klausa kedua pada kalimat kedua.",
            "Tidak ada kalimat utama karena seluruhnya berupa kutipan.",
            "Paragraf tersebut tidak memiliki gagasan yang saling berkaitan.",
        ],
        "Kalimat pertama memuat gagasan utama tentang fungsi ganda hutan kota, kemudian dijelaskan lebih lanjut oleh kalimat kedua dan ditegaskan tindak lanjutnya pada kalimat ketiga.",
        "Letak kalimat utama",
        "Kalimat yang menjadi payung makna bagi seluruh kalimat penjelas adalah kalimat utama.",
        "easy",
    ),
    (
        'Bacalah paragraf berikut!\n\n"Pendidikan vokasi memiliki peran strategis dalam menjembatani kesenjangan antara kurikulum pendidikan dan kebutuhan industri. Melalui porsi praktik kerja lapangan yang proporsional serta penyusunan materi bersama dunia usaha, lulusan lebih siap memasuki pasar kerja. Tanpa pembaruan peralatan praktik yang relevan, kompetensi lulusan dikhawatirkan tertinggal dari perkembangan teknologi produksi."\n\nHubungan antara kalimat kedua dan kalimat ketiga paragraf tersebut adalah ....',
        "Kalimat ketiga menyajikan peringatan syarat atau konsekuensi bila dukungan praktik tidak diperbarui.",
        [
            "Kalimat ketiga mengulang persis isi kalimat pertama dengan sinonim.",
            "Kalimat ketiga memberikan contoh nama perusahaan industri manufaktur.",
            "Kalimat ketiga membantah seluruh manfaat pendidikan vokasi bagi siswa.",
            "Kalimat ketiga menyebutkan tahun berdirinya sekolah kejuruan pertama.",
        ],
        "Kalimat kedua menjelaskan kondisi ideal kesiapan kerja, sedangkan kalimat ketiga mengingatkan risiko kegagalan jika peralatan praktik tidak mengikuti teknologi.",
        "Analisis hubungan antarkalimat",
        "Perhatikan penanda seperti 'tanpa...', 'sebaliknya...', atau 'namun...' untuk mengidentifikasi relasi logis.",
        "hard",
    ),
    (
        'Cermati teks berikut!\n\n"Penghematan energi listrik di gedung perkantoran tidak selalu menuntut penggantian seluruh peralatan dengan mesin baru. Langkah sederhana seperti memaksimalkan pencahayaan alami, mengatur suhu pendingin ruangan secara wajar, dan mematikan perangkat saat tidak digunakan terbukti mampu menekan tagihan secara signifikan. Kedisiplinan seluruh pegawai menjadi faktor penentu keberhasilan gerakan ini."\n\nPernyataan yang **paling sesuai** dengan isi teks tersebut adalah ....',
        "Perilaku hemat sehari-hari pegawai dapat menurunkan biaya listrik secara nyata tanpa harus membeli alat baru.",
        [
            "Penghematan listrik mustahil tercapai apabila gedung tidak memakai panel surya.",
            "Pengaturan suhu pendingin ruangan tidak memengaruhi besaran tagihan listrik.",
            "Tanggung jawab penghematan energi hanya dibebankan kepada bagian teknis gedung.",
            "Mematikan perangkat kantor saat pulang kerja akan mempercepat kerusakan mesin.",
        ],
        "Isi paragraf menyatakan penghematan signifikan dapat dicapai lewat kebiasaan sederhana dan kedisiplinan semua pegawai tanpa mengganti seluruh peralatan.",
        "Pemahaman teks tersurat",
        "Waspadai opsi yang menambah syarat yang tidak ada (panel surya) atau mempersempit pelaku (hanya bagian teknis).",
        "easy",
    ),
    (
        'Bacalah paragraf berikut!\n\n"Keberhasilan program perpustakaan keliling di wilayah kepulauan sangat bergantung pada jadwal kunjungan yang konsisten. Anak-anak akan menumbuhkan minat baca apabila buku baru hadir secara teratur dan disertai sesi membaca bersama yang menyenangkan. Selain itu, keterlibatan relawan lokal membantu memastikan buku yang tersedia sesuai dengan konteks kehidupan masyarakat setempat."\n\nTopik utama yang dibahas dalam paragraf tersebut adalah ....',
        "Faktor pendukung keberhasilan program perpustakaan keliling di wilayah kepulauan.",
        [
            "Sejarah pembangunan gedung perpustakaan nasional di ibu kota.",
            "Perbandingan harga buku cetak dan buku elektronik bagi sekolah dasar.",
            "Kriteria seleksi penerimaan pustakawan bersertifikat di daerah terpencil.",
            "Dampak negatif penggunaan telepon pintar terhadap daya ingat remaja.",
        ],
        "Ketiga kalimat membahas faktor kunci perpustakaan keliling: jadwal konsisten, sesi membaca menarik, dan keterlibatan relawan lokal.",
        "Menentukan topik paragraf",
        "Topik adalah frasa singkat (bukan kalimat lengkap) yang merangkum keseluruhan isi paragraf.",
        "easy",
    ),
    (
        'Cermati paragraf berikut!\n\n"Banjir bandang di kawasan hilir kerap dipicu oleh berkurangnya daerah tangkapan air di wilayah hulu akibat alih fungsi lahan. Ketika vegetasi penahan air hilang, curah hujan tinggi langsung mengalir deras ke permukaan sungai dan melampaui kapasitas tampungnya. Karena itu, mitigasi banjir harus dirancang secara terpadu dari hulu hingga hilir, bukan hanya mengandalkan pengerukan sungai di kota."\n\nTujuan penulis menulis paragraf tersebut adalah ....',
        "Menjelaskan perlunya penanganan banjir terpadu yang mencakup pelestarian kawasan hulu hingga hilir.",
        [
            "Meminta warga kawasan hilir menghentikan seluruh aktivitas pertanian padi.",
            "Menunjukkan bahwa curah hujan tinggi adalah satu-satunya penyebab banjir.",
            "Mengkritik pembangunan jalan tol yang melintasi wilayah perbukitan.",
            "Menganjurkan pemerintah menghentikan seluruh proyek pengerukan sungai.",
        ],
        "Penulis menguraikan hubungan sebab-akibat hulu–hilir lalu menganjurkan pendekatan mitigasi terpadu.",
        "Menentukan tujuan penulis",
        "Baca kalimat terakhir berisi anjuran ('harus dirancang...') untuk melihat maksud utama penulis.",
        "medium",
    ),
    (
        'Bacalah paragraf berikut!\n\n"Penggunaan pupuk organik secara berkelanjutan membantu memperbaiki struktur tanah yang mengeras akibat pemakaian bahan kimia berlebihan. Bahan organik meningkatkan kemampuan tanah menyimpan air sekaligus mengembalikan keragaman mikroorganisme pengurai. Meski hasil panen pada masa transisi kadang belum langsung melonjak, kesehatan lahan jangka panjang akan menekan biaya produksi petani."\n\nIde utama kalimat ketiga dalam paragraf tersebut adalah ....',
        "Pupuk organik memberikan keuntungan efisiensi biaya jangka panjang melalui kesehatan lahan.",
        [
            "Pupuk kimia harus dipakai terus-menerus agar panen selalu meningkat tajam.",
            "Masa transisi penggunaan pupuk organik selalu menyebabkan gagal panen total.",
            "Mikroorganisme pengurai merusak akar tanaman pangan pada musim kemarau.",
            "Petani tidak membutuhkan pengetahuan teknis untuk membuat pupuk organik.",
        ],
        "Kalimat ketiga menggunakan konjungsi konsesif 'meski...': mengakui jeda masa transisi lalu menegaskan manfaat jangka panjang terhadap kesehatan lahan dan biaya produksi.",
        "Makna kalimat konsesif",
        "Pada kalimat berpola 'Meski A, B', gagasan utama penulis selalu berada pada klausa B.",
        "medium",
    ),
    (
        'Cermati paragraf berikut!\n\n"Penerapan tanda tangan elektronik tersertifikasi mempercepat pengesahan surat dinas karena pejabat dapat memproses dokumen dari mana saja tanpa mencetak kertas. Keaslian dokumen juga lebih mudah diverifikasi melalui kode pengaman digital sehingga meminimalkan risiko pemalsuan. Efisiensi ini pada akhirnya mendukung percepatan respons instansi terhadap kebutuhan masyarakat."\n\nDampak berantai (*chain effect*) yang tepat sesuai isi paragraf tersebut adalah ....',
        "Tanda tangan elektronik → pengesahan lebih cepat & aman → respons layanan masyarakat lebih cepat.",
        [
            "Pemalsuan dokumen → penghapusan surat dinas → peningkatan penggunaan kertas.",
            "Pencetakan kertas → verifikasi kode digital → keterlambatan persetujuan pejabat.",
            "Kecepatan respons masyarakat → penghapusan jabatan pejabat → efisiensi biaya.",
            "Verifikasi manual → kemudahan akses jarak jauh → penurunan mutu pelayanan.",
        ],
        "Urutan logis dalam paragraf dimulai dari adopsi tanda tangan elektronik, berlanjut ke kecepatan dan keamanan pengesahan, lalu bermuara pada percepatan layanan publik.",
        "Urutan sebab-akibat dalam paragraf",
        "Ikuti alur dari kalimat pertama (pemicu) sampai kalimat terakhir (dampak akhir).",
        "easy",
    ),
    (
        'Bacalah teks berikut!\n\n"Meningkatnya jumlah lansia menuntut penyesuaian fasilitas publik agar lebih ramah usia, seperti ketersediaan jalur landai, pegangan tangan, dan pencahayaan ruang yang merata. Layanan administrasi pun sebaiknya menyediakan loket prioritas dengan petunjuk visual yang jelas agar mudah diikuti tanpa kebingungan. Langkah adaptif ini memastikan warga senior tetap mandiri dan bermartabat dalam mengakses hak-haknya."\n\nIstilah **ramah usia** pada teks tersebut paling dekat maknanya dengan ....',
        "Dirancang aman, mudah diakses, dan nyaman digunakan oleh kelompok lanjut usia.",
        [
            "Dikhususkan hanya bagi pengunjung yang memiliki kartu anggota berbayar.",
            "Ditutup pada malam hari untuk menghindari biaya operasional tambahan.",
            "Dilengkapi layanan hiburan modern agar tampak mewah dan menarik.",
            "Mengutamakan kecepatan antrean dengan menghapus waktu konsultasi.",
        ],
        "Tiga contoh yang disebutkan (jalur landai, pegangan tangan, pencahayaan merata, petunjuk visual jelas) memperjelas arti 'ramah usia'.",
        "Penjelasan makna lewat contoh kontekstual",
        "Cari contoh konkret tepat setelah kata kunci 'seperti...' untuk memastikan arti paling akurat.",
        "easy",
    ),
    (
        'Cermati paragraf berikut!\n\n"Pola komunikasi dua arah antara pimpinan dan staf menciptakan ruang aman untuk menyampaikan kendala lapangan sejak dini. Apabila laporan masalah hanya disambut kemarahan, anggota tim cenderung menyembunyikan risiko hingga berkembang menjadi krisis besar. Sebaliknya, tanggapan terbuka yang berfokus pada solusi membantu organisasi belajar cepat dan mencegah pengulangan kesalahan yang sama."\n\nPernyataan berikut yang **bertentangan** dengan isi paragraf adalah ....',
        "Sikap marah pimpinan ketika mendengar laporan kendala efektif mencegah timbulnya krisis besar.",
        [
            "Komunikasi dua arah membantu mendeteksi masalah lapangan lebih awal.",
            "Ketakutan staf dapat mendorong penyembunyian risiko pekerjaan.",
            "Respons yang berorientasi solusi mempercepat proses belajar organisasi.",
            "Keterbukaan tim membantu mencegah terulangnya kesalahan serupa.",
        ],
        "Teks menyatakan reaksi marah justru mendorong staf menyembunyikan risiko sehingga berujung krisis besar — berkebalikan dengan opsi E.",
        "Deteksi kontradiksi teks",
        "Bandingkan hubungan sebab-akibat opsi dengan paragraf; cari pembalikan efek positif menjadi negatif.",
        "easy",
    ),
    (
        'Bacalah paragraf berikut!\n\n"Festival kuliner tradisional tidak hanya menjadi ajang hiburan akhir pekan, tetapi juga sarana mewariskan pengetahuan resep daerah kepada generasi muda. Ketika cerita di balik bahan pangan lokal diperkenalkan kembali, masyarakat lebih menghargai kerja petani serta kekayaan biodiversitas nusantara. Dari ruang perjumpaan semacam inilah identitas budaya daerah tetap hidup di tengah arus globalisasi."\n\nMakna kata **biodiversitas** dalam paragraf tersebut adalah ....',
        "Keanekaragaman hayati atau ragam jenis bahan alam lokal.",
        [
            "Teknik pengawetan makanan modern menggunakan pendingin listrik.",
            "Sistem pemasaran digital bagi restoran waralaba internasional.",
            "Standar kebersihan dapur yang diawasi petugas kesehatan kota.",
            "Perjanjian perdagangan bebas untuk komoditas ekspor olahan.",
        ],
        "Kata 'biodiversitas' berasal dari bio (kehidupan) dan diversitas (keberagaman), merujuk pada ragam bahan pangan hayati nusantara.",
        "Kosakata baku serapan",
        "Pecah unsur kata serapan: bio = hayati/hidup, diversitas = keanekaragaman.",
        "easy",
    ),
    (
        'Cermati paragraf berikut!\n\n"Keterampilan membaca kritis sangat penting di era banjir informasi digital. Pembaca perlu memeriksa kredibilitas sumber, tanggal penerbitan, serta kesesuaian judul dengan isi artikel sebelum membagikan tautan kepada orang lain. Kebiasaan verifikasi sederhana ini merupakan benteng utama untuk memutus rantai penyebaran hoaks dan misinformasi di ruang publik."\n\nRingkasan paling padat dan akurat untuk paragraf tersebut adalah ....',
        "Verifikasi sumber, tanggal, dan isi artikel diperlukan sebagai bagian membaca kritis untuk mencegah penyebaran hoaks.",
        [
            "Seluruh informasi di internet pasti merupakan hoaks sehingga tidak perlu dibaca.",
            "Judul artikel yang panjang selalu mencerminkan kredibilitas sumber berita resmi.",
            "Tanggal penerbitan merupakan satu-satunya syarat untuk memastikan kebenaran berita.",
            "Membagikan tautan lebih cepat kepada keluarga dapat meningkatkan literasi digital.",
        ],
        "Ringkasan akurat memadukan ketiga komponen utama paragraf: membaca kritis, langkah verifikasi, dan tujuan memutus rantai hoaks.",
        "Meringkas paragraf secara utuh",
        "Ringkasan yang baik mempertahankan hubungan sebab-tujuan tanpa menghilangkan elemen kunci teks.",
        "easy",
    ),
    (
        'Bacalah paragraf berikut!\n\n"Pembangunan jembatan penghubung antar-pulau memang memerlukan biaya investasi yang sangat besar pada tahap awal. Namun, penghematan waktu tempuh distribusi logistik dan terbukanya akses pendidikan serta kesehatan bagi ribuan warga memberikan manfaat ekonomi sosial jangka panjang. Oleh karena itu, kelayakan proyek infrastruktur publik tidak cukup dinilai hanya dari keuntungan finansial jangka pendek."\n\nSimpulan penulis mengenai penilaian proyek infrastruktur publik adalah ....',
        "Proyek infrastruktur harus mempertimbangkan dampak ekonomi dan sosial jangka panjang, bukan semata laba finansial singkat.",
        [
            "Jembatan antar-pulau tidak pernah layak dibangun karena biayanya mahal.",
            "Waktu tempuh distribusi logistik tidak memengaruhi biaya hidup masyarakat.",
            "Keuntungan finansial jangka pendek adalah satu-satunya tolok ukur kelayakan proyek.",
            "Akses pendidikan dan kesehatan tidak berkaitan dengan keberadaan infrastruktur.",
        ],
        "Kalimat penutup merangkum argumen bahwa manfaat jangka panjang bagi masyarakat jauh melampaui hitungan laba cepat.",
        "Menarik simpulan argumentatif",
        "Perhatikan kalimat setelah konjungsi 'oleh karena itu' karena memuat posisi akhir penulis.",
        "medium",
    ),
    (
        'Cermati paragraf berikut!\n\n"Kerja bakti rutin membersihkan saluran air menjelang musim hujan memberikan dua manfaat sekaligus. Secara teknis, aliran air menjadi lancar sehingga risiko genangan di jalan permukiman dapat diminimalkan. Secara sosial, kegiatan bersama ini mempererat kedekatan antarwarga yang selama hari kerja sibuk dengan aktivitas masing-masing."\n\nKalimat penjelas yang menggambarkan manfaat **sosial** adalah ....',
        "Kegiatan bersama ini mempererat kedekatan antarwarga yang selama hari kerja sibuk dengan aktivitas masing-masing.",
        [
            "Kerja bakti rutin membersihkan saluran air menjelang musim hujan.",
            "Secara teknis, aliran air menjadi lancar.",
            "Risiko genangan di jalan permukiman dapat diminimalkan.",
            "Membersihkan saluran air hanya efektif jika memakai alat berat modern.",
        ],
        "Kalimat ketiga secara eksplisit menggunakan penanda 'secara sosial' untuk menerangkan dampak hubungan antarwarga.",
        "Memilah gagasan penjelas spesifik",
        "Gunakan kata penanda kategori ('secara teknis' vs 'secara sosial') sebagai petunjuk cepat.",
        "easy",
    ),
    (
        'Bacalah teks berikut!\n\n"Banyak dokumen sejarah daerah mulai rapuh dimakan usia karena tersimpan di ruang dengan kelembapan tinggi. Upaya digitalisasi melalui pemindaian beresolusi tinggi memungkinkan masyarakat dan peneliti tetap mempelajari isinya tanpa terus-menerus menyentuh naskah asli. Dengan cara ini, pelestarian fisik dan penyebaran pengetahuan dapat berjalan beriringan."\n\nMasalah pokok yang melatarbelakangi upaya digitalisasi dokumen sejarah dalam teks tersebut adalah ....',
        "Kerapuhan dokumen sejarah akibat penyimpanan di ruang berkelembapan tinggi.",
        [
            "Kurangnya minat peneliti untuk membaca buku cetak berbahasa Indonesia.",
            "Tingginya biaya pencetakan ulang majalah sejarah di perpustakaan kota.",
            "Larangan pemerintah daerah membuka arsip sejarah kepada publik umum.",
            "Penghapusan mata pelajaran sejarah di tingkat sekolah menengah.",
        ],
        "Kalimat pertama langsung memaparkan akar masalah: dokumen mulai rapuh karena kelembapan tinggi.",
        "Identifikasi latar belakang masalah",
        "Masalah pokok biasanya muncul di kalimat awal sebelum kalimat solusi ('upaya...').",
        "easy",
    ),
    (
        'Cermati paragraf berikut!\n\n"Pemberian umpan balik yang konstruktif kepada bawahan sebaiknya dilakukan secara pribadi dan berfokus pada perilaku kerja yang spesifik. Kritik yang disampaikan di hadapan umum cenderung menimbulkan rasa malu sehingga menghambat keterbukaan pegawai untuk memperbaiki kinerja. Sebaliknya, percakapan empat mata yang santun mendorong rasa tanggung jawab tanpa meruntuhkan kepercayaan diri."\n\nPernyataan yang dapat disimpulkan mengenai etika pemberian kritik di tempat kerja adalah ....',
        "Kritik disampaikan secara privat, spesifik pada perilaku, dan santun agar pegawai terdorong memperbaiki diri.",
        [
            "Kritik keras di depan seluruh rapat mempercepat peningkatan kepercayaan diri tim.",
            "Umpan balik sebaiknya bersifat umum dan menyerang karakter pribadi pegawai.",
            "Pimpinan perlu menghindari pembahasan kekurangan kerja sama sekali.",
            "Percakapan empat mata hanya diperlukan ketika pegawai hendak diberhentikan.",
        ],
        "Teks membandingkan kritik di depan umum (negatif) dengan umpan balik pribadi yang fokus perilaku dan santun (positif).",
        "Kesimpulan etis berbasis teks",
        "Rangkum prinsip yang dianjurkan penulis sekaligus hindari bentuk ekstrem yang tak disebutkan.",
        "easy",
    ),
    (
        'Bacalah paragraf berikut!\n\n"Diversifikasi pangan lokal seperti sagu, ubi jalar, dan jagung penting untuk mengurangi ketergantungan masyarakat pada satu jenis bahan pokok. Selain memperkuat ketahanan pangan nasional saat pasokan beras terganggu cuaca ekstrem, pengolahan pangan lokal juga membuka pasar baru bagi petani daerah. Inovasi resep modern dapat meningkatkan daya tarik pangan lokal di kalangan generasi muda."\n\nFrasa **diversifikasi pangan** pada paragraf tersebut berarti ....',
        "Penganekaragaman jenis sumber makanan pokok masyarakat.",
        [
            "Pembatasan konsumsi karbohidrat hanya dari satu komoditas impor.",
            "Penyeragaman menu makan siang di seluruh sekolah nasional.",
            "Penghentian produksi beras di wilayah sentra pertanian pulau Jawa.",
            "Kenaikan harga jual jagung dan sagu di pasar tradisional.",
        ],
        "Konteks langsung memberi contoh sagu, ubi jalar, dan jagung untuk mengurangi ketergantungan pada satu bahan pokok (beras).",
        "Makna istilah 'diversifikasi'",
        "Diversifikasi = penganekaragaman; lawan katanya adalah ketergantungan tunggal/monokultur.",
        "easy",
    ),
    (
        'Cermati paragraf berikut!\n\n"Pemanfaatan panel surya atap di fasilitas pelayanan umum terpencil membantu mengatasi kendala pasokan listrik yang kerap terputus. Dengan pasokan daya yang lebih stabil, lemari pendingin vaksin di puskesmas pembantu dapat berfungsi optimal selama dua puluh empat jam. Inovasi energi bersih ini sekaligus menekan biaya bahan bakar generator diesel setiap bulan."\n\nManfaat ganda pemanfaatan panel surya atap dalam paragraf tersebut adalah ....',
        "Menjaga stabilitas operasional layanan vital seperti penyimpanan vaksin sekaligus menghemat biaya bahan bakar.",
        [
            "Menghapus kebutuhan tenaga medis di seluruh puskesmas pembantu.",
            "Menurunkan tarif retribusi rawat inap pasien di rumah sakit kabupaten.",
            "Mengganti seluruh jaringan jalan darat dengan jalur transportasi udara.",
            "Menambah konsumsi bahan bakar generator diesel pada musim kemarau.",
        ],
        "Kalimat kedua menyoroti manfaat layanan kesehatan (pendingin vaksin stabil) dan kalimat ketiga menyoroti efisiensi biaya bahan bakar.",
        "Menemukan dua manfaat utama teks",
        "Hitung aspek manfaat yang diulas di kalimat penjelas (operasional + finansial).",
        "easy",
    ),
    (
        'Bacalah teks berikut!\n\n"Penulisan pengumuman publik yang terlalu panjang dan penuh istilah hukum sering membuat masyarakat salah menangkap syarat administrasi. Akibatnya, pemohon kerap bolak-balik mengurus berkas karena dokumen yang dibawa kurang lengkap. Penyederhanaan bahasa pengumuman ke dalam poin-poin ringkas akan menghemat waktu warga sekaligus meringankan beban petugas loket."\n\nHubungan sebab-akibat yang paling tepat sesuai paragraf tersebut adalah ....',
        "Pengumuman rumit memicu salah paham syarat, sehingga pemohon bolak-balik mengurus berkas.",
        [
            "Bahasa pengumuman ringkas memperbanyak jumlah istilah hukum pada formulir.",
            "Kelengkapan berkas pemohon menyebabkan bahasa pengumuman menjadi panjang.",
            "Beban petugas loket berkurang apabila masyarakat tidak membaca pengumuman.",
            "Kesalahan petugas loket terjadi karena pemohon enggan menggunakan bahasa daerah.",
        ],
        "Teks memaparkan sebab (pengumuman panjang & penuh jargon) → akibat (salah paham syarat & bolak-balik urus berkas).",
        "Analisis kausalitas teks",
        "Perhatikan kata penghubung kausalitas 'akibatnya' untuk memetakan sebab sebelum dan akibat sesudah.",
        "easy",
    ),
    (
        'Cermati paragraf berikut!\n\n"Ketersediaan jalur sepeda yang terpisah dan aman mampu mendorong warga memilih kendaraan ramah lingkungan untuk jarak pendek. Tanpa perlindungan fisik dari arus kendaraan bermotor, jalur yang hanya ditandai cat tipis sering kali tidak dimanfaatkan karena dianggap berisiko. Oleh sebab itu, kesungguhan perencanaan kota menentukan apakah fasilitas tersebut benar-benar berfungsi atau sekadar pajangan."\n\nSikap penulis terhadap jalur sepeda yang hanya ditandai cat tipis adalah ....',
        "Kritis, karena dinilai belum cukup aman sehingga jarang dimanfaatkan warga.",
        [
            "Sangat mendukung, karena jauh lebih indah dibanding pembatas fisik.",
            "Netral, karena tidak berkaitan dengan keselamatan pengendara sepeda.",
            "Menolak seluruh pembangunan jalur sepeda di wilayah perkotaan.",
            "Yakin bahwa cat tipis otomatis menghentikan kendaraan bermotor masuk jalur.",
        ],
        "Penulis mengkritik desain setengah hati (hanya cat tipis tanpa pembatas fisik) yang tidak menjamin keamanan pengendara.",
        "Mengidentifikasi sikap penulis",
        "Lihat kata bermuatan nilai seperti 'berisiko', 'tidak dimanfaatkan', dan 'sekadar pajangan'.",
        "medium",
    ),
]


def main():
    data = json.loads(PATH.read_text(encoding="utf-8"))
    seen_exp = set()
    dup_ids = []
    for q in data:
        ek = " ".join(b.get("value", "") for b in q["explanation"]["content"]).strip()
        if ek in seen_exp:
            dup_ids.append(q["id"])
        else:
            seen_exp.add(ek)

    print(f"Found {len(dup_ids)} duplicate items vs {len(ITEMS)} replacements")
    assert len(dup_ids) == len(ITEMS), f"Mismatch: {len(dup_ids)} vs {len(ITEMS)}"

    letters = ["A", "B", "C", "D", "E"]
    cur_dist = Counter(q["correct_answer"] for q in data if q["id"] not in dup_ids)
    repl_map = {}
    for qid, item in zip(dup_ids, ITEMS):
        ans = min(letters, key=lambda l: (cur_dist[l], l))
        cur_dist[ans] += 1
        repl_map[qid] = (item, ans)

    updated = []
    for q in data:
        if q["id"] in repl_map:
            stem, correct, dists, exp, kc, tip, diff = repl_map[q["id"]][0]
            ans = repl_map[q["id"]][1]
            c_idx = letters.index(ans)
            opts = []
            di = 0
            for i, l in enumerate(letters):
                val = correct if i == c_idx else dists[di]
                if i != c_idx:
                    di += 1
                opts.append({"id": l, "content": [{"type": "text", "value": val}]})
            nq = dict(q)
            nq["difficulty"] = diff
            nq["question"] = {"type": "text", "content": [{"type": "text", "value": stem}]}
            nq["options"] = opts
            nq["correct_answer"] = ans
            nq["explanation"] = {
                "content": [{"type": "text", "value": exp}],
                "key_concept": kc,
                "tip": tip,
            }
            updated.append(nq)
        else:
            updated.append(q)

    # Verify zero duplicates
    ec = Counter(" ".join(b.get("value", "") for b in q["explanation"]["content"]).strip() for q in updated)
    sc = Counter(" ".join(b.get("value", "") for b in q["question"]["content"]).strip() for q in updated)
    assert sum(v - 1 for v in ec.values() if v > 1) == 0, "Duplicate explanation!"
    assert sum(v - 1 for v in sc.values() if v > 1) == 0, "Duplicate stem!"

    PATH.write_text(json.dumps(updated, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Replaced {len(repl_map)} items in {PATH}")
    print("TWK-BI answer dist:", dict(sorted(Counter(q["correct_answer"] for q in updated).items())))
    print("rep_exp=0, rep_stem=0")


if __name__ == "__main__":
    main()
