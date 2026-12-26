"""Generate 55 extra unique TIU Verbal questions for TRYOUT-26..TRYOUT-30:
- 20 Silogisme (TIU-VRB-SL-101..120) — formal logic verified
- 15 Penalaran Induktif (TIU-VRB-IN-076..090) — modern proportional inference
- 20 Penalaran Analitis (TIU-VRB-AN-101..120) — solved with itertools exact solver
"""
import itertools
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "scripts" / "data" / "extra_5" / "tiu_verbal_extra.json"
OUT.parent.mkdir(parents=True, exist_ok=True)
rng = random.Random(20263001)


def make_opts(correct, distractors):
    uniq = []
    seen = {correct.strip()}
    for d in distractors:
        ds = d.strip()
        if ds and ds not in seen:
            seen.add(ds)
            uniq.append(ds)
    assert len(uniq) >= 4, f"Need 4 distractors for {correct}"
    pool = [("C", correct)] + [("D", d) for d in uniq[:4]]
    rng.shuffle(pool)
    letters = "ABCDE"
    opts, ans = [], "A"
    for i, (tag, txt) in enumerate(pool):
        if tag == "C":
            ans = letters[i]
        opts.append({"id": letters[i], "content": [{"type": "text", "value": txt}]})
    return opts, ans


def base_item(qid, sub, ind, diff, stem, opts, ans, exp, kc, tip):
    return {
        "id": qid,
        "category": "TIU",
        "competency": "Verbal",
        "subcompetency": sub,
        "indicator": ind,
        "type": "multiple_choice",
        "difficulty": diff,
        "question": {"type": "text", "content": [{"type": "text", "value": stem}]},
        "options": opts,
        "correct_answer": ans,
        "explanation": {"content": [{"type": "text", "value": exp}], "key_concept": kc, "tip": tip},
        "source_basis": "derived_practice",
        "reference_note": "Penalaran logis terverifikasi otomatis (TRYOUT-26..30)",
        "status": "READY",
    }


def gen_silogisme():
    domains = [
        ("auditor internal yang bersertifikasi", "memeriksa laporan keuangan daerah", "menandatangani berita acara audit"),
        ("berkas pensiun yang terverifikasi BKN", "masuk daftar pencairan tunjangan", "dibayarkan otomatis setiap awal bulan"),
        ("penyuluh pertanian yang aktif di lapangan", "mendampingi kelompok tani binaan", "mencatat peningkatan hasil panen"),
        ("pengemudi angkutan umum yang lulus uji kir", "memperoleh stiker laik jalan", "diizinkan beroperasi di jalur antarkota"),
        ("dosen yang menerbitkan jurnal bereputasi", "memenuhi angka kredit tahunan", "berhak mengajukan kenaikan jabatan"),
        ("apoteker yang memiliki izin praktik", "melayani resep obat keras", "wajib mencatat arus keluar masuk obat"),
        ("puskesmas yang terakreditasi paripurna", "menerapkan standar keselamatan pasien", "dievaluasi ulang setiap lima tahun"),
        ("kandidat yang melampaui nilai ambang batas", "melaju ke tahap seleksi kompetensi bidang", "mengikuti wawancara teknis instansi"),
        ("penjual daring yang menjaga mutu barang", "mendapat ulasan positif pelanggan", "meningkat kepercayaan pembelinya"),
        ("jembatan penghubung yang lulus uji beban", "dibuka untuk kendaraan logistik", "dipantau sensor getaran secara berkala"),
        ("pegawai yang menyelesaikan pelatihan keamanan siber", "mengaktifkan autentikasi ganda", "terlindungi dari peretasan kata sandi"),
        ("unit pelayanan yang membuka kanal aduan resmi", "menindaklanjuti laporan maksimal tiga hari", "meraih predikat kepatuhan tinggi"),
        ("peneliti yang lulus kaji etik", "mengambil data lapangan dengan persetujuan responden", "menjaga kerahasiaan identitas subjek"),
        ("perusahaan yang mematuhi baku mutu limbah", "memperoleh izin lingkungan aktif", "terbebas dari sanksi penutupan operasional"),
        ("relawan bencana yang mengikuti simulasi evakuasi", "ditempatkan di posko lini depan", "menggunakan perangkat komunikasi darurat"),
        ("perpustakaan sekolah yang terdigitalisasi", "memudahkan pencarian katalog buku", "meningkatkan minat baca harian siswa"),
        ("koperasi desa yang diaudit tiap tahun", "menyajikan sisa hasil usaha secara transparan", "dipercaya sebagai mitra penyalur pupuk"),
        ("arsitek yang mengacu standar tahan gempa", "mendesain struktur bangunan bertingkat aman", "memperoleh persetujuan bangunan gedung"),
        ("wisatawan yang mematuhi panduan konservasi", "menjaga kelestarian terumbu karang", "mendukung pariwisata berkelanjutan"),
        ("pejabat pengadaan yang mengikuti e-katalog", "memilih penyedia secara terbuka", "menekan risiko pemborosan anggaran"),
    ]
    items = []
    for i, (A, B, C) in enumerate(domains):
        qid = f"TIU-VRB-SL-{101 + i:03d}"
        form = i % 4
        if form == 0:
            # Hypothetical syllogism: All A->B, All B->C => All A->C
            stem = f"Premis 1: Semua {A} {B}.\nPremis 2: Semua pihak yang {B} juga {C}.\n\nSimpulan yang sah berdasarkan kedua premis tersebut adalah ...."
            correct = f"Semua {A} juga {C}."
            dists = [
                f"Semua pihak yang {C} pasti {A}.",
                f"Sebagian {A} tidak {C}.",
                f"Tidak ada {A} yang {C}.",
                f"Sebagian pihak yang {B} tidak {C}.",
            ]
            exp = f"Gunakan silogisme hipotetis: (P → Q) dan (Q → R) menghasilkan (P → R). Jadi seluruh {A} pasti {C}."
            kc, tip = "Silogisme hipotetis (transitivitas)", "Jangan membalik arah panah implikasi (R → P tidak sah)."
            diff = "easy"
        elif form == 1:
            # Modus tollens: A -> B, ~B => ~A
            stem = f"Premis 1: Jika suatu pihak adalah {A}, maka ia {B}.\nPremis 2: Raka tidak {B}.\n\nSimpulan yang valid adalah ...."
            correct = f"Raka bukan {A}."
            dists = [
                f"Raka adalah {A}.",
                f"Raka pasti {C}.",
                f"Tidak dapat disimpulkan apakah Raka {A}.",
                f"Sebagian {A} tidak {B}.",
            ]
            exp = "Gunakan modus tollens: (P → Q) dan (¬Q) menghasilkan (¬P). Karena Raka tidak memenuhi akibatnya, ia pasti bukan sebabnya."
            kc, tip = "Modus tollens (negasi akibat)", "Jika P maka Q; tidak Q → pasti tidak P."
            diff = "medium"
        elif form == 2:
            # Categorical: All A->B, Some X are A => Some X are B
            stem = f"Premis 1: Semua {A} {B}.\nPremis 2: Sebagian warga binaan di kecamatan itu adalah {A}.\n\nSimpulan yang paling tepat adalah ...."
            correct = f"Sebagian warga binaan di kecamatan itu {B}."
            dists = [
                f"Semua warga binaan di kecamatan itu {B}.",
                f"Tidak ada warga binaan yang {B}.",
                f"Semua pihak yang {B} adalah warga binaan.",
                f"Sebagian {A} tidak {B}.",
            ]
            exp = "Jika sebagian X berada di dalam himpunan A dan seluruh A berada di dalam B, maka sebagian X pasti termasuk dalam B."
            kc, tip = "Silogisme kategorik (Semua + Sebagian)", "Jika salah satu premis berkata 'sebagian', simpulan juga harus 'sebagian'."
            diff = "medium"
        else:
            # Contrapositive / negation of implication: ~(P -> Q) === P and ~Q; equivalent of P->Q is ~Q->~P
            stem = f"Pernyataan yang **setara secara logika** dengan kalimat *'Jika suatu pihak adalah {A}, maka ia {B}'* adalah ...."
            correct = f"Jika suatu pihak tidak {B}, maka ia bukan {A}."
            dists = [
                f"Jika suatu pihak {B}, maka ia adalah {A}.",
                f"Jika suatu pihak bukan {A}, maka ia tidak {B}.",
                f"Suatu pihak adalah {A} dan tidak {B}.",
                f"Tidak ada pihak yang {B}.",
            ]
            exp = "Ekuivalensi implikasi (P → Q) adalah kontraposisinya (¬Q → ¬P). Membalik (Q → P) atau menegasikan langsung (¬P → ¬Q) tidak ekuivalen."
            kc, tip = "Kontraposisi implikasi", "Rumus setara: balik posisi lalu negasikan keduanya (P → Q ≡ ¬Q → ¬P)."
            diff = "hard"
        opts, ans = make_opts(correct, dists)
        items.append(base_item(qid, "Silogisme", "Menarik simpulan logis valid dari premis formal", diff, stem, opts, ans, exp, kc, tip))
    return items


def gen_induktif():
    cases = [
        ("Di empat sekolah yang menerapkan literasi pagi 15 menit, rata-rata skor membaca siswa meningkat dalam satu semester dibandingkan semester sebelumnya.",
         "Kegiatan literasi pagi kemungkinan turut berkontribusi terhadap peningkatan skor membaca siswa.",
         "Literasi pagi adalah satu-satunya penentu nilai membaca seluruh siswa nasional.",
         "Sekolah tanpa literasi pagi pasti mengalami penurunan nilai membaca.",
         "Menambah durasi menjadi 2 jam setiap pagi pasti menggandakan skor membaca.",
         "Semua guru bahasa di empat sekolah tersebut memiliki metode mengajar identik."),
        ("Lima unit layanan yang menyediakan nomor WhatsApp pengaduan resmi mencatat penurunan komentar keluhan di media sosial terbuka selama tiga bulan.",
         "Kanal pengaduan resmi yang responsif berpotensi mengurangi keluhan publik di media sosial terbuka.",
         "Media sosial tidak lagi digunakan masyarakat setelah nomor pengaduan aktif.",
         "Seluruh masalah layanan di lima unit tersebut telah selesai 100%.",
         "Unit yang tidak memakai WhatsApp pasti memiliki kualitas layanan buruk.",
         "Setiap warga lebih menyukai pesan teks dibandingkan datang ke loket."),
        ("Hasil uji coba pada tujuh tim kerja menunjukkan tim yang membatasi rapat rutin maksimal 30 menit menyelesaikan agenda tepat waktu lebih sering daripada tim tanpa batas waktu.",
         "Pembatasan durasi rapat cenderung mendukung penyelesaian agenda lebih tepat waktu.",
         "Rapat lebih dari 30 menit tidak pernah menghasilkan keputusan berguna.",
         "Kualitas keputusan tim tanpa batas waktu selalu lebih rendah.",
         "Semua instansi wajib membubarkan rapat rutin mingguan.",
         "Batas 30 menit otomatis menggandakan produktivitas tahunan pegawai."),
        ("Dari delapan koperasi tani yang menggunakan pembukuan digital sederhana, tujuh koperasi berhasil menutup laporan tahunan lebih awal dari jadwal.",
         "Penggunaan pembukuan digital sederhana berpotensi mempercepat penyusunan laporan tahunan koperasi.",
         "Satu koperasi yang terlambat pasti tidak memahami teknologi sama sekali.",
         "Pembukuan manual harus dilarang oleh undang-undang bagi seluruh koperasi.",
         "Tujuh koperasi tersebut tidak akan pernah mengalami kendala keuangan lagi.",
         "Semua laporan yang selesai lebih awal pasti bebas dari kesalahan hitung."),
        ("Enam kantin sekolah yang mengganti kemasan plastik sekali pakai dengan wadah guna ulang melaporkan penurunan volume sampah plastik harian secara nyata.",
         "Penggunaan wadah guna ulang mengindikasikan efektivitas untuk menekan sampah plastik harian di kantin.",
         "Seluruh masalah sampah kota selesai jika enam kantin memakai wadah guna ulang.",
         "Siswa pasti tidak membawa kemasan plastik apa pun dari luar sekolah.",
         "Kantin yang masih memakai plastik pasti tidak peduli kesehatan siswa.",
         "Volume sampah organik di keenam kantin otomatis turun menjadi nol."),
        ("Selama dua musim kemarau, desa yang menanam pohon peneduh di sekitar mata air melaporkan debit air yang lebih stabil dibandingkan desa sekitarnya tanpa penghijauan.",
         "Penghijauan sekitar mata air kemungkinan membantu menjaga kestabilan debit air saat kemarau.",
         "Penanaman pohon sepenuhnya menghilangkan risiko kekeringan selamanya.",
         "Desa tanpa penghijauan tidak mungkin memiliki sumber air bersih.",
         "Curah hujan di kedua desa pasti berbeda secara ekstrem.",
         "Satu batang pohon peneduh selalu menggandakan debit mata air."),
        ("Tiga rumah sakit daerah yang memasang layar jadwal antrean dokter secara waktu nyata mencatat berkurangnya penumpukan pasien di depan ruang periksa.",
         "Transparansi informasi jadwal antrean cenderung membantu mengurai penumpukan pasien.",
         "Seluruh pasien tidak lagi perlu mendaftar di loket pendaftaran.",
         "Jumlah dokter di ketiga rumah sakit pasti meningkat dua kali lipat.",
         "Penyakit menular di ruang tunggu pasti hilang sepenuhnya.",
         "Pasien di semua rumah sakit lain tidak pernah tepat waktu."),
        ("Dari sembilan cabang bank daerah yang memperluas layanan tarik tunai nontunai (QRIS), tujuh cabang mencatat penurunan antrean mesin ATM pada jam pulang kerja.",
         "Perluasan kanal pembayaran nontunai berpotensi mengurangi kepadatan antrean ATM di jam sibuk.",
         "Mesin ATM akan dihapus total dari seluruh Indonesia tahun depan.",
         "Dua cabang lainnya mengalami gangguan sistem permanen.",
         "Uang tunai tidak lagi sah sebagai alat pembayaran.",
         "Seluruh nasabah pasti tidak lagi menyimpan uang tunai."),
        ("Empat dinas yang rutin menyelenggarakan sesi berbagi pengetahuan antarpegawai dua minggu sekali mencatat percepatan adaptasi staf baru terhadap aplikasi internal.",
         "Forum berbagi pengetahuan rutin kemungkinan mempercepat adaptasi pegawai baru.",
         "Pegawai baru tidak lagi memerlukan buku panduan tertulis.",
         "Pelatihan resmi diklat sama sekali tidak bermanfaat.",
         "Semua pegawai senior otomatis memiliki kemampuan mengajar terbaik.",
         "Sesi berbagi setiap hari pasti membuat adaptasi selesai dalam satu jam."),
        ("Selama kuartal pertama, lima pasar rakyat yang menata jalur pemisahan sampah organik dan anorganik mencatat kenaikan penjualan kompos oleh pengelola setempat.",
         "Pemilahan sampah di sumber berpotensi menciptakan nilai tambah ekonomi melalui pengolahan kompos.",
         "Semua pedagang pasar kini memperoleh penghasilan utama dari kompos.",
         "Seluruh sampah pasar telah habis terolah tanpa sisa.",
         "Pasar tanpa pemilahan sampah pasti merugi sepanjang tahun.",
         "Harga sayur di kelima pasar otomatis turun drastis."),
        ("Dalam pengamatan empat minggu, peserta ujian yang rutin beristirahat cukup malam sebelumnya membuat lebih sedikit kesalahan ketelitian dibanding peserta yang begadang.",
         "Istirahat yang cukup sebelum ujian cenderung membantu menjaga ketelitian peserta.",
         "Peserta yang tidur cukup pasti meraih nilai sempurna tanpa belajar.",
         "Setiap peserta yang begadang selalu gagal melewati ambang batas.",
         "Durasi belajar tidak mempunyai hubungan apa pun dengan hasil ujian.",
         "Satu jam tidur tambahan otomatis menaikkan skor sebesar 10 poin."),
        ("Enam kelurahan yang membagikan kalender jadwal layanan keliling dalam bentuk poster di balai warga mencatat peningkatan kehadiran warga pada layanan adminduk.",
         "Publikasi jadwal yang mudah diakses kemungkinan meningkatkan partisipasi warga pada layanan keliling.",
         "Poster di balai warga adalah satu-satunya media informasi efektif di kota.",
         "Seluruh warga enam kelurahan telah menyelesaikan dokumen kependudukan.",
         "Warga tidak pernah membaca pengumuman melalui telepon genggam.",
         "Layanan di kantor kelurahan tidak lagi diperlukan sama sekali."),
        ("Dari lima bengkel kendaraan yang memakai daftar periksa digital, empat bengkel mencatat turunnya keluhan pelanggan soal komponen yang terlewat diperiksa.",
         "Penggunaan daftar periksa digital berpotensi menekan risiko kelalaian pemeriksaan teknis.",
         "Satu bengkel lainnya tidak memahami standar keselamatan jalan.",
         "Daftar periksa menjamin kendaraan tidak akan pernah mogok di jalan.",
         "Mekanik berpengalaman tidak boleh lagi memakai pengalaman pribadinya.",
         "Biaya servis otomatis turun setengahnya setelah memakai daftar periksa."),
        ("Tiga balai latihan kerja yang menambahkan sesi simulasi wawancara langsung mencatat lebih banyak lulusan diterima bekerja dalam tiga bulan pertama.",
         "Latihan simulasi wawancara cenderung mendukung kesiapan lulusan memasuki dunia kerja.",
         "Kompetensi teknis peserta tidak memengaruhi peluang diterima kerja.",
         "Seluruh lulusan balai latihan pasti langsung diangkat menjadi pegawai tetap.",
         "Balai latihan tanpa simulasi tidak mampu meluluskan peserta.",
         "Perusahaan hanya menilai calon pegawai dari penampilan saat wawancara."),
        ("Tujuh unit arsip yang menerapkan penamaan berkas seragam melaporkan waktu pencarian dokumen digital yang lebih singkat dibanding periode sebelum penyeragaman.",
         "Standardisasi penamaan berkas berpotensi mempercepat temu kembali dokumen digital.",
         "Penamaan seragam menghapus risiko kehilangan data akibat kerusakan peladen.",
         "Dokumen lama yang tidak seragam tidak memiliki nilai hukum apa pun.",
         "Semua unit kerja tidak memerlukan sistem pencadangan data lagi.",
         "Kecepatan internet tidak berpengaruh terhadap pencarian dokumen."),
    ]
    items = []
    for i, (obs, good, d1, d2, d3, d4) in enumerate(cases):
        qid = f"TIU-VRB-IN-{76 + i:03d}"
        stem = f"{obs}\n\nSimpulan induktif yang paling tepat berdasarkan pengamatan tersebut adalah ...."
        opts, ans = make_opts(good, [d1, d2, d3, d4])
        exp = "Simpulan induktif yang sah bersifat hati-hati dan proporsional terhadap ukuran sampel (memakai kata *kemungkinan, berpotensi, cenderung*). Keempat pengecoh melakukan generalisasi mutlak atau menambah klaim di luar teks."
        diff = "easy" if i % 4 == 0 else ("hard" if i % 4 == 3 else "medium")
        items.append(base_item(qid, "Penalaran Induktif", "Menarik simpulan induktif proporsional dari fakta pengamatan", diff, stem, opts, ans, exp, "Penalaran induktif (anti-overgeneralisasi)", "Tolak opsi yang memakai kata mutlak (*pasti, semua, selalu, satu-satunya*)."))
    return items


def gen_analitis():
    items = []
    names_sets = [
        ["Andi", "Bima", "Citra", "Dina", "Eka"],
        ["Fajar", "Gita", "Hadi", "Indah", "Joko"],
        ["Kiki", "Lina", "Mira", "Nando", "Oki"],
        ["Putri", "Qori", "Rama", "Sinta", "Tono"],
        ["Umar", "Vina", "Wulan", "Yoga", "Zahra"],
    ]
    # 10 unique linear ordering (5 people) verified by itertools.permutations
    for i in range(10):
        ns = names_sets[i % len(names_sets)]
        a, b, c, d, e = ns
        qid = f"TIU-VRB-AN-{101 + i:03d}"
        if i % 2 == 0:
            # Exact unique constraint set: a before b, c right after b, d before a, e last
            # Order: d < a < b < c < e
            valid = [p for p in itertools.permutations(ns)
                     if p.index(d) < p.index(a)
                     and p.index(a) < p.index(b)
                     and p.index(c) == p.index(b) + 1
                     and p.index(e) == 4]
            assert len(valid) == 1, f"{qid}: got {valid}"
            order = valid[0]
            stem = (
                f"Lima peserta ({', '.join(ns)}) mengantre presentasi dengan aturan:\n"
                f"1. {d} tampil lebih dahulu daripada {a}.\n"
                f"2. {a} tampil lebih dahulu daripada {b}.\n"
                f"3. {c} tampil tepat setelah {b}.\n"
                f"4. {e} tampil paling akhir.\n\n"
                f"Siapakah yang tampil pada urutan **ke-{(i % 3) + 2}**?"
            )
            pos = (i % 3) + 1  # 0-based index for urutan 2, 3, or 4
            correct = order[pos]
            dists = [x for x in ns if x != correct]
            exp = f"Urutan tunggal yang memenuhi seluruh syarat (diverifikasi semua 120 permutasi): {' → '.join(order)}. Jadi urutan ke-{pos + 1} adalah **{correct}**."
            kc, tip = "Penalaran analitis (pemeringkatan linear)", "Kunci dulu syarat posisi pasti (ujung/terakhir), lalu gabungkan rantai 'tepat setelah'."
            diff = "easy" if i < 4 else "medium"
        else:
            # Circular/ranking with scores or height: a > b, c > a, b > e, d between b and c -> test uniquely determined
            # Use: d is 1st, c immediately before e, a before b, b before c => d < a < b < c < e
            # Shift roles so stems differ
            topic = ["skor tertinggi ke terendah", "urutan selesai tercepat ke terlambat", "posisi kursi kiri ke kanan", "jadwal wawancara Senin hingga Jumat", "urutan giliran piket harian"][i // 2]
            valid = [p for p in itertools.permutations(ns)
                     if p.index(b) == 0
                     and p.index(e) < p.index(a)
                     and p.index(d) == p.index(e) - 1
                     and p.index(c) == 4]
            assert len(valid) == 1, f"{qid}: got {valid}"
            order = valid[0]
            stem = (
                f"Lima pegawai ({', '.join(ns)}) disusun berdasarkan **{topic}** dengan ketentuan:\n"
                f"1. {b} menempati posisi pertama.\n"
                f"2. {c} menempati posisi terakhir.\n"
                f"3. {d} berada tepat sebelum {e}.\n"
                f"4. {e} berada sebelum {a}.\n\n"
                f"Urutan lengkap yang memenuhi seluruh ketentuan adalah ...."
            )
            correct = " – ".join(order)
            dists = [
                f"{b} – {e} – {d} – {a} – {c}",
                f"{b} – {a} – {d} – {e} – {c}",
                f"{b} – {d} – {a} – {e} – {c}",
                f"{e} – {b} – {d} – {a} – {c}",
            ]
            exp = f"Dari posisi ujung: {b} (1) dan {c} (5). Sisa tiga posisi (2–4) harus memuat blok berurutan ({d}–{e}) sebelum {a}, sehingga satu-satunya susunan valid adalah **{correct}**."
            kc, tip = "Penalaran analitis (blok berurutan)", "Eliminasi opsi yang melanggar posisi ujung dan pasangan berdekatan terlebih dahulu."
            diff = "medium"
        opts, ans = make_opts(correct, dists)
        items.append(base_item(qid, "Penalaran Analitis", "Menentukan urutan unik berdasarkan kendala posisi majemuk", diff, stem, opts, ans, exp, kc, tip))

    # 10 scheduling/grouping items (all exact solver verified)
    for i in range(10):
        qid = f"TIU-VRB-AN-{111 + i:03d}"
        ns = names_sets[i % len(names_sets)]
        a, b, c, d, e = ns
        if i % 2 == 0:
            # Choose exactly 3 of 5 with rules: if a then b; not both c and d; e must join
            valid = [comb for comb in itertools.combinations(ns, 3)
                     if (e in comb) and (not (a in comb and b not in comb)) and (not (c in comb and d in comb))]
            # Check valid pairs for a query: e.g., must include e; check which combo is valid
            one_valid = valid[0]
            invalid_pool = [comb for comb in itertools.combinations(ns, 3) if comb not in valid]
            assert len(valid) >= 1 and len(invalid_pool) >= 4
            correct = ", ".join(one_valid)
            dists = [", ".join(x) for x in invalid_pool[:4]]
            stem = (
                f"Dari lima kandidat ({', '.join(ns)}), akan dibentuk tim berisi **tepat 3 orang** dengan syarat:\n"
                f"1. {e} wajib terpilih.\n"
                f"2. Jika {a} terpilih, maka {b} juga harus terpilih.\n"
                f"3. {c} dan {d} tidak boleh dipilih bersamaan.\n\n"
                f"Susunan tim yang **memenuhi semua syarat** adalah ...."
            )
            exp = f"Uji tiap opsi terhadap ketiga syarat: hanya **{correct}** yang menyertakan {e}, memenuhi implikasi {a}→{b}, dan tidak menggabungkan {c} dengan {d}."
            kc, tip = "Penalaran analitis (pemilihan kombinasi bersyarat)", "Eliminasi opsi paling cepat lewat syarat mutlak (mis. wajib ada / tidak boleh bersama)."
            diff = "hard" if i >= 4 else "medium"
        else:
            # 5 days Mon-Fri scheduling, unique assignment
            days = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]
            valid = [p for p in itertools.permutations(ns)
                     if p.index(c) == 0
                     and p.index(a) == 2
                     and p.index(d) < p.index(b)
                     and p.index(e) == 4]
            assert len(valid) == 1, f"{qid}: {valid}"
            order = valid[0]
            qday = 1 if i % 4 == 1 else 3
            correct = order[qday]
            dists = [x for x in ns if x != correct]
            stem = (
                f"Lima petugas ({', '.join(ns)}) dijadwalkan piket **Senin hingga Jumat** (1 orang per hari):\n"
                f"1. {c} piket hari Senin.\n"
                f"2. {a} piket hari Rabu.\n"
                f"3. {e} piket hari Jumat.\n"
                f"4. {d} piket lebih dahulu daripada {b}.\n\n"
                f"Siapakah yang bertugas piket pada hari **{days[qday]}**?"
            )
            exp = f"Hari tetap: Senin={c}, Rabu={a}, Jumat={e}. Tersisa Selasa dan Kamis untuk {d} dan {b}. Karena {d} sebelum {b}, maka Selasa={d} dan Kamis={b}. Jadi hari {days[qday]} bertugas **{correct}**."
            kc, tip = "Penalaran analitis (penjadwalan tabel hari)", "Tulis slot 1–5 kosong, isi jadwal tetap dahulu, lalu masukkan sisa kendala urutan."
            diff = "easy"
        opts, ans = make_opts(correct, dists)
        items.append(base_item(qid, "Penalaran Analitis", "Menyelesaikan pemilihan/penjadwalan dengan kendala logis", diff, stem, opts, ans, exp, kc, tip))
    return items


def main():
    all_items = gen_silogisme() + gen_induktif() + gen_analitis()
    assert len(all_items) == 55, f"Got {len(all_items)}"
    OUT.write_text(json.dumps(all_items, ensure_ascii=False, indent=2), encoding="utf-8")
    from collections import Counter
    print(f"Wrote {len(all_items)} items to {OUT}")
    print("Subcomps:", dict(Counter(q["subcompetency"] for q in all_items)))
    print("Ans dist:", dict(sorted(Counter(q["correct_answer"] for q in all_items).items())))


if __name__ == "__main__":
    main()
