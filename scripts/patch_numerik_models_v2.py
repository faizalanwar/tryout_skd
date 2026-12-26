"""Enrich TIU Numerik with 134 exact-verified items matching 2026 TIU screenshots (idempotent by ID):
- 15 Angka Satuan Pangkat Besar (TIU-NUM-BH-031..045)
- 10 Sifat Pangkat & Eksponen Cepat (TIU-NUM-BH-046..055)
- 15 Kesamaan Perkalian A x B = C x D (TIU-NUM-BH-056..070)
- 15 Pasangan Operasi Bagi = Kali (TIU-NUM-BH-071..085)
- 15 Estimasi Hitung Cepat Pecahan (A x B / C) (TIU-NUM-BH-086..097, 101..103)
- 20 Cari Suku ke-N dari Tabel (Suku ke-, Nilai) (TIU-NUM-DR-021..040)
- 12 Pekerja & Hari / Berbalik Nilai (TIU-NUM-SC-061..072)
- 12 Jam Berpapasan & Menyusul (TIU-NUM-SC-073..078, 081..086)
- 10 Perbandingan Usia / Rasio dari Rata-rata (TIU-NUM-PK-001..010)
- 10 Perbandingan Kuantitatif P vs Q (TIU-NUM-PK-011..020)
Zero SVG slots touched -> 0 broken / 0 orphan SVGs.
"""
import json
import random
from fractions import Fraction
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data" / "tiu_numerik.json"
rng = random.Random(20261226)


def fmt_id(n: int) -> str:
    return f"{n:,}".replace(",", ".")


def make_opts(correct: str, distractors: list[str], shuffle: bool = True):
    uniq = []
    seen = {correct.strip()}
    for d in distractors:
        ds = d.strip()
        if ds and ds not in seen:
            seen.add(ds)
            uniq.append(ds)
    assert len(uniq) == 4, f"Need 4 unique distractors for {correct!r}, got {uniq!r}"
    pool = [("C", correct)] + [("D", d) for d in uniq]
    if shuffle:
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
        "reference_note": "Model TIU SKD 2026 terverifikasi eksak Python (pow/Fraction)",
        "status": "READY",
    }


def sup(n: int) -> str:
    table = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
    return str(n).translate(table)


def make_angka_satuan_pangkat():
    # 15 items (TIU-NUM-BH-031..045)
    specs = [
        ("add", 7, 2026, 3, 2027),
        ("add", 2, 2026, 8, 2025),
        ("add", 3, 2025, 7, 2027),
        ("sub", 9, 2026, 4, 2025),
        ("add", 4, 2026, 9, 2027),
        ("add", 2, 2027, 3, 2026),
        ("mul", 7, 2025, 3, 2026),
        ("add", 8, 2026, 2, 2028),
        ("sub", 7, 2027, 2, 2026),
        ("add", 3, 2028, 8, 2027),
        ("single", 7, 2029, 0, 0),
        ("single", 3, 2031, 0, 0),
        ("mul", 2, 2025, 7, 2026),
        ("add", 6, 2026, 7, 2028),
        ("sub", 8, 2027, 3, 2025),
    ]
    items = []
    for i, (op, a, ea, b, eb) in enumerate(specs):
        ua = pow(a, ea, 10)
        if op == "single":
            res = ua
            expr = f"{a}{sup(ea)}"
            exp = f"Siklus angka satuan {a}^n berulang tiap 4 pangkat. Sisa {ea} ÷ 4 = {ea % 4 or 4}, sehingga angka satuan {expr} = {res}."
        elif op == "add":
            ub = pow(b, eb, 10)
            res = (ua + ub) % 10
            expr = f"{a}{sup(ea)} + {b}{sup(eb)}"
            exp = f"Angka satuan {a}{sup(ea)} = {ua} (sisa pangkat mod 4 = {ea % 4 or 4}) dan {b}{sup(eb)} = {ub} (sisa {eb % 4 or 4}). Maka ({ua} + {ub}) mod 10 = **{res}**."
        elif op == "sub":
            ub = pow(b, eb, 10)
            res = (ua - ub) % 10
            expr = f"{a}{sup(ea)} − {b}{sup(eb)}"
            exp = f"Angka satuan {a}{sup(ea)} = {ua} dan {b}{sup(eb)} = {ub}. Untuk pengurangan satuan: ({ua} − {ub}) mod 10 = **{res}** (jika negatif tambah 10)."
        else:
            ub = pow(b, eb, 10)
            res = (ua * ub) % 10
            expr = f"{a}{sup(ea)} × {b}{sup(eb)}"
            exp = f"Angka satuan {a}{sup(ea)} = {ua} dan {b}{sup(eb)} = {ub}. Maka ({ua} × {ub}) mod 10 = **{res}**."

        cand = [d for d in range(10) if d != res]
        # Prefer parity-matched or visually plausible digits like [0,2,4,6,8] or [1,3,5,7,9]
        same_parity = [d for d in cand if d % 2 == res % 2]
        dists = [str(x) for x in same_parity[:4]]
        assert len(dists) == 4
        opts, ans = make_opts(str(res), dists)
        qid = f"TIU-NUM-BH-{31 + i:03d}"
        stems = [
            f"Angka satuan dari **{expr}** adalah ....",
            f"Digit terakhir (satuan) dari hasil operasi **{expr}** adalah ....",
            f"Jika hasil **{expr}** dihitung lengkap, angka paling belakangnya adalah ....",
        ]
        items.append(build_item(
            qid, "Berhitung",
            "Pangkat Besar: menentukan angka satuan bilangan berpangkat",
            "medium" if i < 10 else "hard",
            "text", [{"type": "text", "value": stems[i % 3]}], opts, ans, exp,
            "Angka Satuan Pangkat (Siklus mod 4)",
            "Satuan pangkat 2, 3, 7, 8 berulang setiap 4; pangkat 4, 9 setiap 2; pangkat 0, 1, 5, 6 selalu tetap.",
        ))
    return items


def make_eksponen_cepat():
    # 10 items (TIU-NUM-BH-046..055)
    specs = [
        ("Nilai dari **(2⁵ × 4²) ÷ 8²** adalah ....", 2**5 * 4**2 // 8**2, "Ubah ke basis 2: (2⁵ × 2⁴) ÷ 2⁶ = 2^(5+4−6) = 2³ = 8."),
        ("Hasil dari **(3⁶ × 9²) ÷ 27³** adalah ....", 3**6 * 9**2 // 27**3, "Ubah ke basis 3: (3⁶ × 3⁴) ÷ 3⁹ = 3^(6+4−9) = 3¹ = 3."),
        ("Nilai dari **(5⁴ × 25²) ÷ 125²** adalah ....", 5**4 * 25**2 // 125**2, "Ubah ke basis 5: (5⁴ × 5⁴) ÷ 5⁶ = 5^(4+4−6) = 5² = 25."),
        ("Hasil dari **2⁴ + 2⁴ + 2⁴ + 2⁴** adalah ....", 4 * 2**4, "Terdapat 4 suku sama: 4 × 2⁴ = 2² × 2⁴ = 2⁶ = 64."),
        ("Jika **3ˣ = 81**, maka nilai dari **3^(x−2)** adalah ....", 9, "3ˣ = 81 = 3⁴ → x = 4. Maka 3^(4−2) = 3² = 9."),
        ("Nilai dari **(4³)¹/² × 2³** (atau √(4³) × 2³) adalah ....", 8 * 8, "√(4³) = √64 = 8 dan 2³ = 8, sehingga 8 × 8 = 64."),
        ("Hasil dari **(6⁴ ÷ 3⁴) + 2³** adalah ....", (6**4 // 3**4) + 2**3, "6⁴ ÷ 3⁴ = (6/3)⁴ = 2⁴ = 16. Maka 16 + 8 = 24."),
        ("Nilai dari **99² − 98²** adalah ....", 99**2 - 98**2, "Gunakan selisih kuadrat a² − b² = (a − b)(a + b) = (1)(197) = 197."),
        ("Nilai dari **108² − 92²** adalah ....", 108**2 - 92**2, "Selisih kuadrat: (108 − 92)(108 + 92) = 16 × 200 = 3.200."),
        ("Jika **2^(x+1) = 32**, maka nilai **x² + 3** adalah ....", 4**2 + 3, "2^(x+1) = 2⁵ → x + 1 = 5 → x = 4. Maka 4² + 3 = 19."),
    ]
    items = []
    for i, (stem, val, exp) in enumerate(specs):
        assert isinstance(val, int) and val > 0
        if val >= 1000:
            dists = [fmt_id(val + d) for d in (-200, -100, 100, 200)]
            corr = fmt_id(val)
        elif val >= 100:
            dists = [fmt_id(val + d) for d in (-2, -1, 1, 2)]
            corr = fmt_id(val)
        elif val >= 20:
            dists = [str(val + d) for d in (-8, -4, 4, 8) if val + d > 0]
            corr = str(val)
        else:
            dists = [str(val + d) for d in (-2, -1, 1, 2, 3, 4) if val + d > 0][:4]
            corr = str(val)
        opts, ans = make_opts(corr, dists)
        qid = f"TIU-NUM-BH-{46 + i:03d}"
        items.append(build_item(
            qid, "Berhitung",
            "Sifat Pangkat & Eksponen: menyederhanakan operasi bilangan berpangkat",
            "easy" if i < 3 else ("hard" if i >= 7 else "medium"),
            "text", [{"type": "text", "value": stem}], opts, ans, exp,
            "Sifat Eksponen & Selisih Kuadrat",
            "Samakan basis bilangan terlebih dahulu (2, 3, 5), atau pakai a² − b² = (a − b)(a + b).",
        ))
    return items


def make_kesamaan_perkalian():
    # 15 items (TIU-NUM-BH-056..070): A x B = C x D
    # Factorized pairs (p*r, q*s) == (p*s, q*r) guaranteeing exact equality!
    base_pairs = [
        (11, 17, 13, 12),   # 187*156 = 143*204 (matches style of screenshot!)
        (12, 14, 15, 11),   # 168*165 = 132*210
        (13, 14, 12, 15),   # 182*180 = 156*210
        (9, 19, 12, 13),    # 171*156 = 117*228
        (14, 11, 12, 16),   # 154*192 = 168*176
        (15, 13, 12, 14),   # 195*168 = 180*182
        (16, 12, 14, 11),   # 192*154 = 224*132
        (17, 10, 14, 13),   # 170*182 = 221*140
        (18, 9, 12, 11),    # 162*132 = 216*99
        (13, 11, 9, 14),    # 143*126 = 117*154
        (14, 13, 11, 15),   # 182*165 = 154*195
        (16, 9, 12, 13),    # 144*156 = 192*117
        (15, 11, 10, 14),   # 165*140 = 150*154
        (19, 8, 12, 14),    # 152*168 = 228*112
        (17, 9, 11, 12),    # 153*132 = 187*108
    ]
    stems = [
        "Pasangan perkalian yang hasilnya **SAMA** adalah ....",
        "Manakah pasangan operasi perkalian berikut yang bernilai setara?",
        "Pilih satu pasangan perkalian dengan hasil kali yang identik.",
        "Di antara pilihan berikut, kesamaan perkalian yang benar adalah ....",
        "Gunakan faktorisasi atau angka satuan: pasangan perkalian yang sama nilainya adalah ....",
        "Sebuah gudang menghitung ulang dua cara pengelompokan stok. Pasangan perkalian yang menghasilkan total sama adalah ....",
        "Tanpa menghitung penuh, tentukan pasangan perkalian berikut yang nilainya sama persis.",
        "Cek angka satuan dan faktor prima: opsi dengan kedua ruas perkalian bernilai sama adalah ....",
        "Di antara lima kesamaan perkalian di bawah ini, manakah yang tepat?",
        "Manakah dua operasi perkalian yang menghasilkan bilangan bulat yang sama?",
        "Identifikasi pasangan perkalian ekuivalen pada pilihan berikut.",
        "Dua perhitungan luas persegi panjang berikut bernilai sama pada opsi ....",
        "Pilih kesamaan perkalian A × B = C × D yang benar secara matematis.",
        "Bandingkan faktor kedua ruas: pasangan perkalian bernilai sama terdapat pada opsi ....",
        "Manakah pasangan perkalian di bawah ini yang tidak berselisih sama sekali?",
    ]
    items = []
    for i, (p, q, r, s) in enumerate(base_pairs):
        a, b = p * r, q * s
        c, d = p * s, q * r
        assert a * b == c * d
        prod = a * b
        corr = f"{a} × {b} = {c} × {d}"
        # 4 non-equal near-miss distractors (some even match last digit to force real check!)
        wrong_tuples = [
            (a - 1, b + 1, c, d),
            (a, b - 2, c + 1, d + 1),
            (a + 2, b - 3, c - 1, d + 2),
            (a - 3, b + 2, c + 2, d - 1),
        ]
        dists = []
        for wa, wb, wc, wd in wrong_tuples:
            if wa * wb == wc * wd:
                wd += 1
            assert wa * wb != wc * wd
            dists.append(f"{wa} × {wb} = {wc} × {wd}")
        opts, ans = make_opts(corr, dists)
        qid = f"TIU-NUM-BH-{56 + i:03d}"
        exp = (
            f"Faktorisasi pasangan benar:\n"
            f"• {a} × {b} = ({p}×{r}) × ({q}×{s}) = **{fmt_id(prod)}**\n"
            f"• {c} × {d} = ({p}×{s}) × ({q}×{r}) = **{fmt_id(prod)}**\n"
            f"Keduanya tersusun dari faktor prima yang sama sehingga nilainya tepat sama."
        )
        items.append(build_item(
            qid, "Berhitung",
            "Kesamaan Perkalian: mengidentifikasi pasangan A × B = C × D",
            "medium" if i < 10 else "hard",
            "text", [{"type": "text", "value": stems[i]}], opts, ans, exp,
            "Kesamaan Perkalian (Faktorisasi / Angka Satuan)",
            "Cek dulu angka satuan kedua ruas, lalu pecah menjadi faktor kecil (mis. kelipatan 11, 12, 13) alih-alih mengalikan penuh.",
        ))
    return items


def make_bagi_sama_kali():
    # 15 items (TIU-NUM-BH-071..085): A ÷ B = C x D (matches Image 9!)
    contexts = [
        ("Panitia membagi porsi konsumsi ke beberapa meja secara merata.", "nilai sama"),
        ("Toko alat tulis mengemas buku catatan ke sejumlah paket.", "hasil sama"),
        ("Gudang logistik mendistribusikan kardus ke beberapa armada.", "nilai identik"),
        ("Perpustakaan menata ulang buku ke sejumlah lemari.", "hasil yang setara"),
        ("Dinas kesehatan menyalurkan vitamin ke beberapa puskesmas.", "nilai sama"),
    ]
    targets = [
        (119, 18, 17, 7),
        (108, 15, 12, 9),
        (120, 14, 15, 8),
        (132, 16, 12, 11),
        (96, 18, 12, 8),
        (144, 12, 16, 9),
        (104, 15, 13, 8),
        (126, 16, 14, 9),
        (112, 14, 16, 7),
        (135, 12, 15, 9),
        (99, 16, 11, 9),
        (128, 15, 16, 8),
        (140, 14, 14, 10),
        (105, 18, 15, 7),
        (154, 12, 14, 11),
    ]
    items = []
    for i, (val, b, c, d) in enumerate(targets):
        a = val * b
        assert Fraction(a, b) == c * d == val
        if i < 5:
            lead, goal = contexts[i]
            stem = f"{lead} Pasangan operasi pembagian dan perkalian yang menghasilkan {goal} adalah ...."
            sep = " sama dengan "
        else:
            direct = [
                "Pasangan operasi pembagian dan perkalian yang bernilai sama adalah ....",
                "Pilih satu opsi dengan hasil pembagian sama persis dengan hasil perkaliannya.",
                "Manakah kesamaan operasi A ÷ B = C × D yang benar?",
                "Operasi pembagian manakah yang menghasilkan nilai tepat sama dengan pasangan perkaliannya?",
                "Tentukan pasangan operasi yang memiliki hasil hitung identik.",
                "Cek tiap opsi: pasangan bagi dan kali yang nilainya setara adalah ....",
                "Di antara lima pilihan berikut, manakah yang memenuhi A ÷ B = C × D?",
                "Identifikasi satu pilihan yang hasil pembagian dan perkaliannya sama persis.",
                "Manakah pasangan operasi campuran berikut yang ekuivalen?",
                "Sederhanakan tiap opsi untuk menemukan pasangan bagi dan kali yang bernilai sama.",
            ]
            stem = direct[i - 5]
            sep = " = "
        corr = f"{fmt_id(a)} ÷ {b}{sep}{c} × {d}"
        wrong = [
            (a - b * 2, b, c + 1, d + 1),
            (a + b * 3, b, c - 1, d + 2),
            (a - b, b, c + 2, d - 1),
            (a + b * 4, b, c + 1, d - 1),
        ]
        dists = []
        for wa, wb, wc, wd in wrong:
            if Fraction(wa, wb) == wc * wd:
                wc += 1
            assert Fraction(wa, wb) != wc * wd
            dists.append(f"{fmt_id(wa)} ÷ {wb}{sep}{wc} × {wd}")
        opts, ans = make_opts(corr, dists)
        exp = f"Hitung kedua sisi:\n• {fmt_id(a)} ÷ {b} = **{val}**\n• {c} × {d} = **{val}**\nKeduanya bernilai sama persis (**{val}**)."
        qid = f"TIU-NUM-BH-{71 + i:03d}"
        items.append(build_item(
            qid, "Berhitung",
            "Pasangan Operasi Campuran: menyamakan hasil A ÷ B dan C × D",
            "medium" if i < 8 else "hard",
            "text", [{"type": "text", "value": stem}], opts, ans, exp,
            "Pasangan Pembagian = Perkalian",
            "Hitung angka satuan C × D dulu, lalu kalikan dengan pembagi B untuk menguji apakah angka satuan cocok dengan A.",
        ))
    return items


def make_estimasi_pecahan():
    # 15 items (TIU-NUM-BH-086..097, 101..103): A x B / C (matches Image 7!)
    qids = [f"TIU-NUM-BH-{n:03d}" for n in list(range(86, 98)) + [101, 102, 103]]
    specs = [
        (750, 28, 69, 300, 20),   # Exact screenshot model: 750*28/69 = 304.35 -> 300
        (480, 31, 59, 250, 25),   # 252.2 -> 250
        (900, 19, 38, 450, 30),   # 450 exactly
        (640, 24, 49, 320, 20),   # 313.47 -> 320
        (800, 35, 69, 400, 25),   # 405.8 -> 400
        (560, 21, 39, 300, 25),   # 301.5 -> 300
        (1200, 29, 58, 600, 40),  # 600
        (420, 49, 71, 290, 25),   # 289.86 -> 290
        (600, 41, 79, 310, 25),   # 311.39 -> 310
        (720, 19, 41, 330, 30),   # 333.66 -> 330
        (840, 26, 51, 430, 30),   # 428.24 -> 430
        (500, 59, 98, 300, 25),   # 301.02 -> 300
        (960, 14, 29, 460, 30),   # 463.45 -> 460
        (1000, 31, 79, 390, 30),  # 392.4 -> 390
        (650, 39, 81, 310, 25),   # 312.96 -> 310
    ]
    items = []
    for qid, (a, b, c, approx, step) in zip(qids, specs):
        exact = float(Fraction(a * b, c))
        dists_val = [approx - 2 * step, approx - step, approx + step, approx + 2 * step]
        # Verify approx is strictly closer to exact than EVERY distractor!
        err_ok = abs(exact - approx)
        for dv in dists_val:
            assert err_ok < abs(exact - dv), f"{qid}: exact={exact:.2f}, approx={approx}, dv={dv}"
        opts, ans = make_opts(fmt_id(approx), [fmt_id(dv) for dv in dists_val], shuffle=True)
        stem = f"Hasil yang paling mendekati dari operasi berikut adalah ....\n\n**({fmt_id(a)} × {b}) ÷ {c}**"
        exp = (
            f"Bulatkan penyebut/pembilang ke kelipatan mudah (nilai eksak ≈ **{exact:.2f}".replace(".", ",")
            + f"**). Di antara lima opsi yang tersedia, nilai yang paling dekat adalah **{fmt_id(approx)}**."
        )
        items.append(build_item(
            qid, "Berhitung",
            "Estimasi Hitung Cepat Pecahan: menaksir hasil (A × B) ÷ C",
            "easy" if step >= 30 else "medium",
            "text", [{"type": "text", "value": stem}], opts, ans, exp,
            "Estimasi Hitung Cepat Pecahan",
            "Bulatkan penyebut ke kelipatan 10 terdekat lalu sederhanakan dengan pembilang (mis. 28/69 ≈ 28/70 = 0,4).",
        ))
    return items


def make_cari_suku_tabel():
    # 20 items (TIU-NUM-DR-021..040): Table (Suku ke-, Nilai) -> find U_target (Image 5!)
    # (u1, d, start_n, step_n, target_n)
    specs = [
        (11, 3, 54, 3, 15),   # Exact screenshot: U54=170, U57=179.. U15=53!
        (5, 4, 30, 2, 12),
        (7, 5, 40, 3, 10),
        (12, 6, 25, 2, 8),
        (3, 7, 35, 3, 11),
        (15, 2, 50, 4, 20),
        (9, 4, 48, 3, 14),
        (6, 5, 33, 2, 16),
        (10, 3, 60, 5, 22),
        (4, 6, 28, 3, 9),
        (20, 3, 45, 2, 18),
        (8, 5, 52, 4, 15),
        (14, 4, 38, 3, 13),
        (2, 8, 22, 2, 10),
        (13, 3, 55, 3, 25),
        (18, 5, 36, 2, 14),
        (6, 7, 29, 3, 12),
        (25, 4, 42, 3, 17),
        (9, 6, 41, 2, 19),
        (16, 2, 64, 4, 28),
    ]
    items = []
    for i, (a1, d, start_n, step_n, target_n) in enumerate(specs):
        def u(n): return a1 + (n - 1) * d
        rows = [[str(start_n + k * step_n), str(u(start_n + k * step_n))] for k in range(5)]
        ans_val = u(target_n)
        assert ans_val > 0
        # Verify linear consistency
        assert u(start_n + step_n) - u(start_n) == step_n * d
        dists = [str(ans_val + k) for k in (-d, -1, 1, d) if ans_val + k > 0 and k != 0]
        if len(set(dists)) < 4:
            dists = [str(ans_val + k) for k in (-3, -2, -1, 1, 2, 3) if ans_val + k > 0][:4]
        opts, ans = make_opts(str(ans_val), list(dict.fromkeys(dists))[:4])
        content = [
            {"type": "text", "value": "Perhatikan tabel suku barisan aritmetika berikut!"},
            {"type": "table", "headers": ["Suku ke-", "Nilai"], "rows": rows, "caption": f"Pola suku linear (TIU-NUM-DR-{21 + i:03d})"},
            {"type": "text", "value": f"Berapakah nilai **suku ke-{target_n}**?"},
        ]
        n0, v0 = start_n, u(start_n)
        diff_n = target_n - n0
        exp = (
            f"Dari tabel, setiap kenaikan {step_n} suku nilai bertambah {step_n * d}, sehingga beda **b = {d}**. "
            f"Dari suku ke-{n0} ({v0}) ke suku ke-{target_n} (selisih {diff_n} suku): "
            f"U{target_n} = {v0} + ({diff_n}) × {d} = **{ans_val}**."
        )
        qid = f"TIU-NUM-DR-{21 + i:03d}"
        items.append(build_item(
            qid, "Deret Angka",
            "Cari Suku dari Tabel: menentukan nilai suku ke-N barisan aritmetika",
            "easy" if i < 6 else ("hard" if i >= 15 else "medium"),
            "mixed", content, opts, ans, exp,
            "Barisan Aritmetika dari Tabel (Uₙ = Uₖ + (n−k)b)",
            "Jangan cari suku ke-1 dulu jika terlalu jauh — langsung lompat dari suku terdekat di tabel menggunakan selisih nomor suku × beda.",
        ))
    return items


def make_pekerja_hari():
    # 12 items (TIU-NUM-SC-061..072) — Image 2!
    specs = [
        (8, 12, 6), (12, 10, 8), (15, 16, 12), (9, 20, 15),
        (10, 18, 12), (16, 15, 20), (14, 18, 21), (18, 14, 12),
        (20, 12, 15), (24, 15, 18), (6, 28, 8), (12, 21, 9),
    ]
    items = []
    for i, (w1, d1, w2) in enumerate(specs):
        assert (w1 * d1) % w2 == 0
        d2 = (w1 * d1) // w2
        stem = (
            f"Suatu pekerjaan dapat diselesaikan oleh **{w1} pekerja** dalam waktu **{d1} hari**. "
            f"Jika pekerjaan tersebut dikerjakan oleh **{w2} pekerja** dengan kemampuan sama, "
            f"berapa hari waktu yang dibutuhkan?"
        )
        dists = [str(x) for x in [round(w2 * d1 / w1), d2 - 2, d2 + 2, d2 + 4] if x > 0 and x != d2]
        if len(set(dists)) < 4:
            dists = [str(d2 + k) for k in (-3, -2, -1, 1, 2, 3) if d2 + k > 0][:4]
        opts, ans = make_opts(str(d2) + " hari", [x + " hari" for x in list(dict.fromkeys(dists))[:4]])
        exp = (
            f"Perbandingan berbalik nilai (total beban kerja konstan): "
            f"**{w1} × {d1} = {w2} × h** → h = {w1 * d1} ÷ {w2} = **{d2} hari**."
        )
        qid = f"TIU-NUM-SC-{61 + i:03d}"
        items.append(build_item(
            qid, "Soal Cerita",
            "Perbandingan Berbalik Nilai: masalah pekerja dan hari",
            "easy" if i < 4 else "medium",
            "text", [{"type": "text", "value": stem}], opts, ans, exp,
            "Perbandingan Berbalik Nilai (w₁ × t₁ = w₂ × t₂)",
            "Langkah cepat: kalikan jumlah awal (pekerja × hari), lalu bagi dengan jumlah pekerja baru.",
        ))
    return items


def make_berpapasan():
    # 12 items (TIU-NUM-SC-073..078, 081..086) — Image 10!
    qids = [f"TIU-NUM-SC-{n:03d}" for n in list(range(73, 79)) + list(range(81, 87))]
    specs = [
        # (mode, start_h, start_m, v1, v2, dist, delay_min)
        ("berpapasan", 7, 0, 60, 30, 180, 0),    # Exact screenshot: 09.00
        ("berpapasan", 8, 0, 50, 40, 225, 0),    # 2.5h -> 10.30
        ("berpapasan", 6, 30, 45, 55, 200, 0),   # 2h -> 08.30
        ("berpapasan", 7, 15, 70, 50, 180, 0),   # 1.5h -> 08.45
        ("berpapasan", 9, 0, 65, 35, 300, 0),    # 3h -> 12.00
        ("berpapasan", 8, 30, 40, 60, 150, 0),   # 1.5h -> 10.00
        ("berpapasan", 7, 0, 60, 40, 230, 30),   # A headstart 30km -> rem 200km/100=2h -> 09.30
        ("berpapasan", 8, 0, 50, 30, 210, 60),   # A headstart 50km -> rem 160km/80=2h -> 11.00
        ("menyusul", 7, 0, 50, 75, 0, 60),       # headstart 50km / (75-50)=2h -> 10.00
        ("menyusul", 8, 0, 40, 60, 0, 60),       # headstart 40km / 20=2h -> 11.00
        ("menyusul", 6, 0, 60, 80, 0, 30),       # headstart 30km / 20=1.5h -> 08.00
        ("menyusul", 9, 0, 45, 60, 0, 40),       # headstart 30km / 15=2h -> 11.40
    ]
    def fmt_t(total_m):
        total_m = int(round(total_m))
        return f"{total_m // 60:02d}.{total_m % 60:02d}"
    items = []
    for qid, (mode, sh, sm, v1, v2, dist, delay) in zip(qids, specs):
        start_m = sh * 60 + sm
        if mode == "berpapasan":
            head = v1 * delay / 60
            rem = dist - head
            t_min = rem / (v1 + v2) * 60
            meet_m = start_m + delay + t_min
            assert abs(meet_m - round(meet_m)) < 1e-9
            if delay == 0:
                stem = (
                    f"Andi berangkat dari kota A ke kota B pukul **{fmt_t(start_m)}** dengan kecepatan **{v1} km/jam**. "
                    f"Pada saat yang sama, Budi berangkat dari kota B ke kota A dengan kecepatan **{v2} km/jam**. "
                    f"Jika jarak A–B adalah **{dist} km**, mereka berpapasan pukul ...."
                )
                exp = f"t = jarak ÷ (v₁ + v₂) = {dist} ÷ ({v1} + {v2}) = {int(t_min)} menit ({t_min/60:g} jam). Waktu bertemu: {fmt_t(start_m)} + {int(t_min)} menit = **{fmt_t(meet_m)}**."
            else:
                stem = (
                    f"Andi berangkat dari A ke B pukul **{fmt_t(start_m)}** dengan kecepatan **{v1} km/jam**. "
                    f"{delay} menit kemudian, Budi berangkat dari B ke A dengan kecepatan **{v2} km/jam**. "
                    f"Jika jarak A–B **{dist} km**, mereka berpapasan pukul ...."
                )
                exp = f"Selisih jarak awal Andi = {v1} × ({delay}/60) = {int(head)} km. Sisa jarak = {int(rem)} km. Waktu papasan dari keberangkatan Budi ({fmt_t(start_m+delay)}): {int(rem)} ÷ ({v1}+{v2}) = {t_min/60:g} jam → pukul **{fmt_t(meet_m)}**."
            kc = "Kecepatan Berpapasan (t = S ÷ (v₁ + v₂))"
            tip = "Jika berpapasan tanpa jeda, jumlahkan kedua kecepatan. Jika ada selisih jam berangkat, kurangi dulu jarak dengan jarak yang sudah ditempuh."
        else:
            head = v1 * delay / 60
            t_min = head / (v2 - v1) * 60
            meet_m = start_m + delay + t_min
            assert abs(meet_m - round(meet_m)) < 1e-9
            stem = (
                f"Mobil A berangkat pukul **{fmt_t(start_m)}** dengan kecepatan **{v1} km/jam**. "
                f"{delay} menit kemudian, mobil B menyusul dari titik yang sama dengan kecepatan **{v2} km/jam**. "
                f"Mobil B berhasil menyusul mobil A pukul ...."
            )
            exp = f"Jarak awal A = {v1} × ({delay}/60) = {int(head)} km. Waktu susul dari keberangkatan B ({fmt_t(start_m+delay)}): {int(head)} ÷ ({v2} − {v1}) = {t_min/60:g} jam → pukul **{fmt_t(meet_m)}**."
            kc = "Kecepatan Menyusul (t = ΔS ÷ (v₂ − v₁))"
            tip = "Untuk soal menyusul, bagi selisih jarak awal dengan selisih kecepatan (v cepat − v lambat)."
        corr = fmt_t(meet_m)
        dists = [fmt_t(meet_m + d) for d in (-60, -30, 30, 60)]
        opts, ans = make_opts(corr, dists)
        items.append(build_item(
            qid, "Soal Cerita",
            f"Jarak, Kecepatan, & Waktu: soal {mode}",
            "easy" if delay == 0 else "medium",
            "text", [{"type": "text", "value": stem}], opts, ans, exp, kc, tip,
        ))
    return items


def make_rasio_rata():
    # 10 items (TIU-NUM-PK-001..010) — Image 8!
    specs = [
        ("usia Anita, Budi, dan Cindi", (4, 6, 8), 30, 1, "usia Budi", "tahun"),      # Exact screenshot: 30 tahun
        ("usia Rina, Sinta, dan Tono", (2, 3, 5), 20, 2, "usia Tono", "tahun"),
        ("tabungan Andi, Beni, dan Citra", (3, 4, 5), 400000, 1, "tabungan Beni", "rupiah"),
        ("nilai ujian Dina, Eko, dan Fani", (4, 5, 6), 80, 0, "nilai Dina", "poin"),
        ("usia Ayah, Ibu, dan Anak", (9, 8, 3), 40, 0, "usia Ayah", "tahun"),
        ("berat paket P, Q, dan R", (2, 5, 8), 15, 1, "berat paket Q", "kg"),
        ("tinggi rak A, B, dan C", (3, 5, 7), 150, 2, "tinggi rak C", "cm"),
        ("usia Dodi, Eka, dan Farid", (3, 4, 5), 24, 2, "usia Farid", "tahun"),
        ("jumlah buku X, Y, dan Z", (1, 2, 3), 40, 1, "jumlah buku Y", "buku"),
        ("usia Kakek, Ayah, dan Cucu", (10, 6, 2), 36, 1, "usia Ayah", "tahun"),
    ]
    items = []
    for i, (label, (r1, r2, r3), avg, pick, target_lbl, unit) in enumerate(specs):
        total = avg * 3
        s = r1 + r2 + r3
        assert total % s == 0
        val = (total // s) * (r1, r2, r3)[pick]
        is_rp = unit == "rupiah"
        def fval(x): return f"Rp{fmt_id(x)}" if is_rp else f"{fmt_id(x)} {unit}"
        stem = (
            f"Perbandingan {label} adalah **{r1} : {r2} : {r3}**. "
            f"Jika rata-rata ketiganya adalah **{fval(avg)}**, maka berapakah {target_lbl}?"
        )
        step = max(total // s, 5 if not is_rp else 50000)
        dists = [fval(val + d) for d in (-2 * step, -step, step, 2 * step) if val + d > 0]
        if len(dists) < 4:
            dists = [fval(val + k * (total // s)) for k in (1, 2, 3, 4)]
        opts, ans = make_opts(fval(val), dists[:4])
        exp = (
            f"Jumlah total = 3 × {fval(avg)} = {fval(total)}. "
            f"Jumlah rasio = {r1}+{r2}+{r3} = {s}. "
            f"Nilai 1 bagian = {fmt_id(total)} ÷ {s} = {fmt_id(total // s)}. "
            f"Maka {target_lbl} = {(r1, r2, r3)[pick]} × {fmt_id(total // s)} = **{fval(val)}**."
        )
        qid = f"TIU-NUM-PK-{i + 1:03d}"
        items.append(build_item(
            qid, "Perbandingan Kuantitatif",
            "Perbandingan Rasio & Rata-rata: menghitung nilai bagian dari rata-rata tiga data",
            "easy" if i < 5 else "medium",
            "text", [{"type": "text", "value": stem}], opts, ans, exp,
            "Rasio dari Rata-rata (Total = n × Rata-rata)",
            "Selalu kalikan rata-rata dengan banyaknya objek (3) dulu untuk memperoleh total sebelum membagi dengan jumlah rasio.",
        ))
    return items


def make_perbandingan_pq():
    # 10 items (TIU-NUM-PK-011..020): Classic P vs Q quantitative comparison!
    pq_opts = [
        "P > Q",
        "P < Q",
        "P = Q",
        "P = 2Q",
        "Hubungan antara P dan Q tidak dapat ditentukan.",
    ]
    cases = [
        ("Diketahui x bilangan positif.", "x² + 2", "x² + 5", 1, "Karena 2 < 5 untuk setiap nilai x, maka P < Q pasti benar."),
        ("Diketahui p = 18 dan q = 12.", "p² − q²", "(p − q)(p + q)", 2, "Identitas aljabar: p² − q² = (p − q)(p + q) = 180. Jadi P = Q."),
        ("Sebuah proyek selesai oleh 8 pekerja dalam 12 hari.", "Banyak hari jika dikerjakan 6 pekerja", "14 hari", 0, "P = (8 × 12) ÷ 6 = 16 hari > 14 hari (Q). Jadi P > Q."),
        ("Harga sebuah tas Rp250.000.", "Harga setelah diskon 20%", "Harga setelah diskon 10% lalu 10%", 1, "P = 250.000 × 0,8 = Rp200.000. Q = 250.000 × 0,9 × 0,9 = Rp202.500. Jadi P < Q."),
        ("Diketahui a > b > 0.", "a/b", "b/a", 0, "Karena a > b > 0, maka a/b > 1 sedangkan b/a < 1. Jadi P > Q."),
        ("Diketahui x ≠ 0.", "x²", "x", 4, "Jika x = 2 maka P=4 > Q=2. Jika x = 0,5 maka P=0,25 < Q=0,5. Hubungan tidak dapat ditentukan."),
        ("Diketahui 2ˣ = 16 dan 3ʸ = 27.", "x", "y", 0, "x = 4 dan y = 3, sehingga P (4) > Q (3)."),
        ("Perhatikan operasi berikut.", "25% dari 240", "1/3 dari 180", 2, "P = 60 dan Q = 60. Jadi P = Q."),
        ("Diketahui 3p + 2q = 19 dan p = 3.", "q", "5", 2, "3(3) + 2q = 19 → 2q = 10 → q = 5. Jadi P = Q."),
        ("Kecepatan rata-rata mobil 60 km/jam.", "Waktu tempuh 150 km", "2 jam 45 menit", 1, "P = 150/60 = 2,5 jam = 2 jam 30 menit < 2 jam 45 menit (Q). Jadi P < Q."),
    ]
    items = []
    for i, (ctx, p_val, q_val, ans_idx, exp) in enumerate(cases):
        content = [
            {"type": "text", "value": f"{ctx} Manakah hubungan yang benar antara kuantitas P dan Q berikut?"},
            {"type": "table", "headers": ["P", "Q"], "rows": [[p_val, q_val]], "caption": "Perbandingan kuantitas P dan Q"},
        ]
        opts = [{"id": l, "content": [{"type": "text", "value": txt}]} for l, txt in zip("ABCDE", pq_opts)]
        qid = f"TIU-NUM-PK-{11 + i:03d}"
        items.append(build_item(
            qid, "Perbandingan Kuantitatif",
            "Perbandingan Kuantitatif P vs Q: menentukan hubungan dua besaran",
            "medium" if i < 6 else "hard",
            "mixed", content, opts, "ABCDE"[ans_idx], exp,
            "Perbandingan Kuantitatif P vs Q",
            "Untuk soal variabel tanpa batas khusus, uji dua kasus (mis. bilangan >1 dan pecahan 0<x<1, atau positif dan negatif).",
        ))
    return items


def main():
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    assert len(data) == 480
    batches = [
        ("Angka Satuan Pangkat", make_angka_satuan_pangkat()),
        ("Eksponen Cepat", make_eksponen_cepat()),
        ("Kesamaan Perkalian", make_kesamaan_perkalian()),
        ("Bagi = Kali", make_bagi_sama_kali()),
        ("Estimasi Pecahan", make_estimasi_pecahan()),
        ("Cari Suku Tabel", make_cari_suku_tabel()),
        ("Pekerja & Hari", make_pekerja_hari()),
        ("Berpapasan & Menyusul", make_berpapasan()),
        ("Rasio & Rata-rata", make_rasio_rata()),
        ("Perbandingan P vs Q", make_perbandingan_pq()),
    ]
    replacements = {}
    for name, items in batches:
        for q in items:
            assert q["id"] not in replacements, f"Duplicate ID in patch: {q['id']}"
            replacements[q["id"]] = q
        print(f"  +{len(items):2d} {name}")
    new_data = [replacements.get(q["id"], q) for q in data]
    assert len(new_data) == 480
    DATA_FILE.write_text(json.dumps(new_data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"PATCHED TOTAL: {len(replacements)} items in tiu_numerik.json")


if __name__ == "__main__":
    main()
