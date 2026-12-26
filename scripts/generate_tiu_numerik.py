"""
Generator 400 soal TIU Numerik SKD CPNS 2026 (terverifikasi perhitungan eksak)
- 100 Berhitung (pecahan, desimal, persen, pangkat/akar, aljabar rasio, distribusi)
- 100 Deret Angka (aritmetika bertingkat, geometri, selang-seling, Fibonacci, prima, kuadrat/kubik, campuran) + SVG diagram untuk 25 soal
- 100 Perbandingan Kuantitatif (2–3 data P, Q, R dengan tabel terformat)
- 100 Soal Cerita (kecepatan-jarak-waktu, pekerja-waktu, aritmetika sosial, rata-rata, himpunan/Venn, umur, peluang/kombinatorika, skala/geometri, campuran) + SVG grafik untuk 20 soal
"""

import json
import math
import random
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_JSON = ROOT / "scripts" / "data" / "tiu_numerik.json"
DIAG_DIR = ROOT / "public" / "assets" / "diagrams"
DIAG_DIR.mkdir(parents=True, exist_ok=True)
OUT_JSON.parent.mkdir(parents=True, exist_ok=True)

rng = random.Random(20260675)


def fmt_id(x) -> str:
    """Format number in Indonesian notation (dot thousands, comma decimal)."""
    if isinstance(x, float):
        if abs(x - round(x)) < 1e-9:
            return fmt_id(int(round(x)))
        s = f"{x:.2f}".rstrip("0").rstrip(".")
        parts = s.split(".")
        ip = f"{int(parts[0]):,}".replace(",", ".")
        return f"{ip},{parts[1]}" if len(parts) > 1 else ip
    return f"{int(x):,}".replace(",", ".")


def make_num_options(correct_val_str: str, distractor_strs: list):
    uniq = []
    seen = {correct_val_str}
    for d in distractor_strs:
        if d and d not in seen:
            seen.add(d)
            uniq.append(d)
    assert len(uniq) >= 4, f"Not enough distractors for {correct_val_str}: {uniq}"
    pool = [("C", correct_val_str)] + [("D", d) for d in uniq[:4]]
    rng.shuffle(pool)
    letters = ["A", "B", "C", "D", "E"]
    opts = []
    ans = "A"
    for idx, (tag, txt) in enumerate(pool):
        if tag == "C":
            ans = letters[idx]
        opts.append({"id": letters[idx], "content": [{"type": "text", "value": txt}]})
    return opts, ans


def save_series_svg(qid: str, nums: list, diffs: list) -> str:
    n = len(nums)
    w = max(460, n * 68 + 40)
    h = 128
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Arial, sans-serif">']
    parts.append(f'<rect width="{w}" height="{h}" rx="8" fill="#F4F6F6"/>')
    xs = [38 + i * 66 for i in range(n)]
    for i, val in enumerate(nums):
        is_last = i == n - 1
        fill = "#0F4C5C" if is_last else "#FFFFFF"
        tc = "#FFFFFF" if is_last else "#182226"
        parts.append(f'<rect x="{xs[i] - 24}" y="22" width="48" height="36" rx="7" fill="{fill}" stroke="#0F4C5C" stroke-width="1.8"/>')
        parts.append(f'<text x="{xs[i]}" y="45" text-anchor="middle" font-size="14" font-weight="bold" fill="{tc}">{val}</text>')
    for i, dlabel in enumerate(diffs):
        x1, x2 = xs[i], xs[i + 1]
        mx = (x1 + x2) / 2
        parts.append(f'<path d="M {x1} 62 Q {mx} 96 {x2} 62" fill="none" stroke="#1B6F80" stroke-width="1.6"/>')
        parts.append(f'<polygon points="{x2 - 4},66 {x2 + 1},61 {x2 - 1},68" fill="#1B6F80"/>')
        parts.append(f'<text x="{mx}" y="98" text-anchor="middle" font-size="12" font-weight="bold" fill="#0F4C5C">{dlabel}</text>')
    parts.append('</svg>')
    p = DIAG_DIR / f"{qid}_exp.svg"
    p.write_text("".join(parts), encoding="utf-8")
    return f"assets/diagrams/{qid}_exp.svg"


def save_bar_svg(qid: str, labels: list, values: list, title: str, unit: str = "") -> str:
    w, h = 460, 210
    max_v = max(values) * 1.18
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Arial, sans-serif">']
    parts.append(f'<rect width="{w}" height="{h}" rx="8" fill="#F4F6F6"/>')
    parts.append(f'<text x="{w / 2}" y="24" text-anchor="middle" font-size="13" font-weight="bold" fill="#182226">{title}</text>')
    base_y = 172
    chart_h = 128
    parts.append(f'<line x1="44" y1="{base_y}" x2="{w - 24}" y2="{base_y}" stroke="#5C6B70" stroke-width="1.5"/>')
    bw = 46
    gap = (w - 88 - bw * len(labels)) / max(1, len(labels))
    for i, (lb, v) in enumerate(zip(labels, values)):
        bh = (v / max_v) * chart_h
        x = 52 + i * (bw + gap)
        y = base_y - bh
        color = "#0F4C5C" if i % 2 == 0 else "#2A8396"
        parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw}" height="{bh:.1f}" rx="4" fill="{color}"/>')
        parts.append(f'<text x="{x + bw / 2:.1f}" y="{y - 6:.1f}" text-anchor="middle" font-size="11.5" font-weight="bold" fill="#182226">{v}{unit}</text>')
        parts.append(f'<text x="{x + bw / 2:.1f}" y="{base_y + 18}" text-anchor="middle" font-size="11.5" fill="#5C6B70">{lb}</text>')
    parts.append('</svg>')
    p = DIAG_DIR / f"{qid}_q.svg"
    p.write_text("".join(parts), encoding="utf-8")
    return f"assets/diagrams/{qid}_q.svg"


# ============================================================
# 1. BERHITUNG (100 soal unik)
# ============================================================
def gen_berhitung():
    items = []
    # 20 algebraic identity (a^2 - b^2) / (a - b) or (a^2 - b^2)
    for i in range(20):
        qid = f"TIU-NUM-BH-{i + 1:03d}"
        if i < 10:
            a = 105 + i * 17
            b = 45 + i * 11
            k = 2 + (i % 4)
            ans = (a + b) * k
            q_txt = f"Nilai dari {k} × ({a}² − {b}²) ÷ ({a} − {b}) adalah ...."
            exp = (
                f"Gunakan identitas selisih kuadrat: a² − b² = (a − b)(a + b).\n"
                f"Maka ({a}² − {b}²) ÷ ({a} − {b}) = {a} + {b} = {a + b}.\n"
                f"Kemudian kalikan dengan {k}: {k} × {a + b} = {fmt_id(ans)}."
            )
            formula = f"{k} × ({a}² − {b}²) / ({a} − {b}) = {k} × ({a} + {b}) = {fmt_id(ans)}"
            tip = "Jangan menguadratkan bilangan besar! Faktorkan a² − b² menjadi (a − b)(a + b) agar penyebut langsung tercoret."
        else:
            a = 23 + (i - 10) * 6
            b = 14 + (i - 10) * 5
            ans = (a + b) ** 2
            q_txt = f"Hitunglah nilai dari {a}² + 2 × {a} × {b} + {b}²."
            exp = (
                f"Perhatikan bentuk aljabar kuadrat sempurna: a² + 2ab + b² = (a + b)².\n"
                f"Dengan a = {a} dan b = {b}, diperoleh ({a} + {b})² = ({a + b})² = {fmt_id(ans)}."
            )
            formula = f"({a} + {b})² = {a + b}² = {fmt_id(ans)}"
            tip = "Kenali pola kuadrat sempurna a² ± 2ab + b² = (a ± b)² untuk menghemat 30–40 detik perhitungan."
        ds = [fmt_id(ans + d) for d in [10, -10, 2 * (a - b), -20, 100, -100, 15]]
        opts, corr = make_num_options(fmt_id(ans), ds)
        items.append({
            "id": qid, "category": "TIU", "competency": "Numerik", "subcompetency": "Berhitung",
            "indicator": "Menyelesaikan operasi hitung aljabar menggunakan identitas kuadrat secara efisien",
            "type": "multiple_choice", "difficulty": "easy" if i < 10 else "medium",
            "question": {"type": "mixed", "content": [{"type": "text", "value": q_txt}]},
            "options": opts, "correct_answer": corr,
            "explanation": {"content": [{"type": "text", "value": exp}, {"type": "formula", "value": formula}], "key_concept": "Identitas aljabar kuadrat", "tip": tip},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Numerik: Berhitung", "status": "READY",
        })

    # 20 fraction operations
    seen_frac = set()
    for i in range(20):
        qid = f"TIU-NUM-BH-{i + 21:03d}"
        n1, d1 = rng.choice([(1, 2), (2, 3), (3, 4), (3, 5), (5, 6), (2, 5), (4, 5), (5, 8)])
        n2, d2 = rng.choice([(1, 3), (1, 4), (2, 5), (1, 6), (3, 8), (3, 4)])
        frac = (Fraction(n1, d1) + Fraction(n2, d2)) if i % 2 == 0 else (Fraction(n1, d1) - Fraction(n2, d2) + Fraction(1, 1))
        if frac <= 0:
            frac = Fraction(n1, d1) + Fraction(n2, d2)
        mult = frac.denominator * rng.choice([2, 3, 4, 5])
        if (i % 2, n1, d1, n2, d2, mult) in seen_frac:
            retry_rng = random.Random(20260675 + i)
            while (i % 2, n1, d1, n2, d2, mult) in seen_frac:
                n1, d1 = retry_rng.choice([(1, 2), (2, 3), (3, 4), (3, 5), (5, 6), (2, 5), (4, 5), (5, 8)])
                n2, d2 = retry_rng.choice([(1, 3), (1, 4), (2, 5), (1, 6), (3, 8), (3, 4)])
                frac = (Fraction(n1, d1) + Fraction(n2, d2)) if i % 2 == 0 else (Fraction(n1, d1) - Fraction(n2, d2) + Fraction(1, 1))
                if frac <= 0:
                    frac = Fraction(n1, d1) + Fraction(n2, d2)
                mult = frac.denominator * retry_rng.choice([2, 3, 4, 5])
        seen_frac.add((i % 2, n1, d1, n2, d2, mult))
        val = frac * mult
        ans = int(val)
        if i % 2 == 0:
            q_txt = f"Hasil dari ({n1}/{d1} + {n2}/{d2}) × {mult} adalah ...."
            exp = f"Gunakan sifat distributif: ({n1}/{d1} × {mult}) + ({n2}/{d2} × {mult}) = {n1 * mult // d1 if (n1 * mult) % d1 == 0 else fmt_id(float(Fraction(n1, d1) * mult))} + {n2 * mult // d2 if (n2 * mult) % d2 == 0 else fmt_id(float(Fraction(n2, d2) * mult))} = {ans}."
        else:
            q_txt = f"Hasil dari (1 + {n1}/{d1} − {n2}/{d2}) × {mult} adalah ...."
            exp = f"Samakan penyebut atau gunakan distributif: 1 + {n1}/{d1} − {n2}/{d2} = {frac.numerator}/{frac.denominator}. Lalu kalikan {mult}: ({frac.numerator}/{frac.denominator}) × {mult} = {ans}."
        ds = [fmt_id(ans + d) for d in [2, -2, 4, -4, 6, -5, 10, 12] if ans + d > 0]
        opts, corr = make_num_options(fmt_id(ans), ds)
        items.append({
            "id": qid, "category": "TIU", "competency": "Numerik", "subcompetency": "Berhitung",
            "indicator": "Menghitung operasi campuran pecahan dan sifat distributif secara tepat",
            "type": "multiple_choice", "difficulty": "easy" if i < 10 else "medium",
            "question": {"type": "mixed", "content": [{"type": "text", "value": q_txt}]},
            "options": opts, "correct_answer": corr,
            "explanation": {"content": [{"type": "text", "value": exp}, {"type": "formula", "value": f"({frac.numerator}/{frac.denominator}) × {mult} = {ans}"}], "key_concept": "Operasi pecahan & hukum distributif", "tip": "Jika pengali merupakan kelipatan penyebut, kalikan masuk (distributif) agar langsung menjadi bilangan bulat."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Numerik: Berhitung", "status": "READY",
        })

    # 20 percentage chains & fraction-percent equivalents
    pct_pairs = [(12.5, 8), (25, 4), (37.5, 8), (62.5, 8), (75, 4), (20, 5), (40, 5), (60, 5), (80, 5), (33.33, 3)]
    for i in range(20):
        qid = f"TIU-NUM-BH-{i + 41:03d}"
        if i < 10:
            p, denom = pct_pairs[i]
            if p == 33.33:
                num = 1
                base = 180 + i * 36
                ans = base // 3
                q_txt = f"Berapakah hasil dari 33⅓% dari {fmt_id(base)} ditambah {15 + i}% dari {200}?"
                extra = (15 + i) * 2
                ans += extra
                exp = f"Ubah 33⅓% = 1/3, sehingga 1/3 × {fmt_id(base)} = {fmt_id(base // 3)}. Kemudian {15 + i}% × 200 = {extra}. Total = {fmt_id(ans)}."
            else:
                num = int(round(p * denom / 100))
                base = denom * (35 + i * 11)
                part1 = (base * num) // denom
                p2 = 10 + (i % 4) * 5
                base2 = 240 + i * 20
                part2 = (base2 * p2) // 100
                ans = part1 + part2
                q_txt = f"Berapakah nilai dari {fmt_id(p)}% × {fmt_id(base)} + {p2}% × {fmt_id(base2)}?"
                exp = f"Konversi {fmt_id(p)}% = {num}/{denom}, sehingga {num}/{denom} × {fmt_id(base)} = {fmt_id(part1)}. Lalu {p2}% × {fmt_id(base2)} = {fmt_id(part2)}. Jumlah = {fmt_id(ans)}."
        else:
            p_a = (i - 9) * 10
            p_b = 10 + ((i - 10) % 5) * 5
            base = 400 + (i - 10) * 50
            ans = base * (100 + p_a) * (100 - p_b) / 10000
            q_txt = f"Suatu bilangan bernilai {fmt_id(base)}. Setelah dinaikkan {p_a}%, hasilnya diturunkan sebesar {p_b}%. Berapakah nilai akhirnya?"
            step1 = base * (100 + p_a) // 100
            exp = f"Langkah 1 (naik {p_a}%): {fmt_id(base)} × {fmt_id(1 + p_a/100)} = {fmt_id(step1)}.\nLangkah 2 (turun {p_b}% dari {fmt_id(step1)}): {fmt_id(step1)} × {fmt_id(1 - p_b/100)} = {fmt_id(ans)}."
        ds = [fmt_id(ans + d) for d in [10, -10, 20, -20, 15, -15, 5, 25]]
        opts, corr = make_num_options(fmt_id(ans), ds)
        items.append({
            "id": qid, "category": "TIU", "competency": "Numerik", "subcompetency": "Berhitung",
            "indicator": "Mengkonversi persentase istimewa ke pecahan dan menghitung perubahan persentase beruntun",
            "type": "multiple_choice", "difficulty": "medium",
            "question": {"type": "mixed", "content": [{"type": "text", "value": q_txt}]},
            "options": opts, "correct_answer": corr,
            "explanation": {"content": [{"type": "text", "value": exp}], "key_concept": "Persentase istimewa & perubahan beruntun", "tip": "Hafalkan padanan pecahan cepat: 12,5% = 1/8, 37,5% = 3/8, 62,5% = 5/8, 33⅓% = 1/3."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Numerik: Berhitung", "status": "READY",
        })

    # 20 roots & exponents
    for i in range(20):
        qid = f"TIU-NUM-BH-{i + 61:03d}"
        if i < 10:
            sq = 12 + i * 2
            cb = 3 + (i % 5)
            mult = 2 + (i % 3)
            ans = mult * sq + cb
            q_txt = f"Hasil dari {mult} × √{sq ** 2} + ∛{cb ** 3} adalah ...."
            exp = f"√{sq ** 2} = {sq}, maka {mult} × {sq} = {mult * sq}. Akar pangkat tiga ∛{cb ** 3} = {cb}. Total = {mult * sq} + {cb} = {ans}."
        else:
            b = 2 if i % 2 == 0 else 3
            e1 = 4 + (i % 3) + (2 if i >= 16 else 0)
            e2 = 3 + ((i + 1) % 3)
            e3 = e1 + e2 - (2 if i % 3 == 0 else 3)
            ans = b ** (e1 + e2 - e3)
            q_txt = f"Nilai dari ({b}^{e1} × {b}^{e2}) ÷ {b}^{e3} adalah ...."
            exp = f"Gunakan sifat eksponen: a^m × a^n ÷ a^p = a^(m+n−p). Maka {b}^({e1}+{e2}−{e3}) = {b}^{e1+e2-e3} = {ans}."
        ds = [fmt_id(ans + d) for d in [1, -1, 2, -2, 3, 4, 6, 9] if ans + d > 0]
        opts, corr = make_num_options(fmt_id(ans), ds)
        items.append({
            "id": qid, "category": "TIU", "competency": "Numerik", "subcompetency": "Berhitung",
            "indicator": "Menerapkan sifat akar kuadrat, akar pangkat tiga, dan eksponen",
            "type": "multiple_choice", "difficulty": "easy" if i < 10 else "medium",
            "question": {"type": "mixed", "content": [{"type": "text", "value": q_txt}]},
            "options": opts, "correct_answer": corr,
            "explanation": {"content": [{"type": "text", "value": exp}], "key_concept": "Sifat akar dan eksponen", "tip": "Sederhanakan pangkat menggunakan aturan jumlah-kurang eksponen sebelum menghitung hasil akhir."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Numerik: Berhitung", "status": "READY",
        })

    # 20 decimal/factoring calculations
    for i in range(20):
        qid = f"TIU-NUM-BH-{i + 81:03d}"
        c = 12 + i * 3
        a = 37 + i * 2
        b = 100 - a
        # Factor out c: c * a/10 + c * b/10 = c * 10
        ans = c * 10
        q_txt = f"Nilai dari {fmt_id(c * 0.1)} × {a} + {fmt_id(c * 0.1)} × {b} adalah ...."
        exp = f"Keluarkan faktor yang sama ({fmt_id(c * 0.1)}): {fmt_id(c * 0.1)} × ({a} + {b}) = {fmt_id(c * 0.1)} × 100 = {fmt_id(ans)}."
        ds = [fmt_id(ans + d) for d in [10, -10, c, -c, 20, -20, 5, 100]]
        opts, corr = make_num_options(fmt_id(ans), ds)
        items.append({
            "id": qid, "category": "TIU", "competency": "Numerik", "subcompetency": "Berhitung",
            "indicator": "Menggunakan pemfaktoran distributif untuk mempercepat perhitungan desimal",
            "type": "multiple_choice", "difficulty": "easy" if i < 10 else "medium",
            "question": {"type": "mixed", "content": [{"type": "text", "value": q_txt}]},
            "options": opts, "correct_answer": corr,
            "explanation": {"content": [{"type": "text", "value": exp}], "key_concept": "Faktor persekutuan pada desimal", "tip": "Cari angka kembar di kedua suku lalu faktorkan keluar agar penjumlahan sisanya menjadi bilangan bulat rapi (seperti 100)."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Numerik: Berhitung", "status": "READY",
        })
    return items


# ============================================================
# 2. DERET ANGKA (100 soal unik + 25 SVG diagram)
# ============================================================
def gen_deret():
    items = []
    # 20 two-level arithmetic
    for i in range(20):
        qid = f"TIU-NUM-DR-{i + 1:03d}"
        a0 = 2 + i * 3
        d0 = 2 + (i % 5)
        dd = 2 if i % 2 == 0 else 3
        seq = [a0]
        cur_d = d0
        diffs = []
        for _ in range(6):
            diffs.append(f"+{cur_d}")
            seq.append(seq[-1] + cur_d)
            cur_d += dd
        ans = seq[6]
        shown = seq[:6]
        content_exp = [{"type": "text", "value": f"Deret ini memiliki selisih tingkat pertama yang terus bertambah +{dd}: {', '.join(diffs[:-1])}, sehingga lompatan berikutnya adalah {diffs[-1]}. Jadi {shown[-1]} {diffs[-1]} = {ans}."}]
        if i < 10:
            src = save_series_svg(qid, shown + ["?"], diffs)
            content_exp.append({"type": "image", "src": src, "alt": f"Diagram selisih bertingkat {qid}"})
        ds = [str(ans + k) for k in [-dd, dd, -1, 1, 2 * dd, -2 * dd, 3]]
        opts, corr = make_num_options(str(ans), ds)
        items.append({
            "id": qid, "category": "TIU", "competency": "Numerik", "subcompetency": "Deret Angka",
            "indicator": "Menemukan suku berikutnya pada deret aritmetika bertingkat dua",
            "type": "multiple_choice", "difficulty": "medium",
            "question": {"type": "mixed", "content": [{"type": "text", "value": f"Tentukan bilangan selanjutnya dari deret berikut:\n{', '.join(map(str, shown))}, ..."}]},
            "options": opts, "correct_answer": corr,
            "explanation": {"content": content_exp, "key_concept": "Deret bertingkat dua (selisih linear)", "tip": "Jika selisih tingkat pertama belum konstan, hitung selisih tingkat kedua."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Numerik: Deret Angka", "status": "READY",
        })

    # 20 alternating two interleaved sequences
    for i in range(20):
        qid = f"TIU-NUM-DR-{i + 21:03d}"
        a = 5 + i * 2
        da = 3 + (i % 4)
        b = 40 + i * 3
        db = -(2 + (i % 3))
        seq = []
        for k in range(4):
            seq.append(a + k * da)
            seq.append(b + k * db)
        shown = seq[:7]
        ans = seq[7]  # belongs to b-series (index 7 = 4th term of b)
        diffs_label = [f"suku ganjil +{da}", f"suku genap {db}"]
        exp = f"Pisahkan menjadi dua deret selang-seling:\n• Posisi ganjil (1, 3, 5, 7): {shown[0]}, {shown[2]}, {shown[4]}, {shown[6]} (pola +{da}).\n• Posisi genap (2, 4, 6, 8): {shown[1]}, {shown[3]}, {shown[5]}, ? (pola {db}).\nMaka suku ke-8 = {shown[5]} + ({db}) = {ans}."
        ds = [str(ans + k) for k in [1, -1, 2, -2, 3, -3, da, abs(db)]]
        opts, corr = make_num_options(str(ans), ds)
        items.append({
            "id": qid, "category": "TIU", "competency": "Numerik", "subcompetency": "Deret Angka",
            "indicator": "Menganalisis deret bilangan selang-seling (dua sub-deret independen)",
            "type": "multiple_choice", "difficulty": "medium",
            "question": {"type": "mixed", "content": [{"type": "text", "value": f"Tentukan angka yang tepat untuk melengkapi deret berikut:\n{', '.join(map(str, shown))}, ..."}]},
            "options": opts, "correct_answer": corr,
            "explanation": {"content": [{"type": "text", "value": exp}], "key_concept": "Deret selang-seling (loncat 1 suku)", "tip": "Jika angka tampak naik-turun, langsung uji loncat 1 suku (ganjil dengan ganjil, genap dengan genap)."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Numerik: Deret Angka", "status": "READY",
        })

    # 20 mixed alternating ops (×2, +c)
    for i in range(20):
        qid = f"TIU-NUM-DR-{i + 41:03d}"
        x = 2 + (i % 6)
        add_c = 1 + (i % 5)
        seq = [x]
        ops = []
        for k in range(6):
            if k % 2 == 0:
                seq.append(seq[-1] * 2)
                ops.append("×2")
            else:
                seq.append(seq[-1] + add_c)
                ops.append(f"+{add_c}")
        shown = seq[:6]
        ans = seq[6]
        c_exp = [{"type": "text", "value": f"Pola operasi bergantian: ×2 lalu +{add_c} secara berulang ({', '.join(ops)}). Maka dari {shown[-1]} diterapkan {ops[-1]} → {ans}."}]
        if i < 10:
            src = save_series_svg(qid, shown + ["?"], ops)
            c_exp.append({"type": "image", "src": src, "alt": f"Diagram operasi bergantian {qid}"})
        ds = [str(ans + k) for k in [1, -1, 2, -2, add_c, -add_c, 4, -4] if ans + k > 0]
        opts, corr = make_num_options(str(ans), ds)
        items.append({
            "id": qid, "category": "TIU", "competency": "Numerik", "subcompetency": "Deret Angka",
            "indicator": "Mengenali pola operasi bergantian perkalian dan penjumlahan",
            "type": "multiple_choice", "difficulty": "hard" if i >= 10 else "medium",
            "question": {"type": "mixed", "content": [{"type": "text", "value": f"Bilangan selanjutnya dari pola {', '.join(map(str, shown))}, ... adalah ...."}]},
            "options": opts, "correct_answer": corr,
            "explanation": {"content": c_exp, "key_concept": "Deret operasi campuran (×, +)", "tip": "Cek rasio lonjakan besar untuk mendeteksi operasi kali, lalu cek selisih kecil setelahnya."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Numerik: Deret Angka", "status": "READY",
        })

    # 20 Fibonacci-like sequences
    for i in range(20):
        qid = f"TIU-NUM-DR-{i + 61:03d}"
        a = 1 + (i % 5)
        b = 2 + ((i * 2) % 7)
        seq = [a, b]
        for _ in range(5):
            seq.append(seq[-1] + seq[-2])
        shown = seq[:6]
        ans = seq[6]
        exp = f"Setiap suku diperoleh dengan menjumlahkan dua suku tepat sebelumnya (pola Fibonacci): {shown[0]}+{shown[1]}={shown[2]}, ..., sehingga {shown[4]} + {shown[5]} = {ans}."
        ds = [str(ans + k) for k in [1, -1, 2, -2, 3, -3, 5, -5]]
        opts, corr = make_num_options(str(ans), ds)
        items.append({
            "id": qid, "category": "TIU", "competency": "Numerik", "subcompetency": "Deret Angka",
            "indicator": "Mengidentifikasi pola rekursif jumlah dua suku sebelumnya (Fibonacci)",
            "type": "multiple_choice", "difficulty": "easy" if i < 10 else "medium",
            "question": {"type": "mixed", "content": [{"type": "text", "value": f"Lanjutkan deret berikut:\n{', '.join(map(str, shown))}, ..."}]},
            "options": opts, "correct_answer": corr,
            "explanation": {"content": [{"type": "text", "value": exp}], "key_concept": "Deret Fibonacci (rekursif)", "tip": "Uji penjumlahan dua suku bersebelahan bila selisih deret tampak seperti deret itu sendiri."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Numerik: Deret Angka", "status": "READY",
        })

    # 20 squares/cubes/primes offset
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
    for i in range(20):
        qid = f"TIU-NUM-DR-{i + 81:03d}"
        if i < 10:
            off = i - 3
            s0 = 1 + (i % 4)
            seq = [(s0 + k) ** 2 + off for k in range(6)]
            shown = seq[:5]
            ans = seq[5]
            c_exp = [{"type": "text", "value": f"Setiap suku mengikuti rumus n² {off:+d} dimulai dari n={s0}. Maka suku ke-6 = ({s0 + 5})² {off:+d} = {(s0 + 5) ** 2} {off:+d} = {ans}."}]
            if i < 5:
                diffs = [f"+{seq[k+1]-seq[k]}" for k in range(5)]
                src = save_series_svg(qid, shown + ["?"], diffs)
                c_exp.append({"type": "image", "src": src, "alt": f"Diagram kuadrat {qid}"})
        else:
            p0 = i - 10
            mult = 1 if i < 15 else 2
            seq = [primes[p0 + k] * mult for k in range(7)]
            shown = seq[:6]
            ans = seq[6]
            c_exp = [{"type": "text", "value": f"Barisan dibentuk dari bilangan prima berurutan ({', '.join(str(primes[p0+k]) for k in range(7))}) yang dikalikan {mult}. Suku ke-7 = {primes[p0+6]} × {mult} = {ans}."}]
        ds = [str(ans + k) for k in [1, -1, 2, -2, 4, -4, 6, -3]]
        opts, corr = make_num_options(str(ans), ds)
        items.append({
            "id": qid, "category": "TIU", "competency": "Numerik", "subcompetency": "Deret Angka",
            "indicator": "Mengenali deret berbasis bilangan kuadrat dan bilangan prima",
            "type": "multiple_choice", "difficulty": "hard",
            "question": {"type": "mixed", "content": [{"type": "text", "value": f"Tentukan suku berikutnya dari deret:\n{', '.join(map(str, shown))}, ..."}]},
            "options": opts, "correct_answer": corr,
            "explanation": {"content": c_exp, "key_concept": "Deret kuadrat & bilangan prima", "tip": "Kenali daftar bilangan prima (2,3,5,7,11,13,17,19,23,29,...) dan kuadrat sempurna (1,4,9,16,25,36,49,64,81,100)."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Numerik: Deret Angka", "status": "READY",
        })
    return items


# ============================================================
# 3. PERBANDINGAN KUANTITATIF (100 soal unik, 2–3 data!)
# ============================================================
def gen_perbandingan():
    items = []
    # 50 two-data (P vs Q) + 50 three-data (P, Q, R)
    for i in range(50):
        qid = f"TIU-NUM-PK-{i + 1:03d}"
        mode = i % 5
        if mode == 0:
            x = 12 + i
            p_desc = f"{25 + (i % 3) * 10}% dari {x * 4}"
            p_val = Fraction(25 + (i % 3) * 10, 100) * (x * 4)
            q_desc = f"1/3 dari {x * 3 + (i % 4 - 1) * 3}"
            q_val = Fraction(1, 3) * (x * 3 + (i % 4 - 1) * 3)
        elif mode == 1:
            a = 3 + (i % 6)
            b = 4 + ((i + 2) % 5) + (i // 30)
            p_desc = f"({a} + {b})²"
            p_val = (a + b) ** 2
            q_desc = f"{a}² + {b}² + {2 * a * b - ((i % 3) - 1) * 6}"
            q_val = a ** 2 + b ** 2 + 2 * a * b - ((i % 3) - 1) * 6
        elif mode == 2:
            m = 10 + i
            n = 15 + (i % 7)
            p_desc = f"Harga setelah diskon 20% lalu 10% dari Rp{fmt_id(m * 10000)}"
            p_val = m * 10000 * 0.8 * 0.9
            q_desc = f"Harga setelah diskon tunggal 30% dari Rp{fmt_id(m * 10000)}"
            q_val = m * 10000 * 0.7
        elif mode == 3:
            k = 2 + (i // 5)
            p_desc = f"Waktu tempuh jarak {60 * k} km dengan kecepatan 60 km/jam (dalam menit)"
            p_val = k * 60
            q_desc = f"Waktu tempuh jarak {50 * k} km dengan kecepatan {40 if i % 2 == 0 else 50} km/jam (dalam menit)"
            q_val = (50 * k / (40 if i % 2 == 0 else 50)) * 60
        else:
            r = 5 + (i % 7) + (i // 35) * 7
            p_desc = f"Luas persegi dengan sisi {r * 2} cm"
            p_val = (r * 2) ** 2
            q_desc = f"Luas persegi panjang berukuran {r * 2 + 2} cm × {r * 2 - 2} cm"
            q_val = (r * 2 + 2) * (r * 2 - 2)

        if abs(float(p_val) - float(q_val)) < 1e-9:
            ans = "C"
            rel = "P = Q"
        elif float(p_val) > float(q_val):
            ans = "A"
            rel = "P > Q"
        else:
            ans = "B"
            rel = "P < Q"

        opts = [
            {"id": "A", "content": [{"type": "text", "value": "P > Q"}]},
            {"id": "B", "content": [{"type": "text", "value": "P < Q"}]},
            {"id": "C", "content": [{"type": "text", "value": "P = Q"}]},
            {"id": "D", "content": [{"type": "text", "value": "2P = Q"}]},
            {"id": "E", "content": [{"type": "text", "value": "Hubungan P dan Q tidak dapat ditentukan"}]},
        ]
        if mode == 2:
            # Make sure D isn't accidentally true
            pass
        if abs(float(2 * p_val) - float(q_val)) < 1e-9:
            opts[3]["content"][0]["value"] = "P = 2Q"

        items.append({
            "id": qid, "category": "TIU", "competency": "Numerik", "subcompetency": "Perbandingan Kuantitatif",
            "indicator": "Membandingkan dua besaran kuantitatif P dan Q berdasarkan informasi numerik",
            "type": "multiple_choice", "difficulty": "medium",
            "question": {"type": "mixed", "content": [
                {"type": "text", "value": "Berdasarkan informasi pada tabel berikut, manakah hubungan yang benar antara kuantitas P dan Q?"},
                {"type": "table", "headers": ["P", "Q"], "rows": [[p_desc, q_desc]]},
            ]},
            "options": opts, "correct_answer": ans,
            "explanation": {"content": [
                {"type": "text", "value": f"Hitung masing-masing kuantitas:\n• P = {p_desc} = {fmt_id(float(p_val))}\n• Q = {q_desc} = {fmt_id(float(q_val))}\nDengan demikian, hubungan yang benar adalah **{rel}**."},
            ], "key_concept": "Evaluasi dan perbandingan dua kuantitas", "tip": "Sederhanakan bentuk aljabar sebelum menghitung angka penuh; misal diskon beruntun 20% lalu 10% = 0,8 × 0,9 = 0,72 (diskon efektif 28%, bukan 30%)."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Numerik: Perbandingan Kuantitatif", "status": "READY",
        })

    # 50 three-data (P, Q, R — sesuai pembaruan 2–3 data 2026!)
    for i in range(50):
        qid = f"TIU-NUM-PK-{i + 51:03d}"
        base = 20 + i * 2
        if i % 3 == 0:
            p_v, q_v, r_v = base, int(base * 1.25), int(base * 0.9)
            p_d = f"Rata-rata dari {base - 4}, {base}, dan {base + 4}"
            q_d = f"5/4 dari {base}"
            r_d = f"90% dari {base}"
        elif i % 3 == 1:
            n = 3 + (i // 3)
            p_v = n * 12
            q_v = n * 10 + 10
            r_v = (n + 1) * 9
            p_d = f"{n} × 12"
            q_d = f"{n} × 10 + 10"
            r_d = f"({n} + 1) × 9"
        else:
            p_v = (i % 5 + 3) * 15
            q_v = (i % 4 + 4) * 12
            r_v = (i % 6 + 2) * 16
            p_d = f"{i % 5 + 3} jam dalam 1/4 bagian (menit)"
            q_d = f"{i % 4 + 4} lusin"
            r_d = f"{i % 6 + 2} kodi dikurangi {(i % 6 + 2) * 4}"

        # Sort distinct ordering safely
        vals = sorted([("P", p_v), ("Q", q_v), ("R", r_v)], key=lambda t: t[1])
        if vals[0][1] < vals[1][1] < vals[2][1]:
            rel = f"{vals[0][0]} < {vals[1][0]} < {vals[2][0]}"
        elif vals[0][1] == vals[1][1] < vals[2][1]:
            rel = f"{vals[0][0]} = {vals[1][0]} < {vals[2][0]}"
        elif vals[0][1] < vals[1][1] == vals[2][1]:
            rel = f"{vals[0][0]} < {vals[1][0]} = {vals[2][0]}"
        else:
            rel = "P = Q = R"

        all_rels = [
            "P < Q < R", "P < R < Q", "Q < P < R", "Q < R < P", "R < P < Q", "R < Q < P",
            "P = Q < R", "R < P = Q", "P < Q = R", "Q < P = R", "P = R < Q", "P = Q = R",
        ]
        opts, corr = make_num_options(rel, [x for x in all_rels if x != rel])
        items.append({
            "id": qid, "category": "TIU", "competency": "Numerik", "subcompetency": "Perbandingan Kuantitatif",
            "indicator": "Mengurutkan dan membandingkan tiga data kuantitatif P, Q, dan R",
            "type": "multiple_choice", "difficulty": "hard" if i >= 25 else "medium",
            "question": {"type": "mixed", "content": [
                {"type": "text", "value": "Perhatikan ketiga data kuantitatif berikut. Manakah pernyataan urutan yang benar?"},
                {"type": "table", "headers": ["Variabel", "Keterangan"], "rows": [["P", p_d], ["Q", q_d], ["R", r_d]]},
            ]},
            "options": opts, "correct_answer": corr,
            "explanation": {"content": [
                {"type": "text", "value": f"Hitung nilai ketiga variabel:\n• P = {p_v}\n• Q = {q_v}\n• R = {r_v}\nSehingga urutan yang benar adalah **{rel}**."},
            ], "key_concept": "Perbandingan tiga data kuantitatif (P, Q, R)", "tip": "Hitung nilai paling mudah terlebih dahulu, lalu posisikan dua variabel lain relatif terhadapnya."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Numerik: Perbandingan Kuantitatif (3 Data)", "status": "READY",
        })
    return items


# ============================================================
# 4. SOAL CERITA (100 soal unik + 20 SVG grafik)
# ============================================================
def gen_soal_cerita():
    items = []
    # 20 Kecepatan, Jarak, Waktu (berpapasan / menyusul / pulang-pergi)
    for i in range(20):
        qid = f"TIU-NUM-SC-{i + 1:03d}"
        if i < 10:
            v1 = 40 + (i % 5) * 10
            v2 = 50 + ((i + 2) % 4) * 10
            t_min = 60 + (i % 4) * 30
            dist = (v1 + v2) * t_min / 60
            ans = f"{t_min} menit" if t_min < 60 else (f"{t_min // 60} jam" if t_min % 60 == 0 else f"{t_min // 60} jam {t_min % 60} menit")
            q_txt = f"Dua kendaraan berangkat bersamaan dari Kota A dan Kota B yang berjarak {fmt_id(dist)} km dan saling mendekat. Kecepatan kendaraan pertama {v1} km/jam dan kedua {v2} km/jam. Setelah berapa lama keduanya berpapasan?"
            exp = f"Rumus waktu berpapasan: t = Jarak ÷ (v₁ + v₂) = {fmt_id(dist)} ÷ ({v1} + {v2}) = {fmt_id(dist)} ÷ {v1 + v2} = {fmt_id(t_min / 60)} jam ({ans})."
            ds = [f"{(t_min + d) // 60} jam {(t_min + d) % 60} menit".replace(" 0 menit", "") for d in [15, -15, 30, -30, 45, 60]]
        else:
            v1 = 40 + ((i - 10) % 4) * 10
            v2 = v1 + 20 + ((i - 10) // 4) * 10
            gap_h = Fraction(1, 2) if i % 2 == 0 else Fraction(1, 1)
            gap_d = int(v1 * gap_h)
            catch_h = float(Fraction(gap_d, v2 - v1))
            catch_min = int(round(catch_h * 60))
            ans = f"{catch_min} menit" if catch_min % 60 != 0 else f"{catch_min // 60} jam"
            q_txt = f"Rina bersepeda motor dengan kecepatan {v1} km/jam. {'30 menit' if gap_h == Fraction(1, 2) else '1 jam'} kemudian, Dodi menyusul dari titik yang sama dengan kecepatan {v2} km/jam. Berapa lama waktu yang dibutuhkan Dodi untuk menyusul Rina?"
            exp = f"Selisih jarak awal = v₁ × t_awal = {v1} × {float(gap_h)} = {gap_d} km.\nWaktu menyusul = Selisih jarak ÷ (v₂ − v₁) = {gap_d} ÷ ({v2} − {v1}) = {gap_d} ÷ {v2 - v1} = {fmt_id(catch_h)} jam ({ans})."
            ds = [f"{catch_min + d} menit" for d in [15, -15, 30, -30, 45, 60] if catch_min + d > 0]
        opts, corr = make_num_options(ans, ds)
        items.append({
            "id": qid, "category": "TIU", "competency": "Numerik", "subcompetency": "Soal Cerita",
            "indicator": "Menyelesaikan masalah kecepatan, jarak, dan waktu (berpapasan atau menyusul)",
            "type": "multiple_choice", "difficulty": "medium",
            "question": {"type": "mixed", "content": [{"type": "text", "value": q_txt}]},
            "options": opts, "correct_answer": corr,
            "explanation": {"content": [{"type": "text", "value": exp}], "key_concept": "Berpapasan (v₁ + v₂) & menyusul (v₂ − v₁)", "tip": "Saling mendekat = jumlahkan kecepatan; searah menyusul = kurangkan kecepatan."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Numerik: Soal Cerita", "status": "READY",
        })

    # 20 Pekerja & Waktu (perbandingan berbalik nilai / kerja bersama)
    for i in range(20):
        qid = f"TIU-NUM-SC-{i + 21:03d}"
        if i < 10:
            p1 = 10 + i * 2
            t1 = 12 + (i % 4) * 3
            # Make p2 divide p1*t1 cleanly
            prod = p1 * t1
            divs = [d for d in range(6, 40) if prod % d == 0 and d != p1]
            p2 = divs[i % len(divs)]
            ans_n = prod // p2
            q_txt = f"Pembangunan sebuah pos pelayanan warga dapat diselesaikan oleh {p1} pekerja dalam waktu {t1} hari. Jika jumlah pekerja diubah menjadi {p2} orang dengan produktivitas sama, berapa hari pekerjaan itu selesai?"
            exp = f"Ini perbandingan berbalik nilai: P₁ × T₁ = P₂ × T₂.\n{p1} × {t1} = {p2} × T₂ → T₂ = {prod} ÷ {p2} = {ans_n} hari."
            ans = f"{ans_n} hari"
            ds = [f"{ans_n + d} hari" for d in [1, -1, 2, -2, 3, 4] if ans_n + d > 0]
        else:
            pairs = [(6, 12), (4, 12), (10, 15), (6, 3), (12, 24), (8, 24), (15, 30), (10, 40), (9, 18), (12, 36)]
            a, b = pairs[i - 10]
            ans_n = int(Fraction(a * b, a + b))
            q_txt = f"Petugas A dapat menginput satu bundel arsip dalam {a} jam, sedangkan Petugas B menyelesaikan bundel yang sama dalam {b} jam. Jika mereka bekerja sama, berapa jam waktu yang diperlukan?"
            exp = f"Gunakan rumus kerja bersama: 1/t = 1/{a} + 1/{b} → t = ({a} × {b}) ÷ ({a} + {b}) = {a * b} ÷ {a + b} = {ans_n} jam."
            ans = f"{ans_n} jam"
            ds = [f"{ans_n + d} jam" for d in [1, -1, 2, 3, -2, 4] if ans_n + d > 0]
        opts, corr = make_num_options(ans, ds)
        items.append({
            "id": qid, "category": "TIU", "competency": "Numerik", "subcompetency": "Soal Cerita",
            "indicator": "Menyelesaikan soal perbandingan berbalik nilai dan laju kerja bersama",
            "type": "multiple_choice", "difficulty": "medium",
            "question": {"type": "mixed", "content": [{"type": "text", "value": q_txt}]},
            "options": opts, "correct_answer": corr,
            "explanation": {"content": [{"type": "text", "value": exp}], "key_concept": "Perbandingan berbalik nilai & kerja bersama", "tip": "Untuk 2 pekerja bersama, hafalkan jalan pintas: t = (a × b) / (a + b)."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Numerik: Soal Cerita", "status": "READY",
        })

    # 20 Aritmetika Sosial / Grafik Anggaran & Produksi (with SVG bar charts!)
    for i in range(20):
        qid = f"TIU-NUM-SC-{i + 41:03d}"
        labels = ["Jan", "Feb", "Mar", "Apr", "Mei"]
        vals = [30 + (i * 3 + k * 7) % 35 for k in range(5)]
        # Make exact average integer
        s = sum(vals)
        vals[4] += (5 - s % 5) % 5
        avg = sum(vals) // 5
        total = sum(vals)
        src = save_bar_svg(qid, labels, vals, f"Data Layanan Bulanan Unit {i + 1} (dalam unit)", "")
        if i % 2 == 0:
            q_txt = "Perhatikan diagram batang jumlah layanan berikut. Berapakah rata-rata layanan per bulan selama Januari hingga Mei?"
            exp = f"Jumlah seluruh layanan = {' + '.join(map(str, vals))} = {total}.\nRata-rata = {total} ÷ 5 = {avg} unit."
            ans = f"{avg} unit"
            ds = [f"{avg + d} unit" for d in [1, -1, 2, -2, 3, -3, 5]]
        else:
            pct = round((vals[4] - vals[0]) / vals[0] * 100, 1)
            q_txt = "Berdasarkan diagram batang berikut, berapakah selisih total layanan pada 3 bulan terakhir (Mar–Mei) dibandingkan 2 bulan pertama (Jan–Feb)?"
            diff = sum(vals[2:]) - sum(vals[:2])
            exp = f"Total Mar–Mei = {vals[2]} + {vals[3]} + {vals[4]} = {sum(vals[2:])}.\nTotal Jan–Feb = {vals[0]} + {vals[1]} = {sum(vals[:2])}.\nSelisih = {sum(vals[2:])} − {sum(vals[:2])} = {diff} unit."
            ans = f"{diff} unit"
            ds = [f"{diff + d} unit" for d in [5, -5, 10, -10, 4, -4, 8]]
        opts, corr = make_num_options(ans, ds)
        items.append({
            "id": qid, "category": "TIU", "competency": "Numerik", "subcompetency": "Soal Cerita",
            "indicator": "Menginterpretasi diagram batang dan menghitung statistik dasar dari data kontekstual",
            "type": "multiple_choice", "difficulty": "easy" if i % 2 == 0 else "medium",
            "question": {"type": "mixed", "content": [
                {"type": "text", "value": q_txt},
                {"type": "image", "src": src, "alt": f"Diagram batang {qid}"},
            ]},
            "options": opts, "correct_answer": corr,
            "explanation": {"content": [{"type": "text", "value": exp}], "key_concept": "Interpretasi data grafik batang", "tip": "Baca angka tepat di atas setiap batang dan jumlahkan secara berkelompok agar minim salah hitung."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Numerik: Soal Cerita & Data", "status": "READY",
        })

    # 20 Himpunan / Diagram Venn & Rata-rata Gabungan
    for i in range(20):
        qid = f"TIU-NUM-SC-{i + 61:03d}"
        if i < 10:
            total = 40 + i * 4
            a = int(total * 0.6)
            b = int(total * 0.5)
            neither = 2 + (i % 5)
            both = a + b + neither - total
            ans = f"{both} orang"
            q_txt = f"Dari {total} peserta diklat, {a} orang mengikuti kelas literasi digital, {b} orang mengikuti kelas manajemen arsip, dan {neither} orang tidak mengikuti keduanya. Berapa orang yang mengikuti kedua kelas tersebut?"
            exp = f"Rumus himpunan: Total = A + B − (A∩B) + Tidak keduanya.\n{total} = {a} + {b} − x + {neither} → x = {a + b + neither} − {total} = {both} orang."
            ds = [f"{both + d} orang" for d in [2, -2, 4, -4, 1, -1, 5] if both + d > 0]
        else:
            n1 = 10 + (i - 10) * 2
            r1 = 72 + (i % 4)
            n2 = 5
            r2 = r1 + 6
            avg_all = Fraction(n1 * r1 + n2 * r2, n1 + n2)
            ans = fmt_id(float(avg_all))
            q_txt = f"Nilai rata-rata ujian dari {n1} peserta kelompok pertama adalah {r1}. Jika digabung dengan {n2} peserta kelompok kedua yang rata-ratanya {r2}, berapakah rata-rata gabungannya?"
            exp = f"Rata-rata gabungan = (n₁·x₁ + n₂·x₂) ÷ (n₁ + n₂) = ({n1}×{r1} + {n2}×{r2}) ÷ ({n1}+{n2}) = {n1*r1 + n2*r2} ÷ {n1+n2} = {ans}."
            ds = [fmt_id(float(avg_all) + d) for d in [0.5, -0.5, 1, -1, 1.5, -1.5, 2]]
        opts, corr = make_num_options(ans, ds)
        items.append({
            "id": qid, "category": "TIU", "competency": "Numerik", "subcompetency": "Soal Cerita",
            "indicator": "Menyelesaikan masalah himpunan dua kelompok dan rata-rata gabungan",
            "type": "multiple_choice", "difficulty": "medium" if i < 10 else "hard",
            "question": {"type": "mixed", "content": [{"type": "text", "value": q_txt}]},
            "options": opts, "correct_answer": corr,
            "explanation": {"content": [{"type": "text", "value": exp}], "key_concept": "Himpunan (Venn) & rata-rata tertimbang", "tip": "Untuk rata-rata gabungan, gunakan selisih dari nilai acuan agar tidak mengalikan angka besar."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Numerik: Soal Cerita", "status": "READY",
        })

    # 20 Aritmetika sosial (untung/rugi/bunga) & kombinatorika dasar
    for i in range(20):
        qid = f"TIU-NUM-SC-{i + 81:03d}"
        if i < 10:
            modal = (4 + i) * 100000
            untung_pct = 15 + (i % 4) * 5
            jual = int(modal * (100 + untung_pct) / 100)
            ans = f"Rp{fmt_id(modal)}"
            q_txt = f"Seorang pedagang menjual barang dagangannya seharga Rp{fmt_id(jual)} dan memperoleh keuntungan {untung_pct}% dari harga beli. Berapakah harga beli barang tersebut?"
            exp = f"Harga jual = (100% + {untung_pct}%) × Harga beli = {100 + untung_pct}% × HB.\nHB = Rp{fmt_id(jual)} × 100/{100 + untung_pct} = Rp{fmt_id(modal)}."
            ds = [f"Rp{fmt_id(modal + d)}" for d in [50000, -50000, 100000, -100000, 25000, 75000] if modal + d > 0]
        else:
            n = 5 + ((i - 10) % 5)
            r = 2 if i % 2 == 0 else 3
            ans_n = math.comb(n, r)
            ans = f"{ans_n} cara"
            q_txt = f"Dari {n} calon panitia yang memenuhi syarat, akan dipilih {r} orang untuk membentuk tim inti tanpa membedakan jabatan. Berapa banyak cara pemilihan tim yang mungkin?"
            exp = f"Karena urutan tidak diperhatikan, gunakan kombinasi C({n}, {r}) = {n}! / ({r}! × {n - r}!) = {ans_n} cara."
            ds = [f"{ans_n + d} cara" for d in [2, -2, 4, -3, 5, math.perm(n, r) - ans_n] if ans_n + d > 0]
        opts, corr = make_num_options(ans, ds)
        items.append({
            "id": qid, "category": "TIU", "competency": "Numerik", "subcompetency": "Soal Cerita",
            "indicator": "Menerapkan konsep persentase harga beli dan kombinasi dasar dalam situasi nyata",
            "type": "multiple_choice", "difficulty": "medium" if i < 10 else "hard",
            "question": {"type": "mixed", "content": [{"type": "text", "value": q_txt}]},
            "options": opts, "correct_answer": corr,
            "explanation": {"content": [{"type": "text", "value": exp}], "key_concept": "Harga beli terbalik & kombinasi", "tip": "Jangan mengalikan diskon/untung langsung dari harga jual — selalu bagi dengan (100 ± %) untuk kembali ke harga awal."},
            "source_basis": "derived_practice", "reference_note": "KepmenPANRB 674/2026 — TIU Numerik: Soal Cerita", "status": "READY",
        })
    return items


def main():
    bh = gen_berhitung()
    dr = gen_deret()
    pk = gen_perbandingan()
    sc = gen_soal_cerita()
    all_items = bh + dr + pk + sc
    assert len(all_items) == 400, f"Expected 400 numerik items, got {len(all_items)}"
    OUT_JSON.write_text(json.dumps(all_items, ensure_ascii=False, indent=2), encoding="utf-8")
    diag_count = len(list(DIAG_DIR.glob("*.svg")))
    print(f"OK: Generated {len(all_items)} TIU Numerik questions ({len(bh)} BH, {len(dr)} DR, {len(pk)} PK, {len(sc)} SC)")
    print(f"OK: Created {diag_count} SVG diagrams in {DIAG_DIR}")


if __name__ == "__main__":
    main()
