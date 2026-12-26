"""Generate 80 extra unique TIU Numerik questions for TRYOUT-26..TRYOUT-30:
- 20 Berhitung (TIU-NUM-BH-101..120) — exact Fraction arithmetic + estimation
- 20 Deret Angka (TIU-NUM-DR-101..120) — 10 Deret Tabel 3x3 + 10 Deret barisan
- 20 Perbandingan Kuantitatif (TIU-NUM-PK-101..120) — exact table P vs Q
- 20 Soal Cerita (TIU-NUM-SC-101..120) — 6 Optimalisasi Biaya + 6 Kecukupan Data + 8 Soal Cerita
"""
import json
import random
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "scripts" / "data" / "extra_5" / "tiu_numerik_extra.json"
OUT.parent.mkdir(parents=True, exist_ok=True)
rng = random.Random(20263002)


def fmt_id(val):
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return f"{val.numerator:,}".replace(",", ".")
        f = float(val)
        return f"{f:,.2f}".rstrip("0").rstrip(".").replace(",", "X").replace(".", ",").replace("X", ".")
    if isinstance(val, int):
        return f"{val:,}".replace(",", ".")
    return f"{val:,.2f}".rstrip("0").rstrip(".").replace(",", "X").replace(".", ",").replace("X", ".")


def make_opts(correct, distractors):
    uniq = []
    seen = {correct.strip()}
    for d in distractors:
        ds = d.strip()
        if ds and ds not in seen:
            seen.add(ds)
            uniq.append(ds)
    assert len(uniq) >= 4, f"Need 4 distractors for {correct}, got {uniq}"
    pool = [("C", correct)] + [("D", d) for d in uniq[:4]]
    rng.shuffle(pool)
    letters = "ABCDE"
    opts, ans = [], "A"
    for i, (tag, txt) in enumerate(pool):
        if tag == "C":
            ans = letters[i]
        opts.append({"id": letters[i], "content": [{"type": "text", "value": txt}]})
    return opts, ans


def base_item(qid, sub, ind, diff, qtype, content, opts, ans, exp, kc, tip):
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
        "reference_note": "Perhitungan eksak terverifikasi Python Fraction (TRYOUT-26..30)",
        "status": "READY",
    }


def gen_berhitung():
    items = []
    # 5 trick multiplication (x25, x125, x15, x99)
    specs = [
        ("72 × 25", Fraction(72) * 25, "72 × 25 = (72 ÷ 4) × 100 = 18 × 100 = 1.800.", "Trik ×25 (bagi 4 lalu ×100)", "Bagi 4 dulu baru tambah dua nol."),
        ("96 × 25", Fraction(96) * 25, "96 × 25 = (96 ÷ 4) × 100 = 24 × 100 = 2.400.", "Trik ×25 (bagi 4 lalu ×100)", "96 ÷ 4 = 24 → 2.400."),
        ("64 × 125", Fraction(64) * 125, "64 × 125 = (64 ÷ 8) × 1.000 = 8 × 1.000 = 8.000.", "Trik ×125 (bagi 8 lalu ×1.000)", "125 = 1.000/8."),
        ("56 × 125", Fraction(56) * 125, "56 × 125 = (56 ÷ 8) × 1.000 = 7 × 1.000 = 7.000.", "Trik ×125 (bagi 8 lalu ×1.000)", "56 ÷ 8 = 7 → 7.000."),
        ("34 × 99", Fraction(34) * 99, "34 × 99 = 34 × (100 − 1) = 3.400 − 34 = 3.366.", "Trik distributif ×99", "Kalikan 100 lalu kurangi bilangan aslinya."),
        # 5 fraction/decimal ops
        ("3/4 + 2/5 − 1/10", Fraction(3, 4) + Fraction(2, 5) - Fraction(1, 10), "Samakan penyebut ke 20: 15/20 + 8/20 − 2/20 = 21/20 = 1,05.", "Operasi pecahan campuran", "Ubah ke penyebut KPK (20) atau desimal."),
        ("5/8 × 4/5 + 1/2", Fraction(5, 8) * Fraction(4, 5) + Fraction(1, 2), "5/8 × 4/5 = 4/8 = 1/2. Maka 1/2 + 1/2 = 1.", "Sederhanakan silang pecahan", "Coret faktor sama (5 dan 4) sebelum mengalikan."),
        ("7/6 − 1/3 + 1/2", Fraction(7, 6) - Fraction(1, 3) + Fraction(1, 2), "Samakan penyebut 6: (7 − 2 + 3)/6 = 8/6 = 4/3.", "Penjumlahan/pengurangan pecahan", "Sederhanakan pecahan akhir."),
        ("0,75 ÷ 0,25 + 1,5 × 4", Fraction(75, 25) + Fraction(15, 10) * 4, "0,75 ÷ 0,25 = 3; 1,5 × 4 = 6. Total = 3 + 6 = 9.", "Prioritas operasi hitung (KABATAKU)", "Selesaikan pembagian & perkalian sebelum penjumlahan."),
        ("2,4 × 5 − 3,6 ÷ 0,6", Fraction(24, 10) * 5 - Fraction(36, 6), "2,4 × 5 = 12; 3,6 ÷ 0,6 = 6. Hasil = 12 − 6 = 6.", "Desimal dan prioritas operasi", "Geser koma pembagi dan terbagi bersama agar jadi bilangan bulat."),
        # 5 percentages & ratios
        ("37,5% dari 240", Fraction(3, 8) * 240, "37,5% = 3/8. Maka 3/8 × 240 = 3 × 30 = 90.", "Persentase istimewa (37,5% = 3/8)", "Hafalkan kelipatan 12,5% = 1/8."),
        ("62,5% dari 320", Fraction(5, 8) * 320, "62,5% = 5/8. Maka 5/8 × 320 = 5 × 40 = 200.", "Persentase istimewa (62,5% = 5/8)", "5/8 dari 320 dihitung seketika."),
        ("15% dari 480 ditambah 25% dari 120", Fraction(15, 100) * 480 + Fraction(25, 100) * 120, "15% × 480 = 72; 25% × 120 = 30. Jumlah = 102.", "Penjumlahan persentase", "15% = 10% + 5% (48 + 24 = 72)."),
        ("80% dari 350 dikurangi 12,5% dari 160", Fraction(80, 100) * 350 - Fraction(1, 8) * 160, "80% × 350 = 280; 1/8 × 160 = 20. Hasil = 260.", "Persentase istimewa", "Kurangkan langsung hasil tiap suku."),
        ("66⅔% dari 270", Fraction(2, 3) * 270, "66⅔% = 2/3. Maka 2/3 × 270 = 2 × 90 = 180.", "Persentase pecahan 2/3", "33⅓% = 1/3 dan 66⅔% = 2/3."),
        # 5 algebraic identities (difference of squares & squares)
        ("105² − 95²", Fraction(105**2 - 95**2), "a² − b² = (a + b)(a − b) = (105 + 95)(105 − 95) = 200 × 10 = 2.000.", "Identitas selisih kuadrat", "Selalu pakai (a+b)(a−b) untuk menghemat waktu."),
        ("64² − 36²", Fraction(64**2 - 36**2), "(64 + 36)(64 − 36) = 100 × 28 = 2.800.", "Identitas selisih kuadrat", "Pasangan 64 + 36 = 100 langsung memudahkan perkalian."),
        ("(45² − 44²) + 11", Fraction(45**2 - 44**2 + 11), "45² − 44² = (45 + 44)(1) = 89. Maka 89 + 11 = 100.", "Selisih kuadrat berurutan", "Untuk n² − (n−1)² cukup jumlahkan n + (n−1)."),
        ("3,01 × 398 (nilai terdekat)", Fraction(1200), "Bulatkan 3,01 ≈ 3 dan 398 ≈ 400. Estimasi ≈ 3 × 400 = 1.200 (nilai eksak 1.197,98, paling dekat ke 1.200).", "Estimasi perkalian cepat", "Bulatkan ke bilangan bulat mudah selama selisih opsi cukup lebar."),
        ("49,8% × 604 (nilai terdekat)", Fraction(300), "Bulatkan 49,8% ≈ 50% = 1/2 dan 604 ≈ 600. Estimasi ≈ 1/2 × 600 = 300 (nilai eksak 300,792, paling dekat ke 300).", "Estimasi persentase cepat", "Cari pecahan sederhana terdekat dari persen soal."),
    ]
    for i, (expr, ans_val, exp, kc, tip) in enumerate(specs):
        qid = f"TIU-NUM-BH-{101 + i:03d}"
        if ans_val == Fraction(4, 3):
            corr = "4/3"
            dists = ["3/4", "2/3", "5/6", "7/6"]
        else:
            corr = fmt_id(ans_val)
            if ans_val.denominator != 1:
                dists = [fmt_id(ans_val + Fraction(d, 20)) for d in (2, -2, 4, -4)]
            elif ans_val >= 1000:
                dists = [fmt_id(ans_val + d) for d in (100, -100, 200, -200, 150) if ans_val + d > 0]
            elif ans_val >= 100:
                dists = [fmt_id(ans_val + d) for d in (10, -10, 20, -20, 15) if ans_val + d > 0]
            else:
                dists = [fmt_id(ans_val + d) for d in (1, -1, 2, -2, 3, 4, 5) if ans_val + d > 0]
        opts, ans = make_opts(corr, dists)
        stem = f"Nilai dari **{expr}** adalah ...." if "terdekat" not in expr else f"Hasil pendekatan dari **{expr}** adalah ...."
        diff = "easy" if i < 7 else ("hard" if i >= 15 else "medium")
        items.append(base_item(qid, "Berhitung", "Menghitung cepat operasi bilangan, pecahan, persen, dan estimasi", diff, "text", [{"type": "text", "value": stem}], opts, ans, exp, kc, tip))
    return items


def gen_deret():
    items = []
    # 10 Deret Angka Bentuk Tabel (3x3)
    table_specs = [
        ([["5", "4", "9"], ["8", "7", "15"], ["12", "x", "19"]], 7, lambda: 5+4==9 and 8+7==15 and 12+7==19, "Kolom 1 + kolom 2 = kolom 3. Baris 3: 12 + x = 19 → x = 7.", "penjumlahan baris", "easy"),
        ([["14", "6", "8"], ["22", "9", "13"], ["30", "11", "x"]], 19, lambda: 14-6==8 and 22-9==13 and 30-11==19, "Kolom 1 − kolom 2 = kolom 3. Baris 3: 30 − 11 = 19.", "selisih baris", "easy"),
        ([["3", "7", "21"], ["5", "6", "30"], ["8", "x", "32"]], 4, lambda: 3*7==21 and 5*6==30 and 8*4==32, "Kolom 1 × kolom 2 = kolom 3. Baris 3: 8 × x = 32 → x = 4.", "perkalian baris", "easy"),
        ([["4", "8", "16"], ["6", "12", "24"], ["9", "x", "36"]], 18, lambda: 4*2==8 and 8*2==16 and 6*2==12 and 12*2==24 and 9*2==18 and 18*2==36, "Tiap baris dikali 2 ke kanan. Baris 3: 9 × 2 = 18 (18 × 2 = 36).", "rasio baris ×2", "easy"),
        ([["3", "5", "6"], ["4", "2", "3"], ["12", "10", "x"]], 18, lambda: 3*4==12 and 5*2==10 and 6*3==18, "Pola vertikal: baris 1 × baris 2 = baris 3. Kolom 3: 6 × 3 = 18.", "perkalian vertikal", "medium"),
        ([["2", "3", "4"], ["5", "4", "6"], ["9", "10", "x"]], 14, lambda: 2*2+5==9 and 2*3+4==10 and 2*4+6==14, "Pola vertikal: (2 × baris 1) + baris 2 = baris 3. Kolom 3: 2(4) + 6 = 14.", "kombinasi linear vertikal", "medium"),
        ([["3", "2", "11"], ["4", "3", "19"], ["5", "x", "29"]], 4, lambda: 3**2+2==11 and 4**2+3==19 and 5**2+4==29, "Pola baris: (kolom 1)² + kolom 2 = kolom 3. Baris 3: 25 + x = 29 → x = 4.", "kuadrat + kolom 2", "hard"),
        ([["12", "4", "16"], ["18", "6", "24"], ["21", "x", "28"]], 7, lambda: 12+(12//3)==16 and 18+(18//3)==24 and 21+(21//3)==28, "Kolom 1 + kolom 2 = kolom 3 (dan kolom 2 = kolom 1 ÷ 3). Baris 3: 21 + 7 = 28.", "penjumlahan proporsional", "medium"),
        ([["6", "2", "16"], ["7", "4", "22"], ["9", "3", "x"]], 24, lambda: (6+2)*2==16 and (7+4)*2==22 and (9+3)*2==24, "Pola baris: (kolom 1 + kolom 2) × 2 = kolom 3. Baris 3: (9 + 3) × 2 = 24.", "jumlah × 2", "medium"),
        ([["15", "5", "6"], ["24", "8", "6"], ["35", "7", "x"]], 10, lambda: (15//5)*2==6 and (24//8)*2==6 and (35//7)*2==10, "Pola baris: (kolom 1 ÷ kolom 2) × 2 = kolom 3. Baris 3: (35 ÷ 7) × 2 = 10.", "hasil bagi × 2", "hard"),
    ]
    for i, (rows, ans_int, check_fn, exp, concept, diff) in enumerate(table_specs):
        assert check_fn(), f"DR table {i} failed"
        qid = f"TIU-NUM-DR-{101 + i:03d}"
        opts, ans = make_opts(str(ans_int), [str(ans_int + d) for d in (1, -1, 2, -2, 3) if ans_int + d > 0])
        content = [
            {"type": "text", "value": "Perhatikan pola bilangan pada tabel 3×3 berikut."},
            {"type": "table", "headers": [], "rows": rows, "caption": f"Tabel pola deret angka 3×3 ({concept})"},
            {"type": "text", "value": "Nilai x yang tepat untuk melengkapi tabel adalah ...."},
        ]
        items.append(base_item(qid, "Deret Angka", f"Deret Angka Bentuk Tabel: {concept}", diff, "mixed", content, opts, ans, exp, f"Deret Angka Bentuk Tabel ({concept})", "Uji pola horizontal (baris) dulu; jika tidak cocok, uji pola vertikal (kolom)."))

    # 10 classic number series (distinct sequences)
    seq_specs = [
        ([4, 7, 12, 19, 28], 39, "Selisih naik +3, +5, +7, +9 → berikutnya +11: 28 + 11 = 39.", "Deret tingkat dua (bilangan ganjil)", "easy"),
        ([3, 6, 12, 24, 48], 96, "Setiap suku dikali 2: 48 × 2 = 96.", "Deret geometri rasio 2", "easy"),
        ([5, 10, 8, 16, 14, 28], 26, "Pola bergantian ×2 lalu −2: 28 − 2 = 26.", "Deret pola bergantian (×2, −2)", "medium"),
        ([2, 3, 5, 8, 13, 21], 34, "Fibonacci (jumlah dua suku sebelumnya): 13 + 21 = 34.", "Deret Fibonacci", "easy"),
        ([100, 95, 85, 70, 50], 25, "Selisih turun −5, −10, −15, −20 → berikutnya −25: 50 − 25 = 25.", "Deret pengurangan bertingkat", "medium"),
        ([1, 4, 9, 16, 25, 36], 49, "Kuadrat bilangan asli: 7² = 49.", "Deret kuadrat sempurna", "easy"),
        ([2, 9, 28, 65, 126], 217, "Pola n³ + 1: 1³+1=2, ..., 5³+1=126 → 6³+1 = 217.", "Deret kubik + 1", "hard"),
        ([13, 17, 19, 23, 29, 31], 37, "Barisan bilangan prima berurutan setelah 31 adalah 37.", "Deret bilangan prima", "medium"),
        ([3, 10, 5, 12, 7, 14], 9, "Dua deret selang-seling (+2): ganjil (3, 5, 7 → 9), genap (10, 12, 14).", "Deret larik ganda (+2)", "medium"),
        ([80, 40, 44, 22, 26, 13], 17, "Pola bergantian ÷2 lalu +4: 13 + 4 = 17.", "Deret bergantian (÷2, +4)", "hard"),
    ]
    for i, (seq, nxt, exp, kc, diff) in enumerate(seq_specs):
        qid = f"TIU-NUM-DR-{111 + i:03d}"
        seq_str = ", ".join(str(x) for x in seq) + ", ..."
        opts, ans = make_opts(str(nxt), [str(nxt + d) for d in (2, -2, 4, -4, 6) if nxt + d > 0])
        stem = f"Tentukan suku berikutnya dari deret angka berikut:\n\n**{seq_str}**"
        items.append(base_item(qid, "Deret Angka", f"Menentukan suku lanjutan ({kc})", diff, "text", [{"type": "text", "value": stem}], opts, ans, exp, kc, "Tulis selisih antar suku di bawah barisan untuk melihat pola dengan cepat."))
    return items


def gen_pk():
    items = []
    pk_cases = [
        ("20% dari 150", "1/4 dari 120", Fraction(30), Fraction(30)),
        ("3 × 18 − 4", "7 × 7 + 2", Fraction(50), Fraction(51)),
        ("5² + 4²", "6² + 6", Fraction(41), Fraction(42)),
        ("144 ÷ 12 + 8", "5 × 4", Fraction(20), Fraction(20)),
        ("0,4 × 75", "1/3 × 87", Fraction(30), Fraction(29)),
        ("2³ × 5", "6 × 7", Fraction(40), Fraction(42)),
        ("3/5 dari 100", "2/3 dari 90", Fraction(60), Fraction(60)),
        ("12² − 10²", "8 × 5 + 3", Fraction(44), Fraction(43)),
        ("75% dari 80", "0,5 × 124", Fraction(60), Fraction(62)),
        ("18 + 27 ÷ 3", "9 × 3", Fraction(27), Fraction(27)),
        ("15 × 6 − 14", "19 × 4", Fraction(76), Fraction(76)),
        ("10² − 7²", "5 × 10", Fraction(51), Fraction(50)),
        ("4/5 × 45", "38", Fraction(36), Fraction(38)),
        ("0,25 × 200", "12,5% × 400", Fraction(50), Fraction(50)),
        ("9² − 5²", "7 × 8", Fraction(56), Fraction(56)),
        ("16 × 4 + 6", "14 × 5 − 1", Fraction(70), Fraction(69)),
        ("35% dari 200", "1/2 × 144", Fraction(70), Fraction(72)),
        ("11² − 6²", "17 × 5", Fraction(85), Fraction(85)),
        ("60% dari 90", "5³ ÷ 2,5", Fraction(54), Fraction(50)),
        ("210 ÷ 7 + 15", "9 × 5 + 2", Fraction(45), Fraction(47)),
    ]
    labels = ["P > Q", "Q > P", "P = Q", "P = 2Q", "Q = 2P", "Informasi tidak cukup untuk menentukan hubungan P dan Q"]
    for i, (p_expr, q_expr, p_val, q_val) in enumerate(pk_cases):
        qid = f"TIU-NUM-PK-{101 + i:03d}"
        if p_val > q_val:
            corr = "P > Q"
        elif q_val > p_val:
            corr = "Q > P"
        else:
            corr = "P = Q"
        dists = [
            x for x in labels
            if x != corr
            and not (x == "P = 2Q" and p_val == 2 * q_val)
            and not (x == "Q = 2P" and q_val == 2 * p_val)
        ]
        opts, ans = make_opts(corr, dists[:4])
        content = [
            {"type": "text", "value": "Berdasarkan informasi pada tabel berikut, tentukan hubungan yang tepat antara kuantitas P dan Q."},
            {"type": "table", "headers": ["P", "Q"], "rows": [[p_expr, q_expr]], "caption": f"Tabel perbandingan {qid}"},
        ]
        exp = f"Hitung masing-masing nilai:\n• P = {p_expr} = **{fmt_id(p_val)}**\n• Q = {q_expr} = **{fmt_id(q_val)}**\nMaka hubungan yang benar adalah **{corr}**."
        diff = "easy" if i < 8 else ("hard" if i >= 16 else "medium")
        items.append(base_item(qid, "Perbandingan Kuantitatif", "Membandingkan dua nilai numerik P dan Q secara cepat", diff, "mixed", content, opts, ans, exp, "Perbandingan Kuantitatif (P vs Q)", "Sederhanakan kedua ruas sebelum menghitung penuh."))
    return items


def gen_sc():
    items = []
    # 6 Optimalisasi Biaya (SC-101..106)
    opt_specs = [
        ("Pengadaan tepat 60 rim kertas", [["A", "15 rim", "Rp600.000"], ["B", "10 rim", "Rp430.000"], ["C", "5 rim", "Rp230.000"]],
         "4 Paket A (Rp2.400.000)",
         min((a*600000+b*430000+c*230000 for a in range(5) for b in range(7) for c in range(13) if a*15+b*10+c*5==60)),
         2400000,
         ["2 Paket A, 3 Paket B (Rp2.490.000)", "3 Paket A, 1 Paket B, 1 Paket C (Rp2.460.000)", "6 Paket B (Rp2.580.000)", "12 Paket C (Rp2.760.000)"],
         "Harga/rim: A=Rp40.000 (termurah), B=Rp43.000, C=Rp46.000. Karena 60 habis dibagi 15, ambil 4 Paket A = Rp2.400.000."),
        ("Sewa tepat 50 unit laptop ujian", [["X", "20 unit", "Rp1.600.000"], ["Y", "10 unit", "Rp850.000"], ["Z", "5 unit", "Rp475.000"]],
         "2 Paket X dan 1 Paket Y (Rp4.050.000)",
         min((a*1600000+b*850000+c*475000 for a in range(4) for b in range(6) for c in range(11) if a*20+b*10+c*5==50)),
         4050000,
         ["2 Paket X dan 2 Paket Z (Rp4.150.000)", "1 Paket X dan 3 Paket Y (Rp4.150.000)", "5 Paket Y (Rp4.250.000)", "10 Paket Z (Rp4.750.000)"],
         "Harga/unit: X=Rp80.000, Y=Rp85.000, Z=Rp95.000. Maksimalkan X (2×20=40 unit, Rp3.200.000), sisa 10 unit → 1 Paket Y (Rp850.000). Total Rp4.050.000."),
        ("Pembelian tepat 120 botol tinta printer", [["P", "30 botol", "Rp1.200.000"], ["Q", "20 botol", "Rp860.000"], ["R", "10 botol", "Rp460.000"]],
         "4 Paket P (Rp4.800.000)",
         min((a*1200000+b*860000+c*460000 for a in range(5) for b in range(7) for c in range(13) if a*30+b*20+c*10==120)),
         4800000,
         ["6 Paket Q (Rp5.160.000)", "3 Paket P, 1 Paket Q, 1 Paket R (Rp4.920.000)", "2 Paket P, 3 Paket Q (Rp4.980.000)", "12 Paket R (Rp5.520.000)"],
         "Harga/botol: P=Rp40.000 (termurah), Q=Rp43.000, R=Rp46.000. Karena 120 habis dibagi 30, 4 Paket P = Rp4.800.000."),
        ("Kebutuhan tepat 80 map arsip tebal", [["Besar", "25 map", "Rp250.000"], ["Sedang", "15 map", "Rp165.000"], ["Kecil", "5 map", "Rp60.000"]],
         "2 Paket Besar dan 2 Paket Sedang (Rp830.000)",
         min((a*250000+b*165000+c*60000 for a in range(4) for b in range(6) for c in range(17) if a*25+b*15+c*5==80)),
         830000,
         ["3 Paket Besar dan 1 Paket Kecil (Rp810.000)", "4 Paket Sedang dan 4 Paket Kecil (Rp900.000)", "1 Paket Besar, 3 Paket Sedang, 2 Paket Kecil (Rp865.000)", "16 Paket Kecil (Rp960.000)"],
         "Cek! 3 Besar + 1 Kecil = 75 + 5 = 80 → Rp750.000 + Rp60.000 = Rp810.000!"),
    ]
    # Replace opt_specs[3] with exact checked winner = 810000
    opt_specs[3] = (
        "Kebutuhan tepat 80 map arsip tebal", [["Besar", "25 map", "Rp250.000"], ["Sedang", "15 map", "Rp165.000"], ["Kecil", "5 map", "Rp60.000"]],
        "3 Paket Besar dan 1 Paket Kecil (Rp810.000)",
        min((a*250000+b*165000+c*60000 for a in range(4) for b in range(6) for c in range(17) if a*25+b*15+c*5==80)),
        810000,
        ["2 Paket Besar dan 2 Paket Sedang (Rp830.000)", "4 Paket Sedang dan 4 Paket Kecil (Rp900.000)", "1 Paket Besar, 3 Paket Sedang, 2 Paket Kecil (Rp865.000)", "16 Paket Kecil (Rp960.000)"],
        "Harga/map: Besar=Rp10.000 (termurah), Sedang=Rp11.000, Kecil=Rp12.000. 3 Paket Besar = 75 map (Rp750.000) + 1 Kecil = 5 map (Rp60.000) → Total **Rp810.000**.",
    )
    opt_specs.append((
        "Sewa minimal 22 kursi rapat tambahan", [["A", "8 kursi", "Rp160.000"], ["B", "5 kursi", "Rp110.000"], ["C", "2 kursi", "Rp50.000"]],
        "2 Paket A, 1 Paket B, 1 Paket C (Rp480.000)",
        min((a*160000+b*110000+c*50000 for a in range(4) for b in range(6) for c in range(12) if a*8+b*5+c*2>=22)),
        480000,
        ["3 Paket A (Rp480.000)", "2 Paket A dan 3 Paket C (Rp470.000)", "4 Paket B dan 1 Paket C (Rp490.000)", "11 Paket C (Rp550.000)"],
        "Cek!",
    ))
    # Brute force exact winner for #5 & #6 cleanly
    b5 = min(((a, b, c, a*160000+b*110000+c*50000) for a in range(4) for b in range(6) for c in range(12) if a*8+b*5+c*2>=22), key=lambda t: t[3])
    assert b5[3] == 470000, f"b5={b5}"
    opt_specs[4] = (
        "Sewa minimal 22 kursi rapat tambahan", [["A", "8 kursi", "Rp160.000"], ["B", "5 kursi", "Rp110.000"], ["C", "2 kursi", "Rp50.000"]],
        "2 Paket A dan 3 Paket C (Rp470.000)",
        b5[3], 470000,
        ["3 Paket A (Rp480.000)", "2 Paket A, 1 Paket B, 1 Paket C (Rp480.000)", "4 Paket B dan 1 Paket C (Rp490.000)", "11 Paket C (Rp550.000)"],
        "Bandingkan: 2A + 3C = 16 + 6 = 22 kursi → Rp320.000 + Rp150.000 = **Rp470.000** (lebih murah dari 3A = Rp480.000).",
    )
    b6 = min(((a, b, a*140000+b*240000) for a in range(10) for b in range(6) if a*10+b*20==80), key=lambda t: t[2])
    assert b6 == (0, 4, 960000), f"b6={b6}"
    opt_specs.append((
        "Pengadaan tepat 80 paket alat tulis", [["S", "10 paket", "Rp140.000"], ["L", "20 paket", "Rp240.000"]],
        "4 Paket L (Rp960.000)",
        b6[2], 960000,
        ["2 Paket S dan 3 Paket L (Rp1.000.000)", "4 Paket S dan 2 Paket L (Rp1.040.000)", "6 Paket S dan 1 Paket L (Rp1.080.000)", "8 Paket S (Rp1.120.000)"],
        "Harga satuan: S=Rp14.000/paket, L=Rp12.000/paket (lebih murah). Karena 80 habis dibagi 20, ambil 4 Paket L = Rp960.000.",
    ))
    for i, (title, rows, corr, got, exp_min, dists, exp) in enumerate(opt_specs):
        assert got == exp_min, f"Opt {i}: {got} != {exp_min}"
        qid = f"TIU-NUM-SC-{101 + i:03d}"
        opts, ans = make_opts(corr, dists)
        content = [
            {"type": "text", "value": f"Perhatikan daftar tarif berikut untuk **{title}**."},
            {"type": "table", "headers": ["Paket", "Isi/Kapasitas", "Tarif"], "rows": rows},
            {"type": "text", "value": "Kombinasi paling ekonomis adalah ...."},
        ]
        items.append(base_item(qid, "Soal Cerita", f"Optimalisasi Biaya: {title}", "medium" if i < 4 else "hard", "mixed", content, opts, ans, exp, "Optimalisasi Biaya (paket termurah)", "Hitung harga per satuan dulu lalu uji kombinasi bulat paling hemat."))

    # 6 Kecukupan Data (SC-107..112)
    ds_opts = [
        "Pernyataan (1) saja cukup, tetapi pernyataan (2) saja tidak cukup.",
        "Pernyataan (2) saja cukup, tetapi pernyataan (1) saja tidak cukup.",
        "Kedua pernyataan bersama-sama cukup, tetapi masing-masing pernyataan saja tidak cukup.",
        "Masing-masing pernyataan (1) maupun (2) saja cukup.",
        "Kedua pernyataan, baik sendiri-sendiri maupun bersama-sama, tidak cukup.",
    ]
    ds_specs = [
        ("Berapakah luas sebuah segitiga siku-siku ABC?\n\n(1) Panjang alas AB = 12 cm.\n(2) Panjang tinggi AC = 8 cm.", 2,
         "Luas = ½ × alas × tinggi. Pernyataan (1) dan (2) masing-masing hanya memberi satu sisi. Bersama-sama: ½ × 12 × 8 = 48 cm² → **cukup**."),
        ("Berapakah nilai **3a + 6b**?\n\n(1) a + 2b = 9\n(2) a − b = 3", 0,
         "Pernyataan (1) langsung dapat dikali 3 → 3a + 6b = 27 (**cukup**). Pernyataan (2) tidak cukup menentukan 3a + 6b."),
        ("Apakah jumlah uang Rani lebih dari Rp100.000?\n\n(1) Rani memiliki 3 lembar uang Rp50.000.\n(2) Rani tidak memiliki utang.", 0,
         "Dari (1) saja: 3 × Rp50.000 = Rp150.000 > Rp100.000 (terjawab pasti **ya** → cukup). Pernyataan (2) tidak memberi nilai uang."),
        ("Berapakah umur Dika sekarang?\n\n(1) Lima tahun lagi umur Dika 25 tahun.\n(2) Dua tahun lalu umur Dika 18 tahun.", 3,
         "Dari (1): 25 − 5 = 20 tahun (cukup). Dari (2): 18 + 2 = 20 tahun (cukup). Masing-masing saja sudah cukup."),
        ("Apakah bilangan bulat positif x habis dibagi 6?\n\n(1) x habis dibagi 2.\n(2) x habis dibagi 3.", 2,
         "Kelipatan 2 saja bisa 4 (tidak habis dibagi 6). Kelipatan 3 saja bisa 9. Bersama-sama: KPK(2, 3) = 6, sehingga x pasti habis dibagi 6 → **cukup**."),
        ("Berapakah harga sebuah buku tulis?\n\n(1) Harga 2 buku dan 1 pulpen adalah Rp15.000.\n(2) Harga 1 buku dan 1 penggaris adalah Rp9.000.", 4,
         "Terdapat 3 variabel (buku, pulpen, penggaris) tetapi hanya 2 persamaan linear independen → baik sendiri maupun bersama **tidak cukup**."),
    ]
    for i, (stem, ans_idx, exp) in enumerate(ds_specs):
        qid = f"TIU-NUM-SC-{107 + i:03d}"
        opts = [{"id": l, "content": [{"type": "text", "value": txt}]} for l, txt in zip("ABCDE", ds_opts)]
        ans = "ABCDE"[ans_idx]
        items.append(base_item(qid, "Soal Cerita", "Kecukupan Data: menilai apakah pernyataan (1) dan (2) cukup menjawab soal", "medium" if i < 4 else "hard", "text", [{"type": "text", "value": stem}], opts, ans, exp, "Kecukupan Data (Pernyataan 1 & 2)", "Jangan hanya mencari nilai angka; fokus apakah pertanyaan terjawab pasti."))

    # 8 varied word problems (SC-113..120)
    wp_specs = [
        ("Sebuah pekerjaan dapat diselesaikan 12 pekerja dalam 15 hari. Jika ingin selesai dalam 10 hari, berapa tambahan pekerja yang diperlukan?",
         Fraction(12 * 15, 10) - 12, "orang", "Beban kerja = 12 × 15 = 180 hari-orang. Dibutuhkan 180 ÷ 10 = 18 orang. Tambahan = 18 − 12 = 6 orang.", "Perbandingan berbalik nilai"),
        ("Dua kendaraan bergerak saling mendekat dari dua kota berjarak 210 km dengan kecepatan 60 km/jam dan 80 km/jam. Setelah berapa jam keduanya berpapasan?",
         Fraction(210, 60 + 80), "jam", "Kecepatan relatif = 60 + 80 = 140 km/jam. Waktu berpapasan = 210 ÷ 140 = 1,5 jam.", "Waktu berpapasan"),
        ("Harga jaket Rp400.000 mendapat diskon 20%, kemudian diskon tambahan 10% dari harga setelah diskon pertama. Berapa harga akhirnya?",
         Fraction(400000) * Fraction(80, 100) * Fraction(90, 100), "rupiah", "Setelah diskon 20%: 80% × 400.000 = Rp320.000. Diskon tambahan 10%: 90% × 320.000 = Rp288.000.", "Diskon bertingkat"),
        ("Rata-rata nilai 6 siswa adalah 78. Ketika nilai 1 siswa baru ditambahkan, rata-ratanya menjadi 80. Berapa nilai siswa baru tersebut?",
         Fraction(7 * 80 - 6 * 78), "", "Total awal = 6 × 78 = 468. Total baru = 7 × 80 = 560. Nilai siswa baru = 560 − 468 = 92.", "Rata-rata gabungan"),
        ("Dari 50 peserta pelatihan, 30 mengikuti kelas data, 25 mengikuti kelas keamanan siber, dan 10 mengikuti keduanya. Berapa peserta yang tidak mengikuti keduanya?",
         Fraction(50 - (30 + 25 - 10)), "orang", "Mengikuti minimal satu kelas = 30 + 25 − 10 = 45. Tidak mengikuti keduanya = 50 − 45 = 5 orang.", "Diagram Venn (dua himpunan)"),
        ("Perbandingan uang Andi dan Budi adalah 3 : 5. Jika jumlah uang keduanya Rp320.000, berapakah selisih uang mereka?",
         Fraction(2, 8) * 320000, "rupiah", "Jumlah rasio = 3 + 5 = 8; selisih rasio = 5 − 3 = 2. Selisih = 2/8 × Rp320.000 = Rp80.000.", "Perbandingan rasio"),
        ("Sebuah kran A mengisi penuh bak dalam 6 jam, dan kran B dalam 12 jam. Jika keduanya dibuka bersama, berapa jam bak akan penuh?",
         Fraction(1, Fraction(1, 6) + Fraction(1, 12)), "jam", "Laju gabungan = 1/6 + 1/12 = 3/12 = 1/4 bak/jam. Waktu penuh = 4 jam.", "Laju kerja bersama"),
        ("Dari 7 calon panitia akan dipilih 3 orang untuk menjadi tim dokumentasi tanpa memperhatikan jabatan. Ada berapa cara pemilihan yang mungkin?",
         Fraction(7 * 6 * 5, 6), "cara", "Kombinasi C(7,3) = (7 × 6 × 5) ÷ (3 × 2 × 1) = 35 cara.", "Kombinasi (tanpa urutan)"),
    ]
    for i, (stem, val, unit, exp, kc) in enumerate(wp_specs):
        qid = f"TIU-NUM-SC-{113 + i:03d}"
        if unit == "rupiah":
            corr = f"Rp{fmt_id(val)}"
            dists = [f"Rp{fmt_id(val + d)}" for d in (12000, -12000, 20000, -20000) if val + d > 0]
        elif unit == "jam" and val.denominator != 1:
            corr = f"{fmt_id(val)} jam"
            dists = [f"{fmt_id(val + Fraction(d, 2))} jam" for d in (1, -1, 2, 3) if val + Fraction(d, 2) > 0]
        else:
            suf = f" {unit}" if unit else ""
            corr = f"{fmt_id(val)}{suf}"
            dists = [f"{fmt_id(val + d)}{suf}" for d in (1, -1, 2, 3, -2) if val + d > 0]
        opts, ans = make_opts(corr, dists)
        items.append(base_item(qid, "Soal Cerita", f"Menyelesaikan soal cerita kuantitatif ({kc})", "medium" if i < 5 else "hard", "text", [{"type": "text", "value": stem}], opts, ans, exp, kc, "Terjemahkan kalimat cerita ke rumus/persamaan singkat sebelum berhitung."))
    return items


def main():
    all_items = gen_berhitung() + gen_deret() + gen_pk() + gen_sc()
    assert len(all_items) == 80, f"Got {len(all_items)}"
    OUT.write_text(json.dumps(all_items, ensure_ascii=False, indent=2), encoding="utf-8")
    from collections import Counter
    print(f"Wrote {len(all_items)} items to {OUT}")
    print("Subcomps:", dict(Counter(q["subcompetency"] for q in all_items)))
    print("Ans dist:", dict(sorted(Counter(q["correct_answer"] for q in all_items).items())))


if __name__ == "__main__":
    main()
