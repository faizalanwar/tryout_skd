/**
 * Original TKP question bank aligned strictly with KepmenPANRB 674/2026
 * (Lampiran I, Bagian F, angka 1):
 * 1. Pelayanan Publik (8 per tryout = 200)
 * 2. Jejaring Kerja (7 per tryout = 175)
 * 3. Sosial Budaya (7 per tryout = 175)
 * 4. Adaptasi terhadap Perkembangan TIK (8 per tryout = 200)
 * 5. Profesionalisme (8 per tryout = 200)
 * 6. Anti Radikalisme (7 per tryout = 175)
 *
 * Every question has 5 defensible options scored 1..5 (exact permutation).
 */

const OPTS = ['A', 'B', 'C', 'D', 'E'];

const TKP_POOLS = {
  TKP_PELAYANAN_PUBLIK: {
    name: 'Pelayanan Publik',
    count: 8,
    indicators: ['Pelayanan ramah', 'Ketanggapan', 'Pelayanan tanpa pamrih', 'Peningkatan kualitas layanan berkelanjutan'],
    scenarios: [
      {
        ctx: 'antrean warga memanjang mendekati jam tutup loket karena sistem sempat melambat',
        tiers: [
          'Menolak menerima warga baru begitu jarum jam mendekati waktu tutup loket.', // 1
          'Melayani seadanya sambil meminta warga lain kembali esok hari tanpa penjelasan.', // 2
          'Melayani warga yang sudah memegang nomor antrean sambil bekerja sesuai ritme biasa.', // 3
          'Tetap melayani warga yang telah menunggu dengan ramah dan memberi kepastian waktu layanan.', // 4
          'Menyelesaikan seluruh antrean secara ramah, mengatur alur verifikasi cepat, serta mencatat penyebab gangguan untuk perbaikan layanan.' // 5
        ],
        exp: 'Skor tertinggi (5) mencerminkan ketanggapan, keramahan, pelayanan tanpa pamrih, dan orientasi perbaikan berkelanjutan.'
      },
      {
        ctx: 'seorang warga lansia kebingungan mengisi formulir digital layanan kependudukan',
        tiers: [
          'Memintanya meminta bantuan keluarga di rumah sebelum datang lagi.',
          'Menunjuk papan petunjuk dinding agar ia membacanya sendiri.',
          'Memberikan penjelasan singkat dari balik loket tanpa pendampingan.',
          'Membantu mengarahkan pengisian kolom penting hingga warga memahami langkahnya.',
          'Mendampingi dengan sabar langkah demi langkah, memverifikasi kelengkapan berkas, serta mengusulkan panduan cetak ramah lansia.'
        ],
        exp: 'Pelayanan inklusif dan ramah memastikan kelompok rentan memperoleh hak layanan yang setara serta mendorong inovasi panduan.'
      },
      {
        ctx: 'pemohon layanan mengajukan keluhan dengan nada tinggi akibat miskomunikasi persyaratan',
        tiers: [
          'Membalas keluhan dengan nada serupa agar pemohon menghormati petugas.',
          'Meminta pemohon meninggalkan lokasi sampai emosinya mereda.',
          'Mendengarkan keluhan sebentar lalu menyerahkan berkas ke loket pengaduan.',
          'Mendengarkan keluhan dengan tenang, meminta maaf atas ketidaknyamanan, dan menjelaskan persyaratan yang benar.',
          'Menenangkan pemohon secara empatik, menuntaskan solusi berdasarkan aturan, dan mengevaluasi kejelasan informasi syarat agar tidak terulang.'
        ],
        exp: 'Ketanggapan menghadapi keluhan tanpa defensif dan tindak lanjut perbaikan komunikasi merupakan inti pelayanan publik berkualitas.'
      },
      {
        ctx: 'banyak warga memberikan masukan tentang alur pendaftaran yang terasa berbelit-belit',
        tiers: [
          'Mengabaikan masukan karena prosedur tersebut sudah berjalan bertahun-tahun.',
          'Mencatat masukan seadanya tanpa berencana menyampaikannya ke pimpinan.',
          'Menerima masukan dengan sopan dan membiarkan warga tetap mengikuti alur lama.',
          'Merangkum masukan warga dan menyampaikannya dalam rapat evaluasi unit kerja.',
          'Menganalisis titik hambatan dari masukan warga, menyusun usulan penyederhanaan alur, dan memantau uji coba perbaikannya.'
        ],
        exp: 'Peningkatan kualitas layanan berkelanjutan ditunjukkan dengan mengolah umpan balik pengguna menjadi aksi perbaikan nyata.'
      }
    ],
    settings: ['Loket Terpadu', 'Puskesmas', 'Kantor Dukcapil', 'Pelayanan Perizinan', 'Kantor Kecamatan', 'Kantor Pajak Daerah', 'Unit Pengaduan', 'Layanan Sosial']
  },

  TKP_JEJARING_KERJA: {
    name: 'Jejaring Kerja',
    count: 7,
    indicators: ['Kolaborasi internal', 'Kolaborasi eksternal', 'Partisipasi aktif pemangku kepentingan', 'Pencapaian tujuan organisasi'],
    scenarios: [
      {
        ctx: 'tim ditugaskan menyelenggarakan program lintas divisi dengan waktu persiapan terbatas',
        tiers: [
          'Mengerjakan bagian pribadi saja tanpa peduli keterhubungan dengan divisi lain.',
          'Menunggu divisi lain menghubungi terlebih dahulu sebelum memulai koordinasi.',
          'Menghadiri rapat gabungan hanya untuk mencatat pembagian tugas masing-masing.',
          'Aktif berkomunikasi dengan perwakilan divisi lain untuk menyelaraskan jadwal kerja.',
          'Membangun kanal koordinasi bersama, berbagi informasi kritis sejak awal, dan memastikan seluruh pihak bergerak selaras menuju target organisasi.'
        ],
        exp: 'Skor 5 menunjukkan kolaborasi internal proaktif yang berfokus pada keberhasilan tujuan organisasi bersama.'
      },
      {
        ctx: 'instansi memerlukan kerja sama dengan komunitas warga dan mitra lokal untuk sosialisasi program baru',
        tiers: [
          'Melaksanakan sosialisasi sendiri karena menganggap mitra luar hanya menghambat.',
          'Mengundang mitra secara formal tanpa memberi ruang masukan substansi.',
          'Berkomunikasi dengan mitra hanya pada hari pelaksanaan kegiatan.',
          'Melibatkan tokoh komunitas sejak tahap persiapan agar pesan mudah diterima warga.',
          'Merancang kemitraan terbuka dengan pemangku kepentingan lokal, menampung umpan balik, dan membangun jejaring tindak lanjut berkelanjutan.'
        ],
        exp: 'Kolaborasi eksternal yang partisipatif meningkatkan efektivitas program dan kepercayaan publik terhadap instansi.'
      },
      {
        ctx: 'muncul salah paham pembagian peran antara dua unit kerja yang sedang menjalankan proyek bersama',
        tiers: [
          'Menyalahkan unit lain dalam forum rapat agar tim sendiri terlihat benar.',
          'Menarik diri dari proyek sampai pimpinan pusat menyelesaikan konflik.',
          'Menjalankan tugas sesuai pemahaman sendiri sambil menghindari kontak langsung.',
          'Mengajak koordinator unit terkait duduk bersama untuk meluruskan batas tanggung jawab.',
          'Memfasilitasi penyelarasan peran secara objektif, mendokumentasikan kesepakatan bersama, dan menjaga suasana kerja kolaboratif.'
        ],
        exp: 'Menjaga jejaring kerja memerlukan komunikasi konstruktif untuk menyelesaikan tumpang tindih peran demi tujuan bersama.'
      },
      {
        ctx: 'rekan baru dari instansi mitra kesulitan menyesuaikan diri dengan pola kerja tim proyek',
        tiers: [
          'Membiarkannya beradaptasi sendiri supaya cepat mandiri.',
          'Memberikan dokumen prosedur tebal tanpa penjelasan praktis.',
          'Menjawab pertanyaannya jika sempat di sela pekerjaan utama.',
          'Memperkenalkannya ke anggota kunci tim dan menjelaskan alur kerja penting.',
          'Menyambut hangat, menyusun sesi orientasi ringkas, dan aktif melibatkannya dalam diskusi tim agar segera berkontribusi optimal.'
        ],
        exp: 'Dukungan aktif terhadap mitra baru mempercepat sinergi tim dan memperkuat pencapaian target bersama.'
      }
    ],
    settings: ['Proyek Lintas Dinas', 'Forum Mitra Lokal', 'Satuan Tugas Bersama', 'Program Desa Binaan', 'Tim Layanan Terpadu', 'Rapat Pemangku Kepentingan', 'Kemitraan Komunitas']
  },

  TKP_SOSIAL_BUDAYA: {
    name: 'Sosial Budaya',
    count: 7,
    indicators: ['Relasi sosial positif', 'Penghargaan terhadap latar belakang beragam', 'Harmoni sosial', 'Integrasi sosial'],
    scenarios: [
      {
        ctx: 'ditempatkan di daerah baru dengan bahasa lokal dan tradisi kemasyarakatan yang berbeda dari asal Anda',
        tiers: [
          'Membatasi pergaulan hanya dengan rekan sesama daerah asal.',
          'Tetap menjalankan kebiasaan asal tanpa mempertimbangkan norma warga setempat.',
          'Menjalankan tugas kantor secukupnya tanpa ikut kegiatan sosial masyarakat.',
          'Menghormati adat setempat dan mulai mempelajari kosakata dasar warga lokal.',
          'Berbaur secara tulus, mempelajari budaya serta norma setempat, dan memanfaatkannya untuk memperkuat pelayanan yang harmonis.'
        ],
        exp: 'Adaptasi sosial budaya dan penghargaan terhadap latar belakang beragam membangun harmoni serta integrasi sosial.'
      },
      {
        ctx: 'dalam ruang kerja terdapat perbedaan gaya komunikasi antargenerasi dan latar daerah',
        tiers: [
          'Menjauhi rekan dengan gaya komunikasi berbeda agar tidak terjadi gesekan.',
          'Mengeluhkan gaya komunikasi rekan tersebut di belakang tanpa klarifikasi.',
          'Menerima perbedaan secara pasif namun tetap membatasi interaksi kerja.',
          'Menyesuaikan cara berkomunikasi agar pesan tetap mudah dipahami bersama.',
          'Membangun saling pengertian antargenerasi, mendorong empati, dan menciptakan iklim kerja inklusif yang produktif.'
        ],
        exp: 'Relasi sosial positif tumbuh ketika perbedaan dihormati sebagai kekayaan kerja bersama, bukan sumber sekat.'
      },
      {
        ctx: 'sebagian warga menolak kegiatan gotong royong karena perbedaan pandangan jadwal dan kebiasaan',
        tiers: [
          'Memaksakan jadwal lama tanpa memedulikan kondisi warga yang keberatan.',
          'Menilai warga tersebut kurang peduli lingkungan dan mencoretnya dari daftar.',
          'Menjalankan gotong royong seadanya hanya dengan kelompok yang hadir.',
          'Mendengarkan alasan warga lalu mencari jadwal alternatif yang lebih inklusif.',
          'Memfasilitasi dialog terbuka antarwarga hingga tercapai kesepakatan jadwal bersama yang mempererat kebersamaan.'
        ],
        exp: 'Harmoni sosial dijaga melalui dialog yang menghormati keragaman kondisi dan membangun partisipasi sukarela.'
      },
      {
        ctx: 'beredar candaan di grup kantor yang menyinggung logat daerah salah satu rekan kerja',
        tiers: [
          'Ikut tertawa dan menambah candaan serupa agar suasana ramai.',
          'Diam saja karena menganggap candaan tersebut hal biasa di kantor.',
          'Keluar sementara dari grup untuk menghindari ketidaknyamanan.',
          'Mengingatkan secara santun bahwa candaan sebaiknya tidak menyinggung latar daerah.',
          'Mengingatkan dengan empati dan tegas di forum yang tepat, memberi dukungan kepada rekan terkait, serta membangun budaya saling menghargai.'
        ],
        exp: 'Menolak stereotip dan menjaga martabat setiap latar belakang merupakan kunci integrasi sosial di lingkungan kerja.'
      }
    ],
    settings: ['Penempatan Daerah', 'Lingkungan Kerja Majemuk', 'Kegiatan Gotong Royong', 'Forum Warga', 'Unit Layanan Kecamatan', 'Tim Multigenerasi', 'Komunitas Kelurahan']
  },

  TKP_TIK: {
    name: 'Adaptasi terhadap Perkembangan TIK',
    count: 8,
    indicators: ['Adaptasi terhadap perubahan teknologi', 'Penggunaan teknologi secara bijak', 'Penggunaan teknologi secara etis', 'Peningkatan penyelesaian tugas melalui teknologi'],
    scenarios: [
      {
        ctx: 'instansi meluncurkan sistem pelaporan digital baru yang menggantikan pencatatan manual',
        tiers: [
          'Menolak menggunakan sistem baru dan tetap bertahan pada berkas kertas.',
          'Mengeluhkan kerumitan sistem serta meminta rekan lain menginputkan data Anda.',
          'Menggunakan sistem baru sekadar sebatas fitur dasar yang diwajibkan.',
          'Mempelajari panduan penggunaan sistem baru dan mulai menerapkannya secara bertahap.',
          'Cepat menguasai fitur sistem baru, memanfaatkannya untuk mempercepat penyelesaian tugas, serta membantu rekan yang masih kesulitan.'
        ],
        exp: 'Skor 5 menunjukkan adaptasi proaktif, peningkatan efisiensi kerja melalui teknologi, dan kolaborasi literasi digital.'
      },
      {
        ctx: 'seorang rekan membagikan tangkapan layar data pribadi warga di grup pesan tidak resmi untuk mempercepat koordinasi',
        tiers: [
          'Ikut meneruskan tangkapan layar tersebut ke tim lain agar cepat selesai.',
          'Menyimpannya di galeri pribadi tanpa mempertimbangkan keamanan data.',
          'Mengabaikannya karena menganggap niat rekan baik untuk pekerjaan.',
          'Mengingatkan rekan agar tidak mengirim data pribadi melalui grup pesan terbuka.',
          'Segera mengingatkan secara etis, meminta penghapusan, dan mengarahkan penggunaan kanal resmi terenkripsi sesuai prinsip perlindungan data.'
        ],
        exp: 'Penggunaan teknologi secara etis mewajibkan perlindungan privasi serta keamanan data warga dan instansi.'
      },
      {
        ctx: 'perangkat lunak pengolah data mengalami pembaruan antarmuka yang sempat memperlambat alur kerja tim',
        tiers: [
          'Berhenti mengerjakan laporan sampai versi lama dikembalikan.',
          'Mengandalkan rekan lain menyelesaikan seluruh pekerjaan yang memakai versi baru.',
          'Mencoba fitur seadanya dengan hasil kerja lebih lambat dari biasa.',
          'Membaca catatan pembaruan dan mencoba latihan singkat agar segera terbiasa.',
          'Mempelajari fitur baru secara mandiri, merangkum panduan praktis untuk tim, dan memaksimalkan otomasi guna meningkatkan kualitas kerja.'
        ],
        exp: 'Adaptasi terhadap perubahan TIK berarti responsif belajar, bijak menghadapi pembaruan, dan menyebarkan praktik terbaik.'
      },
      {
        ctx: 'tersedia alat bantu digital otomatis untuk merangkum draf surat, namun berpotensi menghasilkan kekeliruan fakta jika tidak diperiksa',
        tiers: [
          'Menyalinkan seluruh keluaran otomatis langsung ke surat resmi tanpa dibaca ulang.',
          'Menghindari segala bentuk alat bantu digital karena takut salah.',
          'Menggunakan keluaran otomatis dengan memeriksa sekilas ejaan saja.',
          'Memanfaatkan alat bantu untuk menyusun kerangka awal lalu memverifikasi isi dan ketepatan bahasanya.',
          'Menggunakan teknologi secara bijak dan etis sebagai pendukung draf, memeriksa akurasi data serta sumber secara menyeluruh, dan menjaga kerahasiaan informasi sensitif.'
        ],
        exp: 'Pemanfaatan teknologi secara bijak menggabungkan efisiensi alat digital dengan verifikasi fakta, etika, dan keamanan informasi.'
      }
    ],
    settings: ['Sistem Pelaporan Baru', 'Keamanan Data Warga', 'Otomasi Administrasi', 'Arsip Elektronik', 'Aplikasi Layanan', 'Rapat Daring', 'Kanal Informasi Resmi', 'Pengolahan Data']
  },

  TKP_PROFESIONALISME: {
    name: 'Profesionalisme',
    count: 8,
    indicators: ['Keahlian profesional', 'Akuntabilitas', 'Integritas', 'Komitmen kerja', 'Kontribusi organisasi'],
    scenarios: [
      {
        ctx: 'mendapat tugas tambahan mendesak ketika target laporan bulanan juga harus selesai minggu ini',
        tiers: [
          'Menolak tugas tambahan secara kasar karena merasa beban kerja sudah penuh.',
          'Menerima kedua tugas tetapi menunda penyelesaiannya melewati tenggat waktu.',
          'Mengerjakan tugas tambahan terlebih dahulu dan membiarkan laporan bulanan terlambat.',
          'Menyusun skala prioritas dan mengomunikasikan jadwal realistis kepada pimpinan.',
          'Memetakan prioritas, mengelola waktu secara disiplin, menyelesaikan keduanya tepat mutu serta tenggat, dan menjaga transparansi progres.'
        ],
        exp: 'Komitmen kerja dan akuntabilitas tercermin pada manajemen prioritas yang matang tanpa mengorbankan mutu hasil.'
      },
      {
        ctx: 'terdapat perbedaan interpretasi teknis dalam dokumen kerja yang berisiko memengaruhi kualitas keputusan pimpinan',
        tiers: [
          'Membiarkan perbedaan tersebut karena pimpinan belum menanyakannya.',
          'Memilih salah satu tafsir secara acak agar dokumen cepat dicetak.',
          'Meneruskan dokumen apa adanya tanpa menyertakan catatan risiko.',
          'Melakukan verifikasi referensi teknis dan memberi catatan perbedaan secara jelas.',
          'Menganalisis secara mendalam berbasis keahlian, memverifikasi sumber sah, dan menyajikan rekomendasi solusi yang akuntabel kepada pimpinan.'
        ],
        exp: 'Keahlian profesional dan akuntabilitas menuntut ketelitian berbasis data agar keputusan organisasi tepat sasaran.'
      },
      {
        ctx: 'rekan meminta Anda menandatangani laporan hasil kerja yang sebenarnya belum Anda periksa isinya',
        tiers: [
          'Langsung menandatangani supaya tidak dianggap memperlambat pekerjaan rekan.',
          'Menandatangani dengan pesan lisan agar rekan bertanggung jawab sendiri jika salah.',
          'Menunda tanda tangan tanpa memberi tahu alasan maupun jadwal pemeriksaan.',
          'Menolak menandatangani sebelum isi laporan diperiksa sesuai standar mutu.',
          'Menjelaskan secara profesional pentingnya verifikasi, segera menelaah substansi laporan, serta memastikan perbaikan tuntas sebelum pengesahan.'
        ],
        exp: 'Integritas dan tanggung jawab profesional mencegah pengesahan dokumen tanpa verifikasi objektif.'
      },
      {
        ctx: 'muncul peluang pelatihan peningkatan kompetensi yang sesuai dengan kebutuhan tugas utama unit kerja',
        tiers: [
          'Menghindari pelatihan karena merasa pengetahuan saat ini sudah mencukupi.',
          'Mengikuti pelatihan hanya untuk mendapatkan sertifikat kehadiran.',
          'Mengikuti pelatihan dengan baik tetapi tidak menerapkannya dalam pekerjaan.',
          'Mempelajari materi pelatihan dan mulai menerapkannya pada tugas pribadi.',
          'Aktif memperdalam keahlian, menerapkannya untuk meningkatkan kinerja unit, serta berbagi ilmu kepada rekan kerja.'
        ],
        exp: 'Pengembangan kompetensi berkelanjutan memperkuat kontribusi nyata bagi kemajuan organisasi.'
      }
    ],
    settings: ['Laporan Bulanan', 'Verifikasi Dokumen', 'Evaluasi Kinerja', 'Pengembangan Kompetensi', 'Pengelolaan Proyek', 'Standar Operasional', 'Rekomendasi Teknis', 'Tim Analisis']
  },

  TKP_ANTI_RADIKALISME: {
    name: 'Anti Radikalisme',
    count: 7,
    indicators: ['Menolak kekerasan', 'Menolak pemaksaan keyakinan pribadi', 'Menghormati perbedaan', 'Menolak ideologi yang bertentangan dengan ideologi negara'],
    scenarios: [
      {
        ctx: 'rekan kerja kerap memaksa anggota tim mengikuti pandangan pribadinya dalam diskusi keagamaan atau politik sempit di jam kerja',
        tiers: [
          'Mendukung pemaksaan tersebut agar seluruh anggota tim bersikap seragam.',
          'Mendiamkan situasi karena takut menimbulkan ketegangan pribadi.',
          'Menghindar dari ruangan setiap kali rekan tersebut mulai berdiskusi.',
          'Menyampaikan dengan santun bahwa setiap orang berhak atas keyakinan dan ruang kerja harus netral.',
          'Menegaskan prinsip saling menghormati perbedaan dan netralitas kerja, mencegah pemaksaan pandangan, serta melaporkan jika berlanjut mengganggu harmoni.'
        ],
        exp: 'Anti radikalisme menuntut sikap tegas menolak pemaksaan keyakinan pribadi sekaligus menjaga ruang publik tetap inklusif.'
      },
      {
        ctx: 'sebuah unggahan daring mengajak penyelesaian perbedaan sosial dengan cara kekerasan terhadap kelompok tertentu',
        tiers: [
          'Ikut menyebarkan unggahan tersebut sebagai bentuk dukungan emosional.',
          'Memberikan tanda suka tanpa mempertimbangkan dampak sosialnya.',
          'Melewatinya begitu saja tanpa upaya pencegahan apa pun.',
          'Menolak konten kekerasan tersebut dan tidak ikut menyebarkannya.',
          'Menolak tegas ajakan kekerasan, melaporkan konten melalui fitur resmi, serta mengedukasi lingkungan terdekat tentang pentingnya dialog damai.'
        ],
        exp: 'Skor 5 mencerminkan penolakan aktif terhadap kekerasan dan kontribusi menjaga kedamaian ruang publik digital.'
      },
      {
        ctx: 'muncul ajakan bergabung pada kajian tertutup yang secara terang-terangan merendahkan dasar negara dan mengajak menolak konstitusi',
        tiers: [
          'Ikut bergabung karena penasaran dengan argumen yang ditawarkan.',
          'Tidak bergabung tetapi tetap menyarankan rekan lain hadir melihat isinya.',
          'Menolak hadir tanpa memberi sikap jelas terhadap ajakan tersebut.',
          'Menolak tegas ajakan tersebut dan menjaga komitmen terhadap dasar negara.',
          'Menolak dengan tegas, menegaskan kesetiaan pada ideologi negara Pancasila, dan melaporkan aktivitas berpotensi mengancam kesatuan melalui jalur resmi.'
        ],
        exp: 'Penolakan terhadap ideologi yang bertentangan dengan ideologi negara adalah bentuk perlindungan langsung atas keutuhan bangsa.'
      },
      {
        ctx: 'seseorang menyarankan tidak perlu menghormati warga yang berbeda keyakinan saat menyalurkan bantuan sosial',
        tiers: [
          'Mengikuti saran tersebut selama tidak terlihat langsung oleh pimpinan.',
          'Meminta kelompok berbeda keyakinan mengurus bantuan di tempat lain.',
          'Menunda penyaluran bantuan kepada warga berbeda keyakinan sampai akhir.',
          'Tetap menyalurkan bantuan secara adil kepada semua warga yang berhak.',
          'Menegaskan prinsip persamaan hak warga, menyalurkan bantuan tanpa diskriminasi, serta meluruskan pandangan intoleran secara bijak dan edukatif.'
        ],
        exp: 'Menghormati perbedaan dan menolak diskriminasi menjaga persatuan serta keadilan sosial dalam pelayanan publik.'
      }
    ],
    settings: ['Ruang Diskusi Kantor', 'Media Sosial', 'Penyaluran Bantuan', 'Lingkungan Kerja', 'Forum Warga', 'Kegiatan Tim', 'Kanal Komunikasi']
  }
};

export function generateTkpForTryout(tryoutNum, getDiff, startNumber) {
  const qs = [];
  let num = startNumber;
  const order = [
    'TKP_PELAYANAN_PUBLIK',
    'TKP_JEJARING_KERJA',
    'TKP_SOSIAL_BUDAYA',
    'TKP_TIK',
    'TKP_PROFESIONALISME',
    'TKP_ANTI_RADIKALISME'
  ];

  for (const compId of order) {
    const comp = TKP_POOLS[compId];
    for (let i = 0; i < comp.count; i++) {
      const sc = comp.scenarios[i % comp.scenarios.length];
      const setting = comp.settings[(tryoutNum * 2 + i * 3) % comp.settings.length];
      const indicator = comp.indicators[(tryoutNum + i) % comp.indicators.length];
      const promptTail = [
        'Tindakan yang paling tepat Anda ambil adalah ...',
        'Bagaimana sikap terbaik Anda menghadapi situasi tersebut?',
        'Langkah yang paling mencerminkan sikap ASN profesional adalah ...',
        'Respons paling tepat yang Anda pilih adalah ...'
      ][(tryoutNum + i) % 4];

      const variantTag = i >= comp.scenarios.length ? ` (Kasus lanjutan ${i - comp.scenarios.length + 2})` : '';
      const stem = `[Paket ${String(tryoutNum).padStart(2, '0')} · ${setting}${variantTag}] Ketika menghadapi situasi ${sc.ctx}, ${promptTail.charAt(0).toLowerCase() + promptTail.slice(1)}`;

      // Deterministic permutation of scores [1,2,3,4,5] mapped to A..E
      const shift = (tryoutNum * 3 + i * 2 + order.indexOf(compId)) % 5;
      const scoresOrder = [1, 2, 3, 4, 5].map((_, idx) => ((idx + shift) % 5) + 1);
      const tkpScores = {};
      const options = OPTS.map((id, idx) => {
        const s = scoresOrder[idx]; // 1..5
        tkpScores[id] = s;
        return {
          id,
          text: sc.tiers[s - 1],
          images: [],
          score: s
        };
      });
      const bestOption = OPTS[scoresOrder.indexOf(5)];

      const qId = `TO${String(tryoutNum).padStart(2, '0')}-TKP-${String(num).padStart(3, '0')}`;
      qs.push({
        id: qId,
        tryoutId: `tryout-${String(tryoutNum).padStart(2, '0')}`,
        number: num,
        category: 'TKP',
        officialCompetencyId: compId,
        officialCompetency: comp.name,
        competencyIndicator: indicator,
        questionType: 'scaled_choice',
        difficulty: getDiff(i, comp.count),
        sourceBasis: 'derived_practice',
        question: { text: stem, images: [] },
        options,
        correctAnswer: bestOption,
        tkpScores,
        explanation: `${sc.exp} Opsi bernilai 5 adalah ${bestOption}: "${sc.tiers[4]}".`,
        weight: 5
      });
      num++;
    }
  }
  return qs;
}
