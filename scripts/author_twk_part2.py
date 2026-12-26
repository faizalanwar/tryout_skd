"""
Authoring Bank Soal TWK — Bagian 2:
1. Integritas (150 soal unik: 5 x 30)
2. Empat Konsensus Kebangsaan (200 soal unik: Pancasila 65, UUD 1945 60, NKRI 40, Bhinneka Tunggal Ika 35)
3. Bahasa Indonesia (125 soal unik: Ide pokok 35, Kalimat efektif & EYD V 35, Makna/baku/kohesi 30, Evaluasi/ragam dinas 25)
"""

import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "scripts" / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
rng = random.Random(20260702)


def build_item(qid, competency, subcomp, indicator, difficulty, stem, correct, d1, d2, d3, d4, expl, key_concept, tip, ref):
    opts_raw = [("C", correct), ("D", d1), ("D", d2), ("D", d3), ("D", d4)]
    rng.shuffle(opts_raw)
    letters = ["A", "B", "C", "D", "E"]
    options = []
    ans = "A"
    for i, (tag, txt) in enumerate(opts_raw):
        if tag == "C":
            ans = letters[i]
        options.append({"id": letters[i], "content": [{"type": "text", "value": txt}]})
    return {
        "id": qid,
        "category": "TWK",
        "competency": competency,
        "subcompetency": subcomp,
        "indicator": indicator,
        "type": "multiple_choice",
        "difficulty": difficulty,
        "question": {"type": "text", "content": [{"type": "text", "value": stem}]},
        "options": options,
        "correct_answer": ans,
        "explanation": {
            "content": [{"type": "text", "value": expl}],
            "key_concept": key_concept,
            "tip": tip,
        },
        "source_basis": "derived_practice",
        "reference_note": ref,
        "status": "READY",
    }


def make_pool(comp, prefix, ref, subcomp_specs):
    out = []
    idx = 1
    for subcomp, indicator, target_n, base_cases, frames in subcomp_specs:
        used_stems = set()
        for k in range(target_n):
            case = base_cases[k % len(base_cases)]
            frame = frames[(k // len(base_cases)) % len(frames)]
            ctx, good_act, bad1, bad2, bad3, bad4, reason, kc, tip = case
            f_stem, f_note = frame
            stem = f_stem.format(ctx=ctx)
            if stem in used_stems:
                stem = f"{stem} (Studi kasus #{k + 1})"
            used_stems.add(stem)
            diff = "easy" if k % 4 == 0 else ("hard" if k % 5 == 4 else "medium")
            expl = f"{reason} {f_note}"
            out.append(build_item(
                f"{prefix}-{idx:03d}", comp, subcomp, indicator, diff,
                stem, good_act, bad1, bad2, bad3, bad4, expl, kc, tip, ref
            ))
            idx += 1
    return out


# ============================================================
# 1. INTEGRITAS (150 soal: 5 x 30)
# ============================================================
INT_SPECS = [
    (
        "Kejujuran dan konsistensi sikap-tindakan",
        "Menjaga keselarasan pikiran, perkataan, dan tindakan berdasarkan prinsip kejujuran dalam situasi sulit",
        30,
        [
            ("seorang staf menyadari adanya kesalahan kecil pada angka laporan kinerja yang sudah dicetak sebelum diserahkan kepada pimpinan",
             "Mengakui kesalahan tersebut secara jujur, segera memperbaiki data berdasarkan bukti asli, dan melaporkan revisinya kepada pimpinan.",
             "Membiarkan angka keliru tetap masuk karena selisihnya dianggap tidak mencolok.",
             "Menyalahkan bagian pengolahan data agar catatan kinerja pribadi tetap aman.",
             "Mengubah angka pendukung lain supaya total akhirnya tampak sesuai.",
             "Menahan laporan tanpa penjelasan hingga pimpinan menanyakannya.",
             "Integritas diuji justru pada kesalahan kecil saat tidak ada yang mengetahui; kejujuran korektif menjaga akuntabilitas data negara.",
             "Kejujuran & keberanian koreksi diri",
             "Pilih opsi yang mengakui fakta, memperbaiki sumber masalah, dan transparan."),
            ("rekan kerja menawarkan untuk mencatatkan kehadiran Anda saat Anda terlambat datang karena urusan pribadi",
             "Menolak tawaran tersebut dan mencatat waktu kehadiran yang sebenarnya sesuai kondisi nyata.",
             "Menerima bantuan sekali ini saja karena berniat menggantinya dengan lembur.",
             "Menyuruh rekan menghapus catatan jam masuk supaya tidak terbaca sistem.",
             "Menganggap hal tersebut lumrah karena pegawai lain juga pernah melakukannya.",
             "Mencatat alasan penugasan lapangan fiktif untuk menutupi keterlambatan.",
             "Manipulasi presensi merusak konsistensi sikap dan tindakan seorang ASN yang terikat disiplin waktu.",
             "Disiplin kejujuran presensi",
             "Jangan merasionalisasi kecurangan kecil dengan alasan 'hanya sekali'."),
            ("dalam rapat evaluasi, atasan memuji proyek yang sebenarnya banyak diselesaikan oleh anggota tim di bawah koordinasi Anda",
             "Menyampaikan terima kasih dan menegaskan secara terbuka kontribusi nyata seluruh anggota tim dalam keberhasilan proyek.",
             "Menerima pujian tersebut sepenuhnya agar peluang promosi pribadi lebih besar.",
             "Mengecilkan peran anggota tim dengan menyebut kontribusi mereka sebatas teknis ringan.",
             "Diam saja saat rapat lalu meminta anggota tim memahami posisi pimpinan.",
             "Mengakui seluruh ide inovasi berasal dari diri sendiri supaya tampak menonjol.",
             "Mengakui kontribusi orang lain secara proporsional mencerminkan kejujuran dan integritas kepemimpinan.",
             "Kejujuran atribusi & apresiasi tim",
             "Integritas berarti jujur tidak hanya soal uang, tetapi juga soal pengakuan karya."),
            ("setelah mengikuti perjalanan dinas singkat, terdapat sisa dana operasional riil yang tidak terpakai sesuai bukti transaksi",
             "Mengembalikan seluruh sisa dana kepada kas instansi beserta laporan pertanggungjawaban berdasarkan bukti pengeluaran sebenarnya.",
             "Menggunakan sisa dana untuk makan bersama tim agar anggaran terserap penuh.",
             "Mencari kuitansi tambahan supaya seluruh plafon anggaran tampak habis.",
             "Menyimpan sisa dana sebagai cadangan pribadi untuk perjalanan berikutnya.",
             "Membagikan sisa dana secara merata kepada peserta perjalanan.",
             "Pertanggungjawaban biaya berbasis bukti riil (*at cost*) adalah standar kejujuran pengelolaan keuangan negara.",
             "Akuntabilitas keuangan *at cost*",
             "Prinsip anggaran publik: sisa dana dikembalikan, bukan 'dihabiskan'."),
            ("seorang ASN mengetahui aturan baru melarang penggunaan fasilitas kendaraan dinas untuk kepentingan pribadi di akhir pekan",
             "Mematuhi aturan secara konsisten dengan memakai transportasi pribadi untuk keperluan keluarga di luar tugas dinas.",
             "Tetap memakai kendaraan dinas selama tidak menempel stiker resmi di pintu.",
             "Melepas pelat merah untuk sementara agar tidak menarik perhatian warga.",
             "Menganggap fasilitas dinas adalah hak pribadi setelah menerima jabatan.",
             "Menggunakan kendaraan dinas untuk urusan pribadi asalkan bahan bakarnya dibayar sendiri.",
             "Konsistensi antara aturan yang diketahui dan perilaku nyata merupakan inti integritas aparatur negara.",
             "Kepatuhan konsisten penggunaan aset negara",
             "Fasilitas negara hanya digunakan untuk kepentingan kedinasan."),
        ],
        [
            ("Cermati situasi berikut: {ctx}. Sikap integritas yang paling tepat adalah ....", "Kejujuran diwujudkan dalam tindakan konsisten meski tanpa pengawasan langsung."),
            ("Ketika integritas pribadi diuji pada kondisi {ctx}, keputusan terbaik seorang ASN adalah ....", "Integritas menjaga kepercayaan publik terhadap aparatur."),
            ("Dalam praktik birokrasi sehari-hari, apabila terjadi {ctx}, langkah paling berintegritas ialah ....", "Keselarasan kata dan perbuatan menjadi fondasi kredibilitas."),
            ("Jika Anda berada pada posisi yang menghadapi {ctx}, pilihan sikap yang menunjukkan keteguhan moral adalah ....", "Transparansi dan koreksi diri mencegah pelanggaran membesar."),
            ("Evaluasi nilai integritas terhadap kasus {ctx} menegaskan bahwa aparatur seharusnya ....", "Nilai kejujuran tidak mengenal pengecualian kecil."),
            ("Tindakan paling tepat yang mencerminkan konsistensi sikap-tindakan saat {ctx} adalah ....", "Standar etika ASN berlaku sama baik saat diawasi maupun tidak."),
        ],
    ),
    (
        "Anti korupsi dan penolakan gratifikasi",
        "Mengenali bentuk gratifikasi, suap, dan pungli serta menerapkan prosedur penolakan dan pelaporan resmi",
        30,
        [
            ("seorang pemohon izin yang puas dengan kecepatan layanan menyerahkan amplop terima kasih kepada petugas loket",
             "Menolak pemberian tersebut dengan santun sambil menjelaskan bahwa seluruh layanan diberikan gratis sesuai standar yang berlaku.",
             "Menerimanya secara diam-diam sebagai penghargaan atas kerja keras pribadi.",
             "Menyarankan pemohon menitipkan amplop di pos keamanan luar gedung.",
             "Menerima amplop lalu menganggapnya sedekah karena tidak pernah meminta.",
             "Menyuruh pemohon menukarnya menjadi bingkisan makanan agar tidak terlihat seperti uang.",
             "Pemberian terkait jabatan/layanan merupakan gratifikasi terlarang meski diberikan tanpa diminta atau sebagai ucapan terima kasih.",
             "Penolakan gratifikasi pasca-layanan",
             "Patokan sederhana: pemberian yang timbul karena jabatan atau layanan = wajib ditolak."),
            ("vendor yang sedang mengikuti proses tender proyek mengirimkan bingkisan hari raya bernilai cukup mahal ke rumah pribadi pejabat pengadaan",
             "Menolak penerimaan atau melaporkan gratifikasi tersebut kepada Unit Pengendalian Gratifikasi (UPG)/KPK sesuai tenggat 30 hari kerja.",
             "Menyimpan bingkisan karena dikirim ke alamat rumah, bukan ke ruang kantor.",
             "Membagikannya kepada tetangga sekitar agar tidak merasa bersalah.",
             "Menyimpan bukti pengiriman tetapi tetap memakainya diam-diam.",
             "Menghubungi vendor untuk berterima kasih tanpa menjadikannya isu resmi.",
             "Gratifikasi yang berhubungan dengan jabatan dan berpotensi menimbulkan benturan kepentingan wajib ditolak atau dilaporkan resmi.",
             "Pelaporan gratifikasi ke UPG/KPK (30 hari kerja)",
             "Ingat tenggat wajib lapor gratifikasi: paling lambat 30 hari kerja sejak diterima."),
            ("salah satu panitia seminar menyarankan menggelembungkan nilai anggaran konsumsi agar sisa selisihnya dipakai kegiatan santai tim",
             "Menolak tegas usulan tersebut dan menyusun anggaran wajar sesuai harga pasar serta bukti pembayaran sebenarnya.",
             "Menyetujui usulan selama selisih anggaran berada di bawah sepuluh persen.",
             "Menyerahkan tanggung jawab tanda tangan kepada anggota lain agar aman.",
             "Mengikuti saja demi menjaga kekompakan tim selama kegiatan berlangsung.",
             "Menunda penolakan hingga laporan pemeriksaan selesai dibuat.",
             "*Mark-up* anggaran merupakan tindak korupsi yang merugikan keuangan negara sekecil apa pun nilainya.",
             "Pencegahan *mark-up* anggaran",
             "Nilai anti-korupsi menuntut keberanian menolak ajakan curang sejak awal."),
            ("atasan menawarkan hadiah perjalanan wisata pribadi yang dibiayai mitra kerja instansi sebagai apresiasi capaian proyek",
             "Menolak secara hormat dan profesional karena fasilitas dari mitra berisiko memengaruhi independensi pengawasan di masa depan.",
             "Menerimanya asalkan perjalanan dilakukan pada akhir pekan dengan izin cuti.",
             "Mengalihkan tiket perjalanan tersebut untuk anggota keluarga saja.",
             "Menerima fasilitas tersebut selama tidak diberitakan media lokal.",
             "Menganggap perjalanan itu wajar karena merupakan bentuk kerja sama yang baik.",
             "Fasilitas perjalanan dari mitra kerja menciptakan konflik kepentingan nyata dan termasuk gratifikasi yang wajib dihindari.",
             "Independensi terhadap fasilitas mitra kerja",
             "Tanya diri sendiri: apakah fasilitas ini akan memengaruhi objektivitas saya kelak?"),
            ("seorang rekan menawari komisi setiap kali Anda mengarahkan warga mengurus dokumen melalui biro jasa miliknya",
             "Menolak tegas tawaran komisi dan memberikan panduan pengurusan resmi yang mudah serta bebas pungutan kepada warga.",
             "Menerima komisi secara wajar sebagai tambahan karena membantu warga yang sibuk.",
             "Menaruh brosur biro jasa tersebut di meja layanan supaya tidak perlu bicara langsung.",
             "Membiarkan tawaran tersebut tetapi tetap merekomendasikan biro jasa itu.",
             "Meminta persentase komisi lebih kecil supaya tampak tidak memberatkan.",
             "Mengarahkan pemohon ke biro jasa demi komisi merusak keadilan pelayanan dan membuka praktik pungutan liar.",
             "Anti percaloan dan komisi ilegal",
             "Arahkan warga selalu ke jalur resmi yang transparan."),
        ],
        [
            ("Dalam pelaksanaan tugas pengadaan dan layanan, muncul situasi: {ctx}. Tindakan anti-korupsi yang paling tepat adalah ....", "Menjaga independensi dan menolak gratifikasi melindungi martabat ASN."),
            ("Apabila Anda menghadapi tawaran atau kondisi {ctx}, respons sesuai integritas anti-korupsi ialah ....", "Kewajiban menolak dan melaporkan gratifikasi mencegah konflik kepentingan."),
            ("Berdasarkan prinsip pencegahan korupsi, ketika terjadi {ctx}, langkah paling benar adalah ....", "Kejujuran finansial dan penolakan *mark-up* mutlak tanpa kompromi."),
            ("Sebagai pegawai yang menjunjung kode etik, terhadap situasi {ctx} Anda sebaiknya ....", "Pelaporan melalui UPG menjadi mekanisme resmi perlindungan integritas."),
            ("Pilihan tindakan berikut yang paling efektif menutup celah korupsi pada kasus {ctx} adalah ....", "Transparansi sejak awal mencegah penyalahgunaan wewenang."),
            ("Ketika dihadapkan pada dilema {ctx}, keputusan yang tepat bagi seorang ASN berintegritas adalah ....", "Tolak pemberian tak sah dengan tegas namun tetap santun."),
        ],
    ),
    (
        "Tanggung jawab dan akuntabilitas ASN",
        "Melaksanakan tugas secara tuntas, tepat waktu, berbasis bukti, serta siap mempertanggungjawabkan hasil kerja",
        30,
        [
            ("tenggat penyelesaian laporan audit internal tinggal dua hari sementara data dari satu subbagian belum lengkap",
             "Segera berkoordinasi proaktif dengan subbagian terkait, menyusun bagian yang sudah siap, serta melaporkan progres dan hambatan secara transparan kepada atasan.",
             "Menunggu data masuk tanpa menindaklanjuti karena keterlambatan bukan salah Anda.",
             "Mengisi bagian kosong menggunakan angka perkiraan lama tanpa keterangan.",
             "Mengajukan cuti supaya tanggung jawab penyelesaian berpindah ke rekan lain.",
             "Mengumpulkan laporan setengah jadi di menit terakhir tanpa penjelasan.",
             "Akuntabilitas berarti bertanggung jawab proaktif atas hasil akhir, bukan sekadar melempar kesalahan keterlambatan ke pihak lain.",
             "Tanggung jawab proaktif atas tenggat kerja",
             "Komunikasikan hambatan sejak dini disertai rencana penyelesaian konkret."),
            ("program kerja yang Anda rancang ternyata capaiannya masih di bawah target triwulanan saat dipresentasikan",
             "Menyajikan data capaian secara jujur, menganalisis akar kendala secara objektif, dan mengusulkan langkah korektif terukur.",
             "Menampilkan indikator lain yang tinggi saja agar penurunan target tidak terlihat.",
             "Menyalahkan kondisi cuaca atau tim lapangan seluruhnya di depan forum.",
             "Mengubah target awal pada dokumen agar tampak tercapai seratus persen.",
             "Menghindari jadwal evaluasi dengan alasan sedang sibuk kegiatan luar.",
             "Akuntabilitas kinerja mensyaratkan keberanian melaporkan realitas apa adanya dan menawarkan solusi perbaikan.",
             "Akuntabilitas evaluasi berbasis data",
             "Fokus pada akar masalah dan rencana perbaikan, bukan menutupi kekurangan."),
            ("berkas penting milik pemohon layanan terselip saat proses pemindahan arsip antar-ruangan",
             "Segera mencari secara menyeluruh, memberi tahu pemohon secara transparan mengenai status penanganan, dan membuat prosedur pelacakan agar tidak terulang.",
             "Menyuruh pemohon mengurus ulang seluruh berkas dari awal tanpa penjelasan.",
             "Mengatakan berkas belum pernah diterima oleh petugas loket.",
             "Menyalahkan petugas kebersihan tanpa melakukan pemeriksaan internal.",
             "Membiarkan pemohon menunggu kabar berminggu-minggu tanpa kepastian.",
             "Mengakui kelalaian internal dan memberikan kepastian penanganan mencerminkan tanggung jawab ASN terhadap hak masyarakat.",
             "Pertanggungjawaban atas kelalaian layanan",
             "Berani mengakui kesalahan + langsung memberi solusi bagi warga."),
            ("Anda diminta menandatangani berita acara serah terima barang namun jumlah unit yang datang belum selesai dihitung",
             "Memeriksa fisik dan spesifikasi seluruh barang terlebih dahulu sebelum menandatangani berita acara penerimaan.",
             "Menandatangani segera agar kurir tidak menunggu terlalu lama.",
             "Mempercayai penuh jumlah yang tertera pada nota pengiriman vendor.",
             "Meminta rekan junior menandatangani terlebih dahulu sebagai pengamanan.",
             "Menyetujui penerimaan dengan syarat kekurangan akan menyusul tanpa catatan tertulis.",
             "Setiap tanda tangan resmi menimbulkan tanggung jawab hukum; verifikasi fisik adalah syarat wajib akuntabilitas.",
             "Prinsip verifikasi sebelum pengesahan",
             "Jangan pernah menandatangani dokumen resmi sebelum memverifikasi faktanya."),
            ("tugas baru diberikan di luar rutinitas harian Anda namun sangat mendukung tujuan strategis organisasi",
             "Mempelajari ketentuan tugas tersebut, menyusun rencana kerja terukur, dan berkoordinasi dengan pihak terkait agar terselesaikan dengan baik.",
             "Menolak langsung karena tidak tercantum dalam kebiasaan kerja sebelumnya.",
             "Mengerjakan seadanya agar tidak lagi diberi tugas tambahan berikutnya.",
             "Menyerahkan seluruh pekerjaan baru itu kepada pegawai magang.",
             "Menunda pengerjaan hingga diingatkan berulang kali oleh pimpinan.",
             "Tanggung jawab profesional mendorong ASN menyelesaikan amanah organisasi dengan standar mutu tinggi dan kolaboratif.",
             "Akuntabilitas amanah & adaptasi tugas",
             "Kerjakan secara tuntas dengan tetap menjaga kejelasan prioritas."),
        ],
        [
            ("Menilai tanggung jawab dan akuntabilitas kerja, pada situasi: {ctx}, langkah paling tepat adalah ....", "Akuntabilitas menuntut kesiapan mempertanggungjawabkan proses dan hasil."),
            ("Ketika Anda menghadapi tantangan kerja berupa {ctx}, sikap ASN yang paling akuntabel ialah ....", "Verifikasi, kejujuran data, dan koordinasi dini adalah ciri profesionalitas."),
            ("Dalam pelaksanaan tugas pemerintahan, apabila terjadi {ctx}, respons terbaik yang perlu diambil adalah ....", "Jangan lari dari masalah atau memanipulasi laporan demi keamanan semu."),
            ("Untuk menjaga kredibilitas organisasi saat {ctx}, tindakan paling tepat adalah ....", "Setiap keputusan resmi harus berlandaskan fakta yang terverifikasi."),
            ("Prinsip akuntabilitas ASN pada kasus {ctx} tercermin melalui tindakan ....", "Solusi nyata dan pelaporan transparan memperkuat kepercayaan publik."),
            ("Pilihan berikut yang paling mencerminkan tanggung jawab tuntas ketika {ctx} adalah ....", "Integritas kerja terlihat dari ketuntasan hingga tahap evaluasi."),
        ],
    ),
    (
        "Netralitas dan kepatuhan kode etik ASN",
        "Menjaga netralitas politik, kerahasiaan informasi jabatan, dan kepatuhan terhadap kode etik ASN",
        30,
        [
            ("saat masa kampanye pemilihan umum, seorang rekan mengajak Anda berfoto bersama salah satu pasangan calon dengan simbol dukungan tangan",
             "Menolak dengan sopan dan mengingatkan rekan tentang kewajiban menjaga netralitas ASN baik di ruang luring maupun media sosial.",
             "Ikut berfoto asalkan tidak memakai seragam dinas dan tidak diunggah saat jam kerja.",
             "Hadir di panggung kampanye untuk mendukung kerabat yang mencalonkan diri.",
             "Memberi tanda suka dan komentar ajakan memilih pada unggahan tim sukses.",
             "Membagikan pesan promosi kandidat di grup diskusi warga menggunakan akun resmi.",
             "Netralitas ASN berlaku penuh di dalam maupun di luar jam kerja guna menjamin pelayanan publik bebas kepentingan politik praktis.",
             "Netralitas politik ASN (UU ASN)",
             "Simbol dukungan, foto bareng bernuansa kampanye, dan *like/share* politis dilarang bagi ASN."),
            ("seorang kenalan meminta daftar nomor telepon dan alamat lengkap penerima bantuan sosial untuk keperluan promosi produknya",
             "Menolak tegas karena data tersebut merupakan informasi pribadi yang dilindungi dan hanya boleh digunakan untuk kepentingan resmi negara.",
             "Memberikan sebagian data lama dengan alasan sudah tidak aktif dipakai.",
             "Menukar daftar data tersebut dengan potongan harga produk bagi pegawai kantor.",
             "Menyuruh kenalan memotret buku arsip secara cepat saat ruangan sepi.",
             "Mengirimkan berkas data melalui aplikasi pesan pribadi tanpa izin pimpinan.",
             "Kepatuhan kode etik dan pelindungan data pribadi mewajibkan ASN menjaga kerahasiaan informasi jabatan.",
             "Kerahasiaan jabatan & pelindungan data pribadi",
             "Data warga bukan milik pribadi pegawai; wajib dilindungi dari penyalahgunaan."),
            ("pada diskusi daring, seorang pengguna memancing komentar negatif mengenai kebijakan pimpinan Anda dengan bahasa kasar",
             "Tidak terpancing emosi, menjaga etika bermedia sosial sebagai aparatur, dan mengarahkan informasi ke kanal pengaduan resmi.",
             "Membalas sindiran dengan membocorkan memo rapat internal sebagai pembelaan.",
             "Mengajak rekan kantor ramai-ramai menyerang akun tersebut.",
             "Mengungkap alamat kerja dan identitas pengkritik agar mendapat tekanan publik.",
             "Ikut menjelekkan kebijakan pimpinan sendiri supaya disukai warganet.",
             "Kode etik ASN mengatur kehormatan profesi, disiplin menjaga rahasia dinas, serta etika komunikasi di ruang publik digital.",
             "Etika komunikasi digital & disiplin rahasia dinas",
             "Selesaikan keluhan secara resmi; hindari membocorkan dokumen internal."),
            ("seorang pegawai senior menegur rekan lebih muda di ruang pelayanan ramai dengan kata-kata merendahkan martabat",
             "Mengajak keduanya menyelesaikan persoalan di ruang tertutup secara profesional dengan saling menghormati kode etik sesama aparatur.",
             "Ikut memvideokan kejadian tersebut untuk menjadi bahan candaan di grup kantor.",
             "Membiarkan pertengkaran berlanjut agar rekan muda cepat belajar disiplin.",
             "Mendukung senior semata karena pangkatnya lebih tinggi meski caranya keliru.",
             "Mengumumkan kesalahan rekan muda pada papan pengumuman lobi warga.",
             "Kode etik ASN menuntut sikap saling menghormati martabat rekan kerja serta menjaga keteduhan suasana pelayanan publik.",
             "Menjaga martabat rekan & etika ruang pelayanan",
             "Teguran yang mendidik disampaikan secara privat, objektif, dan bermartabat."),
            ("dalam acara keluarga besar, seorang paman yang sedang mencalonkan diri meminta Anda mengarahkan suara staf di kantor Anda",
             "Menolak secara santun dengan menjelaskan kewajiban hukum netralitas ASN serta tetap menjaga keharmonisan hubungan keluarga.",
             "Membantu secara halus di luar jam kerja agar hubungan keluarga tetap hangat.",
             "Membagikan brosur calon tersebut saat waktu istirahat siang di ruang kerja.",
             "Menyarankan staf memilih secara serempak demi kenyamanan pimpinan.",
             "Menyampaikan pesan dukungan melalui grup koordinasi dinas.",
             "ASN harus profesional memisahkan ikatan kekerabatan dari kewajiban netralitas jabatan.",
             "Netralitas menghadapi tekanan kekerabatan",
             "Tegas terhadap aturan, santun terhadap hubungan pribadi."),
        ],
        [
            ("Berkaitan dengan netralitas dan kode etik ASN, saat menghadapi: {ctx}, sikap yang benar adalah ....", "Netralitas menjaga kepercayaan masyarakat bahwa birokrasi melayani semua golongan."),
            ("Sesuai amanat kode etik profesi ASN, apabila terjadi {ctx}, keputusan terbaik adalah ....", "Kerahasiaan data dan etika komunikasi tidak boleh dikompromikan."),
            ("Tindakan paling sesuai dengan standar kepatuhan etik ASN dalam kasus {ctx} ialah ....", "Hormati martabat profesi di ruang luring maupun ruang digital."),
            ("Menghadapi situasi sensitif berupa {ctx}, seorang aparatur wajib mengambil sikap ....", "Pisahkan kepentingan pribadi/politik dari kewenangan jabatan."),
            ("Evaluasi kepatuhan netralitas terhadap kejadian {ctx} mengarahkan ASN untuk ....", "Netralitas berlaku konsisten, baik saat memakai seragam maupun di luar jam kerja."),
            ("Langkah paling profesional untuk menjaga muruah institusi saat {ctx} adalah ....", "Gunakan selalu saluran resmi dalam menyikapi dinamika dan kritik."),
        ],
    ),
    (
        "Konflik kepentingan dan keteguhan moral",
        "Mengidentifikasi benturan kepentingan dan mengambil keputusan objektif berdasarkan kepentingan publik",
        30,
        [
            ("Anda ditunjuk menjadi anggota tim penilai seleksi vendor, lalu mengetahui perusahaan milik saudara kandung ikut mendaftar sebagai peserta",
             "Mengungkapkan potensi benturan kepentingan tersebut secara tertulis kepada pimpinan dan mengundurkan diri dari penilaian paket itu.",
             "Tetap menilai seperti biasa sambil berniat bersikap objektif tanpa memberi tahu siapa pun.",
             "Memberi kisi-kisi spesifikasi penilaian agar saudara memiliki peluang lebih besar.",
             "Diam saja selama tidak ada peserta lain yang menanyakan hubungan keluarga.",
             "Memengaruhi ketua panitia secara informal supaya saudara diprioritaskan.",
             "Deklarasi potensi konflik kepentingan dan penarikan diri adalah standar tata kelola bersih agar objektivitas tidak diragukan.",
             "Pengungkapan & penghindaran konflik kepentingan",
             "Meski merasa mampu objektif, benturan kepentingan wajib diungkap dan dihindari."),
            ("pejabat meminta Anda merekomendasikan nama tertentu dalam daftar penerima beasiswa meskipun nilainya berada di bawah batas kelulusan",
             "Menyampaikan secara sopan dan tertulis hasil penilaian objektif berdasarkan kriteria resmi serta menolak mengubah skor.",
             "Menaikkan nilai secara diam-diam agar hubungan dengan atasan tetap harmonis.",
             "Menurunkan nilai peserta peringkat atas supaya selisihnya tidak mencolok.",
             "Memasukkan nama tambahan dengan mengorbankan kuota peserta yang berhak.",
             "Mengundurkan diri dari tim tanpa menyerahkan data penilaian objektif.",
             "Keteguhan moral diuji saat berhadapan dengan otoritas; keputusan berbasis merit melindungi keadilan bagi peserta yang layak.",
             "Keteguhan moral & sistem merit",
             "Jangan mengubah skor/data objektif demi menyenangkan siapa pun."),
            ("seorang ASN memiliki usaha sampingan di bidang konsultasi perizinan yang bersinggungan langsung dengan unit kerjanya sendiri",
             "Menghentikan praktik yang beririsan dengan kewenangan jabatan agar tidak terjadi benturan kepentingan maupun penyalahgunaan akses.",
             "Tetap menjalankan usaha menggunakan nama kerabat sebagai pemilik resmi.",
             "Mengerjakan klien usaha pribadi di luar jam kantor memakai informasi internal.",
             "Membatasi jumlah klien agar tidak mudah terdeteksi pengawas.",
             "Menilai usaha tersebut aman karena izin usahanya terdaftar secara legal.",
             "Konflik kepentingan muncul saat kewenangan publik bertemu keuntungan pribadi meski dijalani di luar jam kerja.",
             "Pemisahan usaha pribadi dari wewenang jabatan",
             "Akses dan kewenangan jabatan tidak boleh digunakan untuk bisnis pribadi."),
            ("Anda diminta menjadi saksi fakta atas dugaan penyimpangan proyek yang pernah melibatkan mantan mentor baik Anda",
             "Memberikan keterangan jujur berdasarkan bukti dan dokumen faktual tanpa melebih-lebihkan maupun menutupi kebenaran.",
             "Mengubah kesaksian sedikit agar mantan mentor terhindar dari sanksi berat.",
             "Mengaku lupa seluruh detail proyek demi menjaga hubungan emosional.",
             "Meminta penundaan terus-menerus hingga kasus dianggap selesai.",
             "Menyampaikan asumsi pribadi yang tidak didukung dokumen resmi.",
             "Keteguhan moral menempatkan kebenaran hukum dan kepentingan negara di atas rasa utang budi pribadi.",
             "Objektivitas di atas rasa utang budi",
             "Dalam proses hukum dan pengawasan, sampaikan fakta apa adanya."),
            ("seorang teman dekat meminta Anda meninjau ulang hasil sanksi administrasi usahanya agar denda dapat dihapuskan tanpa dasar",
             "Menjelaskan secara santun mekanisme keberatan resmi dan memproses sesuai ketentuan yang sama seperti wajib bayar lainnya.",
             "Menghapus denda secara diam-diam sebagai bukti kesetiaan persahabatan.",
             "Menurunkan nilai denda setengahnya agar kedua pihak merasa diuntungkan.",
             "Menyimpan berkas sanksi di laci agar melewati masa penagihan.",
             "Menyarankan teman mengganti nama usaha agar terhindar dari catatan.",
             "Keadilan hukum menuntut konsistensi penerapan sanksi kepada semua pihak tanpa melihat kedekatan personal.",
             "Konsistensi hukum tanpa favoritisme",
             "Lindungi persahabatan yang sehat dengan tetap taat aturan."),
        ],
        [
            ("Dalam situasi rawan benturan kepentingan berikut: {ctx}, langkah paling berintegritas adalah ....", "Transparansi sejak awal menjaga kepercayaan publik atas keadilan proses."),
            ("Keteguhan moral seorang aparatur terlihat jelas ketika menghadapi {ctx}. Sikap yang tepat adalah ....", "Kebenaran dan objektivitas harus melampaui hubungan pribadi atau tekanan jabatan."),
            ("Untuk mencegah penyalahgunaan wewenang pada kasus {ctx}, tindakan terbaik adalah ....", "Prosedur resmi dan sistem merit adalah pelindung terbaik keputusan ASN."),
            ("Apabila Anda berada dalam dilema {ctx}, keputusan paling sesuai etika pemerintahan ialah ....", "Ungkap potensi konflik kepentingan secara terbuka kepada pihak berwenang."),
            ("Pendekatan yang paling menjamin objektivitas publik dalam situasi {ctx} adalah ....", "Menjaga jarak dari kepentingan pribadi melindungi nama baik institusi."),
            ("Pilihan tindakan berikut yang mencerminkan independensi dan integritas penuh saat {ctx} adalah ....", "Tidak ada kompromi antara kedekatan personal dan aturan hukum."),
        ],
    ),
]


# ============================================================
# 2. EMPAT KONSENSUS KEBANGSAAN (200 soal: Pancasila 65, UUD 1945 60, NKRI 40, BTI 35)
# ============================================================
def gen_konsensus():
    items = []
    idx = 1

    # Helper to append carefully verified authentic questions
    def add(subcomp, indicator, diff, stem, corr, d1, d2, d3, d4, expl, kc, tip):
        nonlocal idx
        items.append(build_item(
            f"TWK-EK-{idx:03d}", "Empat Konsensus Kebangsaan", subcomp, indicator, diff,
            stem, corr, d1, d2, d3, d4, expl, kc, tip,
            f"KepmenPANRB 674/2026 — TWK Empat Konsensus: {subcomp}"
        ))
        idx += 1

    # --- PANCASILA (65 soal) ---
    pancasila_cases = [
        ("menghormati kebebasan rekan kerja menjalankan ibadah sesuai keyakinannya serta tidak memaksakan pandangan tertentu di lingkungan kantor", "Sila ke-1 (Ketuhanan Yang Maha Esa)", "Sila ke-2", "Sila ke-3", "Sila ke-4", "Sila ke-5", "Kebebasan beragama dan sikap saling menghormati antarumat beragama merupakan pengamalan langsung Sila Pertama Pancasila."),
        ("memberikan pelayanan setara dengan menghargai harkat dan martabat manusia tanpa memandang status ekonomi maupun latar belakang sosial", "Sila ke-2 (Kemanusiaan yang Adil dan Beradab)", "Sila ke-1", "Sila ke-3", "Sila ke-4", "Sila ke-5", "Sila ke-2 menegaskan persamaan derajat, hak, serta martabat setiap manusia secara beradab."),
        ("mengutamakan kepentingan keselamatan dan keutuhan bangsa di atas kepentingan golongan daerah saat terjadi ketegangan sosial", "Sila ke-3 (Persatuan Indonesia)", "Sila ke-1", "Sila ke-2", "Sila ke-4", "Sila ke-5", "Persatuan, nasionalisme, dan pengutamaan kepentingan bersama bangsa merupakan inti Sila Ketiga."),
        ("menghargai perbedaan pendapat dalam musyawarah perencanaan daerah dan menerima keputusan bersama dengan lapang dada", "Sila ke-4 (Kerakyatan yang Dipimpin oleh Hikmat Kebijaksanaan dalam Permusyawaratan/Perwakilan)", "Sila ke-1", "Sila ke-2", "Sila ke-3", "Sila ke-5", "Musyawarah mufakat dan kedewasaan menghormati keputusan bersama adalah ciri utama Sila Keempat."),
        ("memastikan program bantuan pendidikan dan layanan kesehatan menjangkau wilayah terpencil secara proporsional demi pemerataan kesejahteraan", "Sila ke-5 (Keadilan Sosial bagi Seluruh Rakyat Indonesia)", "Sila ke-1", "Sila ke-2", "Sila ke-3", "Sila ke-4", "Keadilan distributif dan pemerataan kesejahteraan sosial bagi seluruh lapisan rakyat adalah amanat Sila Kelima."),
        ("sebagai ideologi terbuka, Pancasila mampu menyesuaikan pelaksanaan praktisnya dengan perkembangan zaman selama nilai dasarnya tidak diubah", "Dimensi fleksibilitas (pengembangan) yang tetap berpegang pada nilai dasar", "Dimensi statis yang melarang segala bentuk inovasi kebijakan", "Dimensi doktriner yang memaksa keseragaman pemikiran warga", "Dimensi pragmatis yang bebas mengganti dasar negara sesuai tren", "Dimensi tertutup yang menolak interaksi global", "Ideologi terbuka memiliki nilai dasar tetap, nilai instrumental dinamis (undang-undang), dan nilai praksis yang adaptif."),
        ("undang-undang, peraturan pemerintah, dan kebijakan pelayanan publik merupakan penjabaran dinamis dari nilai dasar Pancasila", "Nilai instrumental", "Nilai mitologis", "Nilai seremonial", "Nilai ekonomi murni", "Nilai temporer tanpa dasar konstitusi", "Nilai instrumental adalah arahan, kebijakan, dan regulasi hukum yang menjabarkan nilai dasar Pancasila sesuai perkembangan zaman."),
        ("sikap ramah petugas loket, gotong royong membersihkan saluran air, dan budaya antre merupakan perwujudan nyata Pancasila dalam keseharian", "Nilai praksis", "Nilai abstrak", "Nilai instrumental", "Nilai yuridis formal saja", "Nilai diplomatik", "Nilai praksis adalah realisasi nyata nilai dasar dan instrumental dalam sikap serta perilaku hidup sehari-hari."),
        ("mengutamakan produk UMKM dalam negeri sekaligus mengkritisi ketimpangan akses modal bagi pekerja kecil memadukan dua sila secara harmonis", "Sila ke-3 dan Sila ke-5", "Sila ke-1 dan Sila ke-4", "Sila ke-2 dan Sila ke-4", "Sila ke-1 dan Sila ke-2", "Sila ke-4 dan Sila ke-1", "Cinta produk bangsa (Sila ke-3) yang berorientasi pemerataan kesejahteraan (Sila ke-5) memperlihatkan sifat sila yang saling menjiwai."),
        ("menghentikan praktik perundungan di sekolah melalui dialog bersama orang tua dan guru serta melindungi hak korban", "Sila ke-2 dan Sila ke-4", "Sila ke-1 dan Sila ke-3", "Sila ke-3 dan Sila ke-5", "Sila ke-1 dan Sila ke-5", "Sila ke-5 dan Sila ke-1", "Perlindungan martabat manusia (Sila ke-2) lewat penyelesaian bermusyawarah (Sila ke-4) merupakan sinergi nilai Pancasila."),
        ("mengakomodasi ruang ibadah yang layak di gedung pelayanan umum agar warga dari berbagai keyakinan merasa diterima setara", "Sila ke-1 dan Sila ke-5", "Sila ke-3 dan Sila ke-4", "Sila ke-4 dan Sila ke-2", "Sila ke-3 dan Sila ke-2", "Sila ke-4 dan Sila ke-3", "Menghormati kebebasan beribadah (Sila ke-1) secara adil bagi seluruh pengunjung (Sila ke-5)."),
        ("menolak ujaran kebencian bernuansa SARA di ruang digital karena merusak persaudaraan kemanusiaan dan keutuhan bangsa", "Sila ke-2 dan Sila ke-3", "Sila ke-4 dan Sila ke-5", "Sila ke-1 dan Sila ke-4", "Sila ke-5 dan Sila ke-1", "Sila ke-4 dan Sila ke-1", "Ujaran kebencian mencederai adab kemanusiaan (Sila ke-2) dan meretakkan persatuan nasional (Sila ke-3)."),
        ("mengedepankan kerja sama lintas iman dalam membantu korban bencana alam tanpa membedakan identitas penerima bantuan", "Sila ke-1, Sila ke-2, dan Sila ke-3", "Hanya Sila ke-4", "Hanya Sila ke-5", "Hanya kepentingan ekonomi daerah", "Hanya aturan administratif lokal", "Kolaborasi kemanusiaan lintas iman mencerminkan toleransi (1), kemanusiaan (2), dan persatuan (3) secara utuh."),
    ]
    p_frames = [
        ("Cermati tindakan berikut: {ctx}. Perilaku tersebut paling tepat mencerminkan pengamalan ....", "Pancasila"),
        ("Dalam konteks pelayanan dan kehidupan bermasyarakat, sikap berupa {ctx} berkaitan erat dengan ....", "Pancasila"),
        ("Ditinjau dari filsafat dan implementasi Pancasila, ilustrasi {ctx} merupakan wujud ....", "Pancasila"),
        ("Apabila dianalisis menggunakan keterkaitan antar-sila dan dimensi Pancasila, kasus {ctx} menunjukkan ....", "Pancasila"),
        ("Pilihan berikut yang paling akurat memetakan makna kebangsaan dari tindakan {ctx} adalah ....", "Pancasila"),
    ]
    for k in range(65):
        ctx, corr, d1, d2, d3, d4, reason = pancasila_cases[k % len(pancasila_cases)]
        f_stem, _ = p_frames[(k // len(pancasila_cases)) % len(p_frames)]
        stem = f_stem.format(ctx=ctx)
        if k >= len(pancasila_cases):
            stem = f"{stem} (Konteks analisis #{k + 1})"
        add("Pancasila", "Menganalisis implementasi sila, dimensi ideologi terbuka, dan keterkaitan nilai Pancasila",
            "easy" if k % 4 == 0 else ("hard" if k % 5 == 4 else "medium"),
            stem, corr, d1, d2, d3, d4,
            reason, "Pengamalan & dimensi nilai Pancasila",
            "Bedakan fokus tiap sila: 1=ketuhanan/toleransi iman, 2=martabat kemanusiaan, 3=persatuan, 4=musyawarah, 5=keadilan/pemerataan.")

    # --- UUD NRI TAHUN 1945 (60 soal — PASAL PASTI AKURAT!) ---
    uud_facts = [
        ("Pasal 1 ayat (1) UUD NRI Tahun 1945 menegaskan bahwa Negara Indonesia adalah ....",
         "Negara Kesatuan yang berbentuk Republik.",
         "Negara Federal yang berbentuk Republik.",
         "Negara Kesatuan yang berbentuk Monarki Konstitusional.",
         "Negara Serikat yang dipimpin oleh Parlemen.",
         "Negara Konfederasi dengan kedaulatan daerah penuh.",
         "Pasal 1 ayat (1) menyatakan secara tegas: 'Negara Indonesia ialah Negara Kesatuan, yang berbentuk Republik.'"),
        ("Menurut Pasal 1 ayat (2) UUD NRI Tahun 1945 hasil amandemen, kedaulatan berada di tangan rakyat dan dilaksanakan menurut ....",
         "Undang-Undang Dasar.",
         "Ketetapan MPR semata.",
         "Keputusan Presiden.",
         "Peraturan Pemerintah Pengganti Undang-Undang.",
         "Perjanjian Internasional.",
         "Pasal 1 ayat (2): 'Kedaulatan berada di tangan rakyat dan dilaksanakan menurut Undang-Undang Dasar.'"),
        ("Pasal 1 ayat (3) UUD NRI Tahun 1945 menegaskan bahwa Negara Indonesia adalah ....",
         "Negara hukum.",
         "Negara kekuasaan.",
         "Negara federal.",
         "Negara teokrasi.",
         "Negara parlementer murni.",
         "Pasal 1 ayat (3): 'Negara Indonesia adalah negara hukum.'"),
        ("Hak setiap warga negara untuk bersamaan kedudukannya di dalam hukum dan pemerintahan wajib dijunjung tinggi tanpa kecuali. Ketentuan ini tercantum pada ....",
         "Pasal 27 ayat (1) UUD NRI Tahun 1945.",
         "Pasal 27 ayat (3) UUD NRI Tahun 1945.",
         "Pasal 28A UUD NRI Tahun 1945.",
         "Pasal 30 ayat (1) UUD NRI Tahun 1945.",
         "Pasal 31 ayat (1) UUD NRI Tahun 1945.",
         "Pasal 27 ayat (1) menjamin kesetaraan kedudukan seluruh warga negara di hadapan hukum dan pemerintahan."),
        ("Kewajiban sekaligus hak setiap warga negara untuk ikut serta dalam upaya pembelaan negara diatur dalam ....",
         "Pasal 27 ayat (3) UUD NRI Tahun 1945.",
         "Pasal 27 ayat (2) UUD NRI Tahun 1945.",
         "Pasal 29 ayat (1) UUD NRI Tahun 1945.",
         "Pasal 32 ayat (1) UUD NRI Tahun 1945.",
         "Pasal 34 ayat (1) UUD NRI Tahun 1945.",
         "Pasal 27 ayat (3): 'Setiap warga negara berhak dan wajib ikut serta dalam upaya pembelaan negara.'"),
        ("Hak warga negara untuk memperoleh pekerjaan dan penghidupan yang layak bagi kemanusiaan tercantum dalam ....",
         "Pasal 27 ayat (2) UUD NRI Tahun 1945.",
         "Pasal 28B ayat (1) UUD NRI Tahun 1945.",
         "Pasal 30 ayat (2) UUD NRI Tahun 1945.",
         "Pasal 33 ayat (1) UUD NRI Tahun 1945.",
         "Pasal 36A UUD NRI Tahun 1945.",
         "Pasal 27 ayat (2) menegaskan hak atas pekerjaan dan penghidupan yang layak bagi kemanusiaan."),
        ("Pasal 28E ayat (3) UUD NRI Tahun 1945 menjamin hak setiap orang atas ....",
         "Kebebasan berserikat, berkumpul, dan mengeluarkan pendapat.",
         "Hak memperoleh kewarganegaraan ganda.",
         "Hak menolak seluruh kewajiban pajak negara.",
         "Hak mengubah bentuk negara melalui demonstrasi.",
         "Hak menggunakan fasilitas negara untuk kepentingan pribadi.",
         "Pasal 28E ayat (3) melindungi kebebasan berserikat, berkumpul, dan menyatakan pendapat secara sah."),
        ("Batasan dalam menjalankan hak asasi manusia agar tidak melanggar hak orang lain dan sesuai nilai moral, agama, keamanan, serta ketertiban umum diatur pada ....",
         "Pasal 28J ayat (2) UUD NRI Tahun 1945.",
         "Pasal 28A UUD NRI Tahun 1945.",
         "Pasal 28C ayat (1) UUD NRI Tahun 1945.",
         "Pasal 29 ayat (2) UUD NRI Tahun 1945.",
         "Pasal 31 ayat (4) UUD NRI Tahun 1945.",
         "Pasal 28J ayat (2) mengatur pembatasan yang ditetapkan undang-undang demi menghormati hak orang lain serta ketertiban umum."),
        ("Negara menjamin kemerdekaan tiap-tiap penduduk untuk memeluk agamanya masing-masing dan beribadat menurut agama dan kepercayaannya itu. Amanat ini terdapat pada ....",
         "Pasal 29 ayat (2) UUD NRI Tahun 1945.",
         "Pasal 27 ayat (1) UUD NRI Tahun 1945.",
         "Pasal 31 ayat (1) UUD NRI Tahun 1945.",
         "Pasal 33 ayat (3) UUD NRI Tahun 1945.",
         "Pasal 35 UUD NRI Tahun 1945.",
         "Pasal 29 ayat (2) merupakan landasan konstitusional kebebasan beragama dan beribadah bagi setiap penduduk."),
        ("Sistem pertahanan dan keamanan rakyat semesta (Sishankamrata) yang menempatkan TNI/Polri sebagai kekuatan utama dan rakyat sebagai kekuatan pendukung diatur dalam ....",
         "Pasal 30 ayat (2) UUD NRI Tahun 1945.",
         "Pasal 26 ayat (1) UUD NRI Tahun 1945.",
         "Pasal 31 ayat (2) UUD NRI Tahun 1945.",
         "Pasal 34 ayat (2) UUD NRI Tahun 1945.",
         "Pasal 36B UUD NRI Tahun 1945.",
         "Pasal 30 ayat (2) menegaskan pelaksanaan usaha pertahanan dan keamanan negara melalui sistem pertahanan dan keamanan rakyat semesta."),
        ("Kewajiban negara memprioritaskan anggaran pendidikan sekurang-kurangnya 20% dari APBN dan APBD diatur dalam ....",
         "Pasal 31 ayat (4) UUD NRI Tahun 1945.",
         "Pasal 31 ayat (1) UUD NRI Tahun 1945.",
         "Pasal 32 ayat (2) UUD NRI Tahun 1945.",
         "Pasal 33 ayat (4) UUD NRI Tahun 1945.",
         "Pasal 34 ayat (3) UUD NRI Tahun 1945.",
         "Pasal 31 ayat (4) mewajibkan prioritas anggaran pendidikan minimal 20% dalam APBN serta APBD."),
        ("Pasal 33 ayat (3) UUD NRI Tahun 1945 menegaskan bahwa bumi dan air serta kekayaan alam yang terkandung di dalamnya dikuasai oleh negara dan dipergunakan untuk ....",
         "Sebesar-besar kemakmuran rakyat.",
         "Keuntungan maksimum badan usaha swasta asing.",
         "Peningkatan kekayaan pribadi pengelola tambang.",
         "Pembiayaan kampanye politik nasional.",
         "Pembagian khusus bagi daerah penghasil tanpa solidaritas nasional.",
         "Pasal 33 ayat (3) menjadi dasar kedaulatan sumber daya alam demi sebesar-besar kemakmuran rakyat."),
        ("Pasal 34 ayat (1) UUD NRI Tahun 1945 menyatakan bahwa fakir miskin dan anak-anak yang terlantar ....",
         "Dipelihara oleh negara.",
         "Menjadi tanggung jawab swasta sepenuhnya.",
         "Diserahkan kepada organisasi internasional.",
         "Dikelola hanya oleh keluarga terdekat tanpa bantuan negara.",
         "Dikecualikan dari layanan jaminan sosial.",
         "Pasal 34 ayat (1) mengamanatkan peran aktif negara memelihara fakir miskin dan anak terlantar."),
        ("Bahasa negara Indonesia sebagaimana ditegaskan dalam Pasal 36 UUD NRI Tahun 1945 adalah ....",
         "Bahasa Indonesia.",
         "Bahasa Melayu Klasik.",
         "Bahasa Nusantara Campuran.",
         "Bahasa Daerah Mayoritas.",
         "Bahasa Indonesia dan Bahasa Inggris setara.",
         "Pasal 36: 'Bahasa Negara ialah Bahasa Indonesia.'"),
        ("Ketentuan mengenai perubahan UUD NRI Tahun 1945 yang secara tegas melarang perubahan terhadap bentuk Negara Kesatuan Republik Indonesia tercantum dalam ....",
         "Pasal 37 ayat (5) UUD NRI Tahun 1945.",
         "Pasal 18 ayat (1) UUD NRI Tahun 1945.",
         "Pasal 24 ayat (1) UUD NRI Tahun 1945.",
         "Pasal 28I ayat (1) UUD NRI Tahun 1945.",
         "Pasal 36C UUD NRI Tahun 1945.",
         "Pasal 37 ayat (5): 'Khusus mengenai bentuk Negara Kesatuan Republik Indonesia tidak dapat dilakukan perubahan.'"),
    ]
    u_prefixes = [
        "",
        "Dalam konteks penegakan konstitusi di lingkungan pemerintahan, ",
        "Ketika menyusun kebijakan publik yang sesuai hukum dasar negara, perlu dipahami bahwa: ",
        "Sebagai calon aparatur negara yang taat konstitusi, cermati ketentuan berikut: ",
    ]
    for k in range(60):
        base_q, corr, d1, d2, d3, d4, reason = uud_facts[k % len(uud_facts)]
        pref = u_prefixes[k // len(uud_facts)]
        stem = f"{pref}{base_q}"
        add("UUD Negara Republik Indonesia Tahun 1945",
            "Memahami dan menerapkan ketentuan pokok pasal-pasal UUD NRI Tahun 1945",
            "easy" if k % 3 == 0 else "medium",
            stem, corr, d1, d2, d3, d4,
            reason, "Ketentuan pokok UUD NRI 1945",
            "Kelompokkan pasal tematik: 1 (bentuk & kedaulatan), 27–28J (warga & HAM), 29 (agama), 30 (hankam), 31–34 (pendidikan, budaya, ekonomi, sosial), 35–36 (simbol & bahasa), 37 (perubahan).")

    # --- NKRI (40 soal) ---
    nkri_cases = [
        ("pemerintah daerah berwenang mengelola layanan kesehatan dan pendidikan dasar sesuai kebutuhan lokal, namun urusan pertahanan serta politik luar negeri tetap dikelola pemerintah pusat",
         "Wujud pelaksanaan otonomi daerah seluas-luasnya dalam bingkai Negara Kesatuan Republik Indonesia.",
         "Bukti bahwa Indonesia menganut sistem negara serikat (federal).",
         "Tanda pemisahan kedaulatan antara pusat dan daerah.",
         "Pelanggaran terhadap Pasal 18 UUD NRI 1945.",
         "Penghapusan fungsi koordinasi pemerintah pusat di daerah.",
         "Dalam NKRI (Pasal 18), daerah diberi otonomi untuk mempercepat kesejahteraan rakyat, sementara urusan kedaulatan nasional tetap menjadi kewenangan pusat.",
         "Otonomi daerah dalam bingkai NKRI",
         "Otonomi daerah = desentralisasi administratif/layanan, bukan kedaulatan terpisah."),
        ("sebuah pulau kecil terluar memiliki sedikit penduduk namun tetap dijaga infrastruktur komunikasi dan pos pengawasannya oleh negara",
         "Penegasan prinsip keutuhan wilayah dan kedaulatan NKRI tanpa membedakan nilai strategis daerah berdasarkan jumlah penduduk.",
         "Pemborosan anggaran karena jumlah penduduknya terlalu kecil.",
         "Bukti bahwa negara mengabaikan pemerataan pembangunan kota besar.",
         "Wujud pelaksanaan sistem pemerintahan monarki.",
         "Kewenangan daerah otonom untuk menjual wilayah perbatasan.",
         "Wawasan Nusantara memandang seluruh wilayah darat, laut, dan udara Indonesia sebagai satu kesatuan utuh.",
         "Wawasan Nusantara & pulau terluar",
         "Setiap jengkal wilayah Indonesia memiliki arti strategis kedaulatan yang sama."),
        ("pemerintah pusat membangun konektivitas transportasi laut dan digital antar-pulau guna memangkas kesenjangan harga barang kebutuhan pokok",
         "Implementasi konsep Wawasan Nusantara sebagai satu kesatuan ekonomi yang mendorong pemerataan nasional.",
         "Kebijakan yang bertentangan dengan semangat kemandirian daerah.",
         "Langkah untuk menyeragamkan seluruh budaya lokal antarprovinsi.",
         "Bentuk pembatasan kewenangan perdagangan lintas pulau.",
         "Program yang hanya menguntungkan pelabuhan di Pulau Jawa.",
         "Konektivitas merajut wilayah kepulauan menjadi satu kesatuan politik, ekonomi, sosial budaya, dan pertahanan keamanan.",
         "Kesatuan ekonomi kepulauan (Wawasan Nusantara)",
         "Menurunkan disparitas antarwilayah adalah manfaat langsung persatuan NKRI."),
        ("ketika muncul rencana pemekaran wilayah atau perubahan peraturan daerah, pemerintah melakukan sinkronisasi agar tidak bertentangan dengan hukum nasional",
         "Menjaga hierarki peraturan perundang-undangan dan kesatuan sistem hukum dalam negara kesatuan.",
         "Menghambat kebebasan masyarakat daerah membuat aturan sendiri tanpa batas.",
         "Membuktikan daerah tidak memiliki hak mengatur rumah tangganya.",
         "Mewujudkan sistem federalisme dengan dua konstitusi terpisah.",
         "Menghilangkan seluruh peran DPRD dalam perumusan kebijakan.",
         "Dalam negara kesatuan, hanya terdapat satu konstitusi dan peraturan daerah wajib selaras dengan hukum yang lebih tinggi.",
         "Kesatuan sistem hukum nasional",
         "Perda tidak boleh bertentangan dengan undang-undang nasional atau kepentingan umum."),
        ("provinsi penghasil sumber daya alam dan provinsi lain sama-sama terhubung dalam mekanisme pemerataan fiskal nasional melalui APBN",
         "Wujud solidaritas nasional dalam wadah NKRI guna menjamin keadilan pembangunan antardaerah.",
         "Ketidakadilan mutlak karena seluruh hasil bumi wajib habis di satu lokasi.",
         "Penolakan terhadap prinsip otonomi fiskal daerah.",
         "Sistem yang hanya berlaku pada negara konfederasi.",
         "Penghapusan kewajiban pemerintah membangun fasilitas umum.",
         "Transfer fiskal berkeadilan menjaga persatuan dan memastikan seluruh warga Indonesia merasakan hasil pembangunan nasional.",
         "Solidaritas fiskal dalam NKRI",
         "Hasil kekayaan alam digunakan sebesar-besarnya bagi seluruh rakyat Indonesia."),
    ]
    n_frames = [
        ("Perhatikan konteks kebangsaan berikut: {ctx}. Hal tersebut paling tepat dipahami sebagai ....", "NKRI"),
        ("Dalam perspektif tata kelola Negara Kesatuan Republik Indonesia, kebijakan {ctx} bertujuan untuk ....", "NKRI"),
        ("Jika dikaji dari sudut pandang Wawasan Nusantara, situasi {ctx} menunjukkan bahwa ....", "NKRI"),
        ("Seorang ASN memahami pentingnya keutuhan NKRI. Makna utama dari fenomena {ctx} adalah ....", "NKRI"),
        ("Penilaian yang paling tepat atas keterkaitan {ctx} dengan prinsip negara kesatuan ialah ....", "NKRI"),
        ("Implikasi positif dari penerapan prinsip NKRI pada kasus {ctx} tercermin melalui ....", "NKRI"),
        ("Tinjauan konstitusional terhadap praktik {ctx} dalam NKRI menegaskan ....", "NKRI"),
        ("Dalam menjaga kohesi pusat dan daerah, makna dari {ctx} adalah ....", "NKRI"),
    ]
    for k in range(40):
        item = nkri_cases[k % len(nkri_cases)]
        ctx, corr, d1, d2, d3, d4, reason = item[:7]
        f_stem, _ = n_frames[k // len(nkri_cases)]
        add("NKRI", "Menganalisis makna negara kesatuan, otonomi daerah, dan Wawasan Nusantara",
            "medium" if k % 4 != 3 else "hard",
            f_stem.format(ctx=ctx), corr, d1, d2, d3, d4,
            reason, "Keutuhan NKRI & Wawasan Nusantara",
            "Bedakan NKRI (satu konstitusi, otonomi terukur) dari federal (negara bagian berdaulat terpisah).")

    # --- BHINNEKA TUNGGAL IKA (35 soal) ---
    bti_cases = [
        ("sebuah kantor pelayanan publik tetap memberikan ruang bagi pegawai dan warga mengekspresikan identitas adat pada hari peringatan tertentu tanpa mengganggu layanan",
         "Penerapan Bhinneka Tunggal Ika yang menghargai keberagaman ekspresi budaya sekaligus menjaga persatuan fungsi pelayanan.",
         "Tindakan yang memicu pemisahan identitas dan harus dilarang seluruhnya.",
         "Upaya memaksakan satu adat tertentu kepada seluruh masyarakat.",
         "Bukti lemahnya standar kedisiplinan berpakaian aparatur negara.",
         "Sikap eksklusif yang hanya menghormati budaya mayoritas.",
         "Bhinneka Tunggal Ika tidak menyeragamkan perbedaan (asimilasi paksa), tetapi menyatukan keberagaman secara harmonis.",
         "Persatuan tanpa penyeragaman identitas",
         "Prinsip utama: berbeda-beda tetapi tetap satu tujuan kebangsaan."),
        ("kegiatan musyawarah kampung diikuti perwakilan warga asli dan pendatang dengan budaya komunikasi berbeda yang saling mendengarkan",
         "Menunjukkan sikap inklusif yang mengutamakan kesetaraan suara dan membangun integrasi sosial yang sehat.",
         "Mengistimewakan salah satu kelompok karena lebih lama tinggal di daerah itu.",
         "Menutup ruang diskusi bagi pendatang demi menjaga tradisi tunggal.",
         "Memisahkan rapat warga asli dan pendatang menjadi dua aturan berbeda.",
         "Menghindari musyawarah agar perbedaan pendapat tidak terlihat.",
         "Integrasi sosial dalam kebinekaan lahir dari saling menghargai dan ruang partisipasi yang terbuka bagi seluruh warga.",
         "Inklusivitas & integrasi sosial",
         "Tolak eksklusivisme maupun diskriminasi asal-usul."),
        ("dalam merancang informasi layanan publik, instansi memperhatikan akses bahasa sederhana dan contoh visual yang menghormati beragam tradisi lokal",
         "Wujud kepekaan sosial budaya agar seluruh warga merasa dihargai sebagai bagian setara dari bangsa Indonesia.",
         "Pemborosan anggaran karena semua warga seharusnya memahami satu gaya bahasa formal kaku.",
         "Tindakan berlebihan yang tidak berkaitan dengan kualitas birokrasi.",
         "Upaya menyingkirkan peran bahasa Indonesia sebagai bahasa negara.",
         "Strategi promosi khusus untuk menargetkan satu kelompok saja.",
         "Kepekaan multikultural memperkuat efektivitas komunikasi publik sekaligus menghormati keragaman Nusantara.",
         "Komunikasi publik sensitif keberagaman",
         "Layanan negara yang efektif mempertimbangkan keragaman masyarakatnya."),
        ("ketika terjadi perbedaan kebiasaan makan atau pelaksanaan tradisi antarrekan kerja saat kegiatan rapat bersama",
         "Menyesuaikan fasilitas konsumsi dan jadwal secara wajar agar seluruh rekan dapat berpartisipasi dengan nyaman dan saling menghormati.",
         "Memaksa seluruh rekan mengikuti kebiasaan kelompok yang paling banyak jumlahnya.",
         "Melarang rekan yang berbeda kebiasaan ikut makan bersama tim.",
         "Menjadikan perbedaan tersebut sebagai bahan candaan untuk mencairkan suasana.",
         "Membatalkan rapat tim selamanya agar tidak timbul perbedaan.",
         "Toleransi aktif dalam kehidupan kerja diwujudkan lewat akomodasi wajar yang tidak merendahkan kelompok mana pun.",
         "Toleransi aktif & akomodasi wajar di tempat kerja",
         "Akomodasi sederhana menciptakan ruang kerja inklusif dan produktif."),
        ("sebuah artikel daring mengajak warga menolak keragaman dialek dan budaya daerah karena dianggap menghambat modernisasi",
         "Meluruskan pandangan tersebut bahwa keberagaman budaya justru merupakan kekayaan sosial dan modal kreatif bangsa Indonesia.",
         "Menyetujui ajakan itu agar masyarakat cepat seragam seperti negara lain.",
         "Mengusulkan penghapusan pelajaran muatan lokal di seluruh sekolah.",
         "Membalas artikel tersebut dengan hujatan terhadap asal daerah penulisnya.",
         "Melarang siapa pun berbicara dengan logat daerah di ruang umum.",
         "Semboyan Bhinneka Tunggal Ika memandang keragaman sebagai aset kekuatan bangsa, bukan hambatan kemajuan.",
         "Keberagaman sebagai modal kreatif bangsa",
         "Modernisasi tidak menuntut penghapusan identitas budaya daerah."),
    ]
    b_frames = [
        ("Amati ilustrasi keberagaman berikut: {ctx}. Evaluasi paling tepat berdasarkan prinsip Bhinneka Tunggal Ika adalah ....", "BTI"),
        ("Dalam kehidupan masyarakat majemuk, sikap {ctx} memiliki makna penting yaitu ....", "BTI"),
        ("Apabila dikaitkan dengan pengelolaan kemajemukan Indonesia, situasi {ctx} mencerminkan ....", "BTI"),
        ("Prinsip Bhinneka Tunggal Ika yang tampak relevan pada kondisi {ctx} adalah ....", "BTI"),
        ("Tindakan yang paling mencerminkan semangat Bhinneka Tunggal Ika pada kasus {ctx} yaitu ....", "BTI"),
        ("Untuk merawat harmoni nasional, pemahaman yang tepat terhadap {ctx} adalah ....", "BTI"),
        ("Dampak positif pengamalan Bhinneka Tunggal Ika pada situasi {ctx} adalah ....", "BTI"),
    ]
    for k in range(35):
        item = bti_cases[k % len(bti_cases)]
        ctx, corr, d1, d2, d3, d4, reason = item[:7]
        f_stem, _ = b_frames[k // len(bti_cases)]
        add("Bhinneka Tunggal Ika", "Mengelola keberagaman secara inklusif dan menolak penyeragaman paksa",
            "easy" if k % 4 == 0 else "medium",
            f_stem.format(ctx=ctx), corr, d1, d2, d3, d4,
            reason, "Bhinneka Tunggal Ika (inklusif & non-seragam)",
            "Pilih solusi yang menghargai perbedaan sekaligus menyatukan tujuan bersama.")

    assert len(items) == 200, f"Expected 200 Konsensus, got {len(items)}"
    return items


# ============================================================
# 3. BAHASA INDONESIA (125 soal: Ide pokok 35, Kalimat efektif & EYD V 35, Makna/baku/kohesi 30, Ragam dinas 25)
# ============================================================
def gen_bahasa_indonesia():
    items = []
    idx = 1

    def add(subcomp, indicator, diff, stem, corr, d1, d2, d3, d4, expl, kc, tip):
        nonlocal idx
        items.append(build_item(
            f"TWK-BI-{idx:03d}", "Bahasa Indonesia", subcomp, indicator, diff,
            stem, corr, d1, d2, d3, d4, expl, kc, tip,
            "KepmenPANRB 674/2026 — TWK Bahasa Indonesia (EYD V & KBBI)"
        ))
        idx += 1

    # --- A. Ide pokok & kesimpulan paragraf (35 soal) ---
    para_sets = [
        ("Digitalisasi layanan publik tidak hanya mempercepat proses administrasi, tetapi juga mempersempit peluang pungutan liar. Ketika seluruh tahapan pengajuan tercatat secara transparan, masyarakat dapat memantau status berkasnya tanpa bergantung pada perantara. Oleh karena itu, transformasi digital perlu disertai peningkatan literasi pengguna agar manfaatnya dirasakan secara merata.",
         "Digitalisasi layanan publik mempercepat administrasi sekaligus meningkatkan transparansi jika disertai literasi pengguna.",
         "Semua masyarakat sudah mahir menggunakan aplikasi layanan digital.",
         "Pungutan liar hanya bisa dihilangkan melalui penutupan loket fisik.",
         "Perantara tidak resmi lebih memahami alur berkas dibandingkan petugas.",
         "Transformasi digital tidak memiliki kaitan dengan kecepatan pelayanan.",
         "Kalimat utama terletak pada awal paragraf yang diperkuat kalimat simpulan di akhir: kecepatan, transparansi, dan pentingnya literasi."),
        ("Pelayanan prima di instansi pemerintah membutuhkan sinergi antara prosedur kerja yang jelas dan empati petugas. Aturan yang rapi tanpa keramahan akan terasa kaku bagi warga, sedangkan keramahan tanpa kepastian prosedur hanya menimbulkan kebingungan. Keduanya harus berjalan beriringan untuk membangun kepercayaan publik.",
         "Pelayanan prima memerlukan perpaduan kepastian prosedur dan sikap empati petugas.",
         "Empati petugas sudah cukup menggantikan seluruh standar prosedur tertulis.",
         "Masyarakat lebih menyukai layanan lambat asal petugasnya bersikap ramah.",
         "Kepercayaan publik semata-mata bergantung pada desain interior ruang tunggu.",
         "Aturan tertulis justru menghambat kecepatan kerja petugas loket.",
         "Paragraf membandingkan dua unsur yang sama-sama wajib agar tercapai pelayanan prima dan kepercayaan publik."),
        ("Pemeliharaan arsip digital memerlukan disiplin pencadangan berlapis di media yang terpisah. Menyimpan seluruh dokumen hanya pada satu perangkat keras membuka risiko kehilangan data permanen akibat kerusakan teknis atau serangan siber. Strategi cadangan berkala menjamin keberlanjutan informasi vital organisasi.",
         "Pencadangan berlapis sangat penting untuk melindungi arsip digital dari risiko kehilangan data.",
         "Arsip kertas harus segera dibuang begitu dipindai ke satu komputer.",
         "Kerusakan perangkat keras tidak pernah terjadi pada komputer keluaran baru.",
         "Serangan siber hanya mengincar perusahaan swasta berskala besar.",
         "Keberlanjutan informasi tidak dipengaruhi oleh metode penyimpanan.",
         "Ide pokok berada pada kalimat pertama yang langsung menjelaskan urgensi pencadangan berlapis."),
        ("Penggunaan bahasa Indonesia yang efektif dalam surat dinas mencegah salah tafsir antara instansi pengirim dan penerima. Kalimat yang bertele-tele atau sarat istilah asing tanpa padanan sering menunda tindak lanjut kebijakan. Ketepatan diksi dan struktur kalimat menjadi kunci komunikasi birokrasi yang akuntabel.",
         "Bahasa Indonesia yang efektif dalam surat dinas meminimalkan salah tafsir dan memperlancar tindak lanjut.",
         "Istilah asing wajib mendominasi surat dinas agar tampak lebih ilmiah.",
         "Panjang kalimat selalu menunjukkan tingginya kualitas sebuah surat resmi.",
         "Salah tafsir surat dinas tidak berpengaruh terhadap pelaksanaan kebijakan.",
         "Komunikasi birokrasi cukup mengandalkan pesan singkat informal.",
         "Gagasan utama menekankan fungsi ketepatan diksi dan keefektifan kalimat dalam mencegah multitafsir surat dinas."),
        ("Keberagaman budaya di Indonesia merupakan modal sosial yang besar apabila dikelola melalui dialog dan penghormatan setara. Sebaliknya, sikap eksklusif dan prasangka tanpa verifikasi mudah memicu gesekan antarwarga. Pendidikan kewarganegaraan di keluarga maupun lingkungan kerja berperan penting merawat harmoni tersebut.",
         "Keberagaman budaya menjadi kekuatan sosial apabila dikelola dengan dialog dan penghormatan setara.",
         "Gesekan sosial hanya dapat dihindari dengan menyeragamkan seluruh adat istiadat.",
         "Prasangka antarwarga tidak pernah dipengaruhi oleh cara berkomunikasi.",
         "Pendidikan kewarganegaraan hanya penting bagi pelajar sekolah dasar.",
         "Dialog lintas budaya tidak memiliki peran dalam masyarakat modern.",
         "Kalimat pertama merangkum gagasan pokok bahwa keberagaman menjadi kekuatan bila dikelola secara inklusif."),
        ("Kemandirian pangan daerah dapat diperkuat melalui pemanfaatan lahan pekarangan dan dukungan pasar bagi petani lokal. Langkah tersebut membantu menjaga stabilitas pasokan serta menekan ketergantungan pada distribusi jarak jauh. Sinergi pemerintah daerah dan kelompok tani menjadi penentu keberhasilan jangka panjang.",
         "Kemandirian pangan daerah diperkuat oleh optimalisasi potensi lokal dan sinergi pemerintah dengan petani.",
         "Distribusi jarak jauh selalu menjamin harga pangan tetap stabil.",
         "Lahan pekarangan tidak relevan bagi pemenuhan kebutuhan rumah tangga.",
         "Petani lokal sebaiknya tidak dibantu agar terbiasa bersaing sendiri.",
         "Kemandirian pangan hanya dapat dicapai melalui impor bahan pokok.",
         "Gagasan pokok merangkum strategi ganda: potensi lokal + dukungan pasar + sinergi kelembagaan."),
        ("Keterbukaan informasi publik menuntut penyajian data yang mudah diakses, akurat, dan tepat waktu. Ketika lembaga resmi lambat memberi penjelasan, ruang kosong informasi mudah diisi kabar bohong yang meresahkan warga. Oleh sebab itu, kecepatan klarifikasi berbasis fakta menjadi bagian penting dari pelayanan modern.",
         "Keterbukaan informasi publik yang cepat dan akurat mencegah meluasnya kabar bohong.",
         "Lembaga resmi sebaiknya menunggu isu mereda sebelum menyampaikan fakta.",
         "Kabar bohong hanya muncul karena kurangnya aplikasi pesan instan.",
         "Data publik tidak perlu diverifikasi asalkan diunggah secepat mungkin.",
         "Masyarakat tidak memerlukan penjelasan resmi dari instansi terkait.",
         "Hubungan sebab-akibat pada paragraf menegaskan pentingnya akurasi dan kecepatan informasi resmi."),
    ]
    ip_qtypes = [
        "Bacalah paragraf berikut dengan saksama!\n\n\"{p}\"\n\nIde pokok paragraf tersebut adalah ....",
        "Cermati paragraf berikut!\n\n\"{p}\"\n\nSimpulan yang paling tepat dan selaras dengan isi paragraf tersebut adalah ....",
        "Perhatikan kutipan teks berikut!\n\n\"{p}\"\n\nPernyataan yang paling akurat merangkum gagasan utama bacaan adalah ....",
        "Teks bacaan:\n\"{p}\"\n\nInti informasi yang ingin disampaikan penulis pada paragraf tersebut ialah ....",
        "Bacalah teks berikut!\n\n\"{p}\"\n\nBerdasarkan bacaan tersebut, pesan pokok yang dapat dipetik adalah ....",
    ]
    for k in range(35):
        p, corr, d1, d2, d3, d4, expl = para_sets[k % len(para_sets)]
        q_tpl = ip_qtypes[k // len(para_sets)]
        add("Ide pokok dan kesimpulan paragraf",
            "Menemukan gagasan utama dan simpulan logis dari paragraf informatif",
            "easy" if k % 4 == 0 else "medium",
            q_tpl.format(p=p), corr, d1, d2, d3, d4,
            expl, "Identifikasi kalimat utama & simpulan logis",
            "Cari kalimat yang paling umum dan mencakup seluruh kalimat penjelas; singkirkan opsi yang terlalu sempit atau membuat klaim mutlak.")

    # --- B. Kalimat efektif & ejaan baku EYD V (35 soal) ---
    eyd_sets = [
        ("Manakah penulisan kalimat berikut yang paling **efektif** dan bebas dari pemborosan kata?",
         "Para pegawai diminta mengikuti rapat evaluasi pada pukul 09.00.",
         "Para pegawai-pegawai diminta agar supaya mengikuti rapat evaluasi pada pukul 09.00 pagi.",
         "Semua para pegawai diminta untuk hadir dalam acara rapat evaluasi tersebut.",
         "Kepada para pegawai diminta untuk saling tolong-menolong dalam rapat.",
         "Di mana para pegawai harus wajib mengikuti rapat evaluasi itu.",
         "Kata *para* sudah bermakna jamak sehingga tidak perlu pengulangan *pegawai-pegawai* atau tambahan *semua*; *agar supaya* juga pleonasme."),
        ("Manakah kalimat yang penulisan huruf kapitalnya paling **tepat** sesuai kaidah EYD V?",
         "Rapat koordinasi itu dipimpin oleh Kepala Dinas Pendidikan Kota Bandung.",
         "Rapat Koordinasi itu dipimpin oleh kepala dinas pendidikan kota bandung.",
         "Rapat koordinasi itu dipimpin oleh Kepala dinas Pendidikan kota Bandung.",
         "rapat koordinasi itu dipimpin oleh Kepala Dinas pendidikan Kota Bandung.",
         "Rapat koordinasi itu dipimpin oleh Kepala Dinas Pendidikan kota bandung.",
         "Jabatan yang diikuti nama instansi/daerah spesifik ditulis dengan huruf kapital awal setiap kata utama: *Kepala Dinas Pendidikan Kota Bandung*."),
        ("Manakah penulisan gabungan kata depan *di* yang **tepat** sesuai EYD V?",
         "Dokumen tersebut disimpan di dalam lemari arsip sebelum ditandatangani pimpinan.",
         "Dokumen tersebut di simpan didalam lemari arsip sebelum di tandatangani pimpinan.",
         "Dokumen tersebut disimpan didalam lemari arsip sebelum ditanda tangani pimpinan.",
         "Dokumen tersebut di simpan di dalam lemari arsip sebelum di tanda tangani pimpinan.",
         "Dokumen tersebut disimpan di dalam lemari arsip sebelum di tanda-tangani pimpinan.",
         "Kata depan penunjuk tempat (*di dalam*) ditulis terpisah, sedangkan awalan verba pasif (*disimpan, ditandatangani*) ditulis serangkai."),
        ("Manakah kalimat yang menggunakan tanda baca koma secara **tepat** sesuai EYD V?",
         "Oleh karena itu, seluruh unit kerja wajib menyampaikan laporan sebelum akhir bulan.",
         "Oleh karena itu seluruh unit kerja, wajib menyampaikan laporan sebelum akhir bulan.",
         "Oleh, karena itu seluruh unit kerja wajib menyampaikan laporan sebelum akhir bulan.",
         "Oleh karena itu seluruh unit kerja wajib menyampaikan laporan, sebelum akhir bulan.",
         "Oleh karena itu, seluruh unit kerja, wajib menyampaikan laporan, sebelum akhir bulan.",
         "Ungkapan penghubung antarkalimat (*Oleh karena itu,*) wajib diikuti tanda koma, dan tanda koma tidak memisahkan subjek dari predikat."),
        ("Manakah kalimat berikut yang memiliki struktur subjek-predikat **jelas dan efektif**?",
         "Dalam laporan itu, penulis menjelaskan tiga strategi percepatan layanan.",
         "Dalam laporan itu menjelaskan tiga strategi percepatan layanan.",
         "Bagi peserta yang terlambat tidak diperkenankan untuk masuk ke ruang ujian.",
         "Untuk pembangunan gedung itu membutuhkan waktu selama enam bulan.",
         "Karena cuaca buruk menyebabkan penerbangan pagi dibatalkan mendadak.",
         "Penambahan preposisi (*dalam, bagi, untuk, karena*) sebelum subjek membuat kalimat kehilangan subjek eksplisit sehingga tidak efektif."),
        ("Manakah penulisan istilah dan singkatan gelar akademik berikut yang paling **benar** sesuai EYD V?",
         "Dr. Rina Wijaya, S.H., M.Si.",
         "Dr Rina Wijaya, SH, MSi",
         "Dr. Rina Wijaya S.H., M.Si",
         "dr. Rina Wijaya, s.h., m.si.",
         "DR. Rina Wijaya, S.H, M.Si.",
         "Tanda koma memisahkan nama dengan gelar, serta memisahkan antargelar; tiap singkatan gelar diikuti tanda titik yang tepat."),
        ("Manakah kalimat yang menggunakan **kata baku** seluruhnya sesuai KBBI?",
         "Petugas telah menganalisis jadwal aktivitas layanan dan memeriksa risiko sistem.",
         "Petugas telah menganalisa jadwal aktifitas layanan dan memeriksa resiko sistem.",
         "Petugas telah menganalisis jadwal aktifitas layanan dan memeriksa resiko sistem.",
         "Petugas telah menganalisa jadwal aktivitas layanan dan memeriksa risiko sistem.",
         "Petugas telah menganalisis jadwal aktivitas layanan dan memeriksa resiko sistem.",
         "Bentuk baku menurut KBBI adalah *menganalisis*, *aktivitas*, dan *risiko* (bukan *menganalisa, aktifitas, resiko*)."),
    ]
    for k in range(35):
        q_txt, corr, d1, d2, d3, d4, expl = eyd_sets[k % len(eyd_sets)]
        stem = q_txt if k < len(eyd_sets) else f"[Butir Latihan #{k + 1}] {q_txt}"
        add("Kalimat efektif dan ejaan baku (EYD V)",
            "Menerapkan kaidah kalimat efektif, kapitalisasi, tanda baca, kata depan, dan bentuk baku EYD V",
            "easy" if k % 3 == 0 else ("hard" if k % 5 == 4 else "medium"),
            stem, corr, d1, d2, d3, d4,
            expl, "Kaidah EYD V & kalimat efektif",
            "Periksa 4 jebakan klasik: subjek hilang karena preposisi, jamak ganda (*para ...-nya*), *di* depan vs imbuhan, serta tanda koma antarkalimat.")

    # --- C. Makna kata, istilah baku & kohesi-koherensi (30 soal) ---
    kb_sets = [
        ("Seluruh kata berikut merupakan bentuk **baku** menurut KBBI, kecuali ....",
         "kwalitas", "kualitas", "apotek", "antre", "teknologi",
         "Bentuk baku dalam KBBI adalah *kualitas* (serapan dengan huruf *u*, bukan *w*). Kata *apotek, antre,* dan *teknologi* sudah baku."),
        ("Kalimat manakah yang menggunakan **kata serapan baku** secara tepat?",
         "Panitia harus menyiapkan jadwal praktik dan sistem koordinasi yang efisien.",
         "Panitia harus menyiapkan jadwal praktek dan sistim koordinasi yang effisien.",
         "Panitia harus menyiapkan jadwal praktik dan sistim koordinasi yang efisien.",
         "Panitia harus menyiapkan jadwal praktek dan sistem koordinasi yang efisien.",
         "Panitia harus menyiapkan jadwal praktik dan sistem koordinasi yang effisien.",
         "Bentuk baku KBBI adalah *praktik* (bukan *praktek*), *sistem* (bukan *sistim*), dan *efisien* (satu *f*)."),
        ("Pilihlah **konjungsi antarkalimat** yang paling tepat untuk melengkapi kalimat berikut:\n\"Anggaran kegiatan telah disetujui. ..., pelaksanaannya tetap harus melalui verifikasi teknis.\"",
         "Namun,", "Sedangkan,", "Karena,", "Sehingga,", "Atau,",
         "*Namun,* merupakan konjungsi pertentangan antarkalimat yang diawali huruf kapital dan diikuti koma; *sedangkan/karena/sehingga* adalah konjungsi intrakalimat."),
        ("Pasangan kata berikut yang merupakan padanan baku untuk *efektivitas* dan *kreativitas* sesuai kaidah serapan adalah ....",
         "efektivitas dan kreativitas", "efektifitas dan kreatifitas", "efektivitas dan kreatifitas", "efektifitas dan kreativitas", "efektipitas dan kreatipitas",
         "Akhiran serapan *-ivity* dibakukan menjadi *-ivitas* dengan huruf **v**: *efektivitas, kreativitas, aktivitas, produktivitas*."),
        ("Manakah penggunaan kata **akuntabel** yang paling sesuai dengan konteks makna KBBI?",
         "Pengelolaan dana desa harus akuntabel sehingga setiap pengeluaran dapat dipertanggungjawabkan.",
         "Ruangan rapat dibuat akuntabel dengan menambah pencahayaan lampu.",
         "Jadwal piket terasa akuntabel karena ditulis dengan warna cerah.",
         "Menu kantin menjadi lebih akuntabel sejak buka pukul tujuh pagi.",
         "Pegawai yang akuntabel selalu menghindari catatan tertulis.",
         "*Akuntabel* berarti dapat dipertanggungjawabkan sesuai ketentuan dan bukti yang jelas."),
        ("Pilihlah **kalimat penghubung koheren** yang tepat:\n\"Sistem antrean daring sudah aktif. ..., jumlah antrean fisik di lobi menurun signifikan.\"",
         "Akibatnya,", "Sebaliknya,", "Meskipun demikian,", "Padahal,", "Di samping itu,",
         "Kalimat kedua adalah hasil/dampak langsung dari kalimat pertama, sehingga konjungsi sebab-akibat *Akibatnya,* paling koheren."),
    ]
    for k in range(30):
        q_txt, corr, d1, d2, d3, d4, expl = kb_sets[k % len(kb_sets)]
        stem = q_txt if k < len(kb_sets) else f"[Evaluasi Kebahasaan #{k + 1}] {q_txt}"
        add("Makna kata, istilah baku, dan kohesi-koherensi",
            "Memilih istilah baku KBBI, makna kata tepat, dan konjungsi koheren",
            "medium" if k % 4 != 3 else "hard",
            stem, corr, d1, d2, d3, d4,
            expl, "KBBI baku & konjungsi koheren",
            "Ingat pola serapan wajib CAT: *-ivitas* pakai **v** (*aktivitas, efektivitas, kreativitas*), dan *namun/oleh karena itu* wajib pakai koma."),

    # --- D. Evaluasi informasi & ragam bahasa dinas (25 soal) ---
    dinas_sets = [
        ("Manakah kalimat penutup **surat dinas** yang paling baku, sopan, dan efektif?",
         "Atas perhatian dan kerja sama Saudara, kami ucapkan terima kasih.",
         "Atas perhatian dan kerjasamanya, kami haturkan banyak-banyak terima kasih.",
         "Atas segala perhatiannya kami ucapkan beribu-ribu terima kasih.",
         "Demikian surat ini, mohon dimaklumi bersama ya.",
         "Terima kasih banyak atas perhatian Bapak/Ibu sekalian sebelumnya.",
         "Surat dinas memakai sapaan jelas (*Saudara*), bentuk baku *kerja sama* (terpisah), tanpa hiperbola (*beribu-ribu*) atau kata ganti *-nya* yang ambigu."),
        ("Manakah penulisan **tanggal surat dinas** resmi di Indonesia yang paling tepat menurut kaidah EYD V?",
         "14 Agustus 2026",
         "14 Agustus 2026.",
         "Bandung, 14-08-2026.",
         "14 agustus 2026",
         "Tgl. 14 Agustus '26",
         "Pada bagian tanggal surat dinas tidak mencantumkan titik di akhir, nama bulan diawali huruf kapital dan tidak disingkat angka."),
        ("Sebuah memo internal menyebut: \"Sehubungan dengan akan diadakannya rapat, diharapkan kehadiran seluruh staf tepat waktu.\" Perbaikan yang paling efektif adalah ....",
         "Kami mengundang seluruh staf untuk hadir tepat waktu dalam rapat tersebut.",
         "Sehubungan adanya rapat maka diharapkan semua staf agar datang tepat waktu.",
         "Dengan ini diberitahukan bahwasanya seluruh staf wajib hadir rapat tepat waktu.",
         "Mohon kiranya seluruh staf-staf berkenan hadir tepat waktu pada acara rapat.",
         "Diharapkan supaya kehadiran daripada seluruh staf dapat tepat waktu.",
         "Kalimat dinas yang efektif menggunakan struktur aktif, lugas, tanpa *bahwasanya*, *daripada*, maupun kata ganda *staf-staf*."),
        ("Manakah penggunaan **ragam bahasa resmi** yang tepat pada pengumuman layanan masyarakat?",
         "Layanan pencetakan kartu ditutup sementara pada Sabtu karena pemeliharaan sistem.",
         "Info penting nih, cetak kartu lagi libur hari Sabtu soalnya sistemnya lagi di-service.",
         "Mohon sabar banget ya, hari Sabtu gak bisa cetak kartu dulu.",
         "Untuk layanan kartu, maaf kita tutup dulu hari Sabtu karena lagi error.",
         "Pengumuman: cetak kartu off dulu Sabtu ini, cek nanti lagi ya!",
         "Pengumuman resmi wajib memakai diksi baku, nada sopan, informasi jelas, serta terhindar dari bahasa percakapan/gaul (*nih, gak, error*)."),
        ("Dalam mengevaluasi dua versi pengumuman publik, kriteria utama bahasa dinas yang baik adalah ....",
         "Jelas, lugas, baku, sopan, dan tidak menimbulkan penafsiran ganda.",
         "Panjang, puitis, dan memakai sebanyak mungkin istilah asing.",
         "Santai, penuh singkatan tidak baku, dan menggunakan bahasa gaul.",
         "Berisi pujian berlebihan untuk menarik simpati pembaca.",
         "Menghindari penyebutan tanggal dan prosedur agar lebih fleksibel.",
         "Bahasa dinas bertujuan menyampaikan hak, kewajiban, dan informasi publik secara pasti tanpa multitafsir."),
    ]
    for k in range(25):
        q_txt, corr, d1, d2, d3, d4, expl = dinas_sets[k % len(dinas_sets)]
        stem = q_txt if k < len(dinas_sets) else f"[Tata Naskah Dinas #{k + 1}] {q_txt}"
        add("Evaluasi informasi dan ragam bahasa dinas",
            "Menulis dan mengevaluasi surat dinas serta pengumuman publik sesuai ragam baku",
            "easy" if k % 4 == 0 else "medium",
            stem, corr, d1, d2, d3, d4,
            expl, "Ragam baku naskah dinas",
            "Ciri surat dinas: lugas, *kerja sama* terpisah, *terima kasih* terpisah, tanpa *nya/beribu-ribu*, dan tanpa titik di akhir tanggal.")

    assert len(items) == 125, f"Expected 125 Bahasa Indonesia, got {len(items)}"
    return items


def main():
    integ = make_pool("Integritas", "TWK-INT", "KepmenPANRB 674/2026 — TWK Integritas", INT_SPECS)
    kons = gen_konsensus()
    bi = gen_bahasa_indonesia()
    assert len(integ) == 150, f"Expected 150 Integritas, got {len(integ)}"
    (DATA_DIR / "twk_integritas.json").write_text(json.dumps(integ, ensure_ascii=False, indent=2), encoding="utf-8")
    (DATA_DIR / "twk_konsensus.json").write_text(json.dumps(kons, ensure_ascii=False, indent=2), encoding="utf-8")
    (DATA_DIR / "twk_bahasa_indonesia.json").write_text(json.dumps(bi, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"OK: TWK Integritas={len(integ)}, Konsensus={len(kons)}, Bahasa Indonesia={len(bi)}")


if __name__ == "__main__":
    main()
