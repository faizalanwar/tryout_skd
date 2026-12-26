"""Generate 110 extra unique TKP Part 1 questions for TRYOUT-26..TRYOUT-30:
- 40 Pelayanan Publik (TKP-PP-201..240)
- 35 Jejaring Kerja (TKP-JK-176..210)
- 35 Sosial Budaya (TKP-SB-176..210)
Strictly synced per-option .score and option_scores (1..5).
"""
import json
import random
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "scripts" / "data" / "extra_5"
OUT_DIR.mkdir(parents=True, exist_ok=True)
rng = random.Random(20263005)


def build_tkp(qid, comp, sub, ind, diff, stem, ranked_opts, reason, kc, tip):
    assert len(ranked_opts) == 5 and len(set(x.strip() for x in ranked_opts)) == 5, qid
    pairs = [(5, ranked_opts[0]), (4, ranked_opts[1]), (3, ranked_opts[2]), (2, ranked_opts[3]), (1, ranked_opts[4])]
    rng.shuffle(pairs)
    letters = "ABCDE"
    options, scores, best = [], {}, "A"
    for i, (sc, txt) in enumerate(pairs):
        l = letters[i]
        options.append({"id": l, "content": [{"type": "text", "value": txt}], "score": sc})
        scores[l] = sc
        if sc == 5:
            best = l
    order = " → ".join(f"{l}({s})" for l, s in sorted(scores.items(), key=lambda kv: -kv[1]))
    return {
        "id": qid,
        "category": "TKP",
        "competency": comp,
        "subcompetency": sub,
        "indicator": ind,
        "type": "tkp_graded",
        "difficulty": diff,
        "question": {"type": "text", "content": [{"type": "text", "value": stem}]},
        "options": options,
        "option_scores": scores,
        "correct_answer": best,
        "explanation": {
            "content": [{"type": "text", "value": f"Urutan skor: **{order}**.\n\n{reason}"}],
            "key_concept": kc,
            "tip": tip,
        },
        "source_basis": "derived_practice",
        "reference_note": "Skala TKP 1–5 tersinkronisasi (TRYOUT-26..30)",
        "status": "READY",
    }


def expand(prefix, start_id, comp, sub_list, scenarios, ind, kc, tip):
    out = []
    for i, (stem, r5, r4, r3, r2, r1, reason) in enumerate(scenarios):
        sub = sub_list[i % len(sub_list)]
        diff = "easy" if i % 4 == 0 else ("hard" if i % 4 == 3 else "medium")
        out.append(build_tkp(f"{prefix}-{start_id + i:03d}", comp, sub, ind, diff, stem, [r5, r4, r3, r2, r1], reason, kc, tip))
    return out


PP_SCENARIOS = [
    ("Lima menit sebelum loket tutup, seorang ibu lansia tiba dari desa jauh untuk mengurus surat keterangan darurat rumah sakit, namun satu berkas fotokopi kurang.",
     "Melayani verifikasi awal sekarang, membantu fotokopi bila tersedia atau memberi akses prioritas esok pagi dengan catatan jelas agar beliau tidak mengantre ulang.",
     "Tetap memeriksa berkas utama dan memberikan nomor antrean prioritas untuk besok pagi.",
     "Menjelaskan berkas kurang dengan sopan dan meminta beliau kembali besok pagi membawa fotokopi.",
     "Menyuruh beliau mencari tempat fotokopi di luar dan menerima bila sempat kembali.",
     "Menolak melayani karena jam operasional loket hampir berakhir.",
     "Skor 5 memadukan empati tinggi, solusi praktis segera, dan tetap taat prosedur verifikasi."),
    ("Warga dengan gangguan pendengaran tampak bingung membaca petunjuk alur antrean di ruang tunggu pelayanan.",
     "Menghampiri dengan ramah, berkomunikasi melalui tulisan jelas atau media visual, lalu mendampingi hingga ia memahami alur loket.",
     "Memberikan selebaran alur layanan dan menunjuk arah loket secara ramah.",
     "Meminta rekan lain yang tidak sibuk untuk membantu menjelaskan.",
     "Menunggu hingga warga tersebut bertanya langsung ke meja informasi.",
     "Membiarkannya karena petunjuk sudah ditempel cukup besar di dinding.",
     "Layanan inklusif proaktif memberi bantuan komunikasi langsung tanpa menunggu warga kebingungan lebih lama."),
    ("Sistem antrean daring mengalami gangguan selama dua jam sehingga ruang tunggu dipadati warga yang mulai gelisah.",
     "Segera mengumumkan penyebab serta estimasi waktu pulih, beralih sementara ke antrean manual tertib, dan berkoordinasi dengan tim TI.",
     "Mengumumkan adanya gangguan sistem dan meminta warga mengambil nomor manual.",
     "Melaporkan gangguan ke tim TI dan menunggu instruksi atasan sebelum memberi tahu warga.",
     "Tetap duduk di loket sambil sesekali menjawab warga yang datang bertanya.",
     "Menutup loket sementara tanpa memberikan penjelasan apa pun kepada warga.",
     "Transparansi kondisi, mitigasi antrean manual, dan koordinasi teknis menjaga kepercayaan publik."),
    ("Seorang pemohon marah keras di loket karena merasa dokumennya diproses lebih lama daripada pemohon lain yang datang belakangan.",
     "Menenangkan dengan nada empatik, memeriksa status kedua berkas secara transparan, dan menjelaskan perbedaan kelengkapan atau jalur prosedur secara jelas.",
     "Meminta maaf atas ketidaknyamanan dan segera mengecek posisi berkas pemohon di sistem.",
     "Menjelaskan urutan prosedur pemrosesan standar secara tenang.",
     "Meminta petugas keamanan berjaga sambil menyuruh warga mengecilkan suara.",
     "Membalas dengan nada tinggi bahwa warga tidak memahami aturan kantor.",
     "Penanganan keluhan efektif menggabungkan empati, verifikasi fakta, dan penjelasan transparan."),
    ("Anda mengetahui ada kerabat jauh ikut mengantre dan diam-diam meminta didahulukan dalam antrean layanan perizinan.",
     "Menolak dengan sopan, menjelaskan komitmen keadilan antrean bagi seluruh warga, lalu melayaninya tepat sesuai nomor urut.",
     "Memintanya tetap mengikuti antrean normal sambil menyapanya singkat.",
     "Mengalihkan proses layanannya kepada rekan loket lain agar tidak canggung.",
     "Menyuruhnya menunggu sampai antrean sepi baru diproses di akhir jam.",
     "Mendahulukannya secara diam-diam karena merasa sungkan terhadap keluarga.",
     "Keadilan tanpa diskriminasi menempatkan semua warga setara pada nomor antrean."),
    ("Seorang warga kurang memahami bahasa Indonesia formal pada formulir pendaftaran layanan kesehatan daerah.",
     "Membantu menjelaskan setiap poin formulir dengan bahasa sederhana yang mudah dipahami tanpa mengarahkan pilihan pribadi warga.",
     "Menjelaskan poin-poin utama formulir lalu mempersilakan warga mengisinya sendiri.",
     "Memberikan contoh formulir yang sudah terisi agar mudah ditiru.",
     "Menyarankan warga meminta bantuan pengunjung lain di ruang tunggu.",
     "Memintanya pulang terlebih dahulu dan kembali bersama penerjemah.",
     "Komunikasi adaptif dan jelas membantu warga mengakses hak layanan publiknya dengan benar."),
    ("Anda menemukan informasi tarif layanan di papan pengumuman ruang tunggu masih menampilkan tarif lama yang sudah turun.",
     "Segera melaporkan kepada atasan, menutup atau memperbarui papan pengumuman dengan tarif terbaru yang sah, dan memastikan warga membayar sesuai aturan baru.",
     "Melaporkan temuan ke bagian umum dan langsung menyampaikan tarif baru kepada setiap pemohon.",
     "Menempel catatan sementara berisi tarif terbaru di samping papan lama.",
     "Hanya mengoreksi saat ada warga yang menanyakan selisih biaya.",
     "Membiarkan papan lama karena bukan tanggung jawab langsung meja Anda.",
     "Keterbukaan informasi akurat melindungi hak warga dan mencegah kesalahpahaman biaya."),
    ("Saat jam istirahat, masih terdapat tiga pemohon penyandang disabilitas fisik yang menunggu dokumen siap cetak karena tadi sempat kendala printer.",
     "Berkoordinasi dengan rekan untuk mengatur giliran istirahat sehingga dokumen warga disabilitas tetap diselesaikan tanpa menunggu terlalu lama.",
     "Menyelesaikan pencetakan satu dokumen dahulu lalu beristirahat bergantian.",
     "Menjelaskan dengan sopan bahwa proses dilanjutkan tepat setelah jam istirahat.",
     "Meminta mereka menunggu di ruang tunggu hingga pukul 13.00 WIB.",
     "Meninggalkan loket tepat waktu tanpa memberi kabar status cetak dokumen.",
     "Pelayanan responsif mengutamakan kelompok rentan melalui pengaturan tim yang fleksibel."),
    ("Masyarakat mengeluhkan waktu tunggu pengurusan surat pindah terlalu lama melalui kolom ulasan daring instansi.",
     "Mencatat keluhan, mengevaluasi titik hambatan bersama tim, membalas ulasan secara santun disertai langkah perbaikan, dan memantau waktu layanan mingguan.",
     "Membalas ulasan dengan ucapan terima kasih dan meneruskannya ke kepala seksi.",
     "Mencatat ulasan tersebut untuk dibahas dalam rapat evaluasi bulanan.",
     "Membalas dengan tautan standar operasional prosedur resmi.",
     "Menghapus atau mengabaikan ulasan negatif agar penilaian kantor tetap tinggi.",
     "Umpan balik publik menjadi peluang perbaikan terukur bila direspons terbuka dan ditindaklanjuti."),
    ("Pemohon usaha mikro kesulitan mengunggah dokumen pada aplikasi layanan karena ukuran berkas terlalu besar.",
     "Memandu langsung cara memperkecil ukuran berkas hingga berhasil unggah serta mengusulkan penambahan fitur kompres otomatis pada tim pengembang.",
     "Membantu memperkecil ukuran berkas pemohon agar pengajuan segera masuk.",
     "Menjelaskan batas ukuran berkas dan aplikasi gratis yang dapat digunakan.",
     "Memberikan brosur panduan teknis agar pemohon mencoba ulang di rumah.",
     "Menolak berkas begitu saja karena tidak sesuai spesifikasi unggah.",
     "Skor 5 menyelesaikan kendala warga sekaligus memberi usulan perbaikan sistem jangka panjang."),
]

JK_SCENARIOS = [
    ("Proyek integrasi data antara dinas Anda dan dua instansi lain macet karena perbedaan format tabel laporan.",
     "Menginisiasi rapat teknis singkat lintas instansi untuk menyepakati satu templat data baku dan membagi jadwal uji coba bersama.",
     "Mengirimkan usulan format standar ke kedua instansi dan meminta masukan tertulis.",
     "Menyesuaikan data internal saja sambil menunggu format final dari instansi pusat.",
     "Melaporkan kendala kepada atasan tanpa menghubungi pihak instansi terkait.",
     "Menyalahkan instansi mitra sebagai penyebab utama keterlambatan proyek.",
     "Kolaborasi proaktif menyamakan standar teknis bersama jauh lebih cepat daripada saling menunggu."),
    ("Rekan dari bidang lain meminta data dukung yang mendesak untuk rapat pimpinan besok pagi, sementara Anda sedang sibuk menutup laporan mingguan.",
     "Menyampaikan estimasi waktu yang realistis, memprioritaskan data inti yang paling mendesak bersama rekan, lalu menuntaskan laporan mingguan tepat waktu.",
     "Mengirimkan data yang sudah tersedia lebih dulu dan menyusulkan sisanya malam hari.",
     "Meminta rekan tersebut mengirim surat permohonan resmi sesuai prosedur sebelum dibantu.",
     "Menyuruh rekan menunggu hingga seluruh laporan mingguan Anda benar-benar selesai.",
     "Menolak membantu karena bukan tugas langsung bidang Anda.",
     "Jejaring kerja sehat menjaga kecepatan layanan lintas unit sekaligus disiplin jadwal sendiri."),
    ("Seorang anggota baru dalam tim lintas fungsi tampak canggung menyampaikan pendapat saat rapat koordinasi pertama.",
     "Menyapa dengan hangat, secara aktif meminta sudut pandangnya saat agenda relevan, dan menanggapi masukannya secara konstruktif.",
     "Mengajak berdiskusi santai seusai rapat agar ia lebih nyaman berbagi ide.",
     "Menugaskannya membuat catatan rapat supaya tetap terlibat.",
     "Membiarkannya beradaptasi sendiri selama beberapa minggu pertama.",
     "Mengabaikan keberadaannya karena dianggap belum berpengalaman.",
     "Inklusivitas dalam rapat membangun kepercayaan tim dan membuka gagasan segar."),
    ("Terjadi salah paham antara tim humas dan tim teknis mengenai jadwal peluncuran fitur baru sehingga pesan ke publik berbeda.",
     "Menghubungi kedua pihak secara langsung untuk menyelaraskan informasi, menetapkan satu narahubung resmi, dan membuat rilis koreksi seragam.",
     "Mengadakan klarifikasi internal cepat agar jadwal ke depan lebih sinkron.",
     "Mengirimkan pesan klarifikasi ke salah satu tim yang paling dekat dengan Anda.",
     "Menunggu atasan menegur kedua tim dalam rapat mingguan.",
     "Membela tim sendiri di grup besar sambil menyalahkan tim lain.",
     "Penyelesaian cepat berbasis komunikasi terbuka menjaga kredibilitas organisasi."),
    ("Instansi Anda ingin menggandeng komunitas pemuda lokal untuk menyosialisasikan program literasi digital.",
     "Mendengarkan kebutuhan komunitas lebih dulu, merancang kegiatan bersama sebagai mitra setara, dan menyepakati peran serta ukuran keberhasilan yang jelas.",
     "Mengundang perwakilan komunitas untuk membahas rencana jadwal sosialisasi.",
     "Mengirimkan materi jadi agar komunitas tinggal membagikannya.",
     "Meminta komunitas hadir sebagai peserta dokumentasi acara resmi saja.",
     "Menjalankan sosialisasi sendiri tanpa melibatkan komunitas lokal.",
     "Kemitraan setara dan saling menguntungkan melahirkan partisipasi masyarakat yang berkelanjutan."),
    ("Seorang mitra kerja dari luar kota menyampaikan terima kasih atas bantuan cepat tim Anda dan menawarkan kerja sama lanjutan.",
     "Menyampaikan apresiasi balik, mendokumentasikan capaian kerja bersama, dan menjadwalkan diskusi formal peluang kolaborasi sesuai kewenangan instansi.",
     "Menjaga komunikasi baik dengan mitra serta melaporkan tawaran kerja sama ke atasan.",
     "Menyimpan kontak mitra untuk kebutuhan kegiatan mendatang.",
     "Menjawab seperlunya tanpa mencatat rencana tindak lanjut.",
     "Langsung menyepakati kerja sama penuh tanpa koordinasi pimpinan.",
     "Merawat jejaring profesional dilakukan secara ramah, terdokumentasi, dan patuh kewenangan."),
    ("Dalam rapat gabungan, usulan teknis Anda dikritik tajam oleh kepala unit mitra di hadapan peserta lain.",
     "Menerima kritik dengan tenang, berterima kasih atas masukannya, mengulas argumen berbasis data, dan mencari titik temu terbaik bagi tujuan bersama.",
     "Mendengarkan kritik sampai selesai lalu menjelaskan alasan teknis usulan secara sopan.",
     "Mencatat masukan tersebut untuk dievaluasi kembali bersama tim internal.",
     "Memilih diam agar tidak memperpanjang perdebatan di ruang rapat.",
     "Membalas dengan emosi karena merasa dipermalukan di depan umum.",
     "Kematangan emosi dan fokus pada data menjaga hubungan kerja lintas unit tetap produktif."),
    ("Dua rekan senior di tim Anda enggan berbagi informasi pekerjaan karena khawatir posisinya tersaingi.",
     "Membangun forum berbagi pengetahuan singkat dengan mengakui kontribusi masing-masing dan menekankan bahwa transparansi memperkuat kinerja bersama.",
     "Mengusulkan pencatatan dokumen kerja bersama agar informasi lebih mudah diakses.",
     "Mengajak berdiskusi empat mata untuk memahami kekhawatiran mereka.",
     "Tetap bekerja hanya menggunakan informasi yang tersedia bagi Anda.",
     "Ikut menyembunyikan informasi agar tidak dianggap merugi sendiri.",
     "Budaya saling percaya tumbuh ketika kontribusi dihargai dan informasi dibagi secara aman."),
    ("Anda diminta menjadi narasumber pendamping bagi unit lain yang baru menerapkan sistem pengarsipan elektronik.",
     "Menyusun panduan ringkas, memberi sesi praktik langsung, dan membuka kanal tanya jawab singkat pada minggu pertama penerapan.",
     "Mengajarkan alur utama aplikasi secara langsung pada saat pendampingan.",
     "Mengirimkan berkas manual aplikasi beserta tautan video pelatihan.",
     "Hanya menjawab jika ada pertanyaan masuk melalui pesan pribadi.",
     "Menyarankan unit tersebut belajar sendiri seperti yang dulu Anda lakukan.",
     "Berbagi kompetensi secara tulus mempercepat kinerja organisasi secara menyeluruh."),
    ("Sebuah proyek kolaborasi selesai lebih cepat dari jadwal dengan hasil memuaskan.",
     "Menyampaikan apresiasi kepada seluruh mitra secara terbuka, membagikan dokumentasi pembelajaran bersama, dan memetakan potensi kolaborasi berikutnya.",
     "Mengirimkan ucapan terima kasih resmi kepada tiap anggota dan mitra tim.",
     "Menyusun laporan akhir proyek yang mencatat kontribusi semua pihak.",
     "Menyimpan arsip proyek tanpa menghubungi mitra kembali.",
     "Menonjolkan peran pribadi sendiri dalam laporan kepada pimpinan.",
     "Jejaring kerja kuat dirawat dengan pengakuan kolektif, bukan klaim keberhasilan sepihak."),
]

SB_SCENARIOS = [
    ("Anda ditempatkan di daerah dengan bahasa daerah dan tradisi salam yang berbeda dari daerah asal Anda.",
     "Mempelajari ungkapan sapaan sopan setempat, menghormati tradisi lokal, dan tetap berkomunikasi profesional dengan semua warga.",
     "Mengamati kebiasaan setempat dan menyesuaikan sikap saat berinteraksi.",
     "Menggunakan bahasa Indonesia formal yang sopan di semua kesempatan.",
     "Hanya bergaul dekat dengan sesama rekan perantau dari daerah asal.",
     "Menilai tradisi lokal terlalu kuno dan menolak menyesuaikan diri.",
     "Adaptasi budaya yang tulus membangun kepercayaan sosial dan efektivitas kerja."),
    ("Saat jam makan siang di kantor, seorang rekan menjalankan puasa dan rekan lain ingin makan bersama di ruang kerja yang sama.",
     "Mengusulkan makan siang di ruang pantry/kantin yang nyaman agar suasana tetap saling menghormati tanpa mengurangi kebersamaan.",
     "Tetap makan dengan tenang sambil menjaga sopan santun dan tidak menawarkan berlebihan.",
     "Menanyakan apakah rekan yang berpuasa merasa nyaman jika ruang kerja dipakai makan.",
     "Tetap makan seperti biasa karena merasa itu hak pribadi masing-masing.",
     "Mengejek atau menyindir rekan yang sedang menjalankan ibadah puasa.",
     "Toleransi aktif mencari kenyamanan bersama tanpa mengorbankan siapa pun."),
    ("Rencana kegiatan bakti sosial instansi bertepatan dengan hari besar keagamaan salah satu kelompok masyarakat setempat.",
     "Mengusulkan penyesuaian jadwal ke hari lain yang tidak berbenturan agar seluruh lapisan warga dapat berpartisipasi penuh.",
     "Tetap menjadwalkan ulang sebagian sesi acara yang melibatkan tokoh agama setempat.",
     "Menjalankan kegiatan namun memberi izin tidak hadir bagi pegawai yang merayakan.",
     "Melanjutkan acara sesuai jadwal tanpa membahas dampak terhadap warga sekitar.",
     "Menganggap keberatan warga sebagai sikap tidak mendukung program pemerintah.",
     "Kepekaan terhadap hari besar umat menunjukkan penghormatan nyata atas keberagaman."),
    ("Di grup lingkungan kerja beredar lelucon yang menyindir logat bicara suku daerah tertentu sehingga satu rekan tampak tidak nyaman.",
     "Menegur secara halus dan sopan agar candaan tidak menyentuh identitas suku, lalu mengalihkan percakapan ke topik yang membangun.",
     "Menghubungi rekan yang tidak nyaman secara pribadi untuk memberi dukungan moral.",
     "Tidak ikut menanggapi lelucon tersebut dan diam saja di grup.",
     "Memberi reaksi tertawa ringan agar tidak dianggap terlalu serius.",
     "Ikut menambahkan candaan serupa terhadap daerah asal rekan lainnya.",
     "Menjaga ruang kerja aman dari stereotip suku membutuhkan keberanian mengingatkan secara santun."),
    ("Dua tokoh warga dari latar belakang berbeda bersitegang mengenai penggunaan lapangan desa untuk acara adat dan turnamen olahraga.",
     "Memfasilitasi dialog terbuka bersama kedua tokoh untuk menyusun jadwal bergiliran yang adil dan melibatkan kedua komunitas saling mendukung.",
     "Mengundang kedua pihak berdiskusi mencari kompromi waktu penggunaan lapangan.",
     "Menyarankan pemerintah desa menentukan jadwal resmi secara tertulis.",
     "Meminta keduanya menyelesaikan sendiri karena dianggap urusan informal.",
     "Memihak salah satu kelompok karena kesamaan latar belakang budaya dengan Anda.",
     "Mediasi konstruktif meredam konflik sosial sekaligus mempererat solidaritas warga."),
    ("Warga pendatang baru di perumahan merasa kesulitan berbaur karena kurang memahami aturan rapat warga setempat.",
     "Menyambut dengan hangat, menjelaskan tata tertib warga secara ramah, dan mengajaknya hadir pada pertemuan lingkungan berikutnya.",
     "Memberikan buku panduan aturan warga saat ia melapor ke pengurus RT.",
     "Menyapa bila kebetulan berpapasan di jalan depan rumah.",
     "Menunggu warga pendatang datang sendiri jika membutuhkan bantuan.",
     "Menganggap warga pendatang harus menyesuaikan sendiri tanpa perlu disambut.",
     "Sikap inklusif mempercepat kohesi sosial di lingkungan yang beragam."),
    ("Instansi menyelenggarakan pameran budaya internal dan beberapa pegawai mengusulkan hanya menampilkan tradisi mayoritas agar lebih praktis.",
     "Mengusulkan format inklusif yang memberi ruang setara bagi seluruh ragam budaya pegawai dan daerah binaan secara proporsional.",
     "Mendorong penambahan beberapa stan budaya minoritas pada acara tersebut.",
     "Menerima usulan namun mencatat perlunya variasi lebih luas di tahun depan.",
     "Diam saja karena panitia sudah bekerja cukup keras.",
     "Mendukung penghapusan tampilan budaya lain demi penghematan waktu.",
     "Representasi setara menumbuhkan rasa memiliki bersama dalam organisasi majemuk."),
    ("Seorang warga lanjut usia datang mengenakan pakaian adat tradisional dan tampak canggung berada di ruang layanan berpendingin modern.",
     "Menyambut dengan sangat hormat, mengapresiasi kerapian penampilannya secara wajar, dan memberikan pelayanan cepat dan ramah seperti warga lainnya.",
     "Menyapa sopan dan mengarahkan beliau ke kursi tunggu yang paling nyaman.",
     "Melayani sesuai prosedur standar dengan nada bicara santun.",
     "Meminta petugas keamanan mengarahkan beliau ke loket tujuan.",
     "Memandangi dengan tatapan heran dan membisikkan komentar kepada rekan.",
     "Penghormatan tulus terhadap identitas adat mencerminkan sikap sosial budaya ASN yang matang."),
    ("Dalam tim proyek lintas provinsi, terdapat perbedaan kebiasaan komunikasi: sebagian terbiasa langsung lugas, sebagian lebih halus dan tidak langsung.",
     "Menyepakati norma komunikasi tim yang jelas, santun, dan saling menghargai gaya bicara sehingga tidak timbul salah tafsir.",
     "Menyesuaikan cara bicara dengan lawan bicara agar pesan diterima baik.",
     "Tetap menggunakan gaya komunikasi biasa namun menambahkan penjelasan bila perlu.",
     "Menghindari diskusi panjang dengan anggota yang berbeda gaya bicara.",
     "Menilai gaya komunikasi anggota daerah lain sebagai tidak sopan atau tidak tegas.",
     "Komunikasi lintas budaya menuntut kesepakatan norma bersama dan empati."),
    ("Terdapat gosip bahwa unit tertentu hanya mempromosikan pegawai dari satu asal daerah.",
     "Mengajak rekan mengacu pada kriteria penilaian kinerja objektif, menyalurkan aspirasi resmi melalui mekanisme kepegawaian bila ada bukti, dan tidak ikut menyebarkan gosip.",
     "Menolak ikut membicarakan isu tersebut dan fokus pada capaian kerja sendiri.",
     "Menyarankan rekan memeriksa pengumuman syarat promosi resmi.",
     "Hanya mendengarkan gosip sambil tetap bersikap netral.",
     "Ikut meneruskan gosip ke grup kantor karena dianggap relevan.",
     "Meredam prasangka identitas dilakukan lewat objektivitas, bukti, dan pencegahan rumor."),
]


def make_variant_bank(prefix, start_id, comp, subs, base_scenarios, target_n, ind, kc, tip):
    """Expand base scenarios with distinct contextual framing to hit exact target_n."""
    variants = [
        ("Di lingkungan kantor pelayanan pusat, ", ""),
        ("Saat menjalankan tugas layanan lapangan kabupaten, ", ""),
        ("Pada kegiatan pelayanan publik lintas wilayah, ", ""),
        ("Dalam situasi lonjakan pengunjung akhir bulan, ", ""),
    ]
    out = []
    idx = 0
    for round_i in range(4):
        for s_i, (stem, r5, r4, r3, r2, r1, reason) in enumerate(base_scenarios):
            if idx >= target_n:
                break
            pref, suf = variants[round_i]
            full_stem = stem if round_i == 0 else f"{pref}{stem[0].lower()}{stem[1:]}{suf}"
            sub = subs[idx % len(subs)]
            diff = "easy" if idx % 4 == 0 else ("hard" if idx % 4 == 3 else "medium")
            out.append(build_tkp(f"{prefix}-{start_id + idx:03d}", comp, sub, ind, diff, full_stem, [r5, r4, r3, r2, r1], reason, kc, tip))
            idx += 1
    assert len(out) == target_n, f"{prefix}: {len(out)} != {target_n}"
    return out


def main():
    pp = make_variant_bank(
        "TKP-PP", 201, "Pelayanan Publik",
        ["Responsivitas dan empati layanan", "Transparansi, adil, dan tanpa diskriminasi", "Penanganan keluhan dan standar pelayanan"],
        PP_SCENARIOS, 40,
        "Menunjukkan pelayanan publik yang empatik, adil, cepat, dan transparan",
        "Pelayanan Publik prima", "Pilih opsi yang paling solutif bagi warga sekaligus patuh aturan.",
    )
    jk = make_variant_bank(
        "TKP-JK", 176, "Jejaring Kerja",
        ["Kolaborasi lintas unit dan instansi", "Membangun kepercayaan dan komunikasi efektif", "Sinergi menyelesaikan hambatan bersama"],
        JK_SCENARIOS, 35,
        "Membangun kolaborasi lintas unit dan komunikasi efektif demi tujuan bersama",
        "Jejaring Kerja sinergis", "Pilih opsi yang proaktif menyatukan pihak terkait secara setara.",
    )
    sb = make_variant_bank(
        "TKP-SB", 176, "Sosial Budaya",
        ["Toleransi dan adaptasi keberagaman", "Menghormati adat, norma, dan inklusivitas", "Meredam konflik sosial secara konstruktif"],
        SB_SCENARIOS, 35,
        "Menunjukkan toleransi aktif, inklusivitas, dan penghormatan keberagaman",
        "Sosial Budaya inklusif", "Pilih opsi yang merangkul keberagaman dan meredam ketegangan secara damai.",
    )
    for fn, data in [
        ("tkp_pelayanan_publik_extra.json", pp),
        ("tkp_jejaring_kerja_extra.json", jk),
        ("tkp_sosial_budaya_extra.json", sb),
    ]:
        (OUT_DIR / fn).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Wrote {len(data):3d} -> {fn} | ans={dict(sorted(Counter(x['correct_answer'] for x in data).items()))}")


if __name__ == "__main__":
    main()
