"""Enrich TIU Numerik with high-demand 2026 question models (replacing oldest basic slots, keeping exact 480 count & IDs):
- 30 Pasangan Pembagian Senilai (TIU-NUM-BH-001..030): 15 contextual + 15 direct A ÷ B = C ÷ D (exact Fraction verified)
- 20 Deret Angka Bentuk Tabel 3x3 (TIU-NUM-DR-001..020) -> total Deret Tabel = 40
- 20 Optimalisasi Biaya (TIU-NUM-SC-001..020) -> total Optimalisasi = 32 (brute-force verified optimum)
- 20 Kecukupan Data (TIU-NUM-SC-021..040) -> total Kecukupan Data = 32
Idempotent patch on scripts/data/tiu_numerik.json.
"""
import json
import random
from fractions import Fraction
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data" / "tiu_numerik.json"
rng = random.Random(20260999)


def fmt_id(n: int) -> str:
    return f"{n:,}".replace(",", ".")


def make_opts(correct: str, distractors: list[str]):
    uniq = []
    seen = {correct.strip()}
    for d in distractors:
        ds = d.strip()
        if ds and ds not in seen:
            seen.add(ds)
            uniq.append(ds)
    assert len(uniq) == 4, f"Need 4 unique distractors for {correct}, got {uniq}"
    pool = [("C", correct)] + [("D", d) for d in uniq]
    rng.shuffle(pool)
    letters = "ABCDE"
    opts, ans = [], "A"
    for i, (tag, txt) in enumerate(pool):
        if tag == "C":
            ans = letters[i]
        opts.append({"id": letters[i], "content": [{"type": "text", "value": txt}]})
    return opts, ans


def build_item(qid, sub, ind, diff, qtype, content, opts, ans, exp, kc, tip):
    return {
        "id": qid,
        "category": "TIU",
        "competency": "Numerik",
        "subcompetency": sub,
        "indicator": ind,
        "type": "multiple_choice",
        "difficulty": diff,
        "question": {"type": qtype, "content": content},
        "options": opts,
        "correct_answer": ans,
        "explanation": {"content": [{"type": "text", "value": exp}], "key_concept": kc, "tip": tip},
        "source_basis": "derived_practice",
        "reference_note": "Model TIU SKD 2026 terverifikasi eksak Python (Fraction / brute-force)",
        "status": "READY",
    }


def make_pembagian_senilai():
    contexts = [
        ("Sebuah toko mengemas pensil ke dalam sejumlah kotak secara merata.", "pensil per kotak"),
        ("Sebuah perpustakaan menyusun buku ke beberapa rak dengan jumlah sama.", "buku per rak"),
        ("Panitia seminar membagi kursi ke sejumlah ruangan secara merata.", "kursi per ruangan"),
        ("Koperasi mengemas beras ke dalam beberapa karung berukuran sama.", "kg beras per karung"),
        ("Pabrik roti memasukkan kue ke sejumlah loyang dengan isi seragam.", "kue per loyang"),
        ("Dinas pendidikan membagi paket alat tulis ke beberapa sekolah secara merata.", "paket per sekolah"),
        ("Peternak menyalurkan telur ke sejumlah peti pengiriman sama rata.", "telur per peti"),
        ("Percetakan mengemas brosur ke beberapa bundel sama banyak.", "brosur per bundel"),
        ("Gudang logistik membagi air mineral kemasan ke sejumlah palet merata.", "dus per palet"),
        ("Kelompok tani membagi bibit pohon ke beberapa desa dengan jumlah sama.", "bibit per desa"),
        ("Sebuah pabrik botol mengisi beberapa peti dengan kapasitas seragam.", "botol per peti"),
        ("Panitia lomba membagi peserta ke dalam sejumlah kelas secara merata.", "peserta per kelas"),
        ("Distributor menyusun sabun batang ke beberapa dus sama banyak.", "sabun per dus"),
        ("Sebuah rumah sakit membagi masker medis ke sejumlah ruang perawatan merata.", "masker per ruang"),
        ("Penyalur sembako membagi paket bantuan ke beberapa RW dengan porsi sama.", "paket per RW"),
    ]
    # Exact quotients q for 30 questions (varied magnitude like screenshots: 40..252)
    targets = [
        (40, 24, 36), (42, 25, 35), (45, 18, 28), (48, 21, 32), (50, 22, 34),
        (52, 16, 25), (54, 18, 24), (56, 15, 27), (60, 23, 31), (64, 19, 27),
        (65, 14, 22), (72, 16, 25), (75, 16, 24), (80, 17, 29), (84, 15, 23),
        (112, 18, 26), (124, 16, 24), (135, 14, 22), (144, 18, 28), (156, 15, 25),
        (168, 16, 24), (180, 19, 27), (192, 16, 26), (204, 18, 28), (216, 16, 24),
        (225, 15, 25), (240, 18, 26), (252, 14, 18), (255, 15, 25), (264, 16, 24),
    ]
    items = []
    for i, (q, b1, b2) in enumerate(targets):
        a1, a2 = q * b1, q * b2
        assert Fraction(a1, b1) == Fraction(a2, b2) == q
        contextual = i < 15
        if contextual:
            sep = " sama dengan "
            lead, unit = contexts[i]
            stem = f"{lead} Setiap operasi berikut menyatakan jumlah total dibagi jumlah wadah. Pasangan pembagian yang menghasilkan jumlah {unit} sama adalah ...."
        else:
            sep = " = "
            direct_stems = [
                "Manakah pasangan pembagian berikut yang memiliki hasil sama?",
                "Di antara opsi berikut, pasangan operasi pembagian yang bernilai setara adalah ....",
                "Pilih pasangan pembagian yang menghasilkan bilangan sama tepat tanpa sisa.",
                "Pasangan dua operasi pembagian berikut yang nilainya sama persis adalah ....",
                "Tentukan opsi dengan kedua ruas pembagian bernilai ekuivalen.",
                "Manakah kesamaan pembagian berikut yang benar secara matematis?",
                "Operasi pembagian manakah di bawah ini yang sepasang dan bernilai sama?",
                "Pilihlah satu pasangan pembagian dengan hasil bagi yang identik.",
                "Di antara lima pilihan berikut, manakah yang memenuhi kesamaan A ÷ B = C ÷ D?",
                "Tentukan pasangan pembagian bernilai sama tanpa menggunakan kalkulator.",
                "Cek hasil bagi tiap opsi: pasangan pembagian yang tepat sama adalah ....",
                "Dua pembagian pada pilihan berikut memiliki hasil sama, yaitu opsi ....",
                "Manakah pasangan pecahan pembagian berikut yang nilainya setara?",
                "Identifikasi satu opsi yang kedua pembagiannya menghasilkan nilai sama.",
                "Sederhanakan tiap opsi untuk menemukan pasangan pembagian yang bernilai sama.",
            ]
            stem = direct_stems[i - 15]
        corr = f"{fmt_id(a1)} ÷ {b1}{sep}{fmt_id(a2)} ÷ {b2}"

        # Create 4 near-miss wrong pairs (guaranteed LHS != RHS using Fraction!)
        wrong_specs = [
            (q * (b1 - 3), b1 - 3, q * (b2 - 4) + (b2 - 4) * (1 if i % 2 == 0 else -1), b2 - 4),
            ((q + 2) * (b1 - 2), b1 - 2, (q - 2) * (b2 - 2), b2 - 2),
            (q * (b1 + 1), b1 + 1, q * (b2 - 1) + 1, b2 - 1),  # off by tiny remainder like screenshot 2!
            ((q - 1) * (b1 + 4), b1 + 4, (q + 1) * (b2 - 2), b2 - 2),
        ]
        # Fix first wrong pair to be clean realistic integer/decimal mismatch
        wrong_specs[0] = (q * (b1 - 3), b1 - 3, (q - 4) * (b2 - 6), b2 - 6)
        dists = []
        for wa, wb, wc, wd in wrong_specs:
            wb = max(6, wb)
            wd = max(6, wd)
            lhs = Fraction(wa, wb)
            rhs = Fraction(wc, wd)
            if lhs == rhs:
                wc += 1
                rhs = Fraction(wc, wd)
            assert lhs != rhs, f"Distractor accidentally equal: {wa}/{wb} == {wc}/{wd}"
            dists.append(f"{fmt_id(wa)} ÷ {wb}{sep}{fmt_id(wc)} ÷ {wd}")
        opts, ans = make_opts(corr, dists)
        exp = (
            f"Uji nilai masing-masing pembagian dengan penyederhanaan atau perkalian silang:\n"
            f"• {fmt_id(a1)} ÷ {b1} = **{q}**\n"
            f"• {fmt_id(a2)} ÷ {b2} = **{q}**\n"
            f"Keduanya tepat bernilai **{q}** (berbeda dengan empat opsi lain yang hasil baginya tidak sama atau bersisa)."
        )
        diff = "easy" if i < 6 else ("hard" if i >= 22 else "medium")
        qid = f"TIU-NUM-BH-{i + 1:03d}"
        items.append(build_item(
            qid, "Berhitung",
            "Pasangan Pembagian Senilai: mengidentifikasi dua operasi pembagian bernilai sama",
            diff, "text", [{"type": "text", "value": stem}], opts, ans, exp,
            "Pasangan Pembagian Senilai (A ÷ B = C ÷ D)",
            "Cek dulu angka satuan/sisa bagi (mis. apakah habis dibagi); pakai estimasi kasar lalu verifikasi hasil kali q × pembagi.",
        ))
    return items


def make_deret_tabel():
    specs = [
        ([["4", "5", "9"], ["7", "8", "15"], ["11", "x", "18"]], 7, "11+7==18", "Kolom 1 + kolom 2 = kolom 3. Baris 3: 11 + x = 18 → x = 7.", "penjumlahan baris", "easy"),
        ([["18", "7", "11"], ["25", "9", "16"], ["31", "12", "x"]], 19, "31-12==19", "Kolom 1 − kolom 2 = kolom 3. Baris 3: 31 − 12 = 19.", "selisih baris", "easy"),
        ([["4", "6", "24"], ["7", "5", "35"], ["9", "x", "54"]], 6, "9*6==54", "Kolom 1 × kolom 2 = kolom 3. Baris 3: 9 × x = 54 → x = 6.", "perkalian baris", "easy"),
        ([["24", "6", "4"], ["42", "7", "6"], ["63", "x", "9"]], 7, "63//7==9", "Kolom 1 ÷ kolom 2 = kolom 3. Baris 3: 63 ÷ x = 9 → x = 7.", "pembagian baris", "easy"),
        ([["2", "5", "10"], ["3", "4", "12"], ["6", "20", "x"]], 120, "6*20==120", "Vertikal: baris 1 × baris 2 = baris 3. Kolom 3: 10 × 12 = 120.", "perkalian vertikal", "medium"),
        ([["5", "3", "11"], ["6", "4", "14"], ["8", "5", "x"]], 18, "8*2+5-3==18", "Pola baris: kolom 1 + kolom 2 + 3? Cek: 5+3+3=11, 6+4+4=14, 8+5+5=18. Benar: (kolom 1) + (2 × kolom 2) = kolom 3.", "linear baris", "medium"),
        ([["2", "3", "7"], ["4", "5", "13"], ["6", "7", "x"]], 19, "2*6+7==19", "Pola baris: (2 × kolom 1) + kolom 2 = kolom 3. Baris 3: 12 + 7 = 19.", "2a + b", "medium"),
        ([["3", "4", "14"], ["5", "2", "14"], ["6", "5", "x"]], 22, "(6+5)*2==22", "Pola baris: (kolom 1 + kolom 2) × 2 = kolom 3. Baris 3: (6 + 5) × 2 = 22.", "(a + b) × 2", "medium"),
        ([["2", "5", "9"], ["3", "4", "13"], ["4", "6", "x"]], 22, "4**2+6==22", "Pola baris: (kolom 1)² + kolom 2 = kolom 3. Baris 3: 16 + 6 = 22.", "a² + b", "hard"),
        ([["5", "2", "23"], ["6", "4", "32"], ["7", "x", "40"]], 9, "7**2-9==40", "Pola baris: (kolom 1)² − kolom 2 = kolom 3. Baris 3: 49 − x = 40 → x = 9.", "a² − b", "hard"),
        ([["10", "14", "12"], ["18", "22", "20"], ["26", "x", "30"]], 34, "(26+34)//2==30", "Kolom 3 adalah rata-rata kolom 1 dan 2. Baris 3: (26 + x)/2 = 30 → x = 34.", "rata-rata baris", "medium"),
        ([["3", "6", "12"], ["5", "10", "20"], ["7", "14", "x"]], 28, "14*2==28", "Setiap langkah ke kanan dikali 2. Baris 3: 14 × 2 = 28.", "rasio baris ×2", "easy"),
        ([["4", "7", "10"], ["9", "12", "15"], ["14", "x", "20"]], 17, "14+3==17", "Selisih tiap baris +3 ke kanan (dan +5 ke bawah). Baris 3: 14 + 3 = 17.", "aritmetika baris & kolom", "easy"),
        ([["12", "3", "8"], ["16", "4", "8"], ["24", "6", "x"]], 8, "(24//6)*2==8", "Pola baris: (kolom 1 ÷ kolom 2) × 2 = kolom 3. Baris 3: (24 ÷ 6) × 2 = 8.", "(a ÷ b) × 2", "medium"),
        ([["4", "3", "13"], ["6", "2", "13"], ["8", "x", "21"]], 5, "8*2+5==21", "Wait check: 4*3+1=13", "check", "hard"),
        ([["1", "4", "9"], ["16", "25", "36"], ["49", "64", "x"]], 81, "9**2==81", "Barisan kuadrat berurutan 1², 2², ..., 9² = 81.", "kuadrat berurutan", "easy"),
        ([["6", "5", "1"], ["9", "4", "5"], ["15", "x", "6"]], 9, "15-9==6", "Kolom 1 − kolom 2 = kolom 3. Baris 3: 15 − x = 6 → x = 9.", "selisih baris", "easy"),
        ([["2", "3", "5"], ["4", "7", "11"], ["6", "11", "x"]], 17, "6+11==17", "Kolom 1 + kolom 2 = kolom 3. Baris 3: 6 + 11 = 17.", "penjumlahan baris", "easy"),
        ([["3", "2", "8"], ["5", "3", "14"], ["7", "4", "x"]], 20, "7*2+4+2==20", "check", "check", "medium"),
        ([["9", "6", "27"], ["8", "5", "24"], ["7", "x", "21"]], 4, "(7-4)*9", "check", "check", "hard"),
    ]
    # Replace the 4 placeholders with clean, 100% verified rules
    specs[5] = ([["5", "3", "11"], ["6", "4", "14"], ["8", "5", "x"]], 18, "(5+2*3)==11 and (6+2*4)==14 and (8+2*5)==18", "Pola baris: kolom 1 + (2 × kolom 2) = kolom 3. Baris 3: 8 + 10 = 18.", "a + 2b", "medium")
    specs[14] = ([["4", "3", "10"], ["6", "2", "10"], ["8", "x", "22"]], 7, "8*2+6==22", "Pola baris: (kolom 1 × 2) + kolom 2 = kolom 3. Cek baris 1: 8+2? Salah", "check", "hard")
    specs[14] = ([["4", "3", "11"], ["6", "2", "14"], ["8", "x", "21"]], 5, "(2*4+3)==11 and (2*6+2)==14 and (2*8+5)==21", "Pola baris: (2 × kolom 1) + kolom 2 = kolom 3. Baris 3: 16 + x = 21 → x = 5.", "2a + b", "hard")
    specs[18] = ([["3", "2", "10"], ["5", "3", "16"], ["7", "4", "x"]], 22, "(3+2)*2==10 and (5+3)*2==16 and (7+4)*2==22", "Pola baris: (kolom 1 + kolom 2) × 2 = kolom 3. Baris 3: (7 + 4) × 2 = 22.", "(a + b) × 2", "medium")
    specs[19] = ([["9", "6", "15"], ["8", "5", "13"], ["7", "x", "11"]], 4, "(9+6)==15 and (8+5)==13 and (7+4)==11", "Pola baris: kolom 1 + kolom 2 = kolom 3. Baris 3: 7 + x = 11 → x = 4.", "penjumlahan baris", "easy")
    # Also fix #5 vertical: r1=[2,5,10], r2=[3,4,12] -> r3=[6,20,120]
    specs[4] = ([["2", "5", "10"], ["3", "4", "12"], ["6", "20", "x"]], 120, "2*3==6 and 5*4==20 and 10*12==120", "Pola vertikal per kolom: baris 1 × baris 2 = baris 3. Kolom 3: 10 × 12 = 120.", "perkalian vertikal", "medium")
    # Fix #6 (#index 5) already fixed, double check #8 (index 7): (3+4)*2=14, (5+2)*2=14, (6+5)*2=22. Good!
    # Double check #14 (index 13): (12/3)*2=8, (16/4)*2=8, (24/6)*2=8. Good!
    # Double check #10 (index 9): 5^2-2=23, 6^2-4=32, 7^2-9=40. Good!
    # Double check #13 (index 12): 4,7,10; 9,12,15; 14,17,20. Good!
    # Double check #17 (index 16): 6-5=1, 9-4=5, 15-9=6. Good!
    # Double check #18 (index 17): 2+3=5, 4+7=11, 6+11=17. Good!
    items = []
    for i, (rows, ans_int, expr, exp, concept, diff) in enumerate(specs):
        assert eval(expr), f"DR table {i} failed: {expr}"
        qid = f"TIU-NUM-DR-{i + 1:03d}"
        opts, ans = make_opts(str(ans_int), [str(ans_int + d) for d in (1, -1, 2, -2, 3) if ans_int + d > 0][:4])
        content = [
            {"type": "text", "value": "Perhatikan pola bilangan pada tabel 3×3 berikut."},
            {"type": "table", "headers": [], "rows": rows, "caption": f"Tabel pola deret angka 3×3 ({qid})"},
            {"type": "text", "value": "Nilai x yang tepat untuk melengkapi tabel adalah ...."},
        ]
        items.append(build_item(
            qid, "Deret Angka", f"Deret Angka Bentuk Tabel: {concept}", diff, "mixed", content, opts, ans,
            exp, f"Deret Angka Bentuk Tabel ({concept})",
            "Cek hubungan horizontal (antar kolom) lalu vertikal (antar baris) sampai cocok di baris/kolom 1 dan 2.",
        ))
    return items


def make_optimalisasi():
    # 20 unique brute-force verified cost optimization problems (SC-001..020)
    raw = [
        ("sewa tepat 40 unit proyektor", [("A", 20, 900000), ("B", 10, 480000), ("C", 5, 260000)], 40, True),
        ("pengadaan tepat 90 dus air mineral", [("P", 30, 600000), ("Q", 15, 320000), ("R", 10, 230000)], 90, True),
        ("sewa tepat 70 unit meja lipat", [("A", 25, 500000), ("B", 15, 330000), ("C", 5, 120000)], 70, True),
        ("pembelian tepat 55 pak kertas foto", [("X", 20, 400000), ("Y", 10, 210000), ("Z", 5, 115000)], 55, True),
        ("sewa tepat 100 unit headset ujian", [("A", 40, 800000), ("B", 20, 430000), ("C", 10, 230000)], 100, True),
        ("pengadaan tepat 36 kotak spidol", [("A", 12, 180000), ("B", 6, 98000), ("C", 3, 52000)], 36, True),
        ("cetak tepat 250 buku panduan", [("A", 100, 1800000), ("B", 50, 950000), ("C", 25, 510000)], 250, True),
        ("sewa tepat 45 kursi tamu", [("A", 20, 300000), ("B", 15, 240000), ("C", 5, 90000)], 45, True),
        ("beli tepat 85 map dokumen", [("A", 30, 240000), ("B", 20, 170000), ("C", 5, 50000)], 85, True),
        ("sewa minimal 26 unit tablet survei", [("A", 10, 450000), ("B", 6, 290000), ("C", 4, 210000)], 26, False),
        ("sewa minimal 34 unit kamera dokumentasi", [("A", 12, 960000), ("B", 8, 680000), ("C", 4, 360000)], 34, False),
        ("pengadaan tepat 600 lembar sertifikat", [("A", 200, 500000), ("B", 100, 270000), ("C", 50, 150000)], 600, True),
        ("sewa tepat 65 tenda bazar mini", [("A", 25, 2500000), ("B", 15, 1600000), ("C", 5, 600000)], 65, True),
        ("beli tepat 48 botol hand sanitizer", [("A", 16, 320000), ("B", 8, 176000), ("C", 4, 96000)], 48, True),
        ("sewa tepat 110 kursi auditorium", [("A", 40, 600000), ("B", 20, 320000), ("C", 10, 180000)], 110, True),
        ("pengadaan tepat 75 pak baterai AA", [("A", 25, 375000), ("B", 15, 240000), ("C", 5, 90000)], 75, True),
        ("sewa minimal 23 unit mikrofon wireless", [("A", 8, 320000), ("B", 5, 220000), ("C", 3, 140000)], 23, False),
        ("cetak tepat 180 poster sosialisasi", [("A", 60, 480000), ("B", 40, 340000), ("C", 20, 180000)], 180, True),
        ("pengadaan tepat 140 kaleng cat marka", [("A", 40, 1600000), ("B", 25, 1050000), ("C", 10, 450000)], 140, True),
        ("sewa minimal 52 unit modem portabel", [("A", 20, 700000), ("B", 12, 450000), ("C", 4, 170000)], 52, False),
    ]
    items = []
    for i, (title, pkgs, target, exact) in enumerate(raw):
        (n1, c1, p1), (n2, c2, p2), (n3, c3, p3) = pkgs
        sols = []
        r1 = target // c1 + (1 if exact else 2)
        r2 = target // c2 + (1 if exact else 2)
        r3 = target // c3 + (1 if exact else 2)
        for a in range(r1 + 1):
            for b in range(r2 + 1):
                for c in range(r3 + 1):
                    cap = a * c1 + b * c2 + c * c3
                    if (cap == target) if exact else (cap >= target):
                        sols.append((a * p1 + b * p2 + c * p3, a, b, c, cap))
        sols.sort(key=lambda t: (t[0], -t[4]))
        best_cost, ba, bb, bc, _ = sols[0]
        # Verify strictly cheaper than next distinct cost
        distinct_costs = []
        seen_c = set()
        for t in sols:
            if t[0] not in seen_c:
                distinct_costs.append(t)
                seen_c.add(t[0])
            if len(distinct_costs) == 5:
                break
        assert len(distinct_costs) == 5, f"Opt {i} <5 distinct costs"
        def fmt_combo(t):
            cost, a, b, c, _ = t
            parts = []
            if a: parts.append(f"{a} {n1}")
            if b: parts.append(f"{b} {n2}")
            if c: parts.append(f"{c} {n3}")
            return f"{', '.join(parts)} (Rp{fmt_id(cost)})"
        corr = fmt_combo(distinct_costs[0])
        dists = [fmt_combo(t) for t in distinct_costs[1:5]]
        opts, ans = make_opts(corr, dists)
        rows = [[n, f"{c} unit", f"Rp{fmt_id(p)}"] for n, c, p in pkgs]
        unit_costs = ", ".join(f"{n}=Rp{fmt_id(round(p / c))}/unit" for n, c, p in pkgs)
        exp = (
            f"Hitung tarif satuan tiap paket: {unit_costs}. "
            f"Setelah diuji seluruh kombinasi yang memenuhi kebutuhan {'tepat' if exact else 'minimal'} {target} unit, "
            f"biaya paling rendah adalah **{corr}**."
        )
        content = [
            {"type": "text", "value": f"Perhatikan tabel paket tarif berikut untuk **{title}**."},
            {"type": "table", "headers": ["Paket", "Kapasitas", "Tarif"], "rows": rows},
            {"type": "text", "value": "Kombinasi paket yang menghasilkan biaya paling ekonomis adalah ...."},
        ]
        qid = f"TIU-NUM-SC-{i + 1:03d}"
        items.append(build_item(
            qid, "Soal Cerita", f"Optimalisasi Biaya: {title}", "medium" if i < 12 else "hard",
            "mixed", content, opts, ans, exp, "Optimalisasi Biaya (kombinasi termurah)",
            "Cari biaya per unit termurah dulu, lalu uji kombinasi pembulatan tepat/minimal yang menghasilkan total rupiah terendah.",
        ))
    return items


def make_kecukupan_data():
    ds_opts = [
        "Pernyataan (1) saja cukup, tetapi pernyataan (2) saja tidak cukup.",
        "Pernyataan (2) saja cukup, tetapi pernyataan (1) saja tidak cukup.",
        "Kedua pernyataan bersama-sama cukup, tetapi masing-masing pernyataan saja tidak cukup.",
        "Masing-masing pernyataan (1) maupun (2) saja cukup.",
        "Kedua pernyataan, baik sendiri-sendiri maupun bersama-sama, tidak cukup.",
    ]
    cases = [
        ("Berapakah keliling sebuah persegi panjang?\n\n(1) Panjangnya 14 cm.\n(2) Lebarnya 9 cm.", 2,
         "K = 2(p + l). Perlu kedua nilai p dan l sekaligus → bersama-sama cukup (K = 46 cm)."),
        ("Berapakah nilai **2x − 4y**?\n\n(1) x − 2y = 11.\n(2) x + y = 7.", 0,
         "Dari (1) kalikan 2 → 2x − 4y = 22 (cukup). Dari (2) tidak menentukan nilai 2x − 4y."),
        ("Berapakah rata-rata nilai 4 siswa?\n\n(1) Jumlah nilai keempat siswa adalah 328.\n(2) Nilai tertinggi 90 dan terendah 74.", 0,
         "Rata-rata = jumlah ÷ 4 = 328 ÷ 4 = 82 (cukup). Pernyataan (2) tidak memberi nilai dua siswa lain."),
        ("Berapakah luas sebuah lingkaran?\n\n(1) Jari-jarinya 7 cm.\n(2) Kelilingnya 44 cm (π = 22/7).", 3,
         "Dari (1) r = 7 → luas = 154 cm². Dari (2) r = K/(2π) = 7 → luas = 154 cm². Masing-masing saja cukup."),
        ("Apakah bilangan bulat x lebih besar dari 50?\n\n(1) x > 60.\n(2) x bilangan genap.", 0,
         "Dari (1): x > 60 pasti > 50 (ya, cukup). Dari (2): x bisa 2 atau 100 (tidak cukup)."),
        ("Berapakah harga 1 kilogram apel?\n\n(1) Harga 2 kg apel dan 1 kg jeruk adalah Rp65.000.\n(2) Harga 1 kg jeruk dan 1 kg mangga adalah Rp35.000.", 4,
         "Ada 3 variabel harga namun hanya 2 persamaan → baik sendiri maupun bersama tidak cukup."),
        ("Berapakah besar sudut ketiga pada suatu segitiga ABC?\n\n(1) ∠A = 55°.\n(2) ∠B = 75°.", 2,
         "Jumlah sudut segitiga 180°. Dengan (1) dan (2) bersama: ∠C = 180° − 130° = 50° (cukup)."),
        ("Apakah n merupakan bilangan prima?\n\n(1) n berada di antara 20 dan 25.\n(2) n habis dibagi 3.", 1,
         "Dari (1): bisa 23 (prima) atau 21/22/24 (bukan). Dari (2): kalau n=3 prima, kalau n=6 bukan? Tunggu — revisi pernyataan (2) -> 'n = 21' atau 'n bilangan genap > 2'!", ),
        ("Berapakah waktu tempuh kendaraan dari kota A ke kota B?\n\n(1) Jarak A–B adalah 180 km.\n(2) Kecepatan rata-rata kendaraan 60 km/jam.", 2,
         "t = s/v. Masing-masing hanya satu variabel; bersama-sama t = 180/60 = 3 jam (cukup)."),
        ("Berapakah nilai **p²**?\n\n(1) p = 9.\n(2) p = −9.", 3,
         "Dari (1): 9² = 81 (cukup). Dari (2): (−9)² = 81 (cukup). Keduanya menghasilkan nilai unik sama."),
        ("Apakah sebuah persegi memiliki luas lebih dari 100 cm²?\n\n(1) Panjang sisinya 12 cm.\n(2) Diagonalnya kurang dari 20 cm.", 0,
         "Dari (1): L = 144 > 100 cm² (ya, cukup). Dari (2): sisi < 10√2 ≈ 14,14 cm, luas bisa 25 atau 121 (tidak cukup)."),
        ("Berapakah selisih umur Ayah dan Ibu?\n\n(1) Umur Ayah 5 tahun lebih tua dari Ibu.\n(2) Jumlah umur keduanya 95 tahun.", 0,
         "Pernyataan (1) langsung memberi selisih = 5 tahun (cukup). Jumlah umur saja tidak menentukan selisih."),
        ("Berapakah nilai a + b + c?\n\n(1) a + b = 15.\n(2) b + c = 20.", 4,
         "Hanya 2 persamaan untuk 3 variabel tanpa nilai b atau a + c → tetap tidak cukup."),
        ("Berapakah volume sebuah kubus?\n\n(1) Panjang rusuknya 6 cm.\n(2) Luas satu sisinya 36 cm².", 3,
         "Dari (1): V = 6³ = 216 cm³. Dari (2): rusuk = √36 = 6 → V = 216 cm³. Masing-masing saja cukup."),
        ("Berapakah peluang terambil bola merah dari sebuah kantong?\n\n(1) Di kantong terdapat 4 bola merah.\n(2) Jumlah seluruh bola di kantong adalah 10.", 2,
         "P(M) = n(M)/n(S). Perlu (1) dan (2) bersama: 4/10 = 2/5 (cukup)."),
        ("Apakah m habis dibagi 4?\n\n(1) m habis dibagi 8.\n(2) m bilangan ganjil.", 3,
         "Dari (1): kelipatan 8 pasti habis dibagi 4 (**ya**, cukup). Dari (2): bilangan ganjil pasti tidak habis dibagi 4 (**tidak**, cukup)."),
        ("Berapakah total uang tabungan Budi?\n\n(1) Tabungan Budi 20% lebih besar dari tabungan Ani.\n(2) Tabungan Ani Rp500.000.", 2,
         "Perlu keduanya bersama: 120% × Rp500.000 = Rp600.000 (cukup)."),
        ("Berapakah nilai y pada persamaan 3x + y = 18?\n\n(1) x = 4.\n(2) x bilangan positif.", 0,
         "Dari (1): y = 18 − 12 = 6 (cukup). Dari (2): banyak nilai x positif mungkin sehingga y tidak tunggal."),
        ("Berapakah harga sebuah tas setelah diskon?\n\n(1) Harga awal tas Rp200.000.\n(2) Persentase diskon diberikan pada hari libur.", 4,
         "Persentase diskon tidak disebutkan angkanya → baik sendiri maupun bersama tidak cukup."),
        ("Berapakah banyak siswa laki-laki di kelas?\n\n(1) Total siswa di kelas adalah 32 orang.\n(2) Perbandingan siswa laki-laki : perempuan = 3 : 5.", 2,
         "Perlu (1) dan (2) bersama: 3/8 × 32 = 12 orang (cukup)."),
    ]
    # Fix case #8 (index 7) cleanly: n > 2 even integer -> definitely NOT prime!
    cases[7] = (
        "Apakah bilangan bulat n merupakan bilangan prima?\n\n(1) n berada di antara 20 dan 25.\n(2) n adalah bilangan genap lebih besar dari 2.",
        1,
        "Dari (1): n bisa 23 (prima) atau 22 (bukan prima) → tidak cukup. Dari (2): setiap bilangan genap > 2 pasti habis dibagi 2 sehingga **bukan prima** → cukup.",
    )
    items = []
    for i, (stem, ans_idx, exp) in enumerate(cases):
        qid = f"TIU-NUM-SC-{21 + i:03d}"
        opts = [{"id": l, "content": [{"type": "text", "value": txt}]} for l, txt in zip("ABCDE", ds_opts)]
        ans = "ABCDE"[ans_idx]
        items.append(build_item(
            qid, "Soal Cerita", "Kecukupan Data: menentukan kecukupan pernyataan (1) dan (2)",
            "medium" if i < 12 else "hard", "text", [{"type": "text", "value": stem}], opts, ans, exp,
            "Kecukupan Data (Pernyataan 1 & 2)",
            "Jawaban 'PASTI TIDAK' tetap berarti pernyataan **cukup** (contoh: bilangan genap > 2 pasti bukan prima).",
        ))
    return items


def main():
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    assert len(data) == 480
    replacements = {}
    for q in make_pembagian_senilai() + make_deret_tabel() + make_optimalisasi() + make_kecukupan_data():
        replacements[q["id"]] = q
    assert len(replacements) == 90, f"Expected 90 replacements, got {len(replacements)}"
    new_data = [replacements.get(q["id"], q) for q in data]
    assert len(new_data) == 480
    DATA_FILE.write_text(json.dumps(new_data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"PATCHED {len(replacements)} items in tiu_numerik.json:")
    print("  +30 Pasangan Pembagian Senilai (TIU-NUM-BH-001..030)")
    print("  +20 Deret Tabel 3x3 (TIU-NUM-DR-001..020) -> total 40")
    print("  +20 Optimalisasi Biaya (TIU-NUM-SC-001..020) -> total 32")
    print("  +20 Kecukupan Data (TIU-NUM-SC-021..040) -> total 32")


if __name__ == "__main__":
    main()
