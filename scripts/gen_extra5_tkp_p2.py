"""Generate 115 extra unique TKP Part 2 questions for TRYOUT-26..TRYOUT-30:
- 40 Adaptasi terhadap Perkembangan TIK (TKP-TIK-201..240)
- 40 Profesionalisme (TKP-PR-201..240)
- 35 Anti Radikalisme (TKP-AR-176..210)
Strictly synced per-option .score and option_scores (1..5).
"""
import json
import random
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "scripts" / "data" / "extra_5"
OUT_DIR.mkdir(parents=True, exist_ok=True)
rng = random.Random(20263006)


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


def make_variant_bank(prefix, start_id, comp, subs, base_scenarios, target_n, ind, kc, tip):
    variants = [
        ("Pada operasional harian unit kerja Anda, ", ""),
        ("Di lingkungan kantor pelayanan terpadu, ", ""),
        ("Selama masa transformasi digital instansi, ", ""),
        ("Saat koordinasi tugas lintas bagian berlangsung, ", ""),
    ]
    out = []
    idx = 0
    for round_i in range(4):
        for stem, r5, r4, r3, r2, r1, reason in base_scenarios:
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


TIK_SCENARIOS = [
    ("Instansi meluncurkan aplikasi persuratan elektronik baru untuk menggantikan disposisi kertas, sementara sebagian pegawai senior masih terbiasa cara manual.",
     "Mempelajari fitur utama secara mandiri lebih dulu, menyusun panduan singkat bergambar, lalu mendampingi rekan senior berlatih bertahap.",
     "Menguasai aplikasi baru dan membantu rekan bila mereka meminta bantuan.",
     "Mengikuti jadwal pelatihan resmi kantor dan mulai memakai sistem secara bertahap.",
     "Memakai aplikasi hanya untuk surat wajib sementara sisanya tetap cetak kertas.",
     "Menolak beralih ke sistem digital karena merasa cara lama sudah cukup efektif.",
     "Skor 5 menunjukkan adaptasi cepat sekaligus inisiatif membantu tim bermigrasi mulus."),
    ("Anda menerima surel mencurigakan mengatasnamakan admin TI yang meminta kata sandi akun dinas melalui tautan luar.",
     "Tidak mengklik tautan, segera memverifikasi langsung ke kanal resmi tim TI, dan melaporkan surel phishing agar rekan lain waspada.",
     "Menghapus surel tersebut dan menginformasikan kepada rekan satu meja.",
     "Mengabaikan surel tanpa membuka tautan di dalamnya.",
     "Membuka tautan sekadar untuk melihat apakah tampilannya meyakinkan.",
     "Memasukkan kata sandi sementara karena takut akun dinas dinonaktifkan.",
     "Disiplin keamanan siber mencakup menolak phishing, verifikasi resmi, dan pelaporan dini."),
    ("Laporan bulanan masih direkap manual dari 15 berkas berbeda sehingga memakan waktu dua hari penuh setiap akhir bulan.",
     "Merancang templat otomatis berbasis rumus/validasi standar, menguji akurasinya bersama tim, dan mendokumentasikan cara pakainya.",
     "Menggunakan rumus spreadsheet untuk mempercepat rekap bagian tugas sendiri.",
     "Mengusulkan pelatihan pengolahan data kepada atasan.",
     "Tetap merekap manual namun meminta tambahan satu rekan membantu.",
     "Membiarkan proses dua hari tersebut karena sudah berlangsung bertahun-tahun.",
     "Pemanfaatan TIK efisien lahir dari otomasi terukur, teruji, dan mudah dipakai tim."),
    ("Anda melihat rekan mengunggah foto dokumen kerja yang memuat nomor induk kependudukan warga ke grup pesan tidak resmi untuk menanyakan format.",
     "Mengingatkan secara sopan untuk menghapus gambar tersebut, menyamarkan data sensitif bila perlu berdiskusi, dan memakai kanal resmi terenkripsi.",
     "Menyarankan rekan segera menutup bagian data pribadi pada gambar tersebut.",
     "Melaporkan kejadian tersebut kepada pengawas keamanan informasi internal.",
     "Tidak ikut mengunduh gambar itu namun tidak memberi tahu rekan.",
     "Ikut meneruskan gambar tersebut ke grup lain agar lebih cepat mendapat jawaban.",
     "Perlindungan data pribadi membutuhkan tindakan cepat dan santun untuk meminimalkan paparan."),
    ("Koneksi internet kantor mendadak lambat menjelang tenggat rapat daring penting bersama mitra provinsi.",
     "Segera beralih ke jaringan cadangan aman (hotspot resmi/kabel LAN), mematikan kamera sementara agar audio stabil, dan menyiapkan ringkasan cadangan.",
     "Menggunakan jaringan cadangan ponsel sambil tetap mengikuti rapat.",
     "Melaporkan gangguan jaringan ke tim TI dan menunggu sambungan pulih.",
     "Tetap bertahan di sambungan yang terputus-putus tanpa memberi kabar.",
     "Keluar dari rapat daring begitu saja tanpa konfirmasi ulang.",
     "Ketangkasan teknis dan rencana cadangan menjaga kelancaran komunikasi kedinasan."),
    ("Terdapat fitur baru berbasis analitik sederhana pada dasbor layanan yang belum pernah diajarkan pada pelatihan sebelumnya.",
     "Meluangkan waktu mempelajari dokumentasi resmi, mencoba pada data simulasi aman, lalu membagikan temuan bermanfaat dalam rapat tim.",
     "Mempelajari fitur tersebut untuk mempermudah pemantauan tugas pribadi.",
     "Mencatat fitur baru itu untuk ditanyakan saat ada pelatihan lanjutan.",
     "Mengabaikannya selama fitur lama masih bisa dipakai.",
     "Menghindari pemakaian fitur baru karena khawatir merusak tampilan laporan.",
     "Pembelajaran mandiri terhadap TIK menjaga relevansi dan produktivitas ASN."),
    ("Atasan meminta penyimpanan arsip tim dipindahkan ke layanan awan resmi instansi, namun beberapa berkas belum terstruktur namanya.",
     "Menyusun standar penamaan folder/berkas bersama tim, menata arsip terstruktur, mengatur hak akses sesuai peran, dan melakukan pencadangan.",
     "Mengunggah berkas dengan nama yang rapi dan memberi tahu struktur foldernya.",
     "Memindahkan seluruh berkas apa adanya agar selesai lebih cepat.",
     "Menyimpan sebagian berkas penting tetap di komputer pribadi saja.",
     "Menolak pemindahan karena takut lupa letak berkas lama.",
     "Tata kelola arsip digital memadukan kerapian metadata, kontrol akses, dan backup."),
    ("Warga menyarankan agar informasi jadwal layanan keliling juga dibagikan dalam bentuk infografis digital yang mudah dibaca di ponsel.",
     "Mengolah jadwal resmi menjadi infografis ringkas, jelas, aksesibel, memvalidasi isinya ke atasan, lalu memublikasikannya di kanal resmi.",
     "Membuat ringkasan teks terstruktur untuk diunggah di media sosial kantor.",
     "Mencatat saran warga untuk disampaikan kepada tim humas.",
     "Mengarahkan warga membaca pengumuman PDF panjang di situs web.",
     "Menolak saran karena menganggap warga cukup datang melihat papan pengumuman.",
     "Pemanfaatan TIK berorientasi pengguna memperluas jangkauan keterbukaan informasi."),
    ("Komputer kerja menampilkan notifikasi pembaruan keamanan sistem operasi penting di tengah minggu kerja padat.",
     "Menjadwalkan pembaruan resmi di luar jam layanan aktif setelah menyimpan seluruh pekerjaan dan membuat cadangan singkat.",
     "Melakukan pembaruan keamanan pada akhir jam kerja hari itu juga.",
     "Bertanya kepada tim TI kapan jadwal pembaruan serentak kantor.",
     "Menunda pembaruan selama beberapa minggu karena khawatir lambat.",
     "Mematikan fitur pembaruan otomatis secara permanen.",
     "Pembaruan sistem tepat waktu menutup celah kerentanan tanpa mengganggu jam layanan."),
    ("Rekan mengusulkan menggunakan aplikasi gratis tidak resmi dari internet untuk menggabungkan dokumen rahasia kontrak pengadaan.",
     "Menolak dengan sopan, menjelaskan risiko kebocoran data pada situs pihak ketiga, dan menyarankan perangkat luring resmi yang disetujui kantor.",
     "Menggunakan perangkat lunak resmi kantor saja untuk memproses dokumen rahasia.",
     "Meminta izin tim TI sebelum mengunggah dokumen ke layanan mana pun.",
     "Menghapus nama instansi terlebih dahulu sebelum mengunggah ke situs gratis.",
     "Langsung mengunggah dokumen kontrak utuh agar proses penggabungan cepat selesai.",
     "Kerahasiaan dokumen negara tidak boleh dipertaruhkan pada alat daring tak terverifikasi."),
]

PR_SCENARIOS = [
    ("Dua jam sebelum tenggat laporan tahunan, ditemukan ketidaksinkronan data antara tabel ringkasan dan lampiran.",
     "Segera memetakan sumber selisih, memverifikasi ulang bukti asli bersama rekan terkait, mengoreksi keduanya hingga konsisten, dan menyerahkan laporan akurat tepat waktu.",
     "Melaporkan selisih kepada atasan dan langsung fokus memperbaiki angka utama.",
     "Menyerahkan laporan sementara dengan catatan bagian lampiran sedang dicek.",
     "Menunda penyerahan laporan sampai keesokan hari tanpa konfirmasi awal.",
     "Mengubah angka lampiran secara asal agar terlihat cocok dengan ringkasan.",
     "Profesionalisme menggabungkan akurasi, verifikasi bukti, dan ketepatan waktu."),
    ("Anda menerima dua penugasan mendesak dari pimpinan pada hari yang sama dengan tenggat berdekatan.",
     "Menyusun prioritas berdasarkan dampak dan urgensi, mengomunikasikan rencana pengerjaan serta estimasi waktu secara transparan kepada pimpinan, lalu menuntaskan keduanya.",
     "Mengerjakan tugas paling mendesak lebih dulu sambil memberi tahu pimpinan.",
     "Meminta bantuan rekan untuk berbagi bagian tugas agar selesai bersama.",
     "Mengerjakan kedua tugas bergantian tanpa jadwal jelas hingga salah satunya terlambat.",
     "Mengeluh di grup kerja bahwa beban tugas tidak masuk akal.",
     "Manajemen prioritas dan komunikasi proaktif menunjukkan kendali kinerja yang matang."),
    ("Hasil evaluasi kinerja semester menunjukkan nilai ketelitian administrasi Anda berada di bawah target tim.",
     "Menerima umpan balik dengan lapang dada, menyusun daftar periksa verifikasi mandiri, berlatih rutin, dan meminta evaluasi ulang bulan berikutnya.",
     "Mencatat bagian yang sering keliru agar lebih berhati-hati ke depannya.",
     "Mengikuti saran atasan untuk memeriksa ulang berkas sebelum diserahkan.",
     "Merasa evaluasi kurang adil namun tetap melanjutkan cara kerja biasa.",
     "Menyalahkan tingginya volume pekerjaan sebagai penyebab tunggal kekeliruan.",
     "Ketangguhan kerja dan perbaikan diri berbasis umpan balik adalah inti profesionalisme."),
    ("Sebuah proyek mendadak kehilangan anggota kunci karena sakit menjelang minggu presentasi akhir.",
     "Melakukan serah terima catatan singkat yang ada, membagi ulang sisa tugas berdasarkan keahlian tim, dan menjaga mutu presentasi tetap sesuai standar.",
     "Mengambil alih bagian pekerjaan paling kritis agar tenggat tetap tercapai.",
     "Melaporkan kondisi kepada atasan dan meminta perpanjangan tenggat.",
     "Menyelesaikan bagian sendiri saja sambil menunggu anggota tersebut sembuh.",
     "Meminta presentasi dibatalkan karena tim tidak lengkap.",
     "Profesionalisme menjaga kontinuitas hasil kerja tim dalam situasi tak terduga."),
    ("Dalam proses seleksi penerima bantuan, seorang kenalan meminta Anda memberi nilai tambah sedikit agar lolos batas minimal.",
     "Menolak secara tegas namun sopan serta menilai seluruh pendaftar murni berdasarkan rubrik objektif dan bukti terverifikasi.",
     "Tetap menilai sesuai bukti tanpa menanggapi permintaan kenalan tersebut.",
     "Menginformasikan kepada ketua panitia adanya upaya pendekatan tersebut.",
     "Menyerahkan penilaian berkas kenalan itu kepada rekan tanpa menjelaskan alasannya.",
     "Menambahkan sedikit nilai karena merasa tidak merugikan pendaftar lain terlalu besar.",
     "Keputusan objektif dan akuntabel menolak segala bentuk intervensi personal."),
    ("Anda ditugaskan menangani bidang kebijakan baru yang belum pernah dikerjakan sebelumnya.",
     "Menyusun rencana belajar terarah, mempelajari regulasi terkait, berdiskusi dengan pegawai berpengalaman, dan segera membuat draf kerja awal untuk ditinjau.",
     "Membaca regulasi utama dan bertanya saat menemukan istilah teknis baru.",
     "Menjalankan arahan pimpinan langkah demi langkah sambil belajar.",
     "Menunggu ada bimbingan resmi penuh sebelum mulai bekerja.",
     "Meminta dipindahkan kembali ke tugas lama karena merasa tidak cocok.",
     "Kemauan belajar cepat mencerminkan ketangguhan ASN menghadapi perubahan tugas."),
    ("Saat rapat evaluasi, usulan ide yang pernah Anda siapkan lama ditolak pimpinan karena keterbatasan anggaran.",
     "Menerima keputusan dengan profesional, menanyakan batasan anggaran agar dapat merancang versi bertahap yang realistis, dan mendukung penuh opsi terpilih.",
     "Menerima keputusan rapat dan menawarkan bantuan pada rencana alternatif.",
     "Menyimpan ide tersebut untuk diajukan kembali tahun anggaran mendatang.",
     "Tetap hadir dalam pelaksanaan namun bekerja sekadarnya tanpa antusiasme.",
     "Membicarakan kekecewaan secara terbuka dan enggan mendukung keputusan pimpinan.",
     "Profesionalisme memisahkan ego pribadi dari keputusan kolektif organisasi."),
    ("Anda secara tidak sengaja mengirim versi draf surat yang salah kepada satu unit eksternal.",
     "Segera menghubungi penerima untuk menarik draf tersebut, mengirimkan versi final yang benar dengan permohonan maaf profesional, dan mengevaluasi langkah pengecekan ulang.",
     "Langsung mengirim surat revisi resmi disertai keterangan penarikan draf lama.",
     "Melaporkan kekeliruan kepada atasan dan meminta arahan perbaikan.",
     "Berharap penerima tidak membaca bagian yang keliru tersebut.",
     "Menghapus riwayat pengiriman di komputer sendiri tanpa memberitahu penerima.",
     "Tanggung jawab cepat meminimalkan dampak kekeliruan dan menjaga reputasi instansi."),
    ("Waktu istirahat selesai namun beberapa rekan masih asyik berbincang sehingga layanan kembali terlambat 15 menit.",
     "Kembali ke meja tepat waktu membuka layanan, serta mengajak rekan secara sopan menjaga disiplin jam kerja demi kenyamanan warga menunggu.",
     "Segera kembali bekerja tepat waktu melayani warga tanpa menunda.",
     "Menunggu lima menit lalu ikut mengajak rekan kembali ke meja.",
     "Ikut berbincang sebentar sambil memantau antrean dari jauh.",
     "Menunggu rekan kembali terlebih dahulu baru ikut duduk di loket.",
     "Disiplin diri dan keteladanan sopan menjaga standar waktu pelayanan publik."),
    ("Instansi membuka kesempatan mengikuti kursus singkat peningkatan kompetensi analitik yang diadakan di luar jam kerja rutin.",
     "Mendaftar dengan sungguh-sungguh, mengatur waktu pribadi secara seimbang, dan berkomitmen menerapkan ilmunya untuk memperbaiki kualitas laporan unit.",
     "Mendaftar bila topik kursus relevan langsung dengan tugas saat ini.",
     "Mempertimbangkan mengikuti kursus bila mendapatkan surat tugas atau insentif.",
     "Menunggu rekomendasi langsung dari atasan sebelum mendaftar.",
     "Menolak karena merasa kemampuan saat ini sudah cukup hingga pensiun.",
     "Semangat belajar berkelanjutan memperkuat mutu kinerja jangka panjang."),
]

AR_SCENARIOS = [
    ("Sebuah grup percakapan kerja mulai menerima kiriman tautan dari rekan yang mengajak menolak Pancasila dan mengganti dasar negara.",
     "Menolak ajakan tersebut secara tegas dan santun, mengingatkan komitmen sumpah ASN pada Pancasila, menyimpan bukti, dan melaporkannya melalui saluran resmi pimpinan/pengawas.",
     "Mengingatkan grup agar tidak menyebarkan paham yang bertentangan dengan dasar negara dan melapor ke atasan.",
     "Tidak menanggapi tautan tersebut lalu melaporkan secara pribadi kepada atasan.",
     "Keluar dari grup percakapan tersebut tanpa mengambil langkah lain.",
     "Ikut membuka dan menyebarkan tautan itu agar rekan lain bisa menilainya sendiri.",
     "Deteksi dini, ketegasan menolak paham anti-Pancasila, dan pelaporan resmi mencegah penyebaran radikalisme."),
    ("Seorang pegawai baru terlihat mulai mengisolasi diri dan melabeli rekan berbeda keyakinan sebagai 'musuh' yang tidak layak diajak bekerja sama.",
     "Melakukan pendekatan tenang untuk mengonfirmasi situasi, menegaskan nilai kebangsaan serta profesionalisme kerja tanpa diskriminasi, dan mengomunikasikan ke atasan untuk pembinaan.",
     "Mengingatkan secara sopan bahwa seluruh ASN wajib bekerja sama tanpa memandang keyakinan.",
     "Melaporkan pola sikap eksklusif tersebut kepada pimpinan agar ditindaklanjuti secara bijak.",
     "Tetap bekerja profesional dengannya namun tidak ikut membahas sikap tersebut.",
     "Ikut membalas dengan menjauhi dan menyebarkan cap negatif terhadap pegawai baru itu.",
     "Pencegahan dini bersifat tegas pada nilai kebangsaan sekaligus bijaksana melalui mekanisme pembinaan."),
    ("Di media sosial, seseorang memakai seragam instansi sambil mengunggah ujaran kebencian yang memprovokasi permusuhan antarsuku.",
     "Mendokumentasikan bukti unggahan secara objektif, tidak memperkeruh kolom komentar, dan segera melaporkannya kepada pejabat pembina kepegawaian/pengawas internal.",
     "Melaporkan unggahan melalui mekanisme pengaduan resmi instansi dan fitur pelaporan platform.",
     "Mengingatkan pemilik akun secara pribadi agar segera menghapus ujaran kebencian itu.",
     "Mengabaikan unggahan tersebut karena merasa dilakukan di luar jam kerja.",
     "Membagikan ulang unggahan itu ke berbagai grup dengan komentar memanas-manasi.",
     "Penanganan cepat berbasis bukti menjaga netralitas instansi dan meredam eskalasi kebencian."),
    ("Seorang narasumber luar pada diskusi terbuka kantor menyelipkan narasi yang membenarkan kekerasan sebagai cara mengubah kebijakan negara.",
     "Menyela secara sopan sesuai etika forum untuk meluruskan bahwa perubahan kebijakan wajib melalui koridor hukum dan demokrasi, serta melaporkan materi kepada penyelenggara/pimpinan.",
     "Menyampaikan tanggapan kritis berbasis konstitusi dalam sesi tanya jawab.",
     "Melaporkan muatan diskusi tersebut kepada panitia setelah acara selesai.",
     "Tidak menyimak bagian itu karena tidak setuju dengan pandangannya.",
     "Ikut membenarkan narasi kekerasan karena merasa kecewa dengan birokrasi.",
     "Keberanian meluruskan narasi kekerasan secara tenang dan konstitusional menjaga moderasi publik."),
    ("Anda diajak menghadiri pertemuan tertutup berdalih kajian rutin yang ternyata meminta peserta berjanji setia kepada kelompok penolak kedaulatan NKRI.",
     "Menolak bergabung, segera meninggalkan pertemuan secara aman, dan melaporkan indikasi perekrutan terlarang tersebut kepada pihak berwenang/atasan.",
     "Menolak ajakan tersebut dengan tegas dan menjauh dari kelompok itu.",
     "Meninggalkan ruangan sambil berdalih memiliki agenda lain.",
     "Tetap duduk mendengarkan hingga selesai namun tidak menandatangani apa pun.",
     "Ikut menandatangani janji setia karena merasa segan terhadap pengundang.",
     "Penolakan tegas dan pelaporan dini memutus rantai perekrutan paham anti-NKRI."),
    ("Pada kolom komentar akun resmi layanan publik, beredar provokasi yang mengajak warga memboikot petugas dari latar belakang agama tertentu.",
     "Menyembunyikan/memoderasi komentar melanggar aturan sesuai SOP, merilis pesan netral bahwa layanan terbuka bagi semua warga, dan mendokumentasikan insiden bila berlanjut.",
     "Menegaskan di balasan resmi bahwa seluruh layanan berprinsip adil dan tanpa diskriminasi.",
     "Melaporkan komentar provokatif tersebut kepada koordinator humas dan keamanan.",
     "Membiarkan komentar tersebut agar dianggap menjamin kebebasan berekspresi.",
     "Membalas provokasi dengan komentar menyerang balik bernada serupa.",
     "Moderasi objektif menjaga ruang layanan digital tetap aman, adil, dan sejuk."),
    ("Seorang rekan meminta sumbangan dana mengatasnamakan aksi sosial, namun menolak menjelaskan lembaga resmi, laporan penggunaan, maupun tujuan penyalurannya.",
     "Menolak menyumbang secara sopan, mengingatkan pentingnya transparansi lembaga resmi, dan waspada bila terdapat indikasi pendanaan kegiatan ilegal.",
     "Memilih menyalurkan bantuan langsung melalui lembaga resmi yang terdaftar dan diaudit.",
     "Menolak sementara sampai rekan tersebut membawa bukti resmi lembaga.",
     "Memberi nominal kecil sekadar menjaga perasaan rekan.",
     "Langsung menyumbang dalam jumlah besar tanpa memeriksa legalitasnya.",
     "Kewaspadaan terhadap penggalangan dana tak jelas mencegah risiko penyalahgunaan dana ilegal."),
    ("Dalam rapat lingkungan, muncul usulan melarang warga dari golongan minoritas mengikuti musyawarah kampung karena dianggap tidak sepaham.",
     "Menolak tegas usulan diskriminatif tersebut dan mengingatkan bahwa seluruh warga memiliki hak setara sesuai konstitusi dan prinsip Bhinneka Tunggal Ika.",
     "Menyampaikan pandangan agar musyawarah tetap terbuka bagi seluruh perwakilan warga.",
     "Meminta pimpinan rapat meninjau ulang usulan berdasarkan aturan resmi.",
     "Memilih tidak memberikan suara karena tidak ingin berselisih.",
     "Menyetujui larangan tersebut agar rapat berjalan cepat dan satu suara.",
     "Menjaga moderasi dan hak konstitusional warga adalah benteng terhadap intoleransi."),
    ("Anda menerima selebaran digital yang mengklaim suatu golongan selalu merugikan negara dan mengajak pembaca memusuhi mereka.",
     "Tidak menyebarkan, memverifikasi fakta, mengedukasi pengirim secara tenang agar tidak termakan provokasi, serta melaporkan konten kebencian tersebut.",
     "Menghapus selebaran dan melaporkan akun penyebar melalui kanal resmi platform.",
     "Menyimpannya sendiri dan tidak meneruskannya ke siapa pun.",
     "Meneruskan selebaran ke teman dekat untuk menanyakan pendapatnya.",
     "Membagikannya ke grup besar disertai kalimat bernada curiga.",
     "Memutus rantai ujaran kebencian dimulai dari menolak menyebarluaskan dan melapor."),
    ("Pimpinan meminta masukan upaya preventif mencegah penyebaran intoleransi dan radikalisme di kalangan pegawai baru.",
     "Mengusulkan penguatan moderasi beragama, wawasan kebangsaan kontekstual, ruang dialog inklusif, serta kanal pelaporan dini yang aman dan rahasia.",
     "Menyarankan seminar rutin wawasan kebangsaan dan etika bermedia sosial bagi ASN.",
     "Mengusulkan penandatanganan ulang pakta integritas kebangsaan setiap tahun.",
     "Menyarankan pengawasan ketat semata tanpa program pembinaan dan dialog.",
     "Menganggap pencegahan tidak perlu karena belum pernah ada insiden besar.",
     "Pencegahan efektif memadukan literasi nilai kebangsaan, ruang dialog, dan deteksi dini aman."),
]


def main():
    tik = make_variant_bank(
        "TKP-TIK", 201, "Adaptasi terhadap Perkembangan TIK",
        ["Pemanfaatan teknologi untuk efisiensi kerja", "Keamanan siber, etika digital, dan perlindungan data", "Pembelajaran mandiri terhadap sistem baru"],
        TIK_SCENARIOS, 40,
        "Memanfaatkan TIK secara efisien, aman, etis, dan terus belajar mandiri",
        "Adaptasi TIK aman & efisien", "Pilih opsi yang mengoptimalkan teknologi sekaligus menjaga keamanan data.",
    )
    pr = make_variant_bank(
        "TKP-PR", 201, "Profesionalisme",
        ["Disiplin, target kinerja, dan prioritas tugas", "Pengambilan keputusan objektif dan akuntabel", "Pengembangan kompetensi dan ketangguhan kerja"],
        PR_SCENARIOS, 40,
        "Menunjukkan disiplin, objektivitas, tanggung jawab, dan ketangguhan kerja",
        "Profesionalisme ASN", "Pilih opsi yang tuntas, objektif, terukur, dan bertanggung jawab.",
    )
    ar = make_variant_bank(
        "TKP-AR", 176, "Anti Radikalisme",
        ["Deteksi dini dan penolakan paham ekstremisme", "Menjaga netralitas dan moderasi di lingkungan kerja", "Pelaporan dan pencegahan penyebaran ujaran kebencian"],
        AR_SCENARIOS, 35,
        "Menolak ekstremisme/intoleransi dan menjaga keutuhan Pancasila & NKRI",
        "Anti Radikalisme & Moderasi", "Tolak tegas, tetap tenang, dan laporkan lewat jalur resmi.",
    )
    for fn, data in [
        ("tkp_tik_extra.json", tik),
        ("tkp_profesionalisme_extra.json", pr),
        ("tkp_anti_radikalisme_extra.json", ar),
    ]:
        (OUT_DIR / fn).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Wrote {len(data):3d} -> {fn} | ans={dict(sorted(Counter(x['correct_answer'] for x in data).items()))}")


if __name__ == "__main__":
    main()
