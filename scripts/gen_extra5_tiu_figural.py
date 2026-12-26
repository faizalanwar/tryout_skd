"""Generate 40 extra unique TIU Figural questions + local SVGs for TRYOUT-26..TRYOUT-30:
- 15 Analogi Gambar (TIU-FIG-AN-076..090)
- 15 Serial Gambar (TIU-FIG-SR-076..090)
- 10 Penalaran Matriks (TIU-FIG-MX-051..060)
Reuses exact vector primitives from generate_tiu_figural.py without overwriting items 1..200.
"""
import html
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate_tiu_figural as gf  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "scripts" / "data" / "extra_5" / "tiu_figural_extra.json"
OUT.parent.mkdir(parents=True, exist_ok=True)
rng = random.Random(20263003)
gf.rng = rng  # keep option shuffle deterministic for extra batch


def make_cell(shape, rot=0, fill_mode="none", dot_pos=None, dots=0, inner_shape=None, inner_fill="none", dash=""):
    cx, cy = 48, 48
    s = gf.draw_shape(shape, cx, cy, 26, rot, gf.fill_color(fill_mode), gf.DARK, 2.5, dash)
    if inner_shape:
        s += gf.draw_shape(inner_shape, cx, cy, 12, rot, gf.fill_color(inner_fill), gf.DARK if fill_mode != "dark" else "#FFFFFF", 2.0)
    if dot_pos is not None:
        s += gf.draw_corner_dot(0, 0, 96, dot_pos, gf.TEAL)
    if dots > 0:
        s += gf.draw_dots(cx, cy, dots, 3.6, "#FFFFFF" if fill_mode in ("dark", "teal") else gf.DARK, 11.5)
    return s


def save_q_exp(qid, q_svg, exp_svg):
    return gf.save_svg(f"{qid}_q.svg", q_svg), gf.save_svg(f"{qid}_exp.svg", exp_svg)


def gen_analogi_extra():
    items = []
    # 15 unique rotation+fill+dot analogy items using shapes/angles not identical to 1..75
    combos = [
        ("diamond", 0, "none", 0, "hexagon", 0, "teal", 1, "Berubah arsiran jadi teal & titik geser +1 sudut"),
        ("pentagon", 0, "light", 1, "star", 0, "dark", 2, "Berubah arsiran jadi gelap & titik geser +1 sudut"),
        ("arrow", 45, "none", 0, "lshape", 90, "teal", 0, "Rotasi +90° searah jarum jam & terisi teal"),
        ("tshape", 90, "light", 2, "arrow", 180, "dark", 2, "Rotasi +90° & berubah arsiran gelap"),
        ("circle", 0, "none", 0, "square", 0, "none", 0, "Tambahan 2 titik di dalam bangun"),
        ("triangle", 0, "teal", 3, "diamond", 0, "teal", 3, "Arsiran dibalik menjadi kosong & titik +2 sudut"),
        ("hexagon", 0, "dark", 0, "pentagon", 0, "dark", 0, "Garis tepi berubah putus-putus & titik di sudut 1"),
        ("plus", 0, "none", 1, "star", 0, "none", 1, "Rotasi +45° & arsiran menjadi light"),
        ("lshape", 0, "teal", 2, "tshape", 180, "light", 2, "Rotasi +180° & arsiran menjadi kosong"),
        ("square", 0, "light", 0, "triangle", 0, "light", 0, "Tambahan bangun segitiga kecil di tengah"),
        ("pentagon", 0, "none", 0, "hexagon", 0, "none", 0, "Jumlah titik bertambah +1 & arsiran teal"),
        ("arrow", 270, "dark", 1, "triangle", 180, "dark", 1, "Rotasi +90° & arsiran menjadi kosong"),
        ("diamond", 0, "none", 2, "circle", 0, "none", 2, "Jumlah titik bertambah +2 & sudut geser +1"),
        ("tshape", 0, "teal", 3, "plus", 0, "teal", 3, "Rotasi +45° & garis menjadi putus-putus"),
        ("star", 0, "light", 1, "pentagon", 0, "light", 1, "Berubah arsiran gelap & titik bergeser diagonal"),
    ]
    for i, (s1, r1, f1, d1, s2, r2, f2, d2, rule) in enumerate(combos):
        qid = f"TIU-FIG-AN-{76 + i:03d}"
        if i in (0, 1):
            A = make_cell(s1, r1, f1, d1)
            B = make_cell(s1, r1, f2, (d1 + 1) % 4)
            C = make_cell(s2, r2, f1, d2)
            D = make_cell(s2, r2, f2, (d2 + 1) % 4)
            dists = [
                make_cell(s2, r2, f1, (d2 + 1) % 4),
                make_cell(s2, r2, f2, d2),
                make_cell(s2, r2, "light", (d2 + 2) % 4),
                make_cell(s2, r2, f2, (d2 + 3) % 4),
            ]
        elif i in (2, 3, 8, 11):
            dr = 180 if i == 8 else 90
            nf = "none" if i in (8, 11) else f2
            A = make_cell(s1, r1, f1, d1)
            B = make_cell(s1, (r1 + dr) % 360, nf, d1)
            C = make_cell(s2, r2, f1, d2)
            D = make_cell(s2, (r2 + dr) % 360, nf, d2)
            dists = [
                make_cell(s2, r2, nf, d2),
                make_cell(s2, (r2 + dr) % 360, f1, d2),
                make_cell(s2, (r2 + 270) % 360, nf, d2),
                make_cell(s2, (r2 + dr) % 360, "light", (d2 + 1) % 4),
            ]
        elif i in (4, 10, 12):
            inc = 1 if i == 10 else 2
            b_fill = "teal" if i == 10 else f1
            b_dp = (d1 + 1) % 4 if i == 12 else d1
            d_dp = (d2 + 1) % 4 if i == 12 else d2
            A = make_cell(s1, r1, f1, d1, dots=1)
            B = make_cell(s1, r1, b_fill, b_dp, dots=1 + inc)
            C = make_cell(s2, r2, f1, d2, dots=2)
            D = make_cell(s2, r2, b_fill, d_dp, dots=2 + inc)
            dists = [
                make_cell(s2, r2, b_fill, d_dp, dots=2 + inc - 1),
                make_cell(s2, r2, f1, d_dp, dots=2 + inc + 1),
                make_cell(s2, r2, "dark", (d_dp + 1) % 4, dots=2 + inc),
                make_cell(s2, r2, b_fill, (d_dp + 2) % 4, dots=1),
            ]
        elif i in (5, 9, 14):
            if i == 5:
                A = make_cell(s1, r1, "teal", d1)
                B = make_cell(s1, r1, "none", (d1 + 2) % 4)
                C = make_cell(s2, r2, "teal", d2)
                D = make_cell(s2, r2, "none", (d2 + 2) % 4)
                dists = [
                    make_cell(s2, r2, "teal", (d2 + 2) % 4),
                    make_cell(s2, r2, "none", (d2 + 1) % 4),
                    make_cell(s2, r2, "dark", (d2 + 2) % 4),
                    make_cell(s2, r2, "none", d2),
                ]
            elif i == 9:
                A = make_cell(s1, r1, f1, d1)
                B = make_cell(s1, r1, f1, d1, inner_shape="triangle", inner_fill="teal")
                C = make_cell(s2, r2, f1, d2)
                D = make_cell(s2, r2, f1, d2, inner_shape="triangle", inner_fill="teal")
                dists = [
                    make_cell(s2, r2, f1, d2, inner_shape="circle", inner_fill="teal"),
                    make_cell(s2, r2, f1, d2, inner_shape="triangle", inner_fill="none"),
                    make_cell(s2, r2, "dark", d2, inner_shape="triangle", inner_fill="none"),
                    make_cell(s2, r2, f1, (d2 + 1) % 4, inner_shape="square", inner_fill="teal"),
                ]
            else:
                A = make_cell(s1, r1, f1, d1)
                B = make_cell(s1, r1, "dark", (d1 + 2) % 4)
                C = make_cell(s2, r2, f1, d2)
                D = make_cell(s2, r2, "dark", (d2 + 2) % 4)
                dists = [
                    make_cell(s2, r2, "teal", (d2 + 2) % 4),
                    make_cell(s2, r2, "dark", (d2 + 1) % 4),
                    make_cell(s2, r2, f1, (d2 + 2) % 4),
                    make_cell(s2, r2, "dark", d2),
                ]
        else:  # 6, 7, 13
            dash = "6,4" if i in (6, 13) else ""
            rot_d = 45 if i in (7, 13) else 0
            nf = "light" if i == 7 else f1
            dp_off = 1 if i == 6 else 0
            A = make_cell(s1, r1, f1, d1)
            B = make_cell(s1, (r1 + rot_d) % 360, nf, (d1 + dp_off) % 4, dash=dash)
            C = make_cell(s2, r2, f1, d2)
            D = make_cell(s2, (r2 + rot_d) % 360, nf, (d2 + dp_off) % 4, dash=dash)
            dists = [
                make_cell(s2, r2, nf, (d2 + dp_off + 2) % 4, dash=dash),
                make_cell(s2, (r2 + rot_d) % 360, nf, (d2 + dp_off) % 4, dash="" if dash else "6,4"),
                make_cell(s2, (r2 + rot_d + 180) % 360, "teal" if nf != "teal" else "light", (d2 + dp_off + 1) % 4, dash=dash),
                make_cell(s2, (r2 + rot_d) % 360, "none" if nf != "none" else "light", (d2 + dp_off) % 4, dash=dash),
            ]

        q_inner = (
            gf.cell_box(16, 20, 96, A)
            + f'<text x="128" y="76" text-anchor="middle" font-size="24" font-weight="bold" fill="{gf.TEAL}">:</text>'
            + gf.cell_box(144, 20, 96, B)
            + f'<text x="272" y="75" text-anchor="middle" font-size="26" font-weight="bold" fill="{gf.DARK}">::</text>'
            + gf.cell_box(304, 20, 96, C)
            + f'<text x="416" y="76" text-anchor="middle" font-size="24" font-weight="bold" fill="{gf.TEAL}">:</text>'
            + gf.cell_box(432, 20, 96, "", qmark=True)
        )
        e_inner = (
            gf.cell_box(18, 22, 82, A, inner_size=96)
            + f'<line x1="106" y1="63" x2="128" y2="63" stroke="{gf.TEAL}" stroke-width="2.5"/>'
            + gf.cell_box(142, 22, 82, B, highlight=True, inner_size=96)
            + gf.cell_box(274, 22, 82, C, inner_size=96)
            + f'<line x1="362" y1="63" x2="384" y2="63" stroke="{gf.TEAL}" stroke-width="2.5"/>'
            + gf.cell_box(398, 22, 82, D, highlight=True, inner_size=96)
            + f'<text x="250" y="132" text-anchor="middle" font-size="12" font-weight="bold" fill="{gf.DARK}">Pola: {html.escape(rule)}</text>'
        )
        q_src, exp_src = save_q_exp(qid, gf.svg_wrap(q_inner, 544, 148, gf.BG_Q), gf.svg_wrap(e_inner, 500, 150, gf.BG_Q))
        opts, ans = gf.make_options(D, dists, qid)
        items.append({
            "id": qid,
            "category": "TIU",
            "competency": "Figural",
            "subcompetency": "Analogi Gambar",
            "indicator": "Mengidentifikasi hubungan transformasi pasangan gambar dan menerapkannya",
            "type": "multiple_choice",
            "difficulty": "easy" if i < 5 else ("hard" if i >= 11 else "medium"),
            "question": {"type": "mixed", "content": [
                {"type": "text", "value": "Perhatikan hubungan gambar 1 dan 2, lalu tentukan gambar ke-4 yang memiliki hubungan serupa terhadap gambar 3."},
                {"type": "image", "src": q_src, "alt": f"Analogi gambar {qid}"},
            ]},
            "options": opts,
            "correct_answer": ans,
            "explanation": {
                "content": [
                    {"type": "text", "value": f"Perubahan dari Gambar 1 ke 2: **{rule}**. Terapkan aturan yang sama pada Gambar 3 sehingga diperoleh opsi **{ans}**."},
                    {"type": "image", "src": exp_src, "alt": f"Pembahasan {qid}"},
                ],
                "key_concept": "Analogi transformasi figural",
                "tip": "Urai perubahan satu elemen per satu (bentuk, arah rotasi, arsiran, posisi titik).",
            },
            "source_basis": "derived_practice",
            "reference_note": "SVG vektor lokal deterministik (TRYOUT-26..30)",
            "status": "READY",
        })
    return items


def gen_serial_extra():
    items = []
    shapes = ["arrow", "triangle", "lshape", "tshape", "diamond", "pentagon", "hexagon", "square", "pentagon", "star", "plus", "arrow", "lshape", "tshape", "diamond"]
    fills = ["none", "teal", "light", "dark"]
    for i in range(15):
        qid = f"TIU-FIG-SR-{76 + i:03d}"
        sh = shapes[i]
        mode = i % 3
        if mode == 0:
            # Rotate +45° or +90° + dot steps +1
            step = 45 if i % 2 == 0 else 90
            start_r = (i * 45) % 360
            fl = fills[i % len(fills)]
            frames = [make_cell(sh, (start_r + k * step) % 360, fl, (i + k) % 4) for k in range(5)]
            rule = f"Rotasi +{step}° & titik geser +1 sudut tiap langkah"
            dists = [
                make_cell(sh, (start_r + 3 * step) % 360, fl, (i + 4) % 4),
                make_cell(sh, (start_r + 4 * step) % 360, fl, (i + 3) % 4),
                make_cell(sh, (start_r + 5 * step) % 360, fl, (i + 4) % 4),
                make_cell(sh, (start_r + 4 * step) % 360, "dark" if fl != "dark" else "none", (i + 4) % 4),
            ]
        elif mode == 1:
            # Dot count increases 1 -> 2 -> 3 -> 4 -> 5 + alternating fill
            fl_a = "none" if i % 2 == 0 else "light"
            fl_b = "teal" if i % 2 == 0 else "dark"
            frames = [make_cell(sh, (i * 30) % 360, fl_a if k % 2 == 0 else fl_b, dots=k + 1) for k in range(5)]
            rule = "Titik bertambah +1 tiap langkah & arsiran bergantian"
            dists = [
                make_cell(sh, (i * 30) % 360, fl_b, dots=5),
                make_cell(sh, (i * 30) % 360, fl_a, dots=4),
                make_cell(sh, (i * 30) % 360, fl_a, dots=6),
                make_cell(sh, (i * 30 + 90) % 360, fl_a, dots=5),
            ]
        else:
            # Polygon progression or fill cycle + corner dot
            fl_seq = ["none", "light", "teal", "dark"]
            off = i % 4
            frames = [make_cell(sh, (i * 45 + k * 45) % 360, fl_seq[(off + k) % 4], (off + k) % 4) for k in range(5)]
            rule = "Arsiran siklus 4 warna, rotasi +45°, & titik +1 sudut"
            dists = [
                make_cell(sh, (i * 45 + 4 * 45) % 360, fl_seq[(off + 3) % 4], (off + 4) % 4),
                make_cell(sh, (i * 45 + 4 * 45) % 360, fl_seq[(off + 4) % 4], (off + 3) % 4),
                make_cell(sh, (i * 45 + 4 * 45) % 360, fl_seq[(off + 2) % 4], (off + 1) % 4),
                make_cell(sh, (i * 45 + 4 * 45) % 360, fl_seq[(off + 1) % 4], (off + 2) % 4),
            ]

        q_inner = "".join(
            gf.cell_box(16 + k * 102, 20, 88, frames[k], inner_size=96)
            for k in range(4)
        ) + gf.cell_box(16 + 4 * 102, 20, 88, "", qmark=True)
        e_inner = "".join(
            gf.cell_box(14 + k * 98, 22, 84, frames[k], highlight=(k == 4), inner_size=96)
            for k in range(5)
        ) + f'<text x="256" y="130" text-anchor="middle" font-size="12" font-weight="bold" fill="{gf.DARK}">Pola: {html.escape(rule)}</text>'
        q_src, exp_src = save_q_exp(qid, gf.svg_wrap(q_inner, 532, 136, gf.BG_Q), gf.svg_wrap(e_inner, 512, 148, gf.BG_Q))
        opts, ans = gf.make_options(frames[4], dists, qid)
        items.append({
            "id": qid,
            "category": "TIU",
            "competency": "Figural",
            "subcompetency": "Serial Gambar",
            "indicator": "Memprediksi gambar kelima dari deret pola perubahan visual",
            "type": "multiple_choice",
            "difficulty": "easy" if i < 5 else ("hard" if i >= 11 else "medium"),
            "question": {"type": "mixed", "content": [
                {"type": "text", "value": "Amati urutan perubahan empat gambar berikut. Pilih gambar ke-5 yang paling tepat."},
                {"type": "image", "src": q_src, "alt": f"Serial gambar {qid}"},
            ]},
            "options": opts,
            "correct_answer": ans,
            "explanation": {
                "content": [
                    {"type": "text", "value": f"Aturan deret: **{rule}**. Langkah ke-5 menghasilkan opsi **{ans}**."},
                    {"type": "image", "src": exp_src, "alt": f"Pembahasan {qid}"},
                ],
                "key_concept": "Serial pola visual berulang",
                "tip": "Lacak satu fitur pada satu waktu (hanya titik, lalu hanya rotasi, lalu hanya arsiran).",
            },
            "source_basis": "derived_practice",
            "reference_note": "SVG vektor lokal deterministik (TRYOUT-26..30)",
            "status": "READY",
        })
    return items


def gen_matriks_extra():
    items = []
    # 10 distinct 3x3 matrices (5 dot-addition rows + 5 Latin-square shape/fill)
    for i in range(10):
        qid = f"TIU-FIG-MX-{51 + i:03d}"
        if i < 5:
            sh = ["square", "circle", "diamond", "pentagon", "hexagon"][i]
            fl = ["none", "light", "teal", "none", "light"][i]
            counts = [
                [1 + (i % 2), 2, 3 + (i % 2)],
                [2, 1 + (i % 3), 3 + (i % 3)],
                [1, 3 + (i % 2), 4 + (i % 2)],
            ]
            grid = [[make_cell(sh, 0, fl, dots=counts[r][c]) for c in range(3)] for r in range(3)]
            ans_c = counts[2][2]
            correct_cell = grid[2][2]
            dists = [
                make_cell(sh, 0, fl, dots=max(1, ans_c - 1)),
                make_cell(sh, 0, fl, dots=ans_c + 1),
                make_cell(sh, 0, fl, dots=max(1, ans_c - 2)),
                make_cell(sh, 0, "dark", dots=ans_c),
            ]
            rule = "Jumlah titik kolom 1 + kolom 2 = kolom 3"
        else:
            sh_set = [["triangle", "square", "circle"], ["diamond", "pentagon", "hexagon"], ["star", "plus", "circle"], ["square", "diamond", "triangle"], ["hexagon", "circle", "star"]][i - 5]
            fl_set = ["none", "teal", "light"]
            # Latin square for shape and fill shifted by row
            grid = [
                [make_cell(sh_set[(c + r) % 3], 0, fl_set[(c + 2 * r) % 3]) for c in range(3)]
                for r in range(3)
            ]
            correct_cell = grid[2][2]
            c_sh = sh_set[(2 + 2) % 3]
            c_fl = fl_set[(2 + 4) % 3]
            dists = [
                make_cell(sh_set[0], 0, c_fl),
                make_cell(c_sh, 0, fl_set[(fl_set.index(c_fl) + 1) % 3]),
                make_cell(sh_set[1], 0, fl_set[(fl_set.index(c_fl) + 2) % 3]),
                make_cell(c_sh, 0, "dark"),
            ]
            rule = "Setiap baris & kolom memuat tepat 1 tiap bentuk dan 1 tiap arsiran"

        def render_mat(reveal):
            parts = []
            for r in range(3):
                for c in range(3):
                    is_last = r == 2 and c == 2
                    inner = "" if (is_last and not reveal) else grid[r][c]
                    parts.append(gf.cell_box(18 + c * 92, 18 + r * 92, 82, inner, highlight=(is_last and reveal), qmark=(is_last and not reveal), inner_size=96))
            return gf.svg_wrap("".join(parts), 302, 302 if not reveal else 326, gf.BG_Q) if not reveal else gf.svg_wrap(
                "".join(parts) + f'<text x="151" y="314" text-anchor="middle" font-size="11" font-weight="bold" fill="{gf.DARK}">{html.escape(rule[:48])}</text>',
                302, 326, gf.BG_Q,
            )

        q_src, exp_src = save_q_exp(qid, render_mat(False), render_mat(True))
        opts, ans = gf.make_options(correct_cell, dists, qid)
        items.append({
            "id": qid,
            "category": "TIU",
            "competency": "Figural",
            "subcompetency": "Penalaran Matriks",
            "indicator": "Melengkapi sel matriks figural 3×3 sesuai aturan baris dan kolom",
            "type": "multiple_choice",
            "difficulty": "medium" if i < 6 else "hard",
            "question": {"type": "mixed", "content": [
                {"type": "text", "value": "Amati aturan pada baris dan kolom matriks 3×3 berikut. Tentukan gambar pengganti tanda tanya (?)."},
                {"type": "image", "src": q_src, "alt": f"Matriks figural {qid}"},
            ]},
            "options": opts,
            "correct_answer": ans,
            "explanation": {
                "content": [
                    {"type": "text", "value": f"Aturan matriks: **{rule}**. Maka sel kanan bawah yang tepat adalah opsi **{ans}**."},
                    {"type": "image", "src": exp_src, "alt": f"Pembahasan {qid}"},
                ],
                "key_concept": "Penalaran matriks 3×3",
                "tip": "Pastikan pola berlaku konsisten pada baris 1 dan baris 2 sebelum menentukan baris 3.",
            },
            "source_basis": "derived_practice",
            "reference_note": "SVG vektor lokal deterministik (TRYOUT-26..30)",
            "status": "READY",
        })
    return items


def main():
    all_items = gen_analogi_extra() + gen_serial_extra() + gen_matriks_extra()
    assert len(all_items) == 40, f"Got {len(all_items)}"
    OUT.write_text(json.dumps(all_items, ensure_ascii=False, indent=2), encoding="utf-8")
    from collections import Counter
    print(f"Wrote {len(all_items)} items to {OUT}")
    print("Subcomps:", dict(Counter(q["subcompetency"] for q in all_items)))
    print("Ans dist:", dict(sorted(Counter(q["correct_answer"] for q in all_items).items())))


if __name__ == "__main__":
    main()
