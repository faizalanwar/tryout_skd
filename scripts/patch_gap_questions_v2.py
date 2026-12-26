"""Patch 56 items in place (preserving all 2,750 IDs and exact 25x110 quotas):
- Fix TKP-PR-063..067 missing per-option `score` field (sync with `option_scores`).
- Fix TWK-BI-074/080/086/092/098 answer leaked in stem ("efektivitas dan kreativitas").
- Replace 10 TIU-NUM-DR-091..100 with Deret Angka Bentuk Tabel (3x3).
- Replace 12 TIU-NUM-SC (087..090, 095..096 = 6 Optimalisasi Biaya; 079..080, 097..100 = 6 Kecukupan Data).
  Preserves combinatorics TIU-NUM-SC-091..094 intact.
- Replace 8 TIU-VRB-IN-068..075 with Penalaran Induktif modern.
- Replace 8 TWK-NAS (055..060, 089..090) & 8 TWK-EK (064..065, 164..165, 197..200)
  with 16 original S.ndal-style reasoning TWK items (konsep, bukti historis, relevansi masa kini).
"""
import json
from fractions import Fraction
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"


def txt(s):
    return [{"type": "text", "value": s}]


def opts(pairs):
    return [{"id": k, "content": txt(v)} for k, v in pairs]


def check_eq(label, got, exp):
    assert got == exp, f"Math mismatch {label}: got {got}, expected {exp}"


# ============================================================
# 1. Exact Math Verification
# ============================================================
# Deret tabel (10 items)
check_eq("DR-091", (14 - 8, 22 - 14, 18 - 10), (6, 8, 8))  # +6, +8 per row? Check explicit formula below
check_eq("DR-091 r1", 6 + 3, 9)
check_eq("DR-091 r2", 11 + 5, 16)
check_eq("DR-091 x", 17 - 9, 8)  # c1 + c2 = c3

check_eq("DR-092 r1", 12 - 5, 7)
check_eq("DR-092 r2", 20 - 8, 12)
check_eq("DR-092 x", 25 - 11, 14)

check_eq("DR-093 r1", 4 * 5, 20)
check_eq("DR-093 r2", 6 * 3, 18)
check_eq("DR-093 x", 28 // 7, 4)

check_eq("DR-094 c1", 2 * 3 + 1, 7)
check_eq("DR-094 c2", 4 * 2 + 1, 9)
check_eq("DR-094 x", 5 * 3 + 1, 16)

check_eq("DR-095 r1", (10 - 4) * 2, 12)
check_eq("DR-095 r2", (15 - 7) * 2, 16)
check_eq("DR-095 x", (19 - 8) * 2, 22)

check_eq("DR-096 r1", 3 * 2, 6)
check_eq("DR-096 r1b", 6 * 2, 12)
check_eq("DR-096 r2", 5 * 2, 10)
check_eq("DR-096 r2b", 10 * 2, 20)
check_eq("DR-096 x", 7 * 2, 14)
check_eq("DR-096 r3b", 14 * 2, 28)

check_eq("DR-097 r1", 4 + 7, 11)
check_eq("DR-097 r2", 9 + 6, 15)
check_eq("DR-097 x", 21 - 13, 8)

check_eq("DR-098 r1", 2**2 + 3, 7)
check_eq("DR-098 r2", 3**2 + 5, 14)
check_eq("DR-098 x", 22 - 4**2, 6)

check_eq("DR-099 c1", (2 + 3) * 2, 10)
check_eq("DR-099 c2", (4 + 2) * 2, 12)
check_eq("DR-099 x", (5 + 4) * 2, 18)

check_eq("DR-100 r1", 2 * 5 + 3, 13)
check_eq("DR-100 r2", 2 * 4 + 7, 15)
check_eq("DR-100 x", 17 - 2 * 6, 5)

# Optimalisasi biaya (6 items) - brute force exact minimum
best_87 = min(
    ((a, b, c, a * 240000 + b * 140000 + c * 90000)
     for a in range(10) for b in range(15) for c in range(25)
     if a * 20 + b * 10 + c * 5 == 70),
    key=lambda t: t[3],
)
check_eq("SC-087", best_87, (3, 1, 0, 860000))

best_88 = min(
    ((a, b, c, a * 420000 + b * 240000 + c * 150000)
     for a in range(8) for b in range(12) for c in range(20)
     if a * 6 + b * 3 + c * 1 >= 16 and a * 6 + b * 3 + c * 1 == 16),
    key=lambda t: t[3],
)
# Compare exact-fit vs 18 capacity (3 besar = 1.260.000)
best_88_min = min(
    ((a, b, c, a * 420000 + b * 240000 + c * 150000)
     for a in range(5) for b in range(7) for c in range(18)
     if a * 6 + b * 3 + c * 1 >= 16),
    key=lambda t: t[3],
)
check_eq("SC-088", best_88_min, (2, 1, 1, 1230000))
check_eq("SC-088 cap", 2 * 6 + 1 * 3 + 1 * 1, 16)

best_89 = min(
    ((a, b, a * 55000 + b * 95000)
     for a in range(20) for b in range(10)
     if a * 4 + b * 8 == 32),
    key=lambda t: t[2],
)
check_eq("SC-089", best_89, (0, 4, 380000))

best_90 = min(
    ((a, b, c, a * 180000 + b * 110000 + c * 65000)
     for a in range(10) for b in range(15) for c in range(25)
     if a * 30 + b * 15 + c * 5 == 100),
    key=lambda t: t[3],
)
check_eq("SC-090", best_90, (3, 0, 2, 670000))
# Double check 2*30+2*15+2*5=100 -> 360+220+130=710k; 3*30+0*15+2*5=100 -> 540+130=670k

best_95 = min(
    ((a, b, a * 80000 + b * 150000)
     for a in range(11) for b in range(6)
     if a * 10 + b * 20 == 100),
    key=lambda t: t[2],
)
check_eq("SC-095", best_95, (0, 5, 750000))

best_96 = min(
    ((x, y, z, x * 300000 + y * 250000 + z * 135000)
     for x in range(7) for y in range(8) for z in range(15)
     if x * 25 + y * 20 + z * 10 == 140),
    key=lambda t: t[3],
)
check_eq("SC-096", best_96, (4, 2, 0, 1700000))

# Kecukupan data (6 items)
check_eq("SC-079", (Fraction(36, 4) > 0, 36 // 4), (True, 9))
check_eq("SC-080", 12 * 15 - 12 * 10, 60)
check_eq("SC-097", 60 * 3, 180)
check_eq("SC-098 maxcap", 5 * 45 < 240, True)
check_eq("SC-099", Fraction(30, 2), Fraction(15))
check_eq("SC-100", Fraction(82 + 85 + 78 + 76, 4) >= 80, True)

# ============================================================
# 2. TIU Numerik patches (22 items: 10 Deret Tabel, 6 Optimalisasi, 6 Kecukupan Data)
# ============================================================
tiu_num_patches = {
    "TIU-NUM-DR-091": {
        "difficulty": "easy",
        "indicator": "Deret Angka Bentuk Tabel: pola penjumlahan baris 3×3",
        "question": {
            "type": "mixed",
            "content": [
                {"type": "text", "value": "Perhatikan tabel bilangan berikut. Pola berlaku sama pada setiap baris."},
                {"type": "table", "headers": [], "rows": [["6", "3", "9"], ["11", "5", "16"], ["9", "x", "17"]], "caption": "Tabel pola deret angka 3×3"},
                {"type": "text", "value": "Nilai x yang tepat adalah ...."},
            ],
        },
        "options": opts([("A", "6"), ("B", "7"), ("C", "8"), ("D", "9"), ("E", "10")]),
        "correct_answer": "C",
        "explanation": {
            "content": txt("Pada setiap baris berlaku pola: kolom 1 + kolom 2 = kolom 3.\nBaris 1: 6 + 3 = 9.\nBaris 2: 11 + 5 = 16.\nBaris 3: 9 + x = 17 → x = 17 − 9 = 8."),
            "key_concept": "Deret Angka Bentuk Tabel (penjumlahan horizontal)",
            "tip": "Cek dulu operasi paling sederhana (tambah/kurang) antar kolom dalam satu baris.",
        },
    },
    "TIU-NUM-DR-092": {
        "difficulty": "easy",
        "indicator": "Deret Angka Bentuk Tabel: pola pengurangan baris 3×3",
        "question": {
            "type": "mixed",
            "content": [
                {"type": "text", "value": "Cermati tabel pola bilangan berikut."},
                {"type": "table", "headers": [], "rows": [["12", "5", "7"], ["20", "8", "12"], ["25", "11", "x"]], "caption": "Tabel pola pengurangan 3×3"},
                {"type": "text", "value": "Nilai x yang memenuhi pola adalah ...."},
            ],
        },
        "options": opts([("A", "12"), ("B", "13"), ("C", "14"), ("D", "15"), ("E", "16")]),
        "correct_answer": "C",
        "explanation": {
            "content": txt("Pada setiap baris berlaku pola: kolom 1 − kolom 2 = kolom 3.\nBaris 1: 12 − 5 = 7.\nBaris 2: 20 − 8 = 12.\nBaris 3: 25 − 11 = 14."),
            "key_concept": "Deret Angka Bentuk Tabel (selisih horizontal)",
            "tip": "Jika kolom 1 paling besar di tiap baris, uji pengurangan kolom 1 − kolom 2 = kolom 3.",
        },
    },
    "TIU-NUM-DR-093": {
        "difficulty": "easy",
        "indicator": "Deret Angka Bentuk Tabel: pola perkalian baris 3×3",
        "question": {
            "type": "mixed",
            "content": [
                {"type": "text", "value": "Amati pola perkalian pada setiap baris tabel berikut."},
                {"type": "table", "headers": [], "rows": [["4", "5", "20"], ["6", "3", "18"], ["7", "x", "28"]], "caption": "Tabel pola perkalian 3×3"},
                {"type": "text", "value": "Nilai x yang tepat untuk melengkapi tabel adalah ...."},
            ],
        },
        "options": opts([("A", "3"), ("B", "4"), ("C", "5"), ("D", "6"), ("E", "7")]),
        "correct_answer": "B",
        "explanation": {
            "content": txt("Pada setiap baris berlaku: kolom 1 × kolom 2 = kolom 3.\nBaris 1: 4 × 5 = 20.\nBaris 2: 6 × 3 = 18.\nBaris 3: 7 × x = 28 → x = 28 ÷ 7 = 4."),
            "key_concept": "Deret Angka Bentuk Tabel (perkalian baris)",
            "tip": "Saat angka kolom 3 habis dibagi kolom 1 dan kolom 2, cek pola perkalian.",
        },
    },
    "TIU-NUM-DR-094": {
        "difficulty": "medium",
        "indicator": "Deret Angka Bentuk Tabel: pola perkalian + konstanta vertikal per kolom",
        "question": {
            "type": "mixed",
            "content": [
                {"type": "text", "value": "Perhatikan pola bilangan yang berlaku konsisten pada setiap kolom."},
                {"type": "table", "headers": [], "rows": [["2", "4", "5"], ["3", "2", "3"], ["7", "9", "x"]], "caption": "Tabel pola vertikal 3×3"},
                {"type": "text", "value": "Nilai x yang tepat adalah ...."},
            ],
        },
        "options": opts([("A", "13"), ("B", "14"), ("C", "15"), ("D", "16"), ("E", "17")]),
        "correct_answer": "D",
        "explanation": {
            "content": txt("Pada setiap kolom berlaku: (baris 1 × baris 2) + 1 = baris 3.\nKolom 1: (2 × 3) + 1 = 7.\nKolom 2: (4 × 2) + 1 = 9.\nKolom 3: (5 × 3) + 1 = 15 + 1 = 16."),
            "key_concept": "Deret Angka Bentuk Tabel (pola vertikal)",
            "tip": "Jika baris tidak menunjukkan pola jelas, langsung cek pola dari atas ke bawah tiap kolom.",
        },
    },
    "TIU-NUM-DR-095": {
        "difficulty": "hard",
        "indicator": "Deret Angka Bentuk Tabel: pola selisih dikali dua",
        "question": {
            "type": "mixed",
            "content": [
                {"type": "text", "value": "Cermati hubungan antarkolom pada tabel bilangan berikut."},
                {"type": "table", "headers": [], "rows": [["10", "4", "12"], ["15", "7", "16"], ["19", "8", "x"]], "caption": "Tabel pola selisih ganda 3×3"},
                {"type": "text", "value": "Nilai x yang sesuai dengan pola tabel adalah ...."},
            ],
        },
        "options": opts([("A", "18"), ("B", "20"), ("C", "22"), ("D", "24"), ("E", "26")]),
        "correct_answer": "C",
        "explanation": {
            "content": txt("Setiap baris mengikuti pola: (kolom 1 − kolom 2) × 2 = kolom 3.\nBaris 1: (10 − 4) × 2 = 6 × 2 = 12.\nBaris 2: (15 − 7) × 2 = 8 × 2 = 16.\nBaris 3: (19 − 8) × 2 = 11 × 2 = 22."),
            "key_concept": "Deret Angka Bentuk Tabel (selisih × faktor tetap)",
            "tip": "Bandingkan selisih kolom 1 dan 2 terhadap kolom 3; bila rasionya selalu sama, itu faktor pengalinya.",
        },
    },
    "TIU-NUM-DR-096": {
        "difficulty": "easy",
        "indicator": "Deret Angka Bentuk Tabel: pola rasio perkalian baris",
        "question": {
            "type": "mixed",
            "content": [
                {"type": "text", "value": "Perhatikan tabel berikut. Pola berlaku konsisten pada setiap baris."},
                {"type": "table", "headers": [], "rows": [["3", "6", "12"], ["5", "10", "20"], ["7", "x", "28"]], "caption": "Tabel pola deret angka 3×3"},
                {"type": "text", "value": "Nilai x yang tepat untuk melengkapi pola pada tabel tersebut adalah ...."},
            ],
        },
        "options": opts([("A", "12"), ("B", "14"), ("C", "16"), ("D", "18"), ("E", "20")]),
        "correct_answer": "B",
        "explanation": {
            "content": txt("Pada setiap baris, bilangan ke kanan selalu dikali 2.\nBaris 1: 3 × 2 = 6, lalu 6 × 2 = 12.\nBaris 2: 5 × 2 = 10, lalu 10 × 2 = 20.\nBaris 3: 7 × 2 = 14, dan dicek ke kanan 14 × 2 = 28 (cocok). Jadi x = 14."),
            "key_concept": "Deret Angka Bentuk Tabel (pola geometri horizontal)",
            "tip": "Uji hasil ke kolom paling kanan untuk memastikan konsistensi rasio.",
        },
    },
    "TIU-NUM-DR-097": {
        "difficulty": "easy",
        "indicator": "Deret Angka Bentuk Tabel: pola penjumlahan horizontal 3×3",
        "question": {
            "type": "mixed",
            "content": [
                {"type": "text", "value": "Cermati pola bilangan pada tabel berikut."},
                {"type": "table", "headers": [], "rows": [["4", "7", "11"], ["9", "6", "15"], ["13", "x", "21"]], "caption": "Tabel pola penjumlahan 3×3"},
                {"type": "text", "value": "Nilai x yang memenuhi pola pada tabel adalah ...."},
            ],
        },
        "options": opts([("A", "6"), ("B", "7"), ("C", "8"), ("D", "9"), ("E", "10")]),
        "correct_answer": "C",
        "explanation": {
            "content": txt("Kolom ketiga merupakan hasil penjumlahan kolom pertama dan kedua.\nBaris 1: 4 + 7 = 11.\nBaris 2: 9 + 6 = 15.\nBaris 3: 13 + x = 21 → x = 21 − 13 = 8."),
            "key_concept": "Deret Angka Bentuk Tabel (kolom 1 + kolom 2 = kolom 3)",
            "tip": "Jika kolom terakhir selalu lebih besar dari dua kolom awal, uji penjumlahan atau perkalian lebih dulu.",
        },
    },
    "TIU-NUM-DR-098": {
        "difficulty": "medium",
        "indicator": "Deret Angka Bentuk Tabel: pola kuadrat dan penjumlahan",
        "question": {
            "type": "mixed",
            "content": [
                {"type": "text", "value": "Amati hubungan antarkolom pada tabel bilangan berikut."},
                {"type": "table", "headers": [], "rows": [["2", "3", "7"], ["3", "5", "14"], ["4", "x", "22"]], "caption": "Tabel pola bilangan tingkat dua"},
                {"type": "text", "value": "Nilai x yang tepat untuk melengkapi tabel tersebut adalah ...."},
            ],
        },
        "options": opts([("A", "3"), ("B", "4"), ("C", "5"), ("D", "6"), ("E", "8")]),
        "correct_answer": "D",
        "explanation": {
            "content": txt("Pola setiap baris adalah (kolom 1)² + kolom 2 = kolom 3.\nBaris 1: 2² + 3 = 4 + 3 = 7.\nBaris 2: 3² + 5 = 9 + 5 = 14.\nBaris 3: 4² + x = 22 → 16 + x = 22 → x = 6."),
            "key_concept": "Deret Angka Bentuk Tabel (pola kuadrat + konstanta)",
            "tip": "Saat nilai kolom 3 melompat tajam padahal kolom 1 naik 1, curigai pangkat dua pada kolom 1.",
        },
    },
    "TIU-NUM-DR-099": {
        "difficulty": "medium",
        "indicator": "Deret Angka Bentuk Tabel: pola vertikal penjumlahan dikali dua",
        "question": {
            "type": "mixed",
            "content": [
                {"type": "text", "value": "Perhatikan tabel bilangan berikut. Pola berlaku konsisten pada setiap kolom."},
                {"type": "table", "headers": [], "rows": [["2", "4", "5"], ["3", "2", "4"], ["10", "12", "x"]], "caption": "Tabel pola vertikal 3×3"},
                {"type": "text", "value": "Nilai x yang tepat untuk menggantikan tanda x adalah ...."},
            ],
        },
        "options": opts([("A", "13"), ("B", "14"), ("C", "16"), ("D", "17"), ("E", "18")]),
        "correct_answer": "E",
        "explanation": {
            "content": txt("Pada setiap kolom berlaku: (baris 1 + baris 2) × 2 = baris 3.\nKolom 1: (2 + 3) × 2 = 10.\nKolom 2: (4 + 2) × 2 = 12.\nKolom 3: (5 + 4) × 2 = 9 × 2 = 18."),
            "key_concept": "Deret Angka Bentuk Tabel (pola vertikal)",
            "tip": "Kalau pola baris tidak tampak, langsung balik arah pengamatan ke kolom (atas ke bawah).",
        },
    },
    "TIU-NUM-DR-100": {
        "difficulty": "hard",
        "indicator": "Deret Angka Bentuk Tabel: kombinasi linear kolom",
        "question": {
            "type": "mixed",
            "content": [
                {"type": "text", "value": "Diketahui tabel angka dengan aturan pola seragam pada setiap baris sebagai berikut."},
                {"type": "table", "headers": [], "rows": [["5", "3", "13"], ["4", "7", "15"], ["6", "x", "17"]], "caption": "Tabel pola kombinasi linear 3×3"},
                {"type": "text", "value": "Nilai x yang memenuhi aturan tersebut adalah ...."},
            ],
        },
        "options": opts([("A", "5"), ("B", "6"), ("C", "7"), ("D", "8"), ("E", "9")]),
        "correct_answer": "A",
        "explanation": {
            "content": txt("Pola setiap baris adalah (2 × kolom 1) + kolom 2 = kolom 3.\nBaris 1: 2(5) + 3 = 13.\nBaris 2: 2(4) + 7 = 15.\nBaris 3: 2(6) + x = 17 → 12 + x = 17 → x = 5."),
            "key_concept": "Deret Angka Bentuk Tabel (kombinasi linear 2a + b = c)",
            "tip": "Kurangkan kolom 3 dengan kolom 2 dulu; kalau hasilnya selalu kelipatan tetap kolom 1, langsung ketemu polanya.",
        },
    },
    # 6 Optimalisasi Biaya (SC-087..090, SC-095..096)
    "TIU-NUM-SC-087": {
        "difficulty": "medium",
        "indicator": "Optimalisasi Biaya: memilih kombinasi paket pengiriman paling hemat untuk tepat 70 kg",
        "question": {
            "type": "mixed",
            "content": [
                {"type": "text", "value": "Sebuah kantor hendak mengirim tepat 70 kg dokumen melalui ekspedisi dengan pilihan tarif paket berikut."},
                {"type": "table", "headers": ["Paket", "Berat", "Tarif"], "rows": [["A", "20 kg", "Rp240.000"], ["B", "10 kg", "Rp140.000"], ["C", "5 kg", "Rp90.000"]]},
                {"type": "text", "value": "Biaya minimum untuk mengirim tepat 70 kg dokumen adalah ...."},
            ],
        },
        "options": opts([
            ("A", "Rp840.000"),
            ("B", "Rp860.000"),
            ("C", "Rp880.000"),
            ("D", "Rp900.000"),
            ("E", "Rp980.000"),
        ]),
        "correct_answer": "B",
        "explanation": {
            "content": txt("Tarif per kg:\n• Paket A: Rp240.000 ÷ 20 = Rp12.000/kg (termurah).\n• Paket B: Rp140.000 ÷ 10 = Rp14.000/kg.\n• Paket C: Rp90.000 ÷ 5 = Rp18.000/kg.\nMaksimalkan Paket A: 3 × 20 kg = 60 kg (Rp720.000). Sisa 10 kg dipenuhi 1 Paket B (Rp140.000). Total biaya minimum = Rp720.000 + Rp140.000 = Rp860.000."),
            "key_concept": "Optimalisasi Biaya (tarif per satuan berat)",
            "tip": "Hitung biaya per kg terlebih dahulu, lalu maksimalkan paket termurah selama sisa berat dapat dipenuhi bulat.",
        },
    },
    "TIU-NUM-SC-088": {
        "difficulty": "hard",
        "indicator": "Optimalisasi Biaya: memilih kombinasi kamar hotel dengan kapasitas minimal dan biaya terendah",
        "question": {
            "type": "mixed",
            "content": [
                {"type": "text", "value": "Sebuah tim beranggotakan 16 orang akan menginap selama satu malam. Hotel menyediakan tiga tipe kamar berikut."},
                {"type": "table", "headers": ["Tipe Kamar", "Kapasitas", "Tarif/malam"], "rows": [["Barak", "6 orang", "Rp420.000"], ["Keluarga", "3 orang", "Rp240.000"], ["Standar", "1 orang", "Rp150.000"]]},
                {"type": "text", "value": "Kombinasi kamar dengan kapasitas minimal 16 orang dan biaya paling rendah adalah ...."},
            ],
        },
        "options": opts([
            ("A", "2 Barak, 1 Keluarga, 1 Standar (Rp1.230.000)"),
            ("B", "3 Barak (Rp1.260.000)"),
            ("C", "2 Barak, 2 Keluarga (Rp1.320.000)"),
            ("D", "2 Barak, 4 Standar (Rp1.440.000)"),
            ("E", "5 Keluarga, 1 Standar (Rp1.350.000)"),
        ]),
        "correct_answer": "A",
        "explanation": {
            "content": txt("Bandingkan kombinasi layak untuk ≥ 16 orang:\n• 2 Barak + 1 Keluarga + 1 Standar = 12 + 3 + 1 = 16 orang → Rp840.000 + Rp240.000 + Rp150.000 = **Rp1.230.000** (paling murah).\n• 3 Barak = 18 orang → Rp1.260.000.\n• 2 Barak + 2 Keluarga = 18 orang → Rp1.320.000.\n• 5 Keluarga + 1 Standar = 16 orang → Rp1.350.000.\n• 2 Barak + 4 Standar = 16 orang → Rp1.440.000."),
            "key_concept": "Optimalisasi Biaya dengan kendala kapasitas minimum",
            "tip": "Untuk soal 'kapasitas minimal', jangan lupa cek apakah melebihi kapasitas (mis. 3 Barak) lebih murah daripada pas 16 orang!",
        },
    },
    "TIU-NUM-SC-089": {
        "difficulty": "easy",
        "indicator": "Optimalisasi Biaya: memilih paket air mineral paling ekonomis",
        "question": {
            "type": "mixed",
            "content": [
                {"type": "text", "value": "Panitia lomba membutuhkan tepat 32 botol air minum kemasan. Toko menyediakan dua pilihan paket."},
                {"type": "table", "headers": ["Paket", "Isi", "Harga"], "rows": [["Kecil", "4 botol", "Rp55.000"], ["Besar", "8 botol", "Rp95.000"]]},
                {"type": "text", "value": "Total biaya paling ekonomis untuk membeli tepat 32 botol adalah ...."},
            ],
        },
        "options": opts([
            ("A", "Rp360.000"),
            ("B", "Rp380.000"),
            ("C", "Rp400.000"),
            ("D", "Rp420.000"),
            ("E", "Rp440.000"),
        ]),
        "correct_answer": "B",
        "explanation": {
            "content": txt("Harga per botol:\n• Paket Kecil: Rp55.000 ÷ 4 = Rp13.750/botol.\n• Paket Besar: Rp95.000 ÷ 8 = Rp11.875/botol (lebih hemat).\nKarena 32 habis dibagi 8, beli 4 Paket Besar = 4 × Rp95.000 = Rp380.000."),
            "key_concept": "Optimalisasi Biaya (perbandingan harga satuan)",
            "tip": "Bila kebutuhan merupakan kelipatan paket termurah per unit, langsung ambil 100% paket tersebut.",
        },
    },
    "TIU-NUM-SC-090": {
        "difficulty": "hard",
        "indicator": "Optimalisasi Biaya: kombinasi paket souvenir tepat 100 unit",
        "question": {
            "type": "mixed",
            "content": [
                {"type": "text", "value": "Sebuah dinas perlu menyiapkan tepat 100 suvenir seminar dengan daftar harga paket berikut."},
                {"type": "table", "headers": ["Paket", "Isi", "Harga"], "rows": [["L", "30 buah", "Rp180.000"], ["M", "15 buah", "Rp110.000"], ["S", "5 buah", "Rp65.000"]]},
                {"type": "text", "value": "Kombinasi pembelian paling ekonomis untuk tepat 100 buah suvenir adalah ...."},
            ],
        },
        "options": opts([
            ("A", "3 Paket L dan 2 Paket S (Rp670.000)"),
            ("B", "2 Paket L, 2 Paket M, dan 2 Paket S (Rp710.000)"),
            ("C", "1 Paket L, 4 Paket M, dan 2 Paket S (Rp750.000)"),
            ("D", "6 Paket M dan 2 Paket S (Rp790.000)"),
            ("E", "2 Paket L dan 8 Paket S (Rp880.000)"),
        ]),
        "correct_answer": "A",
        "explanation": {
            "content": txt("Harga satuan:\n• L: Rp180.000 ÷ 30 = Rp6.000/buah (termurah).\n• M: Rp110.000 ÷ 15 ≈ Rp7.333/buah.\n• S: Rp65.000 ÷ 5 = Rp13.000/buah.\nUji maksimal L: 3 Paket L = 90 buah (Rp540.000), sisa 10 buah → 2 Paket S (Rp130.000). Total = **Rp670.000**.\nBandingkan dengan 2L + 2M + 2S = 60 + 30 + 10 = 100 → Rp360.000 + Rp220.000 + Rp130.000 = Rp710.000 (lebih mahal)."),
            "key_concept": "Optimalisasi Biaya dengan uji kombinasi",
            "tip": "Mengurangi jumlah paket termurah (L) dan menggantinya dengan paket sedang (M) hanya menghemat bila mampu menekan sisa paket termahal (S).",
        },
    },
    "TIU-NUM-SC-095": {
        "difficulty": "easy",
        "indicator": "Optimalisasi Biaya: kombinasi paket konsumsi paling ekonomis untuk tepat 100 kotak",
        "question": {
            "type": "mixed",
            "content": [
                {"type": "text", "value": "Sebuah panitia rapat membutuhkan tepat 100 kotak konsumsi. Penyedia katering menawarkan dua pilihan paket berikut."},
                {"type": "table", "headers": ["Paket", "Isi", "Harga"], "rows": [["A", "10 kotak", "Rp80.000"], ["B", "20 kotak", "Rp150.000"]]},
                {"type": "text", "value": "Kombinasi pembelian yang menghasilkan tepat 100 kotak dengan biaya paling ekonomis adalah ...."},
            ],
        },
        "options": opts([
            ("A", "10 Paket A (Rp800.000)"),
            ("B", "8 Paket A dan 1 Paket B (Rp790.000)"),
            ("C", "6 Paket A dan 2 Paket B (Rp780.000)"),
            ("D", "2 Paket A dan 4 Paket B (Rp760.000)"),
            ("E", "5 Paket B saja (Rp750.000)"),
        ]),
        "correct_answer": "E",
        "explanation": {
            "content": txt("Hitung harga per kotak:\n• Paket A: Rp80.000 ÷ 10 = Rp8.000/kotak.\n• Paket B: Rp150.000 ÷ 20 = Rp7.500/kotak (lebih murah).\nKarena 100 habis dibagi 20, gunakan paket termurah sebanyak mungkin: 5 Paket B = 100 kotak seharga 5 × Rp150.000 = Rp750.000."),
            "key_concept": "Optimalisasi Biaya berdasarkan harga satuan",
            "tip": "Selalu bandingkan harga per unit dulu, lalu maksimalkan paket berharga satuan paling murah.",
        },
    },
    "TIU-NUM-SC-096": {
        "difficulty": "medium",
        "indicator": "Optimalisasi Biaya: kombinasi tiga paket sewa kursi untuk tepat 140 kursi",
        "question": {
            "type": "mixed",
            "content": [
                {"type": "text", "value": "Panitia seminar harus menyediakan tepat 140 kursi. Vendor menawarkan tiga paket sewa berikut."},
                {"type": "table", "headers": ["Paket", "Kapasitas", "Tarif"], "rows": [["X", "25 kursi", "Rp300.000"], ["Y", "20 kursi", "Rp250.000"], ["Z", "10 kursi", "Rp135.000"]]},
                {"type": "text", "value": "Kombinasi sewa untuk tepat 140 kursi dengan biaya paling rendah adalah ...."},
            ],
        },
        "options": opts([
            ("A", "4 Paket X dan 2 Paket Y (Rp1.700.000)"),
            ("B", "4 Paket X dan 4 Paket Z (Rp1.740.000)"),
            ("C", "2 Paket X, 4 Paket Y, dan 1 Paket Z (Rp1.735.000)"),
            ("D", "7 Paket Y (Rp1.750.000)"),
            ("E", "5 Paket X, 0 Paket Y, dan 1,5 Paket Z (tidak valid)"),
        ]),
        "correct_answer": "A",
        "explanation": {
            "content": txt("Bandingkan harga per kursi:\n• X: Rp300.000 ÷ 25 = Rp12.000/kursi (paling murah).\n• Y: Rp250.000 ÷ 20 = Rp12.500/kursi.\n• Z: Rp135.000 ÷ 10 = Rp13.500/kursi.\nMaksimal Paket X agar sisa habis dibagi 20/10: 4 Paket X = 100 kursi (Rp1.200.000), sisa 40 kursi → ambil 2 Paket Y (Rp500.000). Total tepat 140 kursi dengan biaya Rp1.700.000."),
            "key_concept": "Optimalisasi Biaya dengan kendala jumlah bulat",
            "tip": "Urutkan dari harga satuan termurah, uji jumlah maksimal, dan pastikan sisa kapasitas masih dapat dipenuhi bulat.",
        },
    },
    # 6 Kecukupan Data (SC-079..080, SC-097..100)
    "TIU-NUM-SC-079": {
        "difficulty": "medium",
        "indicator": "Kecukupan Data: menentukan panjang sisi persegi dari dua pernyataan",
        "question": {
            "type": "text",
            "content": txt("Berapakah panjang sisi sebuah persegi *P*?\n\n(1) Keliling persegi *P* adalah 36 cm.\n(2) Luas persegi *P* adalah 81 cm²."),
        },
        "options": opts([
            ("A", "Pernyataan (1) saja cukup, tetapi pernyataan (2) saja tidak cukup."),
            ("B", "Pernyataan (2) saja cukup, tetapi pernyataan (1) saja tidak cukup."),
            ("C", "Kedua pernyataan bersama-sama cukup, tetapi masing-masing pernyataan saja tidak cukup."),
            ("D", "Masing-masing pernyataan (1) maupun (2) saja cukup."),
            ("E", "Kedua pernyataan, baik sendiri-sendiri maupun bersama-sama, tidak cukup."),
        ]),
        "correct_answer": "D",
        "explanation": {
            "content": txt("• Pernyataan (1) saja: 4s = 36 → s = 9 cm (nilai tunggal pasti) → **cukup**.\n• Pernyataan (2) saja: s² = 81 dan karena panjang sisi s > 0, maka s = 9 cm (nilai tunggal pasti) → **cukup**.\nJadi masing-masing pernyataan saja sudah cukup menjawab pertanyaan."),
            "key_concept": "Kecukupan Data geometri (nilai positif tunggal)",
            "tip": "Untuk besaran geometri seperti panjang/sisi, nilai selalu positif sehingga persamaan kuadrat s² = 81 hanya punya 1 jawaban sah.",
        },
    },
    "TIU-NUM-SC-080": {
        "difficulty": "hard",
        "indicator": "Kecukupan Data: menghitung selisih jumlah karyawan pria dan wanita",
        "question": {
            "type": "text",
            "content": txt("Berapakah selisih banyak pegawai pria dan wanita di Unit X?\n\n(1) Perbandingan banyak pegawai pria dan wanita adalah 3 : 2.\n(2) Jumlah pegawai pria 12 orang lebih banyak daripada pegawai wanita."),
        },
        "options": opts([
            ("A", "Pernyataan (1) saja cukup, tetapi pernyataan (2) saja tidak cukup."),
            ("B", "Pernyataan (2) saja cukup, tetapi pernyataan (1) saja tidak cukup."),
            ("C", "Kedua pernyataan bersama-sama cukup, tetapi masing-masing pernyataan saja tidak cukup."),
            ("D", "Masing-masing pernyataan (1) maupun (2) saja cukup."),
            ("E", "Kedua pernyataan, baik sendiri-sendiri maupun bersama-sama, tidak cukup."),
        ]),
        "correct_answer": "B",
        "explanation": {
            "content": txt("Pertanyaan adalah *selisih* (P − W), bukan jumlah total!\n• Pernyataan (1) saja: hanya memberi rasio 3 : 2 tanpa angka mutlak → selisih bisa 1, 2, 5, dst. → tidak cukup.\n• Pernyataan (2) saja: langsung menyatakan P − W = 12 orang → terjawab pasti → **cukup**."),
            "key_concept": "Kecukupan Data (baca tepat apa yang ditanya)",
            "tip": "Jebakan klasik: pernyataan (2) sering terlihat kurang lengkap, padahal langsung menjawab kalimat pertanyaan.",
        },
    },
    "TIU-NUM-SC-097": {
        "difficulty": "medium",
        "indicator": "Kecukupan Data: menentukan jarak tempuh kendaraan dari dua pernyataan",
        "question": {
            "type": "text",
            "content": txt("Berapakah jarak dari Kota A ke Kota B yang ditempuh oleh Budi?\n\n(1) Budi berkendara dengan kecepatan rata-rata 60 km/jam.\n(2) Budi berangkat pukul 07.00 dan tiba di Kota B pukul 10.00 tanpa berhenti."),
        },
        "options": opts([
            ("A", "Pernyataan (1) saja cukup, tetapi pernyataan (2) saja tidak cukup."),
            ("B", "Pernyataan (2) saja cukup, tetapi pernyataan (1) saja tidak cukup."),
            ("C", "Kedua pernyataan bersama-sama cukup, tetapi masing-masing pernyataan saja tidak cukup."),
            ("D", "Masing-masing pernyataan (1) maupun (2) saja cukup."),
            ("E", "Kedua pernyataan, baik sendiri-sendiri maupun bersama-sama, tidak cukup."),
        ]),
        "correct_answer": "C",
        "explanation": {
            "content": txt("Rumus jarak: s = v × t.\n• Pernyataan (1) saja: hanya tahu kecepatan (v = 60 km/jam), waktu tidak diketahui → tidak cukup.\n• Pernyataan (2) saja: hanya tahu waktu (t = 3 jam), kecepatan tidak diketahui → tidak cukup.\n• Bersama-sama: s = 60 × 3 = 180 km → **cukup**."),
            "key_concept": "Kecukupan Data (jarak = kecepatan × waktu)",
            "tip": "Tulis rumus dasarnya dulu; jika variabel yang hilang baru lengkap setelah (1) dan (2) digabung, jawabannya C.",
        },
    },
    "TIU-NUM-SC-098": {
        "difficulty": "medium",
        "indicator": "Kecukupan Data: menilai kecukupan dua pernyataan pada persoalan kapasitas transportasi",
        "question": {
            "type": "text",
            "content": txt("Sebuah sekolah mengadakan wisata edukasi untuk 240 peserta. Sekolah menyewa beberapa bus berkapasitas sama, dan setiap peserta wajib mendapat satu kursi.\n\n**Pertanyaan:** Apakah seluruh peserta dapat diangkut dalam satu kali perjalanan?\n\n(1) Pihak sekolah menyewa tidak lebih dari 5 bus.\n(2) Setiap bus memiliki kapasitas 45 penumpang."),
        },
        "options": opts([
            ("A", "Pernyataan (1) saja cukup, tetapi pernyataan (2) saja tidak cukup."),
            ("B", "Pernyataan (2) saja cukup, tetapi pernyataan (1) saja tidak cukup."),
            ("C", "Kedua pernyataan bersama-sama cukup, tetapi masing-masing pernyataan saja tidak cukup."),
            ("D", "Masing-masing pernyataan (1) maupun (2) saja cukup."),
            ("E", "Kedua pernyataan, baik sendiri-sendiri maupun bersama-sama, tidak cukup."),
        ]),
        "correct_answer": "C",
        "explanation": {
            "content": txt("• Pernyataan (1) saja: jumlah bus ≤ 5, kapasitas tiap bus tidak diketahui → tidak cukup.\n• Pernyataan (2) saja: kapasitas 45 kursi/bus, jumlah bus tidak diketahui → tidak cukup.\n• Bersama-sama: kapasitas maksimum = 5 × 45 = 225 kursi < 240 peserta, sehingga jawabannya pasti **tidak dapat**.\nDalam soal kecukupan data, jawaban 'pasti tidak' tetap dinilai **cukup**."),
            "key_concept": "Kecukupan Data (jawaban pasti ya/tidak)",
            "tip": "Cukup berarti pertanyaan terjawab pasti (baik 'ya' maupun 'tidak').",
        },
    },
    "TIU-NUM-SC-099": {
        "difficulty": "medium",
        "indicator": "Kecukupan Data: persamaan linear dua variabel dengan bentuk kelipatan",
        "question": {
            "type": "text",
            "content": txt("Berapakah nilai dari **2x + 3y**?\n\n(1) 4x + 6y = 30\n(2) x − y = 2"),
        },
        "options": opts([
            ("A", "Pernyataan (1) saja cukup, tetapi pernyataan (2) saja tidak cukup."),
            ("B", "Pernyataan (2) saja cukup, tetapi pernyataan (1) saja tidak cukup."),
            ("C", "Kedua pernyataan bersama-sama cukup, tetapi masing-masing pernyataan saja tidak cukup."),
            ("D", "Masing-masing pernyataan (1) maupun (2) saja cukup."),
            ("E", "Kedua pernyataan, baik sendiri-sendiri maupun bersama-sama, tidak cukup."),
        ]),
        "correct_answer": "A",
        "explanation": {
            "content": txt("• Pernyataan (1) saja: bagi kedua ruas dengan 2 → 2x + 3y = 15 → **cukup**.\n• Pernyataan (2) saja: x − y = 2 menghasilkan tak hingga nilai 2x + 3y berbeda → tidak cukup.\nJadi hanya pernyataan (1) saja yang cukup."),
            "key_concept": "Kecukupan Data aljabar (kelipatan persamaan)",
            "tip": "Jangan langsung mengira 2 variabel selalu butuh 2 persamaan — cek dulu apakah pertanyaan merupakan kelipatan dari salah satu pernyataan.",
        },
    },
    "TIU-NUM-SC-100": {
        "difficulty": "hard",
        "indicator": "Kecukupan Data: memastikan ambang batas rata-rata empat ujian",
        "question": {
            "type": "text",
            "content": txt("Apakah rata-rata nilai 4 kali ujian Rina minimal **80**?\n\n(1) Tiga ujian pertama Rina bernilai 82, 85, dan 78.\n(2) Nilai ujian keempat Rina adalah 76."),
        },
        "options": opts([
            ("A", "Pernyataan (1) saja cukup, tetapi pernyataan (2) saja tidak cukup."),
            ("B", "Pernyataan (2) saja cukup, tetapi pernyataan (1) saja tidak cukup."),
            ("C", "Kedua pernyataan bersama-sama cukup, tetapi masing-masing pernyataan saja tidak cukup."),
            ("D", "Masing-masing pernyataan (1) maupun (2) saja cukup."),
            ("E", "Kedua pernyataan, baik sendiri-sendiri maupun bersama-sama, tidak cukup."),
        ]),
        "correct_answer": "C",
        "explanation": {
            "content": txt("Target total minimal: 4 × 80 = 320.\n• Pernyataan (1) saja: 82 + 85 + 78 = 245 (ujian ke-4 belum diketahui) → tidak cukup.\n• Pernyataan (2) saja: hanya tahu ujian ke-4 = 76 → tidak cukup.\n• Bersama-sama: total = 245 + 76 = 321 (rata-rata 80,25 ≥ 80) → terjawab pasti **ya**."),
            "key_concept": "Kecukupan Data rata-rata (konversi ke total nilai)",
            "tip": "Ubah pertanyaan rata-rata menjadi total nilai (n × rata-rata) agar lebih cepat dan bebas salah hitung.",
        },
    },
}

# ============================================================
# 3. TIU Verbal — Penalaran Induktif modern (8 items: IN-068..075)
# ============================================================
tiu_vrb_patches = {
    "TIU-VRB-IN-068": {
        "difficulty": "easy",
        "indicator": "Penalaran Induktif: simpulan hati-hati dari pola kebiasaan membaca sebelum rapat",
        "question": {
            "type": "text",
            "content": txt("Dalam dua bulan terakhir, tim yang menerima bahan rapat sehari sebelum pertemuan cenderung menyelesaikan diskusi 20 menit lebih cepat dibandingkan tim yang baru membaca bahan saat rapat dimulai.\n\nSimpulan yang paling tepat adalah ...."),
        },
        "options": opts([
            ("A", "Pembagian bahan rapat sehari sebelumnya pasti menghapus seluruh perbedaan pendapat."),
            ("B", "Pemberian bahan lebih awal kemungkinan membantu mempercepat jalannya diskusi rapat."),
            ("C", "Tim yang membaca saat rapat dimulai tidak pernah menghasilkan keputusan yang tepat."),
            ("D", "Semua rapat tanpa bahan tertulis selalu berlangsung lebih dari dua jam."),
            ("E", "Durasi rapat hanya ditentukan oleh kecepatan membaca masing-masing anggota tim."),
        ]),
        "correct_answer": "B",
        "explanation": {
            "content": txt("Pengamatan hanya menunjukkan kecenderungan selama dua bulan. Opsi B menggunakan kata proporsional (*kemungkinan membantu*). Opsi lain terlalu mutlak (*pasti, tidak pernah, selalu, hanya*)."),
            "key_concept": "Penalaran Induktif (proporsional terhadap bukti)",
            "tip": "Coret opsi berklaim mutlak (*pasti, semua, selalu, satu-satunya*).",
        },
    },
    "TIU-VRB-IN-069": {
        "difficulty": "medium",
        "indicator": "Penalaran Induktif: simpulan dari tren keluhan layanan pasca-penggunaan formulir daring",
        "question": {
            "type": "text",
            "content": txt("Sejak tiga kelurahan mengganti formulir kertas dengan formulir daring berpanduan singkat, jumlah perbaikan berkas karena salah isi turun rata-rata 35% selama satu kuartal.\n\nPernyataan yang paling didukung data tersebut adalah ...."),
        },
        "options": opts([
            ("A", "Penggunaan formulir daring berpanduan singkat berpotensi menurunkan kesalahan pengisian berkas."),
            ("B", "Formulir kertas tidak boleh lagi digunakan di seluruh kelurahan di Indonesia."),
            ("C", "Seluruh warga di tiga kelurahan tersebut sudah mahir menggunakan perangkat digital."),
            ("D", "Kesalahan pengisian berkas akan menjadi nol persen pada kuartal berikutnya."),
            ("E", "Jumlah petugas loket dapat langsung dikurangi sebanyak 35%."),
        ]),
        "correct_answer": "A",
        "explanation": {
            "content": txt("Sampel hanya tiga kelurahan dan satu kuartal. Opsi A (*berpotensi menurunkan*) tepat menggambarkan temuan induktif tanpa memperluas klaim melampaui data."),
            "key_concept": "Penalaran Induktif (hindari overgeneralisasi sampel kecil)",
            "tip": "Jangan menyamakan penurunan 35% kesalahan berkas dengan penurunan 35% kebutuhan pegawai.",
        },
    },
    "TIU-VRB-IN-070": {
        "difficulty": "medium",
        "indicator": "Penalaran Induktif: mengevaluasi hubungan jadwal istirahat dan tingkat ketelitian",
        "question": {
            "type": "text",
            "content": txt("Hasil pengamatan di empat shift layanan data menunjukkan bahwa petugas yang mengambil jeda istirahat singkat setiap dua jam mencatat lebih sedikit salah ketik dibandingkan petugas yang bekerja terus-menerus tanpa jeda selama empat jam.\n\nSimpulan yang paling logis berdasarkan informasi tersebut adalah ...."),
        },
        "options": opts([
            ("A", "Bekerja tanpa jeda selalu menyebabkan kesalahan fatal pada sistem informasi."),
            ("B", "Jeda istirahat singkat berkala berpotensi membantu menjaga ketelitian kerja."),
            ("C", "Semakin lama jam istirahat, semakin tinggi pula volume input data harian."),
            ("D", "Empat jam kerja adalah batas maksimal manusia mampu memproses data."),
            ("E", "Petugas yang sering salah ketik pasti tidak mengambil jeda istirahat."),
        ]),
        "correct_answer": "B",
        "explanation": {
            "content": txt("Pola menunjukkan korelasi positif antara jeda berkala dan lebih sedikitnya salah ketik. Opsi B (*berpotensi membantu menjaga ketelitian*) paling akurat dan hati-hati."),
            "key_concept": "Penalaran Induktif (korelasi vs klaim mutlak)",
            "tip": "Hati-hati pada kebalikan logika (opsi E): data tidak menyebut penyebab tunggal salah ketik.",
        },
    },
    "TIU-VRB-IN-071": {
        "difficulty": "medium",
        "indicator": "Penalaran Induktif: menyimpulkan tren dari survei kepuasan pasca-pelatihan singkat",
        "question": {
            "type": "text",
            "content": txt("Dari sepuluh peserta baru yang mengikuti sesi praktik langsung selama 90 menit, delapan orang mampu menyelesaikan tugas pengolahan tabel secara mandiri pada hari pertama kerja.\n\nSimpulan yang paling tepat dari pernyataan tersebut adalah ...."),
        },
        "options": opts([
            ("A", "Dua peserta yang belum mandiri tidak memiliki minat belajar."),
            ("B", "Sesi praktik langsung mungkin efektif mempercepat kesiapan sebagian besar peserta baru."),
            ("C", "Semua peserta baru yang mengikuti pelatihan 90 menit pasti langsung mahir."),
            ("D", "Pelatihan teori tidak memberikan manfaat apa pun bagi pegawai baru."),
            ("E", "Delapan puluh persen seluruh pegawai di instansi sudah mahir mengolah tabel."),
        ]),
        "correct_answer": "B",
        "explanation": {
            "content": txt("8 dari 10 menunjukkan sebagian besar peserta sampel kecil terbantu. Opsi B tepat membatasi simpulan pada kata *mungkin efektif* dan *sebagian besar peserta baru*."),
            "key_concept": "Penalaran Induktif (batas generalisasi)",
            "tip": "80% dari sampel 10 peserta tidak boleh disamakan dengan 80% seluruh instansi.",
        },
    },
    "TIU-VRB-IN-072": {
        "difficulty": "hard",
        "indicator": "Penalaran Induktif: mengidentifikasi kesimpulan yang tidak melebihi bukti numerik",
        "question": {
            "type": "text",
            "content": txt("Sebuah perpustakaan daerah mencatat peningkatan kunjungan pelajar sebesar 25% setelah membuka sudut baca santai dan memperpanjang jam buka hingga pukul 20.00.\n\nPernyataan yang paling akurat sebagai simpulan induktif adalah ...."),
        },
        "options": opts([
            ("A", "Perubahan fasilitas dan jam layanan cenderung beriringan dengan naiknya kunjungan pelajar."),
            ("B", "Peningkatan kunjungan pasti semata-mata disebabkan oleh sudut baca santai."),
            ("C", "Membuka perpustakaan hingga tengah malam akan menaikkan kunjungan sebesar 50%."),
            ("D", "Sebelum ada sudut baca santai, pelajar sama sekali tidak pernah mengunjungi perpustakaan."),
            ("E", "Kunjungan masyarakat umum juga otomatis meningkat sebesar 25%."),
        ]),
        "correct_answer": "A",
        "explanation": {
            "content": txt("Dua perubahan dilakukan bersamaan sehingga kita tidak bisa memisahkan penyebab tunggal (opsi B salah). Opsi A tepat menyatakan keduanya *cenderung beriringan* dengan kenaikan kunjungan pelajar."),
            "key_concept": "Penalaran Induktif (variabel ganda bersamaan)",
            "tip": "Saat dua intervensi terjadi serentak, tolak opsi yang menunjuk satu faktor sebagai penyebab tunggal.",
        },
    },
    "TIU-VRB-IN-073": {
        "difficulty": "medium",
        "indicator": "Penalaran Induktif: simpulan proporsional dari konsistensi belajar harian",
        "question": {
            "type": "text",
            "content": txt("Seorang guru mengamati bahwa siswa yang belajar 30 menit setiap hari cenderung meraih nilai lebih baik dibandingkan siswa yang belajar beberapa jam sekaligus menjelang ujian, meskipun total waktu belajar keduanya relatif sama.\n\nSimpulan yang paling tepat berdasarkan pengamatan tersebut adalah ...."),
        },
        "options": opts([
            ("A", "Total durasi belajar sama sekali tidak memengaruhi hasil ujian siswa."),
            ("B", "Siswa yang belajar rutin selalu memiliki kemampuan akademik lebih tinggi sejak awal."),
            ("C", "Belajar lebih dari 30 menit per hari pasti menurunkan konsentrasi siswa."),
            ("D", "Konsistensi pembagian waktu belajar kemungkinan turut memengaruhi hasil belajar siswa."),
            ("E", "Semua siswa yang belajar sistem kebut semalam akan gagal memenuhi nilai kelulusan."),
        ]),
        "correct_answer": "D",
        "explanation": {
            "content": txt("Data hanya menunjukkan kecenderungan (*cenderung*, bukan kepastian mutlak). Opsi D memakai kata *kemungkinan turut memengaruhi*. Opsi lain melakukan overgeneralisasi."),
            "key_concept": "Penalaran Induktif (hindari overgeneralisasi)",
            "tip": "Pilih simpulan yang proporsional dengan bukti.",
        },
    },
    "TIU-VRB-IN-074": {
        "difficulty": "medium",
        "indicator": "Penalaran Induktif: tren penurunan pertanyaan berulang di ruang tunggu layanan",
        "question": {
            "type": "text",
            "content": txt("Setelah memasang papan petunjuk alur visual di ruang tunggu, sebuah loket layanan mencatat penurunan jumlah pertanyaan berulang dari pengunjung selama tiga bulan berturut-turut.\n\nSimpulan yang paling didukung oleh informasi tersebut adalah ...."),
        },
        "options": opts([
            ("A", "Papan petunjuk visual kemungkinan membantu pengunjung memahami alur layanan lebih mandiri."),
            ("B", "Petugas informasi tidak lagi dibutuhkan di seluruh loket layanan publik."),
            ("C", "Seluruh pengunjung pasti lebih menyukai papan visual dibandingkan bertanya langsung."),
            ("D", "Kualitas pelayanan loket meningkat dua kali lipat sejak papan tersebut dipasang."),
            ("E", "Sebelum papan dipasang, tidak ada pengunjung yang memahami prosedur layanan."),
        ]),
        "correct_answer": "A",
        "explanation": {
            "content": txt("Fakta pengamatan hanya menunjukkan korelasi selama tiga bulan. Opsi A paling proporsional tanpa menambah klaim angka atau penghapusan peran petugas."),
            "key_concept": "Penalaran Induktif (korelasi vs kausalitas tunggal)",
            "tip": "Tolak opsi yang menambah angka baru yang tidak disebut teks.",
        },
    },
    "TIU-VRB-IN-075": {
        "difficulty": "hard",
        "indicator": "Penalaran Induktif: evaluasi simpulan dari uji coba simulasi risiko aplikasi",
        "question": {
            "type": "text",
            "content": txt("Dari enam proyek peluncuran aplikasi daerah, empat proyek yang melakukan simulasi gangguan sebelum rilis hanya mengalami sedikit kendala teknis pada minggu pertama, sedangkan dua proyek tanpa simulasi mengalami gangguan berulang.\n\nPernyataan yang paling tepat disimpulkan adalah ...."),
        },
        "options": opts([
            ("A", "Simulasi gangguan menjamin aplikasi bebas dari segala kerusakan permanen."),
            ("B", "Dua proyek yang tidak melakukan simulasi dikerjakan oleh tim yang tidak kompeten."),
            ("C", "Pelaksanaan simulasi gangguan sebelum rilis berpotensi menekan risiko kendala awal."),
            ("D", "Kendala teknis setelah minggu pertama tidak mungkin terjadi pada keempat proyek tersebut."),
            ("E", "Jumlah anggota tim adalah satu-satunya penyebab gangguan berulang pada aplikasi."),
        ]),
        "correct_answer": "C",
        "explanation": {
            "content": txt("Sampel hanya enam proyek sehingga tidak dapat menjamin hasil mutlak maupun menyimpulkan kompetensi tim. Opsi C (*berpotensi menekan risiko kendala awal*) paling tepat."),
            "key_concept": "Penalaran Induktif (generalisasi terbatas dari sampel kecil)",
            "tip": "Semakin kecil sampel, semakin hati-hati kata penghubung pada jawaban benar.",
        },
    },
}

# ============================================================
# 4. TWK Nasionalisme — 8 S.ndal-style reasoning items
# ============================================================
twk_nas_patches = {
    "TWK-NAS-055": {
        "difficulty": "medium",
        "indicator": "Menganalisis kecerdasan taktis W.R. Supratman dalam menjaga agenda persatuan di Kongres Pemuda II",
        "question": {
            "type": "text",
            "content": txt("Pada penutupan Kongres Pemuda II tahun 1928, W.R. Supratman memainkan melodi lagu *Indonesia Raya* menggunakan biola tanpa menyanyikan syairnya di tengah pengawasan ketat aparat kolonial Belanda. Makna nasionalisme dari tindakan tersebut adalah ...."),
        },
        "options": opts([
            ("A", "Kompromi diplomatis agar organisasi pemuda mendapat pendanaan dari pemerintah kolonial."),
            ("B", "Kepatuhan prosedural terhadap aturan kolonial tanpa upaya memperjuangkan persatuan."),
            ("C", "Kecerdasan taktis untuk tetap menanamkan simbol persatuan tanpa membubarkan kongres."),
            ("D", "Penyesuaian estetika musik supaya lagu terdengar lebih modern bagi peserta muda."),
            ("E", "Penghindaran tanggung jawab atas risiko politik yang dihadapi panitia kongres."),
        ]),
        "correct_answer": "C",
        "explanation": {
            "content": txt("**Makna Konseptual:** Nasionalisme matang memadukan keteguhan ideal dengan strategi adaptif agar tujuan persatuan tetap tercapai.\n**Bukti Historis:** Aparat kolonial siap membubarkan Kongres Pemuda II jika lirik bernada perlawanan dinyanyikan. Dengan biola tanpa syair, *Indonesia Raya* tetap diperdengarkan dan disepakati sebagai lagu kebangsaan tanpa memicu pembubaran.\n**Relevansi Masa Kini:** Dalam ruang kerja maupun diplomasi, ASN perlu cerdas membaca regulasi dan risiko demi menjaga kepentingan bangsa."),
            "key_concept": "Nasionalisme strategis (Kongres Pemuda II)",
            "tip": "Bedakan sikap taktis yang melindungi tujuan besar bangsa (benar) dari sikap kompromi yang mengorbankan prinsip.",
        },
    },
    "TWK-NAS-056": {
        "difficulty": "medium",
        "indicator": "Menafsirkan makna peci hitam sebagai simbol identitas pergerakan nasional masa kolonial",
        "question": {
            "type": "text",
            "content": txt("Ir. Soekarno memopulerkan pemakaian peci hitam di kalangan tokoh pergerakan nasional pada masa kolonial Belanda. Secara sosiologis dan historis, makna kebangsaan utama di balik simbol tersebut adalah ...."),
        },
        "options": opts([
            ("A", "Penegasan jati diri antikolonial dan simbol persatuan rakyat lintas golongan."),
            ("B", "Kewajiban keagamaan yang hanya berlaku bagi satu kelompok etnis tertentu."),
            ("C", "Penyesuaian mode pakaian Barat agar sejajar dengan pejabat kolonial."),
            ("D", "Pembeda status sosial antara tokoh terpelajar dan pekerja lapangan."),
            ("E", "Strategi pemasaran produk konveksi dalam negeri untuk pasar ekspor."),
        ]),
        "correct_answer": "A",
        "explanation": {
            "content": txt("**Makna Konseptual:** Identitas nasional lahir ketika simbol budaya lokal diangkat menjadi penanda martabat bersama.\n**Bukti Historis:** Soekarno memaknai peci hitam—yang lekat dengan rakyat jelata—sebagai simbol kemerdekaan batin, kesetaraan, dan identitas kebangsaan Indonesia melampaui sekat daerah.\n**Relevansi Masa Kini:** Menjaga simbol dan produk identitas bangsa memperkuat kepercayaan diri kolektif."),
            "key_concept": "Identitas nasional sebagai simbol antikolonial",
            "tip": "Kata kunci soal simbol kebangsaan: *jati diri*, *kesetaraan lintas golongan*, dan *persatuan nasional*.",
        },
    },
    "TWK-NAS-057": {
        "difficulty": "hard",
        "indicator": "Menghubungkan perjuangan organisasi Putri Mardika (1912) dengan kontribusi perempuan masa kini",
        "question": {
            "type": "text",
            "content": txt("Organisasi Putri Mardika berdiri pada tahun 1912 dengan fokus memajukan pendidikan agar perempuan pribumi mampu hidup setara dan berdaya. Nilai napak tilas gerakan tersebut yang paling relevan bagi pembangunan bangsa masa kini adalah ...."),
        },
        "options": opts([
            ("A", "Menjadikan pendidikan perempuan semata-mata sebagai sarana kompetisi pribadi di luar negeri."),
            ("B", "Mendorong akses pendidikan dan kemandirian berpikir agar perempuan berkontribusi setara di ruang publik."),
            ("C", "Membatasi peran perempuan hanya pada kegiatan kebudayaan tanpa keterlibatan kebijakan publik."),
            ("D", "Menghapus seluruh kearifan lokal karena dianggap menghambat kemajuan teknologi."),
            ("E", "Mengutamakan kelompok perempuan perkotaan dan mengabaikan akses pendidikan wilayah tertinggal."),
        ]),
        "correct_answer": "B",
        "explanation": {
            "content": txt("**Makna Konseptual:** Kebangkitan nasional menuntut pemberdayaan seluruh warga negara tanpa diskriminasi gender.\n**Bukti Historis:** Putri Mardika (didirikan 1912 dengan dukungan tokoh Budi Utomo) membuka beasiswa, penerbitan, dan ruang diskursus pendidikan bagi perempuan pribumi.\n**Relevansi Masa Kini:** Kesadaran berbangsa diwujudkan melalui kesetaraan akses pendidikan dan partisipasi substantif perempuan dalam pembangunan."),
            "key_concept": "Pergerakan nasional dan kesetaraan pendidikan",
            "tip": "Pilih opsi yang menghubungkan nilai sejarah dengan kontribusi inklusif di ruang publik masa kini.",
        },
    },
    "TWK-NAS-058": {
        "difficulty": "hard",
        "indicator": "Menganalisis perubahan strategi pergerakan nasional dari kedaerahan menuju organisasi modern",
        "question": {
            "type": "text",
            "content": txt("Setelah tahun 1908, perlawanan bangsa Indonesia bergeser dari perjuangan fisik kedaerahan menuju organisasi modern yang terstruktur dan berorientasi persatuan nasional. Faktor konseptual utama yang membuat pola baru ini lebih efektif adalah ...."),
        },
        "options": opts([
            ("A", "Hilangnya peran pemimpin lokal dalam memotivasi masyarakat di daerah."),
            ("B", "Ketergantungan penuh pada dukungan militer negara tetangga."),
            ("C", "Kemampuan menghimpun kesadaran kolektif lintas daerah dengan visi kemerdekaan yang sama."),
            ("D", "Berakhirnya kebijakan kolonial di bidang pendidikan dan administrasi."),
            ("E", "Pergeseran tujuan perjuangan dari kemerdekaan menjadi perluasan wilayah dagang."),
        ]),
        "correct_answer": "C",
        "explanation": {
            "content": txt("**Makna Konseptual:** Perjuangan kedaerahan mudah dipatahkan politik adu domba (*divide et impera*). Organisasi modern melahirkan kesadaran nasional bersama.\n**Bukti Historis:** Budi Utomo (1908), Sarekat Islam, Indische Partij, hingga Sumpah Pemuda (1928) menyatukan tujuan merdeka lintas suku, agama, dan wilayah.\n**Relevansi Masa Kini:** Sinergi lintas instansi jauh lebih kuat dibanding ego sektoral."),
            "key_concept": "Kesadaran berbangsa lintas daerah",
            "tip": "Ciri era kebangkitan nasional: *organisasi terstruktur*, *visi nasional*, *mengatasi ego kedaerahan*.",
        },
    },
    "TWK-NAS-059": {
        "difficulty": "medium",
        "indicator": "Menghubungkan makna Ikrar Sumpah Pemuda dengan kebijakan penggunaan bahasa Indonesia di ruang publik",
        "question": {
            "type": "text",
            "content": txt("Pada Kongres Pemuda II tahun 1928, para pemuda memilih bahasa Melayu sebagai dasar bahasa persatuan Indonesia alih-alih bahasa daerah dengan penutur terbanyak saat itu. Alasan nasionalis utama di balik pilihan tersebut adalah ...."),
        },
        "options": opts([
            ("A", "Bahasa daerah terbesar tidak memiliki kosakata yang cukup untuk komunikasi lisan."),
            ("B", "Bahasa Melayu telah lama berfungsi sebagai *lingua franca* lintas daerah dan lebih egaliter tanpa tingkatan sosial kaku."),
            ("C", "Pemerintah kolonial mewajibkan seluruh organisasi pemuda memakai bahasa Melayu."),
            ("D", "Tidak ada peserta Kongres Pemuda II yang menguasai bahasa daerah asalnya."),
            ("E", "Bahasa Melayu dipilih semata-mata agar mudah diterjemahkan ke bahasa Eropa."),
        ]),
        "correct_answer": "B",
        "explanation": {
            "content": txt("**Makna Konseptual:** Nasionalisme sejati tidak memaksakan dominasi kelompok mayoritas, melainkan memilih instrumen yang paling adil dan menyatukan.\n**Bukti Historis:** Bahasa Melayu telah menjadi bahasa perhubungan (*lingua franca*) di pelabuhan Nusantara dan relatif egaliter tanpa strata bahasa yang kaku, sehingga mudah diterima seluruh suku.\n**Relevansi Masa Kini:** ASN harus mengutamakan bahasa pemersatu yang inklusif dalam pelayanan publik."),
            "key_concept": "Nasionalisme bahasa (pilihan egaliter)",
            "tip": "Kata kunci pemilihan bahasa Indonesia: *lingua franca*, *egaliter*, dan *persatuan tanpa dominasi suku*.",
        },
    },
    "TWK-NAS-060": {
        "difficulty": "hard",
        "indicator": "Menganalisis sikap kebangsaan Ki Hadjar Dewantara dalam Taman Siswa sebagai perlawanan kultural",
        "question": {
            "type": "text",
            "content": txt("Melalui Taman Siswa (1922), Ki Hadjar Dewantara memilih jalur pendidikan kebangsaan tanpa bergantung pada subsidi pemerintah kolonial. Strategi tersebut mencerminkan prinsip nasionalisme karena ...."),
        },
        "options": opts([
            ("A", "Menolak segala bentuk ilmu pengetahuan modern dari luar negeri."),
            ("B", "Membangun kemandirian intelektual dan karakter merdeka bangsa dari bawah tanpa tunduk pada agenda kolonial."),
            ("C", "Membatasi akses pendidikan hanya bagi kalangan bangsawan Jawa."),
            ("D", "Mempersiapkan lulusan agar langsung menjadi pegawai administrasi Belanda."),
            ("E", "Menghindari partisipasi masyarakat dalam mendanai sekolah rakyat."),
        ]),
        "correct_answer": "B",
        "explanation": {
            "content": txt("**Makna Konseptual:** Kemerdekaan politik membutuhkan kemandirian berpikir dan jati diri budaya.\n**Bukti Historis:** Taman Siswa berdiri pada 3 Juli 1922 dengan prinsip *Tut Wuri Handayani* dan menolak subsidi kolonial agar kurikulumnya bebas membina jiwa merdeka.\n**Relevansi Masa Kini:** Pembangunan SDM unggul berakar pada kemandirian karakter sekaligus keterbukaan terhadap ilmu pengetahuan."),
            "key_concept": "Nasionalisme kultural dan kemandirian pendidikan",
            "tip": "Perlawanan terhadap penjajahan tidak selalu bersenjata—pendidikan dan kebudayaan adalah fondasi kesadaran bangsa.",
        },
    },
    "TWK-NAS-089": {
        "difficulty": "medium",
        "indicator": "Menghubungkan diplomasi Roem-Royen dan KAA 1955 dengan prinsip politik luar negeri bebas aktif",
        "question": {
            "type": "text",
            "content": txt("Penyelenggaraan Konferensi Asia-Afrika (KAA) di Bandung tahun 1955 memperlihatkan nasionalisme Indonesia dalam skala global karena ...."),
        },
        "options": opts([
            ("A", "Menempatkan Indonesia sebagai sekutu militer tetap salah satu blok adidaya."),
            ("B", "Mewujudkan amanat pembukaan konstitusi untuk ikut menghapus penjajahan dan mendorong perdamaian dunia."),
            ("C", "Menutup seluruh kerja sama perdagangan dengan negara di luar kawasan Asia."),
            ("D", "Meminta negara-negara Asia dan Afrika meniru sistem pemerintahan Indonesia secara seragam."),
            ("E", "Mengutamakan kepentingan ekonomi sesaat di atas solidaritas kemerdekaan bangsa lain."),
        ]),
        "correct_answer": "B",
        "explanation": {
            "content": txt("**Makna Konseptual:** Nasionalisme Indonesia bukan chauvinisme sempit, melainkan kebangsaan yang berkemanusiaan dan cinta perdamaian.\n**Bukti Historis:** KAA 1955 (18–24 April 1955) melahirkan Dasasila Bandung yang meneguhkan prinsip kesetaraan kedaulatan dan antikolonialisme di tengah Perang Dingin.\n**Relevansi Masa Kini:** Prinsip *bebas aktif* menjaga kedaulatan sekaligus peran konstruktif Indonesia di forum dunia."),
            "key_concept": "Nasionalisme global (Dasasila Bandung)",
            "tip": "Nasionalisme Indonesia selalu sejalan dengan amanat Pembukaan UUD 1945 alinea ke-4 (*ikut melaksanakan ketertiban dunia*).",
        },
    },
    "TWK-NAS-090": {
        "difficulty": "hard",
        "indicator": "Menganalisis makna Deklarasi Djuanda (1957) bagi keutuhan wilayah dan persatuan bangsa",
        "question": {
            "type": "text",
            "content": txt("Melalui Deklarasi Djuanda tanggal 13 Desember 1957, Indonesia menegaskan laut di antara pulau-pulau sebagai bagian dari wilayah kedaulatan, bukan pemisah. Nilai persatuan bangsa yang terkandung dalam langkah tersebut adalah ...."),
        },
        "options": opts([
            ("A", "Menjadikan seluruh laut dunia berada di bawah pengawasan tunggal pemerintah Indonesia."),
            ("B", "Melarang seluruh kapal dagang asing melintas tanpa alasan di perairan internasional."),
            ("C", "Menghapus sekat geografis antar-pulau sehingga terwujud satu kesatuan wilayah, politik, dan ekonomi."),
            ("D", "Mengurangi peran pemerintah daerah pesisir dalam pengelolaan sumber daya kelautan."),
            ("E", "Memisahkan aturan hukum darat dan laut menjadi dua negara yang berbeda."),
        ]),
        "correct_answer": "C",
        "explanation": {
            "content": txt("**Makna Konseptual:** Wawasan Nusantara memandang darat, laut, dan udara sebagai satu kesatuan utuh (*tanah air*).\n**Bukti Historis:** Deklarasi Djuanda 1957 mengakhiri kantong-kantong laut bebas di tengah kepulauan Indonesia dan kelak diakui internasional melalui UNCLOS 1982.\n**Relevansi Masa Kini:** Menjaga konektivitas maritim adalah kunci pemerataan ekonomi dan keutuhan NKRI."),
            "key_concept": "Wawasan Nusantara (Deklarasi Djuanda 1957)",
            "tip": "Kata kunci Deklarasi Djuanda: *laut sebagai penghubung*, bukan pemisah pulau.",
        },
    },
}

# ============================================================
# 5. TWK Empat Konsensus — 8 S.ndal-style reasoning items
# ============================================================
twk_ek_patches = {
    "TWK-EK-064": {
        "difficulty": "medium",
        "indicator": "Menerapkan nilai kemanusiaan yang adil dan beradab pada penyelesaian sengketa antardesa",
        "question": {
            "type": "text",
            "content": txt("Dua desa bertikai soal batas pemanfaatan air sungai untuk irigasi. Setelah melalui dialog, keduanya sepakat mencari penyelesaian damai yang menjamin hak kebutuhan dasar warga kedua belah pihak. Mekanisme yang paling sesuai dengan nilai **kemanusiaan yang adil dan beradab** adalah ...."),
        },
        "options": opts([
            ("A", "Membiarkan desa yang lebih besar menguasai seluruh aliran air selama musim kemarau."),
            ("B", "Menetapkan pembagian air secara adil dan proporsional tanpa merendahkan martabat salah satu pihak."),
            ("C", "Menutup akses air bagi desa di hilir hingga seluruh tuntutan desa hulu dipenuhi."),
            ("D", "Memindahkan konflik ke media sosial agar mendapat tekanan publik terhadap desa lawan."),
            ("E", "Menghentikan seluruh aktivitas irigasi permanen meskipun merugikan ketahanan pangan warga."),
        ]),
        "correct_answer": "B",
        "explanation": {
            "content": txt("**Makna Konseptual:** Sila ke-2 (*Kemanusiaan yang Adil dan Beradab*) menempatkan penghormatan martabat manusia dan keadilan proporsional sebagai dasar penyelesaian konflik.\n**Penerapan Kasus:** Pembagian air yang adil dan tanpa dominasi menjamin hak hidup warga kedua desa sekaligus menjaga hubungan beradab.\n**Pembeda dengan Sila ke-4:** Sila ke-4 menyoroti *proses musyawarah mufakatnya*, sedangkan Sila ke-2 menyoroti *nilai keadilan dan martabat manusia* dalam substansi kesepakatan."),
            "key_concept": "Sila ke-2: keadilan dan martabat manusia",
            "tip": "Fokus *martabat/hak dasar/adil-beradab* → Sila ke-2; fokus *proses musyawarah/voting* → Sila ke-4.",
        },
    },
    "TWK-EK-065": {
        "difficulty": "hard",
        "indicator": "Menganalisis keseimbangan pembangunan infrastruktur dan hak masyarakat adat sesuai Sila ke-5",
        "question": {
            "type": "text",
            "content": txt("Pemerintah merencanakan pembangunan bendungan strategis nasional di wilayah yang sebagian dihuni masyarakat adat. Pendekatan kebijakan yang paling selaras dengan **Pancasila sebagai paradigma pembangunan berkeadilan sosial** adalah ...."),
        },
        "options": opts([
            ("A", "Melaksanakan proyek secara sepihak demi mengejar target percepatan anggaran tahunan."),
            ("B", "Membatalkan seluruh pembangunan infrastruktur tanpa mengkaji kebutuhan air masyarakat luas."),
            ("C", "Melibatkan masyarakat adat sejak perencanaan, menjamin ganti untung layak, dan memulihkan ruang hidupnya."),
            ("D", "Menyerahkan seluruh keputusan ganti rugi kepada kontraktor swasta tanpa pengawasan negara."),
            ("E", "Mengalihkan proyek ke provinsi lain tanpa melakukan kajian dampak sosial dan lingkungan."),
        ]),
        "correct_answer": "C",
        "explanation": {
            "content": txt("**Makna Konseptual:** Sila ke-5 (*Keadilan Sosial bagi Seluruh Rakyat Indonesia*) menuntut pembangunan nasional tidak mengorbankan kelompok rentan atau masyarakat adat.\n**Penerapan Kasus:** Partisipasi sejak awal, perlindungan hak, dan pemulihan ruang hidup menjaga keseimbangan antara proyek publik dan keadilan sosial."),
            "key_concept": "Sila ke-5: pembangunan berkeadilan sosial",
            "tip": "Jawaban Sila ke-5 menyeimbangkan *kepentingan umum* dengan *perlindungan hak kelompok terdampak*.",
        },
    },
    "TWK-EK-164": {
        "difficulty": "medium",
        "indicator": "Menghubungkan prinsip negara kesatuan desentralistik (Pasal 18 UUD 1945) dengan sinergi pusat-daerah",
        "question": {
            "type": "text",
            "content": txt("Dalam sistem NKRI, pemerintah daerah memiliki kewenangan otonomi luas, namun urusan tertentu tetap menjadi kewenangan pemerintah pusat. Makna konstitusional dari pembagian tersebut adalah ...."),
        },
        "options": opts([
            ("A", "Daerah berhak melepaskan diri bila tidak sepakat dengan kebijakan fiskal nasional."),
            ("B", "Otonomi diberikan agar pelayanan lebih dekat ke rakyat sekaligus menjaga keutuhan kebijakan nasional."),
            ("C", "Pemerintah pusat tidak lagi bertanggung jawab atas pemerataan pembangunan antarprovinsi."),
            ("D", "Setiap daerah bebas mencetak mata uang dan menjalin pakta pertahanan sendiri."),
            ("E", "Seluruh kebijakan daerah wajib menunggu izin teknis harian dari kementerian."),
        ]),
        "correct_answer": "B",
        "explanation": {
            "content": txt("**Makna Konseptual:** NKRI menganut *negara kesatuan dengan desentralisasi*, bukan federalisme maupun sentralisasi absolut.\n**Dasar Konstitusi:** Pasal 18 UUD 1945 menjamin otonomi seluas-luasnya kecuali urusan pemerintahan yang oleh undang-undang ditentukan sebagai urusan Pemerintah Pusat.\n**Relevansi Masa Kini:** Kebijakan efektif memadukan kecepatan lokal dengan standar persatuan nasional."),
            "key_concept": "NKRI desentralistik (Pasal 18 UUD 1945)",
            "tip": "Otonomi daerah bertujuan mempercepat pelayanan *di dalam* bingkai NKRI, bukan membentuk negara bagian.",
        },
    },
    "TWK-EK-165": {
        "difficulty": "hard",
        "indicator": "Menganalisis peran keadilan fiskal antardaerah dalam memperkuat integrasi NKRI",
        "question": {
            "type": "text",
            "content": txt("Suatu provinsi kaya sumber daya alam menuntut seluruh penerimaan daerah tersebut disimpan tanpa kontribusi bagi pemerataan wilayah tertinggal. Respons yang paling mencerminkan semangat **NKRI** adalah ...."),
        },
        "options": opts([
            ("A", "Mengabulkan tuntutan sepenuhnya agar provinsi penghasil terpisah dari sistem nasional."),
            ("B", "Menerapkan dana bagi hasil yang adil sekaligus menjaga solidaritas fiskal lintas daerah dalam satu negara."),
            ("C", "Menghapus seluruh hak bagi hasil daerah penghasil sumber daya alam."),
            ("D", "Menghentikan pemanfaatan sumber daya alam di provinsi tersebut secara permanen."),
            ("E", "Menyerahkan seluruh pengelolaan sumber daya kepada perusahaan asing."),
        ]),
        "correct_answer": "B",
        "explanation": {
            "content": txt("**Makna Konseptual:** Persatuan NKRI berdiri di atas keadilan sekaligus solidaritas antardaerah.\n**Penerapan:** Daerah penghasil tetap memperoleh porsi adil atas kontribusinya, sementara sebagian penerimaan negara mendanai pemerataan layanan dasar di seluruh Indonesia."),
            "key_concept": "Solidaritas fiskal dalam NKRI",
            "tip": "Tolak dua ekstrem (daerah ambil semua / pusat ambil semua); pilih formula *adil dan berimbang*.",
        },
    },
    "TWK-EK-197": {
        "difficulty": "medium",
        "indicator": "Membedakan asimilasi paksa dan integrasi Bhinneka Tunggal Ika dalam pengelolaan keberagaman",
        "question": {
            "type": "text",
            "content": txt("Seorang pemimpin unit kerja mengusulkan penghapusan seluruh perayaan tradisi lokal karyawan agar suasana kantor tampak seragam. Evaluasi yang paling tepat berdasarkan prinsip **Bhinneka Tunggal Ika** adalah ...."),
        },
        "options": opts([
            ("A", "Usulan tepat karena keseragaman adalah satu-satunya syarat persatuan tim."),
            ("B", "Usulan keliru karena persatuan dalam Bhinneka Tunggal Ika dirawat lewat penghormatan perbedaan, bukan penyeragaman."),
            ("C", "Usulan tepat selama tidak ada karyawan yang berani menyampaikan keberatan."),
            ("D", "Usulan keliru karena karyawan seharusnya bekerja di unit terpisah berdasarkan suku."),
            ("E", "Usulan tepat jika tradisi yang dihapus hanya milik kelompok minoritas."),
        ]),
        "correct_answer": "B",
        "explanation": {
            "content": txt("**Makna Konseptual:** *Bhinneka Tunggal Ika* berarti *unity in diversity*—bukan *uniformity* (penyeragaman paksa) dan bukan *segregation* (pemisahan berdasarkan identitas).\n**Relevansi Masa Kini:** Ruang kerja ASN harus inklusif, profesional, dan menghargai identitas kultural dalam batas etika bersama."),
            "key_concept": "Bhinneka Tunggal Ika vs penyeragaman paksa",
            "tip": "Penyeragaman (hapus perbedaan) dan segregasi (pisahkan kelompok) sama-sama bertentangan dengan Bhinneka Tunggal Ika.",
        },
    },
    "TWK-EK-198": {
        "difficulty": "medium",
        "indicator": "Menerapkan toleransi aktif Bhinneka Tunggal Ika dalam pelayanan publik multikultural",
        "question": {
            "type": "text",
            "content": txt("Sebuah instansi pelayanan publik melayani masyarakat dari beragam latar belakang bahasa daerah dan keyakinan. Praktik kerja yang paling mencerminkan **Bhinneka Tunggal Ika** adalah ...."),
        },
        "options": opts([
            ("A", "Memberikan antrean prioritas kepada warga yang satu daerah asal dengan petugas."),
            ("B", "Menetapkan standar pelayanan yang setara sambil menyediakan bantuan informasi ramah bagi warga berkebutuhan bahasa khusus."),
            ("C", "Menolak melayani warga yang tidak fasih menggunakan istilah teknis birokrasi."),
            ("D", "Memisahkan loket pelayanan berdasarkan agama atau suku pemohon."),
            ("E", "Menyampaikan informasi hanya melalui satu komunitas lokal tertentu."),
        ]),
        "correct_answer": "B",
        "explanation": {
            "content": txt("**Makna Konseptual:** Toleransi aktif di sektor publik berarti memastikan standar layanan *setara* sekaligus akses *inklusif* tanpa diskriminasi.\n**Penerapan:** Membantu warga memahami prosedur tanpa membeda-bedakan latar belakang mewujudkan persatuan dalam keberagaman."),
            "key_concept": "Bhinneka Tunggal Ika dalam pelayanan publik",
            "tip": "Cari opsi yang memadukan *kesetaraan standar* dengan *dukungan inklusif*.",
        },
    },
    "TWK-EK-199": {
        "difficulty": "hard",
        "indicator": "Menghubungkan keberagaman anggota BPUPKI dengan makna Bhinneka Tunggal Ika dalam perumusan negara",
        "question": {
            "type": "text",
            "content": txt("Menurut arsip *Risalah Sidang BPUPKI*, keanggotaan sidang perumusan dasar negara mencakup tokoh golongan nasionalis, Islam, pendidikan/budaya, hingga peranakan Tionghoa. Fakta historis tersebut mencerminkan prinsip Bhinneka Tunggal Ika karena ...."),
        },
        "options": opts([
            ("A", "Menunjukkan ruang perumusan negara sejak awal bersifat inklusif dan bebas sekat etnis maupun agama."),
            ("B", "Membuktikan hanya satu golongan ideologi yang boleh mengusulkan rancangan konstitusi."),
            ("C", "Menandakan keputusan kenegaraan ditentukan sepenuhnya oleh pemerintah kolonial."),
            ("D", "Mengharuskan seluruh anggota melepas latar belakang budaya asalnya sebelum bersidang."),
            ("E", "Membatasi partisipasi tokoh daerah agar sidang berlangsung lebih singkat."),
        ]),
        "correct_answer": "A",
        "explanation": {
            "content": txt("**Makna Konseptual:** *Bhinneka Tunggal Ika* berarti keberagaman bukan hambatan, melainkan modal dasar berdirinya republik.\n**Bukti Historis:** Dalam sidang BPUPKI (Mei–Juli 1945), tokoh seperti Ir. Soekarno, Drs. Moh. Hatta, Ki Bagus Hadikusumo, Ki Hadjar Dewantara, hingga perwakilan peranakan Tionghoa duduk dalam satu forum perumusan negara.\n**Relevansi Masa Kini:** Perumusan kebijakan publik yang baik membuka ruang aspirasi lintas latar belakang."),
            "key_concept": "Bhinneka Tunggal Ika dalam sejarah BPUPKI",
            "tip": "Inklusivitas sejak masa perumusan negara membuktikan republik dibangun di atas konsensus lintas golongan.",
        },
    },
    "TWK-EK-200": {
        "difficulty": "hard",
        "indicator": "Menafsirkan kalimat 'Tan Hana Dharma Mangrwa' pada Kakawin Sutasoma dalam konteks negara modern",
        "question": {
            "type": "text",
            "content": txt("Semboyan *Bhinneka Tunggal Ika* dalam *Kakawin Sutasoma* karya Mpu Tantular diakhiri ungkapan *Tan Hana Dharma Mangrwa* (tidak ada kebenaran yang mendua). Makna filosofis ungkapan tersebut dalam penyelesaian perbedaan pandangan kebangsaan adalah ...."),
        },
        "options": opts([
            ("A", "Setiap perbedaan pendapat harus diselesaikan dengan membungkam suara minoritas."),
            ("B", "Kebenaran tunggal hanya dimiliki oleh kelompok yang paling banyak jumlah anggotanya."),
            ("C", "Keragaman jalan dan latar belakang tetap bermuara pada tujuan moral serta persatuan bangsa yang satu."),
            ("D", "Seluruh budaya daerah wajib diseragamkan agar tidak memunculkan tafsir berbeda."),
            ("E", "Konstitusi tidak perlu mengakomodasi nilai-nilai luhur masyarakat yang beragam."),
        ]),
        "correct_answer": "C",
        "explanation": {
            "content": txt("**Makna Konseptual:** *Tan Hana Dharma Mangrwa* menegaskan bahwa di balik ragam keyakinan, suku, dan tradisi (*bhinneka*), nilai kebenaran luhur dan tujuan bersama tetap satu (*tunggal*).\n**Bukti Historis:** Mpu Tantular menulis *Kakawin Sutasoma* pada masa Majapahit untuk merukunkan ajaran Siwa dan Buddha dalam satu harmoni kenegaraan.\n**Relevansi Masa Kini:** Di masyarakat majemuk, ASN mengelola perbedaan lewat dialog setara demi satu kepentingan bangsa."),
            "key_concept": "Filosofi Tan Hana Dharma Mangrwa",
            "tip": "Bhinneka Tunggal Ika berarti kesatuan tujuan di atas keberagaman, bukan penyeragaman.",
        },
    },
}

# ============================================================
# 6. Apply all patches cleanly
# ============================================================
def apply_patches(filename, patch_map):
    path = DATA / filename
    items = json.loads(path.read_text(encoding="utf-8"))
    found = set()
    for q in items:
        qid = q["id"]
        if qid in patch_map:
            q.update(patch_map[qid])
            found.add(qid)
    missing = set(patch_map.keys()) - found
    assert not missing, f"Missing IDs in {filename}: {missing}"
    path.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Patched {len(found)} items in {filename}")


apply_patches("tiu_numerik.json", tiu_num_patches)
apply_patches("tiu_verbal.json", tiu_vrb_patches)
apply_patches("twk_nasionalisme.json", twk_nas_patches)
apply_patches("twk_konsensus.json", twk_ek_patches)

# Fix TWK-BI answer leak in stem (5 items)
bi_path = DATA / "twk_bahasa_indonesia.json"
bi_items = json.loads(bi_path.read_text(encoding="utf-8"))
bi_fixed = 0
for q in bi_items:
    if q["id"] in ("TWK-BI-074", "TWK-BI-080", "TWK-BI-086", "TWK-BI-092", "TWK-BI-098"):
        for b in q["question"]["content"]:
            if b.get("type") == "text":
                old_val = b["value"]
                b["value"] = b["value"].replace(
                    "padanan baku untuk *efektivitas* dan *kreativitas*",
                    "padanan baku dari istilah asing *effectiveness* dan *creativity*",
                )
                assert b["value"] != old_val, f"Replace missed on {q['id']}: {old_val}"
        bi_fixed += 1
assert bi_fixed == 5, f"Expected 5 TWK-BI leak fixes, got {bi_fixed}"
bi_path.write_text(json.dumps(bi_items, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Fixed answer leak in {bi_fixed} items in twk_bahasa_indonesia.json")

# Fix TKP-PR-063..067 missing per-option score mirror (5 items)
pr_path = DATA / "tkp_profesionalisme.json"
pr_items = json.loads(pr_path.read_text(encoding="utf-8"))
pr_fixed = 0
for q in pr_items:
    if q["id"] in ("TKP-PR-063", "TKP-PR-064", "TKP-PR-065", "TKP-PR-066", "TKP-PR-067"):
        oscores = q["option_scores"]
        for o in q["options"]:
            o["score"] = oscores[o["id"]]
        pr_fixed += 1
assert pr_fixed == 5, f"Expected 5 TKP-PR score sync fixes, got {pr_fixed}"
pr_path.write_text(json.dumps(pr_items, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Synced per-option score in {pr_fixed} items in tkp_profesionalisme.json")
