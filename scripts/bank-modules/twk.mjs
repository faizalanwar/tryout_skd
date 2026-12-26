/**
 * Original TWK question bank aligned strictly with KepmenPANRB 674/2026
 * (Lampiran I, Bagian F, angka 1):
 * 1. Nasionalisme (6 per tryout = 150)
 * 2. Integritas (6 per tryout = 150)
 * 3. Bela Negara (6 per tryout = 150)
 * 4. Empat Konsensus Kebangsaan (6 per tryout = 150)
 * 5. Bahasa Indonesia (6 per tryout = 150)
 *
 * Uses rich, distinct Indonesian public-service scenarios and policy dilemmas
 * with varied question formulations and zero duplicate stems.
 */

const OPTS = ['A', 'B', 'C', 'D', 'E'];

const TWK_POOLS = {
  TWK_NASIONALISME: {
    name: 'Nasionalisme',
    indicators: [
      'Cinta tanah air',
      'Kesadaran berbangsa dan bernegara',
      'Penghargaan terhadap keberagaman',
      'Persatuan dan kesatuan',
      'Cita-cita dan tujuan nasional',
      'Identitas nasional'
    ],
    scenarios: [
      {
        ctx: 'pengadaan seragam dinas dari tenun UMKM lokal dibandingkan produk impor berharga lebih murah',
        focus: 'mengutamakan produk dalam negeri demi kemandirian ekonomi nasional',
        correct: 'Mendorong penggunaan produk UMKM lokal sambil memastikan standar mutu serta transparansi pengadaan.',
        wrong: [
          'Memilih produk impor semata karena efisiensi biaya jangka pendek tanpa menilai dampak lokal.',
          'Menunda seluruh pengadaan hingga ada instruksi tertulis dari kementerian pusat.',
          'Membebankan pemilihan bahan sepenuhnya kepada rekanan tanpa kriteria identitas nasional.',
          'Membuat dua standar seragam berbeda bagi pegawai senior dan pegawai baru.'
        ],
        exp: 'Nasionalisme dalam peran ASN diwujudkan dengan cinta tanah air melalui dukungan terhadap ekonomi dan karya anak bangsa secara akuntabel.'
      },
      {
        ctx: 'munculnya ketegangan antarwarga berbeda latar budaya menjelang perayaan hari besar nasional di tingkat kelurahan',
        focus: 'memperkuat persatuan serta penghargaan terhadap keberagaman',
        correct: 'Memfasilitasi dialog terbuka tokoh masyarakat guna menyusun agenda perayaan bersama yang inklusif.',
        wrong: [
          'Membatalkan perayaan hari besar nasional tanpa melibatkan perwakilan warga.',
          'Memilih hanya satu kelompok mayoritas sebagai penanggung jawab penuh kegiatan.',
          'Menyerahkan penyelesaian sepenuhnya kepada media sosial agar dinilai masyarakat luas.',
          'Membiarkan tiap kelompok mengadakan kegiatan terpisah tanpa koordinasi bersama.'
        ],
        exp: 'Penghargaan terhadap keberagaman dan upaya menjaga persatuan merupakan inti kesadaran berbangsa serta identitas nasional Indonesia.'
      },
      {
        ctx: 'rencana penempatan pegawai baru di wilayah kepulauan terluar yang memiliki keterbatasan fasilitas',
        focus: 'kesadaran berbangsa dan komitmen pemerataan pembangunan nasional',
        correct: 'Menerima penugasan dengan penuh kesadaran bahwa seluruh wilayah Indonesia memiliki hak layanan yang setara.',
        wrong: [
          'Mengajukan perpindahan segera agar tetap bekerja di kota asal dengan fasilitas lengkap.',
          'Menjalani tugas sekadar menggugurkan kewajiban administratif tanpa inovasi layanan.',
          'Menunggu rekan lain menunjukkan hasil kerja terlebih dahulu sebelum aktif bertugas.',
          'Meminta tunjangan tambahan di luar ketentuan sebelum berangkat ke lokasi tugas.'
        ],
        exp: 'Kesediaan melayani di seluruh pelosok Nusantara mencerminkan cinta tanah air serta tekad mewujudkan tujuan nasional berupa keadilan sosial.'
      },
      {
        ctx: 'pembangunan portal layanan publik yang belum menyediakan penjelasan dengan bahasa yang mudah dipahami warga daerah',
        focus: 'memastikan akses setara bagi seluruh elemen bangsa tanpa meninggalkan identitas kebangsaan',
        correct: 'Menyajikan panduan dalam Bahasa Indonesia yang jelas disertai pendampingan kontekstual bagi warga setempat.',
        wrong: [
          'Mewajibkan seluruh pengguna memahami istilah teknis berbahasa asing sejak halaman awal.',
          'Menyediakan layanan digital hanya untuk masyarakat perkotaan yang terbiasa daring.',
          'Menghapus Bahasa Indonesia dari antarmuka agar terlihat lebih modern secara global.',
          'Membatasi akses layanan daring hanya pada jam tertentu tanpa informasi resmi.'
        ],
        exp: 'Identitas nasional dan persatuan diperkuat ketika layanan negara inklusif, menggunakan Bahasa Indonesia secara baik, dan menghormati kondisi warga.'
      },
      {
        ctx: 'diskusi tim perumusan program pemuda daerah yang mulai didominasi kepentingan kelompok kedaerahan tertentu',
        focus: 'menempatkan cita-cita dan tujuan nasional di atas kepentingan sektoral',
        correct: 'Mengarahkan kembali rumusan program agar berpijak pada tujuan kebangsaan dan manfaat lintas daerah.',
        wrong: [
          'Mengikuti usulan kelompok terkuat supaya rapat cepat selesai tanpa perdebatan.',
          'Menghentikan seluruh program pemuda untuk menghindari perbedaan pendapat.',
          'Menyetujui pembagian anggaran secara tidak merata sesuai jumlah perwakilan hadir.',
          'Menyimpan keberatan pribadi tanpa menyampaikannya dalam forum resmi.'
        ],
        exp: 'Kesadaran bernegara menuntut ASN mendahulukan kepentingan bangsa dan tujuan nasional di atas kepentingan sempit kelompok.'
      },
      {
        ctx: 'upaya pelestarian kesenian tradisional daerah di tengah derasnya arus budaya populer asing di kalangan pelajar',
        focus: 'merawat identitas nasional tanpa menutup diri terhadap perkembangan zaman',
        correct: 'Mengemas kesenian daerah dalam media digital kreatif agar tetap relevan bagi generasi muda.',
        wrong: [
          'Melarang seluruh akses pelajar terhadap produk budaya luar negeri secara sepihak.',
          'Membiarkan kesenian tradisional punah karena dianggap tidak lagi sesuai selera pasar.',
          'Mengganti seluruh kurikulum muatan lokal dengan materi tren hiburan global.',
          'Menjadikan kesenian tradisional eksklusif hanya untuk kalangan peneliti tertentu.'
        ],
        exp: 'Nasionalisme yang sehat merawat identitas budaya bangsa secara terbuka dan adaptif terhadap perkembangan zaman.'
      }
    ],
    settings: [
      'Kantor Kecamatan', 'Pemerintah Kabupaten', 'Balai Layanan Terpadu', 'Dinas Pendidikan Daerah',
      'Unit Kerja Pelayanan', 'Forum Musyawarah Warga', 'Kantor Wilayah Provinsi', 'Lembaga Diklat Daerah',
      'Sekretariat Daerah', 'Dinas Pariwisata & Budaya', 'Unit Pengadaan Barang', 'Pusat Informasi Publik',
      'Balai Pemberdayaan Masyarakat', 'Dinas Koperasi & UMKM', 'Kantor Perwakilan Wilayah'
    ]
  },

  TWK_INTEGRITAS: {
    name: 'Integritas',
    indicators: [
      'Kejujuran',
      'Tanggung jawab',
      'Konsistensi',
      'Keteguhan moral',
      'Keselarasan pikiran, perkataan, sikap, dan tindakan',
      'Kepentingan bangsa dan negara'
    ],
    scenarios: [
      {
        ctx: 'rekan kerja menawarkan bingkisan bernilai tinggi sebagai tanda terima kasih usai berkas izin usaha selesai diperiksa',
        focus: 'menolak gratifikasi dan menjaga kejujuran pelayanan publik',
        correct: 'Menolak secara sopan, menjelaskan aturan netralitas layanan, dan melaporkan tawaran sesuai mekanisme.',
        wrong: [
          'Menerima bingkisan tersebut karena berkas sudah diproses sesuai prosedur yang berlaku.',
          'Menyuruh rekan lain menerima bingkisan agar tidak terlihat langsung oleh pimpinan.',
          'Menerima sebagian isi bingkisan dengan alasan menghormati niat baik pemohon.',
          'Meminta pemohon mengirimkannya ke alamat rumah pribadi di luar jam kantor.'
        ],
        exp: 'Integritas ASN menuntut keteguhan moral dan kejujuran dengan menolak segala bentuk gratifikasi yang berpotensi mencederai objektivitas layanan.'
      },
      {
        ctx: 'ditemukan selisih kecil pada laporan realisasi kegiatan yang sudah terlanjur ditandatangani sebelum dikirim ke atasan',
        focus: 'tanggung jawab dan keselarasan antara data fakta dengan laporan tertulis',
        correct: 'Segera mengakui kekeliruan, memperbaiki angka berdasarkan bukti riil, dan menginformasikan kepada atasan.',
        wrong: [
          'Menutupi selisih tersebut dengan mengubah rincian belanja fiktif agar laporan tampak seimbang.',
          'Tetap mengirim laporan lama sambil berharap tidak ada pemeriksaan lanjutan.',
          'Menyalahkan staf administrasi tanpa memeriksa ulang tanggung jawab diri sendiri.',
          'Menunggu laporan dikembalikan inspektorat baru melakukan perbaikan angka.'
        ],
        exp: 'Integritas tercermin dari keberanian mengakui kesalahan, bertanggung jawab atas koreksi, dan menjaga konsistensi antara fakta serta laporan.'
      },
      {
        ctx: 'seorang kerabat dekat meminta berkas permohonannya didahulukan melewati antrean masyarakat lain',
        focus: 'konsistensi menerapkan aturan secara adil demi kepentingan publik',
        correct: 'Menolak permintaan khusus dengan santun dan memproses berkas sesuai nomor urut yang berlaku.',
        wrong: [
          'Memproses berkas kerabat saat istirahat agar tidak disaksikan pengantre lainnya.',
          'Menyuruh petugas lain melayani kerabat secara diam-diam tanpa antrean.',
          'Mendahulukan berkas karena hubungan keluarga dianggap layak diprioritaskan.',
          'Meminta kerabat kembali esok hari untuk langsung masuk lewat pintu belakang.'
        ],
        exp: 'Keselarasan antara perkataan, sikap, dan tindakan menuntut penerapan aturan yang konsisten tanpa favoritisme.'
      },
      {
        ctx: 'atasan meminta tanda tangan persetujuan terhadap berita acara serah terima barang yang fisiknya belum tiba lengkap',
        focus: 'keteguhan moral dan kepatuhan pada fakta hukum administrasi',
        correct: 'Menyampaikan secara profesional bahwa penandatanganan hanya dapat dilakukan setelah barang lengkap terverifikasi.',
        wrong: [
          'Langsung menandatangani demi menjaga hubungan baik dengan atasan di unit kerja.',
          'Menandatangani dengan memberi tanggal mundur sesuai permintaan rekanan penyedia.',
          'Meminta staf bawahan yang menandatangani agar risiko tidak melekat pada diri sendiri.',
          'Menyetujui berita acara dengan catatan lisan tanpa dokumentasi kekurangan barang.'
        ],
        exp: 'Integritas mencegah manipulasi dokumen negara; keputusan resmi harus selalu selaras dengan kondisi faktual demi kepentingan bangsa dan negara.'
      },
      {
        ctx: 'penggunaan kendaraan operasional kantor oleh rekan untuk keperluan wisata keluarga di akhir pekan',
        focus: 'menjaga amanah aset negara dan keberanian mengingatkan secara etis',
        correct: 'Mengingatkan bahwa fasilitas dinas khusus untuk tugas resmi dan menempuh jalur pelaporan bila tetap diabaikan.',
        wrong: [
          'Membiarkan hal tersebut karena menganggap tidak merugikan anggaran pribadi.',
          'Ikut memanfaatkan kendaraan dinas pada kesempatan berikutnya agar terasa adil.',
          'Menyebarkan foto kendaraan tersebut ke grup publik tanpa klarifikasi internal.',
          'Menutupi peminjaman tersebut dalam log perjalanan kendaraan kantor.'
        ],
        exp: 'Tanggung jawab atas aset negara menuntut kejujuran pencatatan dan ketegasan menjaga etika penggunaan fasilitas publik.'
      },
      {
        ctx: 'tekanan jadwal ketat membuat sebagian tim mengusulkan menyalin laporan tahun lalu tanpa memverifikasi data lapangan',
        focus: 'kejujuran akademik/administratif dan tanggung jawab hasil kerja',
        correct: 'Menolak penyalinan data lama dan menyusun pembagian kerja terfokus agar data aktual tetap terverifikasi.',
        wrong: [
          'Menyetujui penyalinan selama tanggal dan nama pejabat di sampul laporan diperbarui.',
          'Menyerahkan laporan lama sepenuhnya dengan alasan keterbatasan waktu pengerjaan.',
          'Mengubah angka tahun lalu secara perkiraan agar terlihat berbeda dari laporan lama.',
          'Membiarkan tim bekerja sendiri tanpa mengambil sikap terhadap keaslian data.'
        ],
        exp: 'Konsistensi dan kejujuran dalam penyajian data menjadi dasar akuntabilitas kebijakan yang berpihak pada kepentingan masyarakat.'
      }
    ],
    settings: [
      'Unit Layanan Perizinan', 'Bagian Keuangan Daerah', 'Tim Pengadaan Barang', 'Kantor Pertanahan',
      'Subbagian Umum & Aset', 'Inspektorat Pembantu', 'Seksi Verifikasi Data', 'Dinas Sosial Daerah',
      'Kantor Pelayanan Pajak', 'Sekretariat Panitia', 'Unit Pengawasan Internal', 'Balai Uji Mutu',
      'Biro Perencanaan', 'Bagian Kepegawaian', 'Kantor Kecamatan'
    ]
  },

  TWK_BELA_NEGARA: {
    name: 'Bela Negara',
    indicators: [
      'Kecintaan kepada tanah air',
      'Kesadaran berbangsa dan bernegara',
      'Kesetiaan kepada Pancasila',
      'Kerelaan berkorban',
      'Kemampuan awal bela negara',
      'Peran dalam menjaga kedaulatan, keutuhan wilayah, dan keselamatan bangsa'
    ],
    scenarios: [
      {
        ctx: 'beredarnya kabar bohong mengenai pencemaran air bersih yang memicu kepanikan warga sekitar instalasi publik',
        focus: 'peran nonmiliter menjaga ketenangan dan keselamatan bangsa di ruang digital',
        correct: 'Memverifikasi informasi melalui otoritas berwenang, menyebarkan klarifikasi resmi, dan mengimbau warga tetap tenang.',
        wrong: [
          'Meneruskan pesan berantai tersebut ke seluruh kontak agar masyarakat segera waspada.',
          'Membalas pesan dengan komentar emosional tanpa mencantumkan data resmi.',
          'Mengabaikan isu tersebut karena bukan bagian dari tugas teknis pribadi.',
          'Menyarankan warga memblokir seluruh kanal komunikasi pemerintah daerah.'
        ],
        exp: 'Bela negara di era modern mencakup menjaga ketahanan informasi, menangkal disinformasi, dan melindungi keselamatan masyarakat.'
      },
      {
        ctx: 'terjadinya bencana banjir yang memutus akses layanan dasar ketika hari libur akhir pekan',
        focus: 'kerelaan berkorban dan kesiapsiagaan demi keselamatan masyarakat',
        correct: 'Menyatakan siap membantu sesuai kapasitas koordinasi tanggap darurat demi kelancaran bantuan warga.',
        wrong: [
          'Menunda keterlibatan hingga hari kerja aktif dimulai kembali.',
          'Menunggu instruksi tertulis berjenjang meskipun situasi warga sedang mendesak.',
          'Berangkat sendiri tanpa berkoordinasi dengan posko darurat setempat.',
          'Membagikan dokumentasi lokasi bencana tanpa mengutamakan keselamatan diri dan warga.'
        ],
        exp: 'Kerelaan berkorban waktu dan tenaga untuk membantu sesama saat krisis merupakan wujud nyata bela negara dan keselamatan bangsa.'
      },
      {
        ctx: 'ditemukannya praktik kebocoran dokumen teknis strategis yang dapat membahayakan kedaulatan layanan publik',
        focus: 'kewaspadaan dan perlindungan kepentingan nasional terhadap ancaman siber',
        correct: 'Segera melaporkan insiden ke tim keamanan informasi serta mengamankan akses sesuai prosedur penanganan insiden.',
        wrong: [
          'Menghapus catatan aktivitas sistem agar kebocoran tidak terdeteksi pihak lain.',
          'Membahas detail celah keamanan tersebut pada forum terbuka di internet.',
          'Menunggu sampai kerusakan semakin luas baru menginformasikan kepada pimpinan.',
          'Mengunduh salinan tambahan ke perangkat pribadi untuk disimpan sendiri.'
        ],
        exp: 'Menjaga kerahasiaan data strategis dan keamanan siber instansi merupakan bagian langsung dari menjaga kedaulatan dan keutuhan negara.'
      },
      {
        ctx: 'pelatihan kebugaran fisik dan disiplin kerja guna menunjang tugas lapangan di daerah rawan',
        focus: 'kemampuan awal bela negara secara fisik dan psikis',
        correct: 'Menjaga kesehatan jasmani, ketangguhan mental, dan kedisiplinan kerja secara berkelanjutan.',
        wrong: [
          'Menganggap kemampuan bela negara hanya relevan bagi personel bersenjata.',
          'Mengikuti latihan fisik hanya bila diwajibkan sebagai syarat kenaikan pangkat.',
          'Menghindari pembinaan mental karena dianggap tidak terkait administrasi kantor.',
          'Mengutamakan jam lembur tanpa memperhatikan kebugaran dan keselamatan kerja.'
        ],
        exp: 'Kemampuan awal bela negara meliputi kesiapan fisik, kesehatan mental, disiplin, dan kecakapan menghadapi situasi darurat.'
      },
      {
        ctx: 'kelompok tertentu mengajak rekan kerja mengabaikan peraturan negara karena dianggap tidak sesuai agenda mereka',
        focus: 'kesetiaan kepada Pancasila dan keteguhan menjaga keutuhan negara',
        correct: 'Menolak ajakan tersebut secara tegas, berpegang pada konstitusi, dan melaporkan sesuai jalur kelembagaan.',
        wrong: [
          'Bersikap netral dengan tidak menolak maupun menerima demi menjaga kenyamanan pertemanan.',
          'Ikut hadir dalam pertemuan tertutup kelompok tersebut atas dasar rasa penasaran.',
          'Membiarkan penyebaran paham tersebut berlangsung di lingkungan kantor.',
          'Membalas dengan ujaran kebencian agar kelompok tersebut merasa tertekan.'
        ],
        exp: 'Kesetiaan kepada Pancasila dan kesiapan menolak paham yang mengancam keutuhan negara adalah pilar utama bela negara.'
      },
      {
        ctx: 'ketika pelaksanaan upacara kebangsaan dan kegiatan penghormatan simbol negara di lingkungan instansi',
        focus: 'kesadaran berbangsa dan rasa hormat terhadap identitas kedaulatan negara',
        correct: 'Mengikuti dengan tertib, khidmat, dan memaknainya sebagai penguatan komitmen pengabdian kepada bangsa.',
        wrong: [
          'Hadir sekadar untuk mengisi daftar absensi sambil menggunakan ponsel selama upacara.',
          'Menghindari upacara dengan alasan sedang menyelesaikan pekerjaan rutin.',
          'Menganggap penghormatan terhadap simbol negara sudah tidak relevan di era digital.',
          'Menunjukkan sikap tidak tertib selama kegiatan berlangsung di lapangan.'
        ],
        exp: 'Menghormati simbol negara dengan kesadaran penuh menumbuhkan kecintaan kepada tanah air serta kesadaran berbangsa dan bernegara.'
      }
    ],
    settings: [
      'Posko Siaga Daerah', 'Unit Keamanan Informasi', 'Kantor Camat Perbatasan', 'Balai Pelatihan Sipil',
      'Satuan Tugas Layanan', 'Dinas Ketahanan Pangan', 'Kantor Pelabuhan Laut', 'Tim Reaksi Cepat',
      'Pusat Data Daerah', 'Kantor Wilayah Kerja', 'Lingkungan Pemukiman', 'Unit Komunikasi Publik',
      'Balai Konservasi Alam', 'Dinas Kesehatan', 'Sekretariat Bersama'
    ]
  },

  TWK_PILAR_NEGARA: {
    name: 'Empat Konsensus Kebangsaan',
    indicators: [
      'Pancasila sebagai dasar dan ideologi negara',
      'UUD NRI 1945 sebagai hukum dasar tertulis',
      'NKRI sebagai bentuk negara',
      'Bhinneka Tunggal Ika sebagai semboyan negara dan landasan persatuan'
    ],
    scenarios: [
      {
        ctx: 'penyusunan kebijakan daerah yang awalnya hanya menguntungkan kelompok ekonomi kuat di pusat kota',
        focus: 'pengamalan Pancasila sebagai dasar negara, khususnya keadilan sosial',
        correct: 'Meninjau ulang rancangan agar menjamin pemerataan manfaat dan keadilan sosial bagi seluruh lapisan masyarakat.',
        wrong: [
          'Tetap mengesahkan kebijakan karena menyumbang pendapatan asli daerah dalam jumlah besar.',
          'Mengecualikan wilayah pinggiran hingga infrastruktur pusat kota selesai seluruhnya.',
          'Menyerahkan penyusunan kebijakan sepenuhnya kepada pihak investor besar.',
          'Membatalkan seluruh program pembangunan tanpa mengusulkan alternatif adil.'
        ],
        exp: 'Pancasila sebagai dasar dan ideologi negara mewajibkan setiap kebijakan publik mewujudkan keadilan sosial bagi seluruh rakyat Indonesia.'
      },
      {
        ctx: 'tim penyusun peraturan teknis menemukan rancangan pasal yang bertentangan dengan ketentuan UUD NRI 1945',
        focus: 'kedudukan UUD NRI 1945 sebagai hukum dasar tertulis tertinggi',
        correct: 'Menyelaraskan rancangan pasal tersebut agar tunduk dan sejalan dengan norma UUD NRI 1945.',
        wrong: [
          'Tetap memberlakukan pasal tersebut karena disusun demi kebutuhan praktis jangka pendek.',
          'Menunggu munculnya sengketa hukum terlebih dahulu sebelum melakukan revisi.',
          'Mengganti rujukan hukum dasar tertulis dengan kebiasaan lisan di unit kerja.',
          'Mengabaikan catatan harmonisasi hukum agar target jadwal tercapai.'
        ],
        exp: 'Sebagai hukum dasar tertulis, UUD NRI 1945 menjadi landasan dan batas tertinggi bagi seluruh peraturan perundang-undangan di bawahnya.'
      },
      {
        ctx: 'perbedaan pandangan tajam antarkomunitas daerah terkait pembagian kewenangan layanan lintas perbatasan wilayah',
        focus: 'menjaga keutuhan bentuk negara kesatuan (NKRI)',
        correct: 'Mendorong koordinasi lintas daerah dalam kerangka satu kesatuan wilayah hukum dan pelayanan NKRI.',
        wrong: [
          'Mewajibkan pemisahan total sistem layanan sehingga warga daerah tetangga tidak dapat mengakses.',
          'Menganggap daerah memiliki kedaulatan penuh yang terlepas dari kebijakan nasional.',
          'Mengabaikan kepentingan masyarakat perbatasan demi menjaga ego kewilayahan.',
          'Menghentikan layanan publik di wilayah perbatasan hingga batas waktu tidak ditentukan.'
        ],
        exp: 'Bentuk NKRI menegaskan bahwa otonomi daerah berjalan dalam satu kesatuan negara, bukan pemisahan kedaulatan wilayah.'
      },
      {
        ctx: 'musyawarah penentuan lokasi fasilitas umum yang melibatkan warga dari berbagai suku, agama, dan profesi',
        focus: 'penerapan Bhinneka Tunggal Ika sebagai landasan persatuan dalam keberagaman',
        correct: 'Mengutamakan musyawarah mufakat yang mendengarkan seluruh perspektif demi kesepakatan bersama.',
        wrong: [
          'Memaksakan keputusan sepihak oleh kelompok dengan jumlah peserta rapat terbanyak.',
          'Menolak aspirasi warga minoritas karena dianggap tidak menentukan hasil akhir.',
          'Menutup ruang diskusi agar rapat selesai dalam waktu singkat.',
          'Membangun fasilitas berbeda untuk tiap kelompok sosial tanpa dasar kebutuhan.'
        ],
        exp: 'Bhinneka Tunggal Ika memandu masyarakat beragam untuk tetap bersatu melalui penghormatan setara dan musyawarah.'
      },
      {
        ctx: 'penyelenggaraan pelayanan kesehatan yang harus memperlakukan pasien tanpa membedakan status sosial maupun latar belakang',
        focus: 'keselarasan sila kemanusiaan yang adil dan beradab dalam praktik negara',
        correct: 'Memberikan layanan standar bermutu yang sama kepada setiap warga sesuai kebutuhan medis.',
        wrong: [
          'Memberikan layanan cepat hanya kepada pasien yang memiliki kenalan di manajemen.',
          'Membedakan ruang tunggu berdasarkan asal daerah pasien secara tidak relevan.',
          'Menunda penanganan pasien kurang mampu hingga berkas tambahan dilengkapi seluruhnya.',
          'Menilai prioritas pasien dari penampilan luar dibandingkan tingkat kegawatan.'
        ],
        exp: 'Sila kedua Pancasila menegaskan pengakuan harkat dan martabat manusia secara setara dalam setiap pelayanan negara.'
      },
      {
        ctx: 'pelaksanaan kebebasan menyampaikan pendapat di ruang publik yang harus tetap menghormati hak warga lain',
        focus: 'keseimbangan hak warga negara dan ketertiban konstitusional berdasarkan UUD NRI 1945',
        correct: 'Menjamin ruang penyampaian pendapat secara damai sesuai koridor hukum tanpa merugikan ketertiban umum.',
        wrong: [
          'Melarang seluruh bentuk kritik masyarakat terhadap kebijakan pemerintah.',
          'Membiarkan tindakan perusakan fasilitas umum atas nama kebebasan berpendapat.',
          'Menghukum penyampai aspirasi damai tanpa dasar hukum yang sah.',
          'Mengizinkan penyebaran fitnah pribadi sebagai bagian dari ekspresi bebas.'
        ],
        exp: 'UUD NRI 1945 menjamin hak konstitusional warga sekaligus menuntut pelaksanaan yang bertanggung jawab dan menghormati hak orang lain.'
      }
    ],
    settings: [
      'Rapat Koordinasi Daerah', 'Tim Harmonisasi Hukum', 'Forum Kerukunan Warga', 'Dinas Kesehatan Provinsi',
      'Badan Legislasi Daerah', 'Musyawarah Pembangunan', 'Kantor Ombudsman Lokal', 'Unit Layanan Publik',
      'Kantor Wilayah Perbatasan', 'Komite Etika Instansi', 'Balai Informasi Daerah', 'Dinas Kependudukan',
      'Sekretariat DPRD', 'Forum Lintas Agama', 'Lembaga Kajian Kebijakan'
    ]
  },

  TWK_BAHASA_INDONESIA: {
    name: 'Bahasa Indonesia',
    indicators: [
      'Pengetahuan kebahasaan',
      'Kemampuan berbahasa',
      'Memahami informasi',
      'Menggunakan informasi',
      'Mengevaluasi informasi',
      'Merefleksi informasi',
      'Penggunaan Bahasa Indonesia dalam kehidupan bermasyarakat, berbangsa, dan bernegara'
    ],
    scenarios: [
      {
        ctx: 'perbaikan kalimat surat dinas yang tidak efektif akibat penggunaan pleonasme dan subjek ganda',
        focus: 'pengetahuan kebahasaan dan penyusunan kalimat efektif dalam naskah resmi',
        correct: 'Para peserta rapat diharapkan hadir tepat waktu di ruang utama.',
        wrong: [
          'Para peserta-peserta rapat semuanya diharapkan agar supaya hadir tepat waktu.',
          'Kepada seluruh para tamu undangan dimohon kehadirannya tepat pada waktunya.',
          'Rapat tersebut yang akan dilaksanakan di ruang utama untuk seluruh pegawai.',
          'Demi untuk mengefektifkan waktu maka rapat dimulai pukul sembilan tepat.'
        ],
        exp: 'Kalimat efektif bersifat hemat, lugas, dan memiliki subjek serta predikat jelas tanpa pengulangan makna (pleonasme) seperti "para peserta-peserta".'
      },
      {
        ctx: 'penulisan kata baku pada laporan pertanggungjawaban kegiatan masyarakat',
        focus: 'ketepatan ejaan dan kosakata baku sesuai kaidah Bahasa Indonesia',
        correct: 'Analisis risiko tersebut telah disahkan oleh tim pemeriksa pada jadwal resmi.',
        wrong: [
          'Analisa resiko tersebut telah di sahkan oleh tim pemeriksa pada jadual resmi.',
          'Analisis resiko tersebut telah disahkan oleh tim pemeriksa pada jadual resmi.',
          'Analisa risiko tersebut telah disahkan oleh tim pemeriksa pada jadwal resmi.',
          'Analisis risiko tersebut telah di sah kan oleh tim pemeriksa pada jadual resmi.'
        ],
        exp: 'Bentuk baku sesuai KBBI adalah "analisis", "risiko", "disahkan" (awalan di- dirangkai untuk kata kerja pasif), dan "jadwal".'
      },
      {
        ctx: 'paragraf laporan yang menjelaskan penurunan antrean layanan sebesar 40 persen setelah pendaftaran daring diterapkan',
        focus: 'memahami informasi utama dan menentukan simpulan yang tepat',
        correct: 'Penerapan pendaftaran daring berkontribusi nyata menurunkan lama antrean layanan.',
        wrong: [
          'Seluruh pegawai layanan daring harus bekerja dua kali lebih cepat daripada sebelumnya.',
          'Warga daerah tidak lagi memerlukan loket layanan tatap muka untuk selamanya.',
          'Penurunan antrean disebabkan oleh berkurangnya jumlah penduduk secara drastis.',
          'Layanan tatap muka tidak memiliki peran sama sekali dalam kepuasan warga.'
        ],
        exp: 'Memahami dan menyimpulkan informasi menuntut penalaran yang didukung langsung oleh data paragraf tanpa menambah klaim berlebihan.'
      },
      {
        ctx: 'evaluasi pengumuman publik yang memuat klaim "semua warga wajib mengunduh aplikasi berbayar besok pagi" tanpa mencantumkan dasar aturan',
        focus: 'mengevaluasi informasi dan kredibilitas teks publik',
        correct: 'Pengumuman tersebut belum memenuhi unsur kejelasan sumber resmi dan dasar kebijakan yang sah.',
        wrong: [
          'Pengumuman tersebut sudah lengkap karena kalimatnya singkat dan tegas.',
          'Bahasa perintah tanpa rujukan selalu lebih efektif daripada penjelasan formal.',
          'Masyarakat cukup mematuhi pesan tersebut tanpa memeriksa sumber penerbit.',
          'Penggunaan kata wajib memastikan seluruh isi pengumuman otomatis benar.'
        ],
        exp: 'Mengevaluasi informasi publik berarti menilai ketepatan, kejelasan sumber, serta bukti pendukung sebelum informasi digunakan atau disebarkan.'
      },
      {
        ctx: 'penggunaan Bahasa Indonesia di papan nama instansi publik dan dokumen kemitraan nasional',
        focus: 'penggunaan Bahasa Indonesia sebagai bahasa negara dalam kehidupan berbangsa',
        correct: 'Mengutamakan Bahasa Indonesia yang baik dan benar pada informasi resmi serta memosisikan bahasa asing sebagai pendamping.',
        wrong: [
          'Menggunakan istilah asing sepenuhnya agar instansi terlihat berkelas internasional.',
          'Menghilangkan Bahasa Indonesia dari panduan layanan masyarakat perkotaan.',
          'Mencampur istilah tidak baku dan bahasa gaul dalam surat keputusan resmi.',
          'Menyerahkan pemilihan bahasa pengumuman sepenuhnya kepada selera desainer grafis.'
        ],
        exp: 'Bahasa Indonesia berfungsi sebagai bahasa resmi kenegaraan yang wajib diutamakan dalam dokumen dan ruang publik instansi.'
      },
      {
        ctx: 'penyusunan kalimat penutup surat pemberitahuan yang santun dan sesuai kaidah formal',
        focus: 'kemampuan berbahasa dan merefleksikan ketepatan laras bahasa dinas',
        correct: 'Atas perhatian dan kerja sama Saudara, kami mengucapkan terima kasih.',
        wrong: [
          'Atas perhatiannya diucapkan banyak-banyak terima kasih sekali.',
          'Sekian dulu surat ini, terima kasih banyak atas bantuannya ya.',
          'Demikian atas perhatian dan kerjasamanya kami haturkan terima kasih yang sebesar-besarnya.',
          'Atas kesediaannya maka daripada itu kami sampaikan terima kasih.'
        ],
        exp: 'Kalimat penutup surat dinas yang tepat menghindari bentuk tidak baku seperti "-nya" tak merujuk, penulisan "kerjasamanya" serangkai, serta hiperbola.'
      }
    ],
    settings: [
      'Surat Edaran', 'Laporan Triwulan', 'Pengumuman Publik', 'Risalah Rapat',
      'Nota Dinas', 'Pedoman Pelayanan', 'Buletin Instansi', 'Artikel Edukasi',
      'Siaran Pers', 'Laporan Evaluasi', 'Panduan Aplikasi', 'Dokumen Kerja Sama',
      'Kajian Singkat', 'Lembar Informasi', 'Naskah Pidato'
    ]
  }
};

export function generateTwkForTryout(tryoutNum, getDiff, startNumber) {
  const qs = [];
  let num = startNumber;
  const order = ['TWK_NASIONALISME', 'TWK_INTEGRITAS', 'TWK_BELA_NEGARA', 'TWK_PILAR_NEGARA', 'TWK_BAHASA_INDONESIA'];

  for (const compId of order) {
    const comp = TWK_POOLS[compId];
    for (let i = 0; i < 6; i++) {
      const sc = comp.scenarios[i];
      const setting = comp.settings[(tryoutNum * 3 + i * 2) % comp.settings.length];
      const indicator = comp.indicators[(tryoutNum + i) % comp.indicators.length];
      const angleLabel = [
        'Tindakan yang paling tepat adalah ...',
        'Sikap yang paling mencerminkan kompetensi tersebut adalah ...',
        'Keputusan paling selaras dengan prinsip kebangsaan yang tepat adalah ...',
        'Respons terbaik yang seharusnya dilakukan adalah ...',
        'Pilihan yang paling tepat sesuai kaidah dan prinsip yang berlaku adalah ...'
      ][(tryoutNum + i) % 5];

      const stem = `[Paket ${String(tryoutNum).padStart(2, '0')} · ${setting}] Dalam konteks ${sc.ctx}, aspek utama yang diuji adalah ${sc.focus}. ${angleLabel}`;

      const pos = (tryoutNum * 2 + i * 3 + order.indexOf(compId)) % 5;
      const arr = [...sc.wrong];
      arr.splice(pos, 0, sc.correct);

      const qId = `TO${String(tryoutNum).padStart(2, '0')}-TWK-${String(num).padStart(3, '0')}`;
      qs.push({
        id: qId,
        tryoutId: `tryout-${String(tryoutNum).padStart(2, '0')}`,
        number: num,
        category: 'TWK',
        officialCompetencyId: compId,
        officialCompetency: comp.name,
        competencyIndicator: indicator,
        questionType: 'multiple_choice',
        difficulty: getDiff(i, 6),
        sourceBasis: 'derived_practice',
        question: { text: stem, images: [] },
        options: OPTS.map((id, idx) => ({ id, text: arr[idx], images: [] })),
        correctAnswer: OPTS[pos],
        explanation: sc.exp,
        weight: 5
      });
      num++;
    }
  }
  return qs;
}
