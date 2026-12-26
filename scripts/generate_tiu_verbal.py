"""
Generator 275 soal TIU Verbal SKD CPNS 2026 (terverifikasi logika formal)
- 100 Silogisme (Modus Ponens, Modus Tollens, Silogisme Hipotetis, Kategorik A/E/I/O, De Morgan, Ekuivalensi Implikasi)
- 75 Penalaran Induktif (pengganti Analogi Kata — KepmenPANRB 674/2026)
- 100 Penalaran Analitis (pemeringkatan, penjadwalan, tempat duduk, pengelompokan — diverifikasi dengan solver permutasi Python!)
"""

import itertools
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_JSON = ROOT / "scripts" / "data" / "tiu_verbal.json"
OUT_JSON.parent.mkdir(parents=True, exist_ok=True)

rng = random.Random(20260676)


def make_opts(correct: str, distractors: list):
    uniq = []
    seen = {correct.strip()}
    for d in distractors:
        ds = d.strip()
        if ds and ds not in seen:
            seen.add(ds)
            uniq.append(ds)
    assert len(uniq) >= 4, f"Need 4 unique distractors for {correct}, got {len(uniq)}"
    pool = [("C", correct)] + [("D", d) for d in uniq[:4]]
    rng.shuffle(pool)
    letters = ["A", "B", "C", "D", "E"]
    opts = []
    ans = "A"
    for idx, (tag, txt) in enumerate(pool):
        if tag == "C":
            ans = letters[idx]
        opts.append({"id": letters[idx], "content": [{"type": "text", "value": txt}]})
    return opts, ans


# ============================================================
# 1. SILOGISME (100 soal unik terverifikasi logika)
# ============================================================
def gen_silogisme():
    items = []
    # Rich unique domain propositions (100 distinct contexts — no duplicate text!)
    domains = [
        ("pegawai yang lolos uji kompetensi", "memperoleh sertifikat teknis", "diberi wewenang mengelola arsip digital"),
        ("peserta diklat yang hadir penuh", "menerima surat keterangan lulus", "berhak mengikuti pelatihan lanjutan"),
        ("dokumen pengadaan yang telah diverifikasi", "masuk ke sistem pembayaran elektronik", "dapat dicairkan oleh bendahara"),
        ("warga yang mendaftar daring", "mendapatkan nomor antrean digital", "dilayani pada loket prioritas cepat"),
        ("perangkat lunak instansi yang diperbarui", "memiliki enkripsi data mutakhir", "tahan terhadap serangan siber umum"),
        ("laporan kinerja triwulanan yang lengkap", "dinilai oleh tim evaluator", "menjadi dasar pemberian penghargaan unit"),
        ("petugas pelayanan yang ramah", "mendapat umpan balik positif dari masyarakat", "meningkatkan citra birokrasi"),
        ("usulan kebijakan yang berbasis data", "disetujui oleh pimpinan tertinggi", "segera diterapkan secara bertahap"),
        ("arsip fisik yang telah dipindai", "tersimpan di peladen cadangan lokal", "terlindungi dari risiko kerusakan fisik"),
        ("aparatur yang mematuhi jam kerja", "menjaga kesinambungan pelayanan publik", "mendapat kepercayaan masyarakat"),
        ("siswa peserta magang yang disiplin", "menyelesaikan proyek tepat waktu", "memperoleh rekomendasi tertulis"),
        ("gedung layanan yang ramah disabilitas", "memenuhi standar aksesibilitas nasional", "mudah dijangkau seluruh lapisan warga"),
        ("permohonan izin yang lengkap berkasnya", "diproses dalam tiga hari kerja", "selesai sesuai maklumat pelayanan"),
        ("anggota tim yang terbuka terhadap kritik", "mampu memperbaiki kualitas kerjanya", "berkontribusi positif bagi organisasi"),
        ("kegiatan sosialisasi yang interaktif", "meningkatkan pemahaman warga secara merata", "meminimalkan kesalahpahaman kebijakan"),
        ("berkas audit yang transparan", "memudahkan pemeriksaan inspektorat", "mencegah terjadinya temuan berulang"),
        ("staf humas yang memverifikasi fakta", "menyampaikan informasi resmi yang akurat", "mencegah penyebaran kabar bohong"),
        ("kendaraan dinas yang dirawat berkala", "tetap layak operasional di lapangan", "mendukung respons cepat petugas"),
        ("ruang rapat yang dilengkapi jadwal digital", "terhindar dari benturan pemakaian", "mendukung efisiensi koordinasi lintas bidang"),
        ("koperasi pegawai yang dikelola profesional", "menyajikan laporan keuangan terbuka", "meningkatkan kepercayaan seluruh anggota"),
        ("peraturan daerah yang diuji publik", "menyerap aspirasi masyarakat setempat", "lebih mudah dilaksanakan di lapangan"),
        ("tim tanggap darurat yang rutin berlatih", "mampu bertindak terukur saat krisis", "mengurangi dampak kerusakan fasilitas"),
        ("mahasiswa peneliti yang menjaga etika data", "melindungi identitas responden", "menghasilkan kajian yang dapat dipertanggungjawabkan"),
        ("pegawai baru yang mengikuti orientasi", "memahami alur birokrasi instansi", "mampu bekerja mandiri lebih cepat"),
        ("pengajuan cuti melalui aplikasi resmi", "tercatat dalam rekam kehadiran", "memudahkan pemantauan beban kerja tim"),
    ]

    # 4 logical forms x 25 domains = 100 unique silogisme!
    # Form A: Modus Tollens (P -> Q, ~Q |= ~P)
    for i, (p, q, r) in enumerate(domains):
        qid = f"TIU-VRB-SL-{i + 1:03d}"
        p1 = f"Semua {p} pasti {q}."
        p2 = f"Ternyata ada seorang subjek dalam layanan ini yang tidak {q}."
        correct = f"Subjek tersebut bukan {p}."
        dists = [
            f"Subjek tersebut pasti {p}.",
            f"Sebagian {p} tidak {q}.",
            f"Subjek tersebut tidak {r}.",
            "Tidak dapat ditarik kesimpulan yang pasti.",
            f"Semua yang tidak {q} pasti {r}.",
        ]
        opts, ans = make_opts(correct, dists)
        items.append({
            "id": qid, "category": "TIU", "competency": "Verbal", "subcompetency": "Silogisme",
            "indicator": "Menarik kesimpulan sah dengan kaidah Modus Tollens",
            "type": "multiple_choice", "difficulty": "easy" if i < 12 else "medium",
            "question": {"type": "text", "content": [{"type": "text", "value": f"Premis 1: {p1}\nPremis 2: {p2}\n\nKesimpulan yang tepat adalah ...."}]},
            "options": opts, "correct_answer": ans,
            "explanation": {"content": [{"type": "text", "value": f"Gunakan kaidah Modus Tollens:\n• P → Q (Jika {p}, maka {q})\n• ~Q (Tidak {q})\n• Kesimpulan sah: ~P (Bukan {p}).\n\nOpsi lain keliru karena tidak mengikuti arah implikasi atau menambah informasi baru ({r}) yang tidak ada di premis."}], "key_concept": "Modus Tollens: P → Q, ~Q ⊢ ~P", "tip": "Ingat: menyangkal akibat (~Q) pasti menyangkal sebab (~P), sedangkan menyangkal sebab (~P) belum tentu menyangkal akibat."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Verbal: Silogisme", "status": "READY",
        })

    # Form B: Hypothetical Syllogism (P -> Q, Q -> R |= P -> R)
    for i, (p, q, r) in enumerate(domains):
        qid = f"TIU-VRB-SL-{i + 26:03d}"
        p1 = f"Jika {p}, maka {q}."
        p2 = f"Jika {q}, maka {r}."
        correct = f"Jika {p}, maka {r}."
        dists = [
            f"Jika {r}, maka {p}.",
            f"Jika tidak {p}, maka tidak {r}.",
            f"Jika {q}, maka tidak {p}.",
            f"Sebagian yang {r} pasti bukan {p}.",
            f"Tidak ada {p} yang {r}.",
        ]
        opts, ans = make_opts(correct, dists)
        items.append({
            "id": qid, "category": "TIU", "competency": "Verbal", "subcompetency": "Silogisme",
            "indicator": "Menarik kesimpulan berantai menggunakan Silogisme Hipotetis",
            "type": "multiple_choice", "difficulty": "easy" if i < 10 else "medium",
            "question": {"type": "text", "content": [{"type": "text", "value": f"Premis 1: {p1}\nPremis 2: {p2}\n\nKesimpulan yang tepat adalah ...."}]},
            "options": opts, "correct_answer": ans,
            "explanation": {"content": [{"type": "text", "value": f"Dengan Silogisme Hipotetis (P → Q dan Q → R ⊢ P → R), bagian tengah ({q}) terhubungkan langsung sehingga diperoleh: Jika {p}, maka {r}. Membalik arah menjadi R → P atau menegasikan kedua sisi tanpa membalik (~P → ~R) merupakan kesesatan logika."}], "key_concept": "Silogisme Hipotetis: P → Q, Q → R ⊢ P → R", "tip": "Coret pernyataan tengah yang sama (Q), lalu sambungkan sebab pertama (P) ke akibat terakhir (R)."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Verbal: Silogisme", "status": "READY",
        })

    # Form C: Categorical All + Some (Semua A adalah B; Sebagian A adalah C |= Sebagian B adalah C)
    for i, (p, q, r) in enumerate(domains):
        qid = f"TIU-VRB-SL-{i + 51:03d}"
        p1 = f"Semua {p} juga {q}."
        p2 = f"Sebagian {p} {r}."
        correct = f"Sebagian yang {q} juga {r}."
        dists = [
            f"Semua yang {q} pasti {r}.",
            f"Semua yang {r} pasti {p}.",
            f"Tidak ada yang {q} yang {r}.",
            f"Sebagian {p} pasti tidak {q}.",
            f"Hanya yang {r} yang boleh {q}.",
        ]
        opts, ans = make_opts(correct, dists)
        items.append({
            "id": qid, "category": "TIU", "competency": "Verbal", "subcompetency": "Silogisme",
            "indicator": "Menarik kesimpulan dari kombinasi kuantor universal dan partikular",
            "type": "multiple_choice", "difficulty": "medium",
            "question": {"type": "text", "content": [{"type": "text", "value": f"Premis 1: {p1}\nPremis 2: {p2}\n\nKesimpulan yang tepat adalah ...."}]},
            "options": opts, "correct_answer": ans,
            "explanation": {"content": [{"type": "text", "value": f"Misalkan kelompok itu A ({p}), B ({q}), C ({r}). Premis 1 menyatakan A ⊆ B, dan Premis 2 menyatakan A ∩ C ≠ ∅. Maka irisan B ∩ C juga pasti tidak kosong, sehingga **sebagian yang {q} juga {r}**."}], "key_concept": "Kuantor Semua + Sebagian ⊢ Sebagian", "tip": "Prinsip emas kuantor: jika ada satu premis 'sebagian', maka kesimpulan sah hampir selalu juga memakai 'sebagian', bukan 'semua'."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Verbal: Silogisme", "status": "READY",
        })

    # Form D: Negation of Universal / Contrapositive equivalence (~(Semua) or P->Q ≡ ~P v Q)
    for i, (p, q, r) in enumerate(domains):
        qid = f"TIU-VRB-SL-{i + 76:03d}"
        if i % 2 == 0:
            p1 = f"Tidak benar bahwa semua {p} akan {q}."
            correct = f"Ada {p} yang tidak {q}."
            dists = [
                f"Tidak ada {p} yang {q}.",
                f"Semua {p} tidak {q}.",
                f"Sebagian yang {q} bukan {p}.",
                f"Semua yang tidak {q} adalah {p}.",
                f"Ada yang bukan {p} namun {q}.",
            ]
            key_c = "Negasi kuantor universal: ~(∀x P(x)) ≡ ∃x ~P(x)"
            exp = f"Negasi dari 'Semua A adalah B' adalah 'Ada/Sebagian A yang bukan B', **bukan** 'Tidak ada A yang B'. Maka pernyataan yang ekuivalen adalah: **Ada {p} yang tidak {q}**."
        else:
            p1 = f"Pernyataan 'Jika {p}, maka {q}' memiliki makna yang setara (ekuivalen) dengan ...."
            correct = f"Jika tidak {q}, maka bukan {p}."
            dists = [
                f"Jika tidak {p}, maka tidak {q}.",
                f"Jika {q}, maka {p}.",
                f"Semua yang {q} adalah {p}.",
                f"Bukan {p} dan tidak {q}.",
                f"Pasti {p} meskipun tidak {q}.",
            ]
            key_c = "Ekuivalensi kontraposisi: P → Q ≡ ~Q → ~P"
            exp = f"Suatu implikasi P → Q selalu ekuivalen secara logika dengan kontraposisinya (~Q → ~P): **Jika tidak {q}, maka bukan {p}**. Invers (~P → ~Q) dan konvers (Q → P) belum tentu bernilai sama."
        opts, ans = make_opts(correct, dists)
        items.append({
            "id": qid, "category": "TIU", "competency": "Verbal", "subcompetency": "Silogisme",
            "indicator": "Menentukan negasi kuantor universal atau ekuivalensi kontraposisi",
            "type": "multiple_choice", "difficulty": "hard",
            "question": {"type": "text", "content": [{"type": "text", "value": p1 if i % 2 == 1 else f"{p1}\n\nPernyataan yang ekuivalen dengan kalimat tersebut adalah ...."}]},
            "options": opts, "correct_answer": ans,
            "explanation": {"content": [{"type": "text", "value": exp}], "key_concept": key_c, "tip": "Hafalkan pasangan ekuivalen wajib CAT: P → Q ≡ ~Q → ~P ≡ ~P ∨ Q."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Verbal: Silogisme", "status": "READY",
        })
    return items


# ============================================================
# 2. PENALARAN INDUKTIF (75 soal unik — pengganti Analogi Kata 2026!)
# ============================================================
def gen_induktif():
    items = []
    scenarios = [
        ("Pada lima puskesmas yang menerapkan antrean daring, rata-rata waktu tunggu pasien turun dari 48 menit menjadi 19 menit dalam dua bulan.", "Digitalisasi antrean berpotensi mempercepat waktu tunggu pasien di fasilitas layanan kesehatan serupa.", "Semua rumah sakit pasti tidak akan lagi memiliki antrean setelah memakai aplikasi.", "Pasien tidak lagi membutuhkan tenaga medis karena antrean sudah daring.", "Hanya puskesmas kecil yang bisa mengurangi waktu tunggu.", "Aplikasi antrean daring selalu menurunkan biaya pengobatan hingga nol persen."),
        ("Selama empat musim hujan terakhir, desa yang rutin membersihkan saluran drainase setiap pekan hanya mengalami genangan ringan dibandingkan desa sekitar yang terendam.", "Pemeliharaan drainase secara rutin berkorelasi dengan berkurangnya risiko genangan berat.", "Hujan deras tidak akan pernah menyebabkan banjir di mana pun jika selokan bersih.", "Desa yang tidak membersihkan drainase pasti selalu terisolasi total.", "Pembersihan drainase merupakan satu-satunya faktor penentu cuaca.", "Semua program infrastruktur air dapat dihentikan karena kerja bakti sudah cukup."),
        ("Dari 8 unit kerja yang menerapkan ringkasan rapat satu halaman sebelum diskusi, 7 unit menyelesaikan rapat 30% lebih cepat dengan keputusan yang lebih jelas.", "Penyediaan ringkasan sebelum rapat cenderung meningkatkan efisiensi jalannya diskusi.", "Rapat tanpa ringkasan pasti selalu gagal menghasilkan keputusan.", "Semua rapat dinas seharusnya ditiadakan dan diganti surat elektronik.", "Unit kerja ke-8 pasti sengaja menunda keputusan karena tidak profesional.", "Membatasi kertas menjadi satu halaman menjamin tidak ada konflik pendapat."),
        ("Pengamatan pada enam perpustakaan daerah menunjukkan kunjungan pelajar meningkat dua kali lipat setelah jam operasional diperpanjang hingga malam dan akses internet gratis tersedia.", "Perpanjangan jam layanan dan fasilitas akses digital mendukung peningkatan minat kunjungan pelajar.", "Pelajar hanya datang ke perpustakaan karena tidak memiliki listrik di rumah.", "Menambah koleksi buku tidak lagi berguna bagi perpustakaan modern.", "Semua tempat umum yang buka malam otomatis berubah menjadi perpustakaan.", "Jam layanan siang hari sebaiknya ditutup seluruhnya agar anggaran hemat."),
        ("Tiga kota yang menata jalur sepeda terpisah dan trotoar teduh mencatat peningkatan jumlah pejalan kaki sebesar 40% dalam setahun pertama.", "Ketersediaan infrastruktur yang aman dan nyaman mendorong masyarakat berjalan kaki atau bersepeda.", "Seluruh kendaraan bermotor di kota tersebut telah dilarang beroperasi.", "Setiap kota yang menata trotoar pasti mengalami kenaikan 40% tepat dalam 12 bulan.", "Masyarakat sebelumnya tidak pernah mau berolahraga di luar ruangan.", "Biaya pemeliharaan jalan raya tidak lagi diperlukan setelah jalur sepeda dibuat."),
        ("Dalam survei internal di sepuluh kantor pelayanan, pegawai yang mengikuti pelatihan komunikasi empatik memperoleh skor kepuasan warga lebih tinggi dibanding periode sebelumnya.", "Pelatihan komunikasi empatik berpotensi meningkatkan kualitas pengalaman warga saat menerima layanan.", "Pegawai yang belum mengikuti pelatihan pasti bersikap kasar kepada warga.", "Skor kepuasan warga tidak dipengaruhi oleh kecepatan maupun kejelasan prosedur.", "Satu kali pelatihan menjamin tidak akan pernah muncul keluhan sepanjang tahun.", "Seluruh anggaran teknologi dapat dialihkan sepenuhnya untuk pelatihan komunikasi."),
        ("Sejumlah koperasi tani yang menjual produk secara langsung melalui platform daring bersama mendapatkan harga jual rata-rata 18% lebih tinggi dibandingkan penjualan lewat tengkulak.", "Akses pasar digital langsung dapat membantu meningkatkan margin harga bagi petani anggota koperasi.", "Seluruh pedagang perantara di sektor pertanian otomatis bangkrut.", "Penjualan daring menjamin seluruh hasil panen tidak pernah membusuk.", "Petani tidak perlu lagi menjaga mutu panen asalkan produk diunggah ke internet.", "Setiap usaha di bidang apa pun pasti naik keuntungan tepat 18% saat memakai aplikasi."),
        ("Data enam bulan dari empat pelabuhan logistik memperlihatkan penurunan waktu bongkar muat sebesar 25% setelah seluruh jadwal sandar terintegrasi dalam satu dasbor bersama.", "Integrasi penjadwalan secara digital mendukung kelancaran arus bongkar muat logistik.", "Pelabuhan tanpa dasbor digital tidak pernah bisa melayani kapal barang.", "Pengurangan waktu bongkar muat menghilangkan kebutuhan pekerja lapangan.", "Setiap gangguan cuaca dapat dicegah sepenuhnya dengan aplikasi penjadwalan.", "Kapal yang datang terlambat tidak perlu lagi mengikuti antrean sandar."),
        ("Pada lima kelurahan yang mengaktifkan pos layanan pengaduan terpadu berbasis pesan singkat, tingkat penyelesaian keluhan tepat waktu meningkat dari 54% menjadi 86%.", "Kanal pengaduan yang mudah diakses dan terpadu cenderung meningkatkan ketepatan waktu tindak lanjut.", "Seluruh masalah infrastruktur kelurahan selesai hanya dengan mengirim pesan.", "Warga tidak lagi memerlukan layanan tatap muka untuk urusan kependudukan.", "Tingkat penyelesaian 14% sisanya pasti disebabkan tidak adanya anggaran.", "Pesan singkat selalu lebih efektif dibandingkan musyawarah langsung."),
        ("Evaluasi terhadap tujuh sekolah vokasi yang bekerja sama dengan industri lokal menunjukkan 82% lulusannya terserap kerja dalam waktu kurang dari enam bulan.", "Kemitraan sekolah vokasi dengan dunia industri berperan positif terhadap kesiapan kerja lulusan.", "Sekolah tanpa kemitraan industri mustahil meluluskan peserta didik.", "Seluruh 18% lulusan sisanya dipastikan tidak memiliki keterampilan teknis.", "Pendidikan akademik non-vokasi tidak lagi relevan bagi kebutuhan tenaga kerja.", "Semua perusahaan wajib menerima lulusan tanpa proses seleksi."),
        ("Tiga balai arsip daerah yang rutin membuat salinan cadangan di dua media terpisah berhasil memulihkan seluruh dokumen penting saat terjadi gangguan perangkat keras.", "Strategi pencadangan berlapis meningkatkan ketahanan data terhadap kegagalan perangkat.", "Perangkat keras yang baru dibeli tidak mungkin mengalami kerusakan.", "Satu salinan cadangan saja sudah tidak memerlukan keamanan akses.", "Dokumen fisik dapat langsung dimusnahkan begitu tersimpan di satu komputer.", "Gangguan jaringan tidak akan memengaruhi sistem penyimpanan mana pun."),
        ("Penelitian lapangan pada delapan pasar rakyat yang menerapkan label harga terbuka mencatat penurunan keluhan transaksi dari konsumen secara konsisten selama tiga triwulan.", "Transparansi harga di pasar rakyat berpotensi meningkatkan rasa keadilan dan kepercayaan konsumen.", "Konsumen tidak lagi menawar barang apa pun jika ada label harga.", "Semua pedagang di pasar tanpa label harga pasti berbuat curang.", "Label harga menjamin pasokan barang pokok tidak pernah mengalami kelangkaan.", "Pendapatan pedagang pasti langsung berlipat ganda dalam satu pekan."),
        ("Di empat instansi yang melakukan rotasi staf lintas bagian setiap dua tahun, kemampuan koordinasi saat proyek darurat dinilai lebih baik oleh pimpinan dibandingkan unit yang statis.", "Rotasi berkala cenderung memperluas pemahaman lintas fungsi dan memperkuat koordinasi tim.", "Pegawai yang bertahan di satu posisi lebih dari dua tahun pasti tidak kompeten.", "Semua proyek darurat hanya bisa berhasil bila seluruh staf diganti tiap bulan.", "Keahlian spesialis teknis tidak lagi diperlukan dalam birokrasi.", "Rotasi menghilangkan kebutuhan adanya standar operasional prosedur tertulis."),
        ("Hasil uji coba pada sembilan rute bus kota dengan jalur khusus menunjukkan ketepatan waktu kedatangan naik dari 61% menjadi 90% saat jam sibuk.", "Jalur khusus angkutan umum berkontribusi signifikan terhadap ketepatan waktu layanan di jam padat.", "Kemacetan di jalur kendaraan pribadi otomatis hilang sepenuhnya.", "Tidak ada lagi penumpang yang memilih menggunakan kendaraan pribadi.", "Bus di jalur khusus tidak mungkin mengalami keterlambatan karena sebab teknis.", "Jumlah armada bus dapat dikurangi menjadi setengahnya tanpa dampak layanan."),
        ("Enam program pemberdayaan UMKM yang memadukan pendampingan pembukuan sederhana dan akses pembiayaan mikro menunjukkan tingkat kelancaran cicilan di atas 95%.", "Pendampingan literasi keuangan membantu meningkatkan disiplin pembayaran pada usaha mikro.", "Semua UMKM yang menerima modal pasti berhasil tanpa memperhatikan kondisi pasar.", "Pemberian modal tanpa pendampingan pasti menyebabkan seluruh usaha bangkrut.", "Usaha besar tidak memerlukan pembukuan karena sudah memiliki banyak pelanggan.", "Suku bunga pinjaman sama sekali tidak berpengaruh terhadap kelancaran usaha."),
    ]
    # Add 60 more concise realistic inductive reasoning items using 5 distinct analytical families
    base_themes = [
        ("penerapan tanda tangan elektronik tersertifikasi", "waktu pengesahan surat dinas", "menurun rata-rata 65%"),
        ("pengadaan buku ajar berbasis repositori terbuka", "pengeluaran cetak tahunan sekolah", "turun hingga 40%"),
        ("layanan konseling karier daring bagi pencari kerja", "tingkat kecocokan penempatan kerja", "meningkat 22%"),
        ("penggunaan sensor kualitas udara di ruas jalan utama", "kecepatan respons kebijakan uji emisi", "menjadi dua kali lebih cepat"),
        ("pembentukan forum warga lintas RT untuk keamanan malam", "angka kejadian kehilangan lingkungan", "menurun konsisten"),
        ("penerapan sistem presensi biometrik terintegrasi", "kedisiplinan kehadiran tepat waktu", "meningkat stabil"),
        ("penyediaan pojok baca anak di ruang tunggu pelayanan", "kenyamanan orang tua yang mengurus dokumen", "dinilai sangat baik"),
        ("standardisasi formulir satu pintu untuk perizinan usaha", "jumlah berkas yang dikembalikan karena kurang lengkap", "berkurang drastis"),
        ("pendampingan sanitasi berbasis masyarakat di pesisir", "kualitas kebersihan lingkungan permukiman", "membaik dalam setahun"),
        ("penggunaan lampu jalan hemat energi otomatis", "tagihan listrik penerangan publik", "hemat sekitar 35%"),
        ("penerapan kelas hibrida untuk pelatihan ASN daerah", "jangkauan peserta dari wilayah terpencil", "meningkat pesat"),
        ("sistem pengingat jatuh tempo pajak berbasis pesan resmi", "kepatuhan pembayaran tepat waktu", "tumbuh positif"),
        ("audit berkala terhadap keamanan kata sandi akun dinas", "kasus akses tidak sah pada sistem internal", "menurun tajam"),
        ("penyusunan kamus istilah layanan dalam bahasa sederhana", "tingkat pemahaman pemohon layanan baru", "meningkat signifikan"),
        ("pengelolaan bank sampah terpilah di tiap dusun", "volume sampah organik ke TPA", "berkurang nyata"),
        ("pelatihan pertolongan pertama bagi petugas lapangan", "kesiapan penanganan cedera ringan sebelum tim medis tiba", "meningkat"),
        ("penerapan jadwal pemeliharaan preventif pada mesin cetak dokumen", "frekuensi gangguan layanan akibat mesin rusak", "berkurang"),
        ("evaluasi berkala berdasarkan indikator kinerja terukur", "kejelasan prioritas tugas antarpegawai", "menguat"),
        ("pemanfaatan katalog produk lokal dalam belanja operasional kantor", "perputaran ekonomi pelaku usaha daerah", "bertambah"),
        ("pembuatan panduan visual alur pengurusan layanan di lobi", "jumlah pertanyaan berulang di meja informasi", "berkurang"),
    ]
    # 15 full scenarios + 60 varied inductive stems (generalization, causal caution, strengthening) = 75!
    for i, (stem, corr, d1, d2, d3, d4) in enumerate(scenarios):
        qid = f"TIU-VRB-IN-{i + 1:03d}"
        opts, ans = make_opts(corr, [d1, d2, d3, d4])
        items.append({
            "id": qid, "category": "TIU", "competency": "Verbal", "subcompetency": "Penalaran Induktif",
            "indicator": "Merumuskan generalisasi yang paling proporsional dan berpeluang benar dari sejumlah pengamatan",
            "type": "multiple_choice", "difficulty": "medium",
            "question": {"type": "text", "content": [{"type": "text", "value": f"{stem}\n\nBerdasarkan informasi tersebut, kesimpulan induktif yang paling tepat dan masuk akal adalah ...."}]},
            "options": opts, "correct_answer": ans,
            "explanation": {"content": [{"type": "text", "value": f"Dalam penalaran induktif (kisi-kisi SKD 2026), simpulan yang tepat bersifat **proporsional dan tidak melampaui bukti** (menggunakan kata terukur seperti *berpotensi*, *cenderung*, *berkorelasi*). Opsi benar menyatakan hubungan yang didukung langsung oleh data pengamatan, sedangkan pengecoh membuat klaim mutlak (*pasti*, *selalu*, *tidak pernah*) atau melompat ke kesimpulan tanpa dasar."}], "key_concept": "Generalisasi induktif proporsional", "tip": "Waspadai kata ekstrem seperti 'selalu', 'pasti', 'tidak pernah', 'satu-satunya', dan 'seluruhnya' pada opsi pengecoh penalaran induktif."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Verbal: Penalaran Induktif", "status": "READY",
        })

    for j in range(60):
        qid = f"TIU-VRB-IN-{j + 16:03d}"
        act, metric, outcome = base_themes[j % len(base_themes)]
        qtype = j % 3
        n_obs = 4 + (j % 5)
        if qtype == 0:
            stem = f"Observasi di {n_obs} lokasi percontohan menunjukkan bahwa setelah {act}, {metric} {outcome}. Prinsip umum yang paling dapat didukung dari fakta tersebut adalah ...."
            corr = f"Implementasi {act} memiliki indikasi positif terhadap perbaikan {metric}."
            ds = [
                f"Tanpa {act}, {metric} pasti gagal total di seluruh wilayah.",
                f"Faktor lain selain {act} terbukti tidak berpengaruh sama sekali.",
                f"Seluruh permasalahan organisasi selesai hanya melalui {act}.",
                f"Di semua negara di dunia, {metric} hanya bisa membaik dengan {act}.",
            ]
            ind = "Menarik simpulan umum induktif yang tidak melampaui ruang lingkup observasi"
            tip = "Pilih simpulan yang paling dekat dengan fakta tanpa over-generalization."
        elif qtype == 1:
            stem = f"Pihak pengelola melaporkan bahwa {act} membuat {metric} {outcome}. Manakah pernyataan berikut yang paling **memperkuat** argumen induktif tersebut?"
            corr = f"Kelompok pembanding di periode yang sama tanpa {act} tidak mengalami perubahan berarti pada {metric}."
            ds = [
                f"Anggaran untuk {act} masih belum direncanakan pada tahun berikutnya.",
                f"Sebagian warga lebih menyukai warna logo baru pada pengumuman layanan.",
                f"Tidak ada pegawai yang mengetahui jadwal pelatihan sebelumnya.",
                f"Lokasi percontohan tersebut berada di daerah dengan curah hujan rendah.",
            ]
            ind = "Mengidentifikasi bukti pembanding yang memperkuat inferensi kausal induktif"
            tip = "Bukti terkuat untuk hubungan sebab-akibat adalah adanya kelompok kontrol/pembanding yang kondisinya serupa tanpa perlakuan."
        else:
            stem = f"Sebuah laporan menyimpulkan bahwa {act} menyebabkan {metric} {outcome} hanya dari data {n_obs} hari pertama. Pertanyaan evaluasi yang paling relevan untuk menguji keabsahan simpulan tersebut adalah ...."
            corr = f"Apakah perubahan serupa tetap bertahan dalam jangka panjang setelah faktor musiman dikendalikan?"
            ds = [
                f"Siapakah yang mendesain sampul depan laporan hasil observasi tersebut?",
                f"Berapa jumlah huruf pada judul laporan resmi yang dipublikasikan?",
                f"Apakah gedung kantor tersebut memiliki taman hijau di halaman belakang?",
                f"Siapa pembicara hiburan saat acara peluncuran berlangsung?",
            ]
            ind = "Mengevaluasi kelemahan dan kecukupan bukti pada generalisasi induktif"
            tip = "Fokus pada validitas data: durasi pengamatan, faktor perancu, dan keterwakilan sampel."
        opts, ans = make_opts(corr, ds)
        items.append({
            "id": qid, "category": "TIU", "competency": "Verbal", "subcompetency": "Penalaran Induktif",
            "indicator": ind,
            "type": "multiple_choice", "difficulty": "medium" if qtype == 0 else "hard",
            "question": {"type": "text", "content": [{"type": "text", "value": stem}]},
            "options": opts, "correct_answer": ans,
            "explanation": {"content": [{"type": "text", "value": f"Evaluasi penalaran induktif menilai seberapa kuat bukti mendukung simpulan. Opsi **{ans}** relevan langsung dengan struktur bukti ({act} → {metric}), sedangkan pengecoh lain memuat klaim absolut atau detail yang tidak berhubungan dengan argumen."}], "key_concept": ind, "tip": tip},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Verbal: Penalaran Induktif", "status": "READY",
        })
    return items


# ============================================================
# 3. PENALARAN ANALITIS (100 soal unik diverifikasi permutasi Python!)
# ============================================================
def gen_analitis():
    items = []
    name_sets = [
        ["Andi", "Budi", "Citra", "Dina", "Eko"],
        ["Fajar", "Gita", "Hadi", "Indah", "Joko"],
        ["Kiki", "Lina", "Mira", "Nando", "Oki"],
        ["Putri", "Raka", "Sari", "Tono", "Wulan"],
        ["Arya", "Bima", "Dewa", "Elisa", "Farah"],
    ]
    contexts = [
        ("urutan presentasi dari pertama hingga kelima", "tampil sebelum", "tampil tepat setelah", "berada pada urutan ke-", "tidak berada pada urutan ke-", "tidak tampil berurutan dengan"),
        ("urutan antrean loket dari depan ke belakang", "berada di depan", "berada tepat di belakang", "menempati antrean ke-", "tidak menempati antrean ke-", "tidak bersebelahan dengan"),
        ("jadwal piket hari Senin hingga Jumat", "bertugas sebelum hari", "bertugas tepat setelah hari", "bertugas pada hari ke-", "tidak bertugas pada hari ke-", "tidak bertugas pada hari berurutan dengan"),
        ("peringkat nilai ujian dari tertinggi (1) hingga kelima (5)", "memperoleh peringkat lebih baik daripada", "tepat di bawah", "menempati peringkat ke-", "tidak menempati peringkat ke-", "tidak berada pada peringkat berurutan dengan"),
        ("posisi kursi berderet dari kiri (1) ke kanan (5)", "duduk di sebelah kiri", "duduk tepat di sebelah kanan", "duduk di kursi nomor ", "tidak duduk di kursi nomor ", "tidak duduk bersebelahan dengan"),
    ]

    all_perms = {tuple(ns): list(itertools.permutations(ns)) for ns in name_sets}

    for i in range(100):
        qid = f"TIU-VRB-AN-{i + 1:03d}"
        names = name_sets[i % len(name_sets)]
        ctx_desc, before_w, adj_after_w, pos_w, not_pos_w, not_adj_w = contexts[(i // 5) % len(contexts)]
        perms = all_perms[tuple(names)]
        perm = list(names)
        rng.shuffle(perm)
        pos_map = {n: idx for idx, n in enumerate(perm)}

        # Choose (1) fixed anchor and (2) contiguous 2-person block NOT containing the anchor
        # so counting remaining slots ("hitung tempat sisa") is meaningful.
        chosen = None
        for _attempt in range(250):
            fix_idx = rng.choice([0, 1, 2, 3, 4])
            fix_p = perm[fix_idx]
            # Pick adjacent block strictly disjoint from fix_idx
            adj_candidates = [k for k in range(4) if k != fix_idx and k + 1 != fix_idx]
            adj_idx = rng.choice(adj_candidates)
            adj_y, adj_x = perm[adj_idx], perm[adj_idx + 1]
            # Remaining two free participants (neither anchor nor block)
            free_people = [p for p in perm if p not in (fix_p, adj_y, adj_x)]

            # Step 1-2-3 base constraints (anchor + block)
            base_valid = [
                p for p in perms
                if p[fix_idx] == fix_p and p.index(adj_x) == p.index(adj_y) + 1
            ]

            # Build genuine (4) Larangan constraints satisfied by ground-truth `perm`
            forb_pool = []
            # Forbidden slot for block start/end or free participants
            for person in free_people + [adj_y, adj_x]:
                for slot in range(5):
                    if slot != pos_map[person] and slot != fix_idx:
                        if any(p[slot] == person for p in base_valid):
                            forb_pool.append(("not_pos", person, slot))
            # Non-adjacency prohibition between two non-adjacent participants in `perm`
            for p1, p2 in itertools.combinations(names, 2):
                if abs(pos_map[p1] - pos_map[p2]) > 1 and {p1, p2} != {adj_y, adj_x}:
                    if any(abs(p.index(p1) - p.index(p2)) == 1 for p in base_valid):
                        forb_pool.append(("not_adj", p1, p2))

            rng.shuffle(forb_pool)
            for forb in forb_pool[:24]:
                if forb[0] == "not_pos":
                    f_valid = [p for p in base_valid if p[forb[2]] != forb[1]]
                else:
                    f_valid = [p for p in base_valid if abs(p.index(forb[1]) - p.index(forb[2])) != 1]
                # Try 1 prohibition first (cleanest 4-step logic), then optionally add 1 non-redundant relative order
                cand_orders = [None]
                # Non-redundant ordering pairs: must NOT match the adjacent block pair
                for o1, o2 in itertools.combinations(perm, 2):
                    if {o1, o2} == {adj_y, adj_x} or o1 == fix_p or o2 == fix_p:
                        continue
                    if pos_map[o1] < pos_map[o2]:
                        cand_orders.append((o1, o2))
                rng.shuffle(cand_orders)
                # Prefer 0 extra order constraints first, then 1 ordering constraint
                for ord_pair in [None] + [x for x in cand_orders if x is not None][:8]:
                    if ord_pair is None:
                        final_valid = f_valid
                        wo_forb = base_valid
                    else:
                        final_valid = [p for p in f_valid if p.index(ord_pair[0]) < p.index(ord_pair[1])]
                        wo_forb = [p for p in base_valid if p.index(ord_pair[0]) < p.index(ord_pair[1])]
                    # Find a non-anchor asked_pos that is 100% invariant WITH larangan,
                    # AND genuinely ambiguous (>1 candidate) WITHOUT larangan!
                    good_pos = [
                        idx for idx in range(5)
                        if idx != fix_idx
                        and len({p[idx] for p in final_valid}) == 1
                        and len({p[idx] for p in wo_forb}) > 1
                    ]
                    if good_pos:
                        # Prefer positions of free people or block members evenly
                        asked_pos = rng.choice(good_pos)
                        chosen = (fix_idx, fix_p, adj_y, adj_x, forb, ord_pair, None, final_valid, asked_pos, wo_forb)
                        break
                if chosen:
                    break
            if chosen:
                break

        # Fallback: add a second larangan constraint so every item requires Larangan without giveaways
        if not chosen:
            fix_idx = 2
            fix_p = perm[fix_idx]
            adj_y, adj_x = perm[0], perm[1]
            f1 = ("not_pos", perm[3], 4)
            f2 = ("not_adj", perm[4], fix_p)
            base_valid = [p for p in perms if p[fix_idx] == fix_p and p.index(adj_x) == p.index(adj_y) + 1]
            final_valid = [p for p in base_valid if p[f1[2]] != f1[1] and abs(p.index(f2[1]) - p.index(f2[2])) != 1]
            if len(final_valid) == 0 or all(len({p[idx] for p in final_valid}) > 1 for idx in range(5) if idx != fix_idx):
                final_valid = [p for p in base_valid if p[3] != perm[4]]
                f1 = ("not_pos", perm[4], 3)
                f2 = None
            asked_pos = next(idx for idx in range(5) if idx != fix_idx and len({p[idx] for p in final_valid}) == 1)
            chosen = (fix_idx, fix_p, adj_y, adj_x, f1, None, f2, final_valid, asked_pos, base_valid)

        fix_idx, fix_p, adj_y, adj_x, forb, ord_pair, forb2, valid, asked_pos, wo_forb = chosen
        answer_name = valid[0][asked_pos]
        assert asked_pos != fix_idx, f"Direct giveaway on {qid}"
        assert all(p[asked_pos] == answer_name for p in valid), f"Ambiguous analytical item {qid}"

        # Remaining contiguous slots after placing anchor (for step 3 explanation)
        rem_slots = [k + 1 for k in range(5) if k != fix_idx]
        block_starts = [k + 1 for k in range(4) if k != fix_idx and k + 1 != fix_idx]

        def fmt_forb(fb):
            if fb[0] == "not_pos":
                return f"{fb[1]} {not_pos_w}{fb[2] + 1}."
            return f"{fb[1]} {not_adj_w} {fb[2]}."

        bullets = [
            f"• {fix_p} {pos_w}{fix_idx + 1}.",
            f"• {adj_x} {adj_after_w} {adj_y}.",
        ]
        if ord_pair:
            bullets.append(f"• {ord_pair[0]} {before_w} {ord_pair[1]}.")
        bullets.append(f"• {fmt_forb(forb)}")
        if forb2:
            bullets.append(f"• {fmt_forb(forb2)}")
        constraints = "\n".join(bullets)

        q_txt = (
            f"Lima peserta ({', '.join(names)}) diatur dalam {ctx_desc} dengan ketentuan berikut:\n"
            f"{constraints}\n\n"
            f"Siapakah yang pasti {pos_w}{asked_pos + 1}?"
        )
        dists = [n for n in names if n != answer_name]
        opts, ans = make_opts(answer_name, dists)
        order_str = " → ".join(f"{k + 1}. {nm}" for k, nm in enumerate(valid[0]))
        rem_desc = ", ".join(str(s) for s in rem_slots)
        blk_desc = ", ".join(f"({s},{s + 1})" for s in block_starts)
        extra_ord = f" serta syarat urutan ({ord_pair[0]} sebelum {ord_pair[1]})" if ord_pair else ""
        forb_desc = fmt_forb(forb).rstrip(".") + (f" dan {fmt_forb(forb2).rstrip('.')}" if forb2 else "")
        exp = (
            f"Gunakan **4 langkah urutan mengisi**:\n"
            f"1) **Posisi pasti:** {fix_p} di posisi {fix_idx + 1}.\n"
            f"2) **Blok:** {adj_y} dan {adj_x} harus berdampingan sebagai blok ({adj_y}, {adj_x}).\n"
            f"3) **Hitung tempat sisa:** tersisa 4 slot ({rem_desc}), sehingga blok ({adj_y}, {adj_x}) hanya bisa menempati pasangan slot {blk_desc}.\n"
            f"4) **Larangan:** terapkan syarat \"{forb_desc}\"{extra_ord} untuk mencoret susunan yang melanggar.\n\n"
            f"Susunan yang memenuhi seluruh syarat (terverifikasi {len(valid)} kemungkinan valid): **{order_str}**.\n"
            f"Tanpa syarat larangan masih ada {len({p[asked_pos] for p in wo_forb})} kandidat di posisi ke-{asked_pos + 1}; setelah larangan diterapkan, posisi ke-{asked_pos + 1} pasti ditempati oleh **{answer_name}** (opsi {ans})."
        )
        items.append({
            "id": qid, "category": "TIU", "competency": "Verbal", "subcompetency": "Penalaran Analitis",
            "indicator": "Menentukan urutan pasti lima elemen dengan metode posisi pasti, blok, hitung tempat sisa, dan larangan",
            "type": "multiple_choice", "difficulty": "medium" if i % 2 == 0 else "hard",
            "question": {"type": "text", "content": [{"type": "text", "value": q_txt}]},
            "options": opts, "correct_answer": ans,
            "explanation": {"content": [{"type": "text", "value": exp}], "key_concept": "Penjadwalan & pengurutan bersyarat (4 langkah)", "tip": "Urutan mengisi 5 slot (1–5): 1) Posisi pasti → 2) Blok → 3) Hitung tempat sisa → 4) Larangan."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Verbal: Penalaran Analitis", "status": "READY",
        })
    return items


def main():
    sl = gen_silogisme()
    ind = gen_induktif()
    an = gen_analitis()
    all_items = sl + ind + an
    assert len(all_items) == 275, f"Expected 275 verbal items, got {len(all_items)}"
    OUT_JSON.write_text(json.dumps(all_items, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"OK: Generated {len(all_items)} TIU Verbal questions ({len(sl)} Silogisme, {len(ind)} Induktif, {len(an)} Analitis)")


if __name__ == "__main__":
    main()
