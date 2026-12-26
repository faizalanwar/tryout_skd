"""
Generator 200 soal TIU Figural SKD CPNS 2026 (KepmenPANRB No. 674 Tahun 2026)
- 75 Analogi Gambar (A : B :: C : ?)
- 75 Serial Gambar (1 -> 2 -> 3 -> 4 -> ?)
- 50 Penalaran Matriks (3x3 grid -> cell [2][2] = ?)

Menghasilkan:
- public/assets/figural/<id>_q.svg (gambar soal)
- public/assets/figural/<id>_opt_A.svg ... E.svg (5 opsi gambar berbeda secara kanonis)
- public/assets/figural/<id>_exp.svg (diagram pembahasan beranotasi)
- scripts/data/tiu_figural.json (200 soal lengkap tervalidasi)
"""

import html
import json
import math
import os
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSET_DIR = ROOT / "public" / "assets" / "figural"
OUT_JSON = ROOT / "scripts" / "data" / "tiu_figural.json"

ASSET_DIR.mkdir(parents=True, exist_ok=True)
OUT_JSON.parent.mkdir(parents=True, exist_ok=True)

rng = random.Random(20260674)

TEAL = "#0F4C5C"
DARK = "#182226"
ACCENT = "#D97706"
BG_CELL = "#FFFFFF"
BG_Q = "#F4F6F6"
GRID = "#CBD5D8"
LIGHT_FILL = "#A9D3DA"


def svg_wrap(inner: str, w: int, h: int, bg: str = BG_CELL) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="{w}" height="{h}" font-family="Arial, sans-serif">'
        f'<rect width="{w}" height="{h}" fill="{bg}" rx="8"/>'
        f'{inner}</svg>'
    )


def poly_points(cx: float, cy: float, r: float, sides: int, rot_deg: float = -90) -> str:
    pts = []
    for i in range(sides):
        a = math.radians(rot_deg + i * 360 / sides)
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return " ".join(pts)


def draw_shape(
    shape: str,
    cx: float,
    cy: float,
    r: float,
    rot: float = 0,
    fill: str = "none",
    stroke: str = DARK,
    sw: float = 2.6,
    dash: str = "",
) -> str:
    da = f' stroke-dasharray="{dash}"' if dash else ""
    if shape == "circle":
        return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>'
    if shape == "square":
        return (
            f'<rect x="{cx - r * 0.85:.1f}" y="{cy - r * 0.85:.1f}" width="{r * 1.7:.1f}" height="{r * 1.7:.1f}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da} transform="rotate({rot:.1f} {cx:.1f} {cy:.1f})"/>'
        )
    if shape == "diamond":
        return (
            f'<polygon points="{poly_points(cx, cy, r, 4, -90 + rot)}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>'
        )
    if shape == "triangle":
        return (
            f'<polygon points="{poly_points(cx, cy, r * 1.05, 3, -90 + rot)}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>'
        )
    if shape == "pentagon":
        return (
            f'<polygon points="{poly_points(cx, cy, r, 5, -90 + rot)}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>'
        )
    if shape == "hexagon":
        return (
            f'<polygon points="{poly_points(cx, cy, r, 6, -90 + rot)}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>'
        )
    if shape == "star":
        pts = []
        for i in range(10):
            rr = r if i % 2 == 0 else r * 0.44
            a = math.radians(-90 + rot + i * 36)
            pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
        return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>'
    if shape == "plus":
        w = r * 0.42
        l = r
        p = (
            f"{cx - w:.1f},{cy - l:.1f} {cx + w:.1f},{cy - l:.1f} {cx + w:.1f},{cy - w:.1f} "
            f"{cx + l:.1f},{cy - w:.1f} {cx + l:.1f},{cy + w:.1f} {cx + w:.1f},{cy + w:.1f} "
            f"{cx + w:.1f},{cy + l:.1f} {cx - w:.1f},{cy + l:.1f} {cx - w:.1f},{cy + w:.1f} "
            f"{cx - l:.1f},{cy + w:.1f} {cx - l:.1f},{cy - w:.1f} {cx - w:.1f},{cy - w:.1f}"
        )
        return f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da} transform="rotate({rot:.1f} {cx:.1f} {cy:.1f})"/>'
    if shape == "arrow":
        p = (
            f"{cx:.1f},{cy - r:.1f} {cx + r * 0.72:.1f},{cy - r * 0.08:.1f} {cx + r * 0.28:.1f},{cy - r * 0.08:.1f} "
            f"{cx + r * 0.28:.1f},{cy + r * 0.92:.1f} {cx - r * 0.28:.1f},{cy + r * 0.92:.1f} "
            f"{cx - r * 0.28:.1f},{cy - r * 0.08:.1f} {cx - r * 0.72:.1f},{cy - r * 0.08:.1f}"
        )
        return f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da} transform="rotate({rot:.1f} {cx:.1f} {cy:.1f})"/>'
    if shape == "lshape":
        p = (
            f"{cx - r * 0.7:.1f},{cy - r * 0.85:.1f} {cx - r * 0.1:.1f},{cy - r * 0.85:.1f} "
            f"{cx - r * 0.1:.1f},{cy + r * 0.25:.1f} {cx + r * 0.75:.1f},{cy + r * 0.25:.1f} "
            f"{cx + r * 0.75:.1f},{cy + r * 0.85:.1f} {cx - r * 0.7:.1f},{cy + r * 0.85:.1f}"
        )
        return f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da} transform="rotate({rot:.1f} {cx:.1f} {cy:.1f})"/>'
    if shape == "tshape":
        p = (
            f"{cx - r * 0.85:.1f},{cy - r * 0.75:.1f} {cx + r * 0.85:.1f},{cy - r * 0.75:.1f} "
            f"{cx + r * 0.85:.1f},{cy - r * 0.18:.1f} {cx + r * 0.28:.1f},{cy - r * 0.18:.1f} "
            f"{cx + r * 0.28:.1f},{cy + r * 0.85:.1f} {cx - r * 0.28:.1f},{cy + r * 0.85:.1f} "
            f"{cx - r * 0.28:.1f},{cy - r * 0.18:.1f} {cx - r * 0.85:.1f},{cy - r * 0.18:.1f}"
        )
        return f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da} transform="rotate({rot:.1f} {cx:.1f} {cy:.1f})"/>'
    return draw_shape("circle", cx, cy, r, rot, fill, stroke, sw, dash)


def fill_color(fill_mode: str) -> str:
    if fill_mode == "dark":
        return DARK
    if fill_mode == "teal":
        return TEAL
    if fill_mode == "light":
        return LIGHT_FILL
    if fill_mode == "accent":
        return ACCENT
    return "none"


def draw_dots(cx: float, cy: float, count: int, r: float = 3.6, color: str = DARK, spread: float = 13.0) -> str:
    if count <= 0:
        return ""
    if count == 1:
        return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{color}"/>'
    pts = []
    if count == 2:
        pts = [(cx - spread * 0.65, cy), (cx + spread * 0.65, cy)]
    elif count == 3:
        pts = [(cx, cy - spread * 0.7), (cx - spread * 0.7, cy + spread * 0.55), (cx + spread * 0.7, cy + spread * 0.55)]
    elif count == 4:
        pts = [
            (cx - spread * 0.65, cy - spread * 0.65),
            (cx + spread * 0.65, cy - spread * 0.65),
            (cx - spread * 0.65, cy + spread * 0.65),
            (cx + spread * 0.65, cy + spread * 0.65),
        ]
    elif count == 5:
        pts = [
            (cx - spread * 0.7, cy - spread * 0.7),
            (cx + spread * 0.7, cy - spread * 0.7),
            (cx, cy),
            (cx - spread * 0.7, cy + spread * 0.7),
            (cx + spread * 0.7, cy + spread * 0.7),
        ]
    else:
        for i in range(count):
            a = math.radians(-90 + i * 360 / count)
            pts.append((cx + spread * 0.85 * math.cos(a), cy + spread * 0.85 * math.sin(a)))
    return "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>' for x, y in pts)


def draw_corner_dot(x: float, y: float, size: float, pos: int, color: str = TEAL) -> str:
    # 0=TL, 1=TR, 2=BR, 3=BL (clockwise)
    m = 13
    coords = [(x + m, y + m), (x + size - m, y + m), (x + size - m, y + size - m), (x + m, y + size - m)]
    px, py = coords[pos % 4]
    return f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5.2" fill="{color}"/>'


def draw_segments_grid(cx: float, cy: float, r: float, mask: int, stroke: str = DARK, sw: float = 3.2) -> str:
    """8-segment cross + diagonals bitmask from center (0=N,1=NE,2=E,3=SE,4=S,5=SW,6=W,7=NW)."""
    out = [f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.0" fill="{stroke}"/>']
    for i in range(8):
        if mask & (1 << i):
            a = math.radians(-90 + i * 45)
            x2 = cx + r * math.cos(a)
            y2 = cy + r * math.sin(a)
            out.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"/>')
    return "".join(out)


def draw_mini_grid_3(cx: float, cy: float, cell: float, active: set, fill: str = TEAL) -> str:
    start_x = cx - 1.5 * cell
    start_y = cy - 1.5 * cell
    out = []
    for r in range(3):
        for c in range(3):
            f = fill if (r, c) in active else "#FFFFFF"
            out.append(
                f'<rect x="{start_x + c * cell:.1f}" y="{start_y + r * cell:.1f}" '
                f'width="{cell:.1f}" height="{cell:.1f}" fill="{f}" stroke="{DARK}" stroke-width="1.4"/>'
            )
    return "".join(out)


def cell_box(x: float, y: float, s: float, inner: str, highlight: bool = False, qmark: bool = False, inner_size: float = 0) -> str:
    stroke = TEAL if highlight else "#9BAAB0"
    sw = "2.6" if highlight else "1.8"
    bg = "#EEF6F7" if highlight else "#FFFFFF"
    if qmark:
        return (
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{s:.1f}" height="{s:.1f}" rx="8" fill="#EEF6F7" stroke="{TEAL}" stroke-width="2.4" stroke-dasharray="6,4"/>'
            f'<text x="{x + s / 2:.1f}" y="{y + s / 2 + 12:.1f}" text-anchor="middle" font-size="36" font-weight="bold" fill="{TEAL}">?</text>'
        )
    if inner_size and abs(inner_size - s) > 0.01:
        scale = s / inner_size
        transform = f"translate({x:.1f},{y:.1f}) scale({scale:.4f})"
    else:
        transform = f"translate({x:.1f},{y:.1f})"
    return (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{s:.1f}" height="{s:.1f}" rx="8" fill="{bg}" stroke="{stroke}" stroke-width="{sw}"/>'
        f'<g transform="{transform}">{inner}</g>'
    )


def save_svg(filename: str, content: str) -> str:
    path = ASSET_DIR / filename
    path.write_text(content, encoding="utf-8")
    return f"assets/figural/{filename}"


def make_options(correct_svg_inner: str, distractors_inner: list, qid: str, size: int = 96):
    """Guarantees 5 distinct options A-E and returns (options_list, correct_letter)."""
    uniq = []
    seen = {correct_svg_inner.strip()}
    for d in distractors_inner:
        ds = d.strip()
        if ds and ds not in seen:
            seen.add(ds)
            uniq.append(ds)
    assert len(uniq) >= 4, f"Not enough unique distractors for {qid}: got {len(uniq)}"
    candidates = [("CORRECT", correct_svg_inner)] + [(f"D{i}", d) for i, d in enumerate(uniq[:4])]
    rng.shuffle(candidates)
    letters = ["A", "B", "C", "D", "E"]
    options = []
    correct_letter = "A"
    for idx, (tag, inner) in enumerate(candidates):
        ltr = letters[idx]
        if tag == "CORRECT":
            correct_letter = ltr
        svg = svg_wrap(inner, size, size, "#FFFFFF")
        src = save_svg(f"{qid}_opt_{ltr}.svg", svg)
        options.append({
            "id": ltr,
            "content": [{"type": "image", "src": src, "alt": f"Opsi {ltr} untuk {qid}"}],
        })
    return options, correct_letter


def assign_packages_round_robin(items: list, per_pkg: int):
    for i, item in enumerate(items):
        item["target_pkg"] = (i % 25) + 1


# ============================================================
# 1. GENERATE 75 ANALOGI GAMBAR
# ============================================================
def gen_analogi(start_idx: int = 1) -> list:
    items = []
    shapes = ["triangle", "square", "pentagon", "hexagon", "diamond", "circle", "star", "plus", "arrow", "lshape", "tshape"]
    poly_chain = ["triangle", "square", "pentagon", "hexagon"]
    fills = ["none", "dark", "teal", "light"]

    def render_analogy_q(a_in, b_in, c_in):
        s = 96
        inner = (
            cell_box(16, 20, s, a_in)
            + f'<text x="128" y="76" text-anchor="middle" font-size="24" font-weight="bold" fill="{TEAL}">:</text>'
            + cell_box(144, 20, s, b_in)
            + f'<text x="272" y="75" text-anchor="middle" font-size="26" font-weight="bold" fill="{DARK}">::</text>'
            + cell_box(304, 20, s, c_in)
            + f'<text x="416" y="76" text-anchor="middle" font-size="24" font-weight="bold" fill="{TEAL}">:</text>'
            + cell_box(432, 20, s, "", qmark=True)
            + f'<text x="64" y="136" text-anchor="middle" font-size="12" fill="#5C6B70">Gambar 1</text>'
            + f'<text x="192" y="136" text-anchor="middle" font-size="12" fill="#5C6B70">Gambar 2</text>'
            + f'<text x="352" y="136" text-anchor="middle" font-size="12" fill="#5C6B70">Gambar 3</text>'
            + f'<text x="480" y="136" text-anchor="middle" font-size="12" font-weight="bold" fill="{TEAL}">Gambar 4</text>'
        )
        return svg_wrap(inner, 544, 152, BG_Q)

    def render_analogy_exp(a_in, b_in, c_in, d_in, rule_text):
        s = 82
        inner = (
            cell_box(18, 22, s, a_in, inner_size=96)
            + f'<line x1="106" y1="63" x2="128" y2="63" stroke="{TEAL}" stroke-width="2.5"/>'
            + f'<polygon points="128,57 138,63 128,69" fill="{TEAL}"/>'
            + cell_box(142, 22, s, b_in, highlight=True, inner_size=96)
            + cell_box(274, 22, s, c_in, inner_size=96)
            + f'<line x1="362" y1="63" x2="384" y2="63" stroke="{TEAL}" stroke-width="2.5"/>'
            + f'<polygon points="384,57 394,63 384,69" fill="{TEAL}"/>'
            + cell_box(398, 22, s, d_in, highlight=True, inner_size=96)
            + f'<text x="250" y="132" text-anchor="middle" font-size="12.5" font-weight="bold" fill="{DARK}">Pola: {html.escape(rule_text)}</text>'
        )
        return svg_wrap(inner, 500, 150, BG_Q)

    def opt_render(shape, rot=0, fill_mode="none", dot_pos=None, inner_shape=None, inner_fill="none", dash="", dots=0, scale=1.0, corner_bars=0):
        cx, cy = 48, 48
        s = draw_shape(shape, cx, cy, 27 * scale, rot, fill_color(fill_mode), DARK, 2.5, dash)
        if inner_shape:
            s += draw_shape(inner_shape, cx, cy, 12.5 * scale, rot, fill_color(inner_fill), DARK if fill_mode != "dark" else "#FFFFFF", 2.0)
        if dot_pos is not None:
            s += draw_corner_dot(0, 0, 96, dot_pos, TEAL)
        if dots > 0:
            s += draw_dots(cx, cy, dots, 3.6, "#FFFFFF" if fill_mode in ("dark", "teal") else DARK, 11.5)
        for b in range(corner_bars):
            s += f'<line x1="12" y1="{14 + b * 6}" x2="26" y2="{14 + b * 6}" stroke="{TEAL}" stroke-width="2.4"/>'
        return s

    # 75 Analogi across 5 families x 15 variations (all distinct parameter combos)
    rot_pairs = [
        ("arrow", 0, 90, "tshape", 90),
        ("lshape", 0, 180, "arrow", 45),
        ("triangle", 0, 90, "arrow", 180),
        ("tshape", 0, 90, "lshape", 90),
        ("arrow", 45, 135, "lshape", 180),
        ("lshape", 90, 270, "tshape", 180),
        ("triangle", 0, 180, "tshape", 45),
        ("arrow", 0, 270, "triangle", 90),
        ("square", 0, 45, "arrow", 90),
        ("pentagon", 0, 180, "lshape", 270),
        ("tshape", 90, 270, "arrow", 135),
        ("lshape", 0, 90, "pentagon", 0),
        ("arrow", 90, 270, "triangle", 45),
        ("triangle", 90, 270, "lshape", 0),
        ("tshape", 45, 135, "arrow", 270),
    ]
    for i, (s1, r1, r2, s2, r3) in enumerate(rot_pairs):
        qid = f"TIU-FIG-AN-{i + 1:03d}"
        delta = (r2 - r1) % 360
        r4 = (r3 + delta) % 360
        f_a = fills[i % 2]
        f_b = "teal" if f_a == "none" else "none"
        f_c = fills[(i + 1) % 2]
        f_d = "teal" if f_c == "none" else "none"
        dp1 = i % 4
        dp2 = (dp1 + 1) % 4
        dp3 = (i + 2) % 4
        dp4 = (dp3 + 1) % 4

        a = opt_render(s1, r1, f_a, dp1)
        b = opt_render(s1, r2, f_b, dp2)
        c = opt_render(s2, r3, f_c, dp3)
        d = opt_render(s2, r4, f_d, dp4)

        dists = [
            opt_render(s2, (r4 + 90) % 360, f_d, dp4),
            opt_render(s2, r4, f_c, dp4),
            opt_render(s2, r4, f_d, (dp4 + 2) % 4),
            opt_render(s2, (r3 - delta) % 360, f_d, (dp3 + 3) % 4),
            opt_render(s2, (r4 + 180) % 360, f_c, dp3),
        ]
        options, correct = make_options(d, dists, qid)
        q_src = save_svg(f"{qid}_q.svg", render_analogy_q(a, b, c))
        rule = f"Rotasi {delta}° searah jarum jam, isi warna terbalik, titik sudut bergeser +1"
        e_src = save_svg(f"{qid}_exp.svg", render_analogy_exp(a, b, c, d, f"Rotasi +{delta}°, inversi isi, titik +1"))
        items.append({
            "id": qid, "category": "TIU", "competency": "Figural", "subcompetency": "Analogi Gambar",
            "indicator": "Mengidentifikasi hubungan transformasi rotasi, pengisian warna, dan pergeseran elemen antar gambar",
            "type": "multiple_choice", "difficulty": "medium" if delta in (90, 180) else "hard",
            "question": {"type": "mixed", "content": [
                {"type": "text", "value": "Perhatikan pasangan gambar berikut. Tentukan gambar yang tepat untuk melengkapi tanda tanya (?) agar memiliki hubungan analogi yang sama."},
                {"type": "image", "src": q_src, "alt": f"Analogi gambar {qid}"},
            ]},
            "options": options, "correct_answer": correct,
            "explanation": {"content": [
                {"type": "text", "value": f"Transformasi dari Gambar 1 ke Gambar 2 mengikuti tiga aturan sekaligus: (1) bangun diputar sebesar {delta}° searah jarum jam, (2) status isian bangun dibalik (kosong menjadi terisi atau sebaliknya), dan (3) titik indikator di sudut bergeser 1 langkah searah jarum jam."},
                {"type": "image", "src": e_src, "alt": f"Ilustrasi pembahasan {qid}"},
                {"type": "text", "value": f"Menerapkan aturan yang sama pada Gambar 3 (sudut awal {r3}° → menjadi {r4}°), maka jawaban yang paling tepat adalah opsi {correct}."},
            ], "key_concept": rule, "tip": "Lacak satu elemen per satu: mulai dari rotasi arah utama, lalu inversi arsiran, baru posisi titik kecil untuk mengeliminasi opsi dengan cepat."},
            "source_basis": "derived_practice",
            "reference_note": "KepmenPANRB 674/2026 — TIU Figural: Analogi Gambar",
            "status": "READY",
        })

    # Family 2: Outer-Inner Shape Swap (15 items)
    swap_pairs = [
        ("square", "circle", "triangle", "diamond"),
        ("circle", "triangle", "hexagon", "square"),
        ("diamond", "square", "pentagon", "circle"),
        ("hexagon", "circle", "square", "triangle"),
        ("pentagon", "diamond", "circle", "square"),
        ("triangle", "circle", "square", "pentagon"),
        ("square", "diamond", "triangle", "hexagon"),
        ("circle", "square", "diamond", "pentagon"),
        ("hexagon", "triangle", "circle", "diamond"),
        ("pentagon", "square", "hexagon", "circle"),
        ("diamond", "circle", "triangle", "square"),
        ("square", "pentagon", "circle", "triangle"),
        ("triangle", "square", "pentagon", "hexagon"),
        ("circle", "pentagon", "square", "diamond"),
        ("hexagon", "square", "diamond", "triangle"),
    ]
    for i, (o1, in1, o2, in2) in enumerate(swap_pairs):
        qid = f"TIU-FIG-AN-{i + 16:03d}"
        fo = "none" if i % 2 == 0 else "light"
        fi = "teal" if i % 3 == 0 else "dark"
        a = opt_render(o1, 0, fo, inner_shape=in1, inner_fill=fi)
        b = opt_render(in1, 0, fi, inner_shape=o1, inner_fill=fo)
        c = opt_render(o2, 0, fo, inner_shape=in2, inner_fill=fi)
        d = opt_render(in2, 0, fi, inner_shape=o2, inner_fill=fo)
        dists = [
            opt_render(o2, 0, fi, inner_shape=in2, inner_fill=fo),
            opt_render(in2, 0, fo, inner_shape=o2, inner_fill=fi),
            opt_render(in2, 0, fi, inner_shape=in2, inner_fill=fo),
            opt_render(o2, 0, fo, inner_shape=o2, inner_fill=fi),
            opt_render(in2, 45, fo, inner_shape=o2, inner_fill=fo),
        ]
        options, correct = make_options(d, dists, qid)
        q_src = save_svg(f"{qid}_q.svg", render_analogy_q(a, b, c))
        e_src = save_svg(f"{qid}_exp.svg", render_analogy_exp(a, b, c, d, "Tukar bangun luar↔dalam beserta warnanya"))
        items.append({
            "id": qid, "category": "TIU", "competency": "Figural", "subcompetency": "Analogi Gambar",
            "indicator": "Menganalisis pertukaran posisi dan atribut warna antara bangun luar dan bangun dalam",
            "type": "multiple_choice", "difficulty": "easy" if i < 5 else "medium",
            "question": {"type": "mixed", "content": [
                {"type": "text", "value": "Carilah gambar yang tepat untuk menggantikan tanda tanya (?) berdasarkan pola hubungan pasangan gambar pertama."},
                {"type": "image", "src": q_src, "alt": f"Analogi pertukaran bangun {qid}"},
            ]},
            "options": options, "correct_answer": correct,
            "explanation": {"content": [
                {"type": "text", "value": "Dari Gambar 1 ke Gambar 2 terjadi pertukaran lengkap (swap) antara bangun luar dan bangun dalam, sekaligus warna/isian masing-masing bangun ikut berpindah mengikuti bangunnya."},
                {"type": "image", "src": e_src, "alt": f"Pembahasan {qid}"},
                {"type": "text", "value": f"Sehingga pada Gambar 3, bangun dalam berpindah ke luar membawa warnanya, dan bangun luar berpindah ke dalam membawa warnanya. Opsi yang benar adalah {correct}."},
            ], "key_concept": "Pertukaran posisi luar-dalam sekaligus perpindahan atribut warna", "tip": "Cek dua hal terpisah: (1) apakah bentuk luar sekarang adalah bentuk dalam sebelumnya, (2) apakah warnanya ikut berpindah atau tertinggal."},
            "source_basis": "derived_practice",
            "reference_note": "KepmenPANRB 674/2026 — TIU Figural: Analogi Gambar",
            "status": "READY",
        })

    # Family 3: Polygon side +1 or +2 & dot increment (15 items)
    for i in range(15):
        qid = f"TIU-FIG-AN-{i + 31:03d}"
        step_s = 1 if i % 3 != 2 else 2
        idx1 = 0 if step_s == 2 else (i % 2)
        idx2 = idx1 + step_s
        idx3 = 0 if step_s == 2 else ((i + 1) % 3)
        if idx3 + step_s >= len(poly_chain):
            idx3 = len(poly_chain) - 1 - step_s
        idx4 = idx3 + step_s
        d_a = (i % 3) + 1
        d_inc = 1 if i % 2 == 0 else 2
        d_b = d_a + d_inc
        d_c = ((i + 1) % 3) + 1
        d_d = d_c + d_inc
        f_ab = "none" if i % 2 == 0 else "light"
        a = opt_render(poly_chain[idx1], 0, f_ab, dots=d_a)
        b = opt_render(poly_chain[idx2], 0, f_ab, dots=d_b)
        c = opt_render(poly_chain[idx3], 0, f_ab, dots=d_c)
        d = opt_render(poly_chain[idx4], 0, f_ab, dots=d_d)
        dists = [
            opt_render(poly_chain[idx4], 0, f_ab, dots=max(1, d_d - 1)),
            opt_render(poly_chain[idx4], 0, f_ab, dots=d_d + 1),
            opt_render(poly_chain[min(3, idx3 + 1 if step_s == 2 else max(0, idx3))], 0, f_ab, dots=d_d),
            opt_render(poly_chain[idx4], 0, "dark" if f_ab == "none" else "none", dots=d_d),
            opt_render(poly_chain[idx3], 0, f_ab, dots=d_c),
        ]
        options, correct = make_options(d, dists, qid)
        q_src = save_svg(f"{qid}_q.svg", render_analogy_q(a, b, c))
        e_src = save_svg(f"{qid}_exp.svg", render_analogy_exp(a, b, c, d, f"Sisi poligon +{step_s}, jumlah titik +{d_inc}"))
        items.append({
            "id": qid, "category": "TIU", "competency": "Figural", "subcompetency": "Analogi Gambar",
            "indicator": "Menghitung penambahan sisi poligon dan jumlah titik secara konsisten",
            "type": "multiple_choice", "difficulty": "medium",
            "question": {"type": "mixed", "content": [
                {"type": "text", "value": "Tentukan gambar keempat (?) yang memiliki pola perubahan sisi dan jumlah titik yang sejalan dengan pasangan pertama."},
                {"type": "image", "src": q_src, "alt": f"Analogi sisi dan titik {qid}"},
            ]},
            "options": options, "correct_answer": correct,
            "explanation": {"content": [
                {"type": "text", "value": f"Perubahan dari Gambar 1 ke Gambar 2 adalah: jumlah sisi bangun bertambah +{step_s}, dan jumlah titik di dalam bangun bertambah +{d_inc}."},
                {"type": "image", "src": e_src, "alt": f"Pembahasan {qid}"},
                {"type": "text", "value": f"Diterapkan pada Gambar 3: poligon menjadi {idx4 + 3} sisi dengan {d_d} titik di dalamnya. Jawaban benar adalah {correct}."},
            ], "key_concept": f"Sisi +{step_s} dan titik +{d_inc}", "tip": "Ubah gambar menjadi pasangan angka (sisi, titik) agar hubungan numerik langsung terlihat jelas."},
            "source_basis": "derived_practice",
            "reference_note": "KepmenPANRB 674/2026 — TIU Figural: Analogi Gambar",
            "status": "READY",
        })

    # Family 4: Stroke solid↔dashed + scale + dot corner opposite (15 items)
    base_shapes_4 = ["square", "triangle", "pentagon", "hexagon", "diamond", "circle", "star", "plus", "lshape", "tshape", "arrow", "square", "hexagon", "triangle", "diamond"]
    for i in range(15):
        qid = f"TIU-FIG-AN-{i + 46:03d}"
        s_a = base_shapes_4[i]
        s_c = base_shapes_4[(i + 5) % len(base_shapes_4)]
        dash_a = "" if i % 2 == 0 else "5,3"
        dash_b = "5,3" if dash_a == "" else ""
        sc_a = 0.72 if i % 3 == 0 else 1.0
        sc_b = 1.08 if sc_a < 1 else 0.72
        dp1 = i % 4
        dp2 = (dp1 + 2) % 4  # diagonal opposite
        dp3 = (i + 1) % 4
        dp4 = (dp3 + 2) % 4
        rot_c = 45 if i % 4 == 1 else 0
        a = opt_render(s_a, 0, "none", dp1, dash=dash_a, scale=sc_a)
        b = opt_render(s_a, 0, "none", dp2, dash=dash_b, scale=sc_b)
        c = opt_render(s_c, rot_c, "none", dp3, dash=dash_a, scale=sc_a)
        d = opt_render(s_c, rot_c, "none", dp4, dash=dash_b, scale=sc_b)
        dists = [
            opt_render(s_c, rot_c, "none", dp4, dash=dash_a, scale=sc_b),
            opt_render(s_c, rot_c, "none", dp4, dash=dash_b, scale=sc_a),
            opt_render(s_c, rot_c, "none", (dp3 + 1) % 4, dash=dash_b, scale=sc_b),
            opt_render(s_c, rot_c, "light", dp4, dash=dash_b, scale=sc_b),
            opt_render(s_c, rot_c, "none", dp3, dash=dash_b, scale=sc_b),
        ]
        options, correct = make_options(d, dists, qid)
        q_src = save_svg(f"{qid}_q.svg", render_analogy_q(a, b, c))
        ukuran = "membesar" if sc_b > sc_a else "mengecil"
        garis = "putus-putus" if dash_b else "utuh"
        e_src = save_svg(f"{qid}_exp.svg", render_analogy_exp(a, b, c, d, f"Garis {garis}, {ukuran}, titik lompat diagonal"))
        items.append({
            "id": qid, "category": "TIU", "competency": "Figural", "subcompetency": "Analogi Gambar",
            "indicator": "Menganalisis perubahan gaya garis, ukuran relatif, dan pencerminan diagonal titik",
            "type": "multiple_choice", "difficulty": "hard" if i >= 8 else "medium",
            "question": {"type": "mixed", "content": [
                {"type": "text", "value": "Amati perubahan garis tepi, ukuran, serta posisi titik pada pasangan pertama. Pilihlah gambar yang paling sesuai untuk mengisi tanda tanya (?)."},
                {"type": "image", "src": q_src, "alt": f"Analogi gaya garis dan skala {qid}"},
            ]},
            "options": options, "correct_answer": correct,
            "explanation": {"content": [
                {"type": "text", "value": f"Tiga aturan transformasi yang berlaku: (1) gaya garis berubah menjadi {garis}, (2) ukuran bangun {ukuran}, dan (3) titik sudut berpindah ke sudut yang berseberangan secara diagonal (+2 posisi sudut)."},
                {"type": "image", "src": e_src, "alt": f"Pembahasan {qid}"},
                {"type": "text", "value": f"Satu-satunya opsi yang memenuhi ketiga syarat secara serentak adalah {correct}."},
            ], "key_concept": f"Garis {garis}, skala {ukuran}, titik sudut diagonal", "tip": "Perhatikan gaya garis (putus-putus vs utuh) terlebih dahulu karena paling cepat menyingkirkan 2–3 pengecoh."},
            "source_basis": "derived_practice",
            "reference_note": "KepmenPANRB 674/2026 — TIU Figural: Analogi Gambar",
            "status": "READY",
        })

    # Family 5: 8-Segment Star Bitwise Rotation / Inversion (15 items)
    base_masks = [0b00000111, 0b00001101, 0b00010101, 0b00100011, 0b01001001, 0b00001011, 0b00110001, 0b00011010,
                  0b01010010, 0b00010011, 0b00101100, 0b01100010, 0b00001111, 0b01000110, 0b00100111]
    def rot_mask(m, steps):
        out = 0
        for b in range(8):
            if m & (1 << b):
                out |= 1 << ((b + steps) % 8)
        return out

    for i, m1 in enumerate(base_masks):
        qid = f"TIU-FIG-AN-{i + 61:03d}"
        step = 1 if i % 3 == 0 else (2 if i % 3 == 1 else 3)
        m2 = rot_mask(m1, step)
        m3 = rot_mask(m1, 4) if i % 2 == 0 else ((m1 ^ 0b00110011) & 0xFF)
        if m3 == 0:
            m3 = 0b00001010
        m4 = rot_mask(m3, step)
        a = draw_segments_grid(48, 48, 30, m1)
        b = draw_segments_grid(48, 48, 30, m2)
        c = draw_segments_grid(48, 48, 30, m3)
        d = draw_segments_grid(48, 48, 30, m4)
        dists = [
            draw_segments_grid(48, 48, 30, rot_mask(m3, (step + 1) % 8 or 1)),
            draw_segments_grid(48, 48, 30, rot_mask(m3, (8 - step) % 8 or 4)),
            draw_segments_grid(48, 48, 30, rot_mask(m3, (step + 4) % 8)),
            draw_segments_grid(48, 48, 30, m4 ^ 0b00000001 if (m4 ^ 0b00000001) != m4 else m4 ^ 0b00000010),
            draw_segments_grid(48, 48, 30, m4 ^ 0b00010000),
        ]
        options, correct = make_options(d, dists, qid)
        q_src = save_svg(f"{qid}_q.svg", render_analogy_q(a, b, c))
        deg = step * 45
        e_src = save_svg(f"{qid}_exp.svg", render_analogy_exp(a, b, c, d, f"Semua ruas berputar +{deg}° searah jarum jam"))
        items.append({
            "id": qid, "category": "TIU", "competency": "Figural", "subcompetency": "Analogi Gambar",
            "indicator": "Mengidentifikasi rotasi serentak seluruh ruas garis dari titik pusat",
            "type": "multiple_choice", "difficulty": "hard",
            "question": {"type": "mixed", "content": [
                {"type": "text", "value": "Setiap garis memancar dari titik pusat. Tentukan susunan garis yang tepat untuk menggantikan tanda tanya (?)."},
                {"type": "image", "src": q_src, "alt": f"Analogi ruas garis {qid}"},
            ]},
            "options": options, "correct_answer": correct,
            "explanation": {"content": [
                {"type": "text", "value": f"Seluruh ruas garis pada Gambar 1 diputar serentak sebesar {deg}° ({step} langkah arah mata angin 8 penjuru) searah jarum jam untuk menghasilkan Gambar 2."},
                {"type": "image", "src": e_src, "alt": f"Pembahasan {qid}"},
                {"type": "text", "value": f"Jumlah ruas tetap sama, hanya posisinya berputar {deg}°. Maka konfigurasi yang benar untuk Gambar 4 adalah opsi {correct}."},
            ], "key_concept": f"Rotasi kompas +{deg}° tanpa menambah/mengurangi ruas", "tip": "Pilih satu ruas yang paling terpisah (ujung unik), lalu lacak arah jarum jamnya — teknik ini super cepat untuk soal ruas memancar."},
            "source_basis": "derived_practice",
            "reference_note": "KepmenPANRB 674/2026 — TIU Figural: Analogi Gambar",
            "status": "READY",
        })
    return items


# ============================================================
# 2. GENERATE 75 SERIAL GAMBAR
# ============================================================
def gen_serial() -> list:
    items = []

    def render_serial_q(cells_inner):
        s = 88
        gap = 14
        out = []
        for idx, cin in enumerate(cells_inner):
            x = 18 + idx * (s + gap)
            out.append(cell_box(x, 22, s, cin))
            out.append(f'<text x="{x + s / 2:.1f}" y="128" text-anchor="middle" font-size="11.5" fill="#5C6B70">({idx + 1})</text>')
            if idx < 4:
                ax = x + s + 3
                out.append(f'<polygon points="{ax},61 {ax + 8},66 {ax},71" fill="{TEAL}"/>')
        xq = 18 + 4 * (s + gap)
        out.append(cell_box(xq, 22, s, "", qmark=True))
        out.append(f'<text x="{xq + s / 2:.1f}" y="128" text-anchor="middle" font-size="11.5" font-weight="bold" fill="{TEAL}">(5)</text>')
        return svg_wrap("".join(out), 532, 142, BG_Q)

    def render_serial_exp(cells_5, rule_text):
        s = 84
        gap = 14
        out = []
        for idx, cin in enumerate(cells_5):
            x = 18 + idx * (s + gap)
            out.append(cell_box(x, 20, s, cin, highlight=(idx == 4), inner_size=88))
            if idx < 4:
                ax = x + s + 2
                out.append(f'<polygon points="{ax},57 {ax + 9},62 {ax},67" fill="{TEAL}"/>')
        out.append(f'<text x="256" y="130" text-anchor="middle" font-size="12.5" font-weight="bold" fill="{DARK}">Pola: {html.escape(rule_text)}</text>')
        return svg_wrap("".join(out), 512, 146, BG_Q)

    # Family 1: Clockwise rotation + corner dot walk + fill toggle (20 items)
    seq_shapes = ["arrow", "tshape", "lshape", "triangle", "pentagon"]
    for i in range(20):
        qid = f"TIU-FIG-SR-{i + 1:03d}"
        sh = seq_shapes[i % len(seq_shapes)]
        rot0 = (i * 45) % 360
        rot_step = [45, 90, 135, 270][i % 4]
        dp0 = i % 4
        dp_step = 1 if i % 2 == 0 else 3  # CW or CCW
        f_cycle = ["none", "teal"] if i % 3 != 2 else ["none", "light", "dark"]
        cells = []
        for k in range(5):
            r = (rot0 + k * rot_step) % 360
            dp = (dp0 + k * dp_step) % 4
            fm = f_cycle[k % len(f_cycle)]
            cells.append(
                draw_shape(sh, 44, 44, 24, r, fill_color(fm), DARK, 2.4)
                + draw_corner_dot(0, 0, 88, dp, ACCENT if fm == "teal" else TEAL)
            )
        # Convert cell 5 to 96x96 coords for options
        def opt_cell(k_rot, k_dp, k_fm):
            return (
                draw_shape(sh, 48, 48, 25, k_rot, fill_color(k_fm), DARK, 2.5)
                + draw_corner_dot(0, 0, 96, k_dp, ACCENT if k_fm == "teal" else TEAL)
            )
        r5 = (rot0 + 4 * rot_step) % 360
        dp5 = (dp0 + 4 * dp_step) % 4
        f5 = f_cycle[4 % len(f_cycle)]
        correct_in = opt_cell(r5, dp5, f5)
        dists = [
            opt_cell((r5 + 90) % 360, dp5, f5),
            opt_cell(r5, (dp5 + 1) % 4, f5),
            opt_cell(r5, dp5, f_cycle[3 % len(f_cycle)]),
            opt_cell((r5 + 45) % 360, (dp5 + 2) % 4, f5),
            opt_cell((r5 + 180) % 360, (dp5 + 3) % 4, f_cycle[1 % len(f_cycle)]),
        ]
        options, correct = make_options(correct_in, dists, qid)
        q_src = save_svg(f"{qid}_q.svg", render_serial_q(cells[:4]))
        dp_lbl = "searah jarum jam" if dp_step == 1 else "berlawanan jarum jam"
        e_src = save_svg(f"{qid}_exp.svg", render_serial_exp(cells, f"Rotasi +{rot_step}°, titik {dp_lbl}, siklus warna {len(f_cycle)}"))
        items.append({
            "id": qid, "category": "TIU", "competency": "Figural", "subcompetency": "Serial Gambar",
            "indicator": "Memprediksi gambar kelima berdasarkan deret rotasi, pergerakan titik, dan siklus arsiran",
            "type": "multiple_choice", "difficulty": "easy" if rot_step == 90 else ("medium" if rot_step == 45 else "hard"),
            "question": {"type": "mixed", "content": [
                {"type": "text", "value": "Perhatikan deret gambar berikut dari kiri ke kanan. Tentukan gambar kelima (?) yang melanjutkan pola secara tepat."},
                {"type": "image", "src": q_src, "alt": f"Serial gambar {qid}"},
            ]},
            "options": options, "correct_answer": correct,
            "explanation": {"content": [
                {"type": "text", "value": f"Tiga pola bekerja serentak: (1) bangun berputar +{rot_step}° tiap langkah, (2) titik sudut berpindah 1 sudut {dp_lbl}, dan (3) warna isian bergantian dalam siklus {len(f_cycle)} langkah."},
                {"type": "image", "src": e_src, "alt": f"Pembahasan {qid}"},
                {"type": "text", "value": f"Pada kotak ke-5, sudut rotasi mencapai {r5}°, sehingga jawaban yang benar adalah opsi {correct}."},
            ], "key_concept": f"Deret rotasi +{rot_step}°, titik {dp_lbl}", "tip": "Cek pola siklus warna dan posisi titik terlebih dahulu — biasanya langsung menyisakan 1–2 opsi saja."},
            "source_basis": "derived_practice",
            "reference_note": "KepmenPANRB 674/2026 — TIU Figural: Serial Gambar",
            "status": "READY",
        })

    # Family 2: Grid 3x3 walking dot + shape dot count (20 items)
    paths = [
        [(0,0),(0,1),(0,2),(1,2),(2,2)],
        [(0,0),(1,0),(2,0),(2,1),(2,2)],
        [(0,2),(0,1),(0,0),(1,0),(2,0)],
        [(2,0),(1,0),(0,0),(0,1),(0,2)],
        [(2,2),(2,1),(2,0),(1,0),(0,0)],
        [(0,0),(1,1),(2,2),(1,2),(0,2)],
        [(0,1),(1,1),(2,1),(2,2),(1,2)],
        [(1,0),(1,1),(1,2),(0,2),(0,1)],
        [(0,0),(0,2),(2,2),(2,0),(1,1)],
        [(2,0),(2,1),(1,1),(0,1),(0,2)],
        [(0,2),(1,2),(2,2),(2,1),(2,0)],
        [(1,2),(1,1),(1,0),(2,0),(2,1)],
        [(0,0),(1,0),(1,1),(2,1),(2,2)],
        [(2,2),(1,2),(1,1),(0,1),(0,0)],
        [(0,1),(0,2),(1,2),(2,2),(2,1)],
        [(2,1),(2,0),(1,0),(0,0),(0,1)],
        [(0,2),(1,1),(2,0),(1,0),(0,0)],
        [(1,1),(0,1),(0,0),(1,0),(2,0)],
        [(1,1),(1,2),(2,2),(2,1),(2,0)],
        [(0,0),(0,1),(1,1),(1,2),(2,2)],
    ]
    for i, path in enumerate(paths):
        qid = f"TIU-FIG-SR-{i + 21:03d}"
        show_trail = i % 2 == 0
        cells = []
        for k in range(5):
            if show_trail:
                act = {path[j] for j in range(max(0, k - 1), k + 1)}
            else:
                act = {path[k]}
            cells.append(draw_mini_grid_3(44, 44, 18, act, TEAL))
        def g_opt(act_set):
            return draw_mini_grid_3(48, 48, 20, act_set, TEAL)
        target_act = {path[3], path[4]} if show_trail else {path[4]}
        correct_in = g_opt(target_act)
        # Generate distractors from other cells
        all_rc = [(r, c) for r in range(3) for c in range(3)]
        dists = []
        for alt in all_rc:
            cand_set = {path[3], alt} if show_trail else {alt}
            if cand_set != target_act:
                dists.append(g_opt(cand_set))
        options, correct = make_options(correct_in, dists, qid)
        q_src = save_svg(f"{qid}_q.svg", render_serial_q(cells[:4]))
        desc = "Dua kotak berurutan bergerak membentuk jejak mengikuti lintasan" if show_trail else "Satu kotak berwarna berpindah langkah demi langkah mengikuti lintasan"
        e_src = save_svg(f"{qid}_exp.svg", render_serial_exp(cells, f"{desc} → posisi {path[4]}"))
        items.append({
            "id": qid, "category": "TIU", "competency": "Figural", "subcompetency": "Serial Gambar",
            "indicator": "Melacak perpindahan sel aktif dalam grid 3×3 secara sekuensial",
            "type": "multiple_choice", "difficulty": "medium" if not show_trail else "hard",
            "question": {"type": "mixed", "content": [
                {"type": "text", "value": "Amati perpindahan sel berwarna di dalam kotak grid 3×3 dari gambar (1) hingga (4). Tentukan gambar (5) yang tepat."},
                {"type": "image", "src": q_src, "alt": f"Serial grid {qid}"},
            ]},
            "options": options, "correct_answer": correct,
            "explanation": {"content": [
                {"type": "text", "value": f"{desc}. Lintasan posisi utama (baris, kolom) dari langkah 1 ke 5 adalah: {path[0]} → {path[1]} → {path[2]} → {path[3]} → {path[4]}."},
                {"type": "image", "src": e_src, "alt": f"Pembahasan {qid}"},
                {"type": "text", "value": f"Maka pada gambar (5) opsi yang sesuai adalah {correct}."},
            ], "key_concept": "Pelacakan lintasan koordinat pada kisi 3×3", "tip": "Tuliskan koordinat (baris, kolom) secara singkat di kertas buram bila lintasan berbelok-belok."},
            "source_basis": "derived_practice",
            "reference_note": "KepmenPANRB 674/2026 — TIU Figural: Serial Gambar",
            "status": "READY",
        })

    # Family 3: Growing/alternating bar counts & dots (20 items)
    for i in range(20):
        qid = f"TIU-FIG-SR-{i + 41:03d}"
        if i < 10:
            # Dot count arithmetic progression inside polygon
            start = (i % 2) + 1
            step = 1
            counts = [start + k * step for k in range(5)]
            poly_list = ["triangle", "square", "pentagon", "hexagon", "circle"]
            p0 = i % 2
            cells = []
            for k in range(5):
                sh = poly_list[(p0 + k) % len(poly_list)] if i % 2 == 0 else poly_list[i % len(poly_list)]
                cells.append(draw_shape(sh, 44, 44, 29, 0, "none", DARK, 2.2) + draw_dots(44, 44, counts[k], 3.3, TEAL, 12.5))
            sh5 = poly_list[(p0 + 4) % len(poly_list)] if i % 2 == 0 else poly_list[i % len(poly_list)]
            sh_alt = poly_list[(p0 + 3) % len(poly_list)] if i % 2 == 0 else poly_list[(i + 1) % len(poly_list)]
            correct_in = draw_shape(sh5, 48, 48, 31, 0, "none", DARK, 2.3) + draw_dots(48, 48, counts[4], 3.5, TEAL, 13)
            dists = [
                draw_shape(sh5, 48, 48, 31, 0, "none", DARK, 2.3) + draw_dots(48, 48, counts[4] - 1, 3.5, TEAL, 13),
                draw_shape(sh5, 48, 48, 31, 0, "none", DARK, 2.3) + draw_dots(48, 48, counts[4] + 1, 3.5, TEAL, 13),
                draw_shape(sh_alt, 48, 48, 31, 0, "none", DARK, 2.3) + draw_dots(48, 48, counts[4], 3.5, TEAL, 13),
                draw_shape(sh5, 48, 48, 31, 0, "light", DARK, 2.3) + draw_dots(48, 48, counts[3], 3.5, TEAL, 13),
                draw_shape(sh_alt, 48, 48, 31, 0, "none", DARK, 2.3) + draw_dots(48, 48, counts[3], 3.5, TEAL, 13),
            ]
            rule_txt = f"Jumlah titik bertambah +{step} tiap gambar ({', '.join(map(str, counts))})"
        else:
            # Dual clock hands (hour hand +45° CW, minute hand +90° CW or -45° CCW)
            h0 = ((i - 10) * 45) % 360
            m0 = ((i - 10) * 90 + 45) % 360
            hs = 45 if i % 2 == 0 else 90
            ms = -90 if i % 3 == 0 else 135
            def clock_svg(cx, cy, r, ang_h, ang_m):
                hx = cx + r * 0.56 * math.cos(math.radians(-90 + ang_h))
                hy = cy + r * 0.56 * math.sin(math.radians(-90 + ang_h))
                mx = cx + r * 0.86 * math.cos(math.radians(-90 + ang_m))
                my = cy + r * 0.86 * math.sin(math.radians(-90 + ang_m))
                return (
                    f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF" stroke="{DARK}" stroke-width="2.0"/>'
                    f'<line x1="{cx}" y1="{cy}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{DARK}" stroke-width="3.6" stroke-linecap="round"/>'
                    f'<line x1="{cx}" y1="{cy}" x2="{mx:.1f}" y2="{my:.1f}" stroke="{TEAL}" stroke-width="2.2" stroke-linecap="round"/>'
                    f'<circle cx="{cx}" cy="{cy}" r="3" fill="{DARK}"/>'
                )
            cells = [clock_svg(44, 44, 28, (h0 + k * hs) % 360, (m0 + k * ms) % 360) for k in range(5)]
            h5, m5 = (h0 + 4 * hs) % 360, (m0 + 4 * ms) % 360
            correct_in = clock_svg(48, 48, 30, h5, m5)
            dists = [
                clock_svg(48, 48, 30, (h5 + 45) % 360, m5),
                clock_svg(48, 48, 30, h5, (m5 + 45) % 360),
                clock_svg(48, 48, 30, (h5 + 90) % 360, (m5 - 45) % 360),
                clock_svg(48, 48, 30, m5, h5),
                clock_svg(48, 48, 30, (h5 + 180) % 360, (m5 + 90) % 360),
            ]
            rule_txt = f"Jarum pendek +{hs}°, jarum panjang {ms:+d}° per langkah"

        options, correct = make_options(correct_in, dists, qid)
        q_src = save_svg(f"{qid}_q.svg", render_serial_q(cells[:4]))
        e_src = save_svg(f"{qid}_exp.svg", render_serial_exp(cells, rule_txt))
        items.append({
            "id": qid, "category": "TIU", "competency": "Figural", "subcompetency": "Serial Gambar",
            "indicator": "Mengidentifikasi pola perubahan kuantitas elemen atau sudut dua jarum penunjuk",
            "type": "multiple_choice", "difficulty": "medium" if i < 10 else "hard",
            "question": {"type": "mixed", "content": [
                {"type": "text", "value": "Tentukan gambar kelima (?) yang secara konsisten melanjutkan deret pola berikut."},
                {"type": "image", "src": q_src, "alt": f"Serial gambar {qid}"},
            ]},
            "options": options, "correct_answer": correct,
            "explanation": {"content": [
                {"type": "text", "value": f"Aturan deret ini adalah: {rule_txt}."},
                {"type": "image", "src": e_src, "alt": f"Pembahasan {qid}"},
                {"type": "text", "value": f"Dengan meneruskan aturan yang sama dari gambar (4) ke gambar (5), jawaban yang tepat adalah {correct}."},
            ], "key_concept": rule_txt, "tip": "Jika terdapat dua elemen independen (misal dua jarum), lacak satu per satu secara terpisah agar tidak tertukar."},
            "source_basis": "derived_practice",
            "reference_note": "KepmenPANRB 674/2026 — TIU Figural: Serial Gambar",
            "status": "READY",
        })

    # Family 4: Alternating dual-rule radial segments (15 items)
    for i in range(15):
        qid = f"TIU-FIG-SR-{i + 61:03d}"
        start_idx = i % 8
        step = 1 if i % 2 == 0 else 3  # gcd(1,8)=1 and gcd(3,8)=1 so 5 distinct segments always!
        masks = []
        cur = 0
        indices = [(start_idx + k * step) % 8 for k in range(5)]
        for idx_b in indices:
            cur = cur | (1 << idx_b)
            masks.append(cur)
        last_idx = indices[4]
        stroke_c = TEAL if i % 2 == 0 else DARK
        cells = [draw_segments_grid(44, 44, 27, m, stroke_c, 3.0) for m in masks]
        correct_in = draw_segments_grid(48, 48, 29, masks[4], stroke_c, 3.2)
        alt_masks = [
            masks[4] ^ (1 << last_idx),
            masks[3] | (1 << ((last_idx + 1) % 8)),
            masks[3] | (1 << ((last_idx + 2) % 8)),
            masks[4] | (1 << ((last_idx + step) % 8)),
            masks[4] ^ (1 << indices[0]),
            masks[3] | (1 << ((last_idx + 4) % 8)),
        ]
        # Ensure we always have 4+ distinct non-equal non-zero masks
        for extra_b in range(8):
            alt_masks.append(masks[4] ^ (1 << extra_b))
        dists = [draw_segments_grid(48, 48, 29, m, stroke_c, 3.2) for m in alt_masks if m != masks[4] and m != 0]
        options, correct = make_options(correct_in, dists, qid)
        q_src = save_svg(f"{qid}_q.svg", render_serial_q(cells[:4]))
        e_src = save_svg(f"{qid}_exp.svg", render_serial_exp(cells, f"Tambah 1 ruas baru setiap +{step * 45}° searah jarum jam"))
        items.append({
            "id": qid, "category": "TIU", "competency": "Figural", "subcompetency": "Serial Gambar",
            "indicator": "Mengenali penambahan kumulatif ruas garis memancar pada sudut tetap",
            "type": "multiple_choice", "difficulty": "medium",
            "question": {"type": "mixed", "content": [
                {"type": "text", "value": "Perhatikan pertambahan ruas garis dari pusat ke arah luar pada setiap langkah. Tentukan gambar kelima (?) yang tepat."},
                {"type": "image", "src": q_src, "alt": f"Serial penambahan ruas {qid}"},
            ]},
            "options": options, "correct_answer": correct,
            "explanation": {"content": [
                {"type": "text", "value": f"Setiap langkah, ruas lama dipertahankan lalu ditambah 1 ruas baru pada arah +{step * 45}° searah jarum jam dari ruas terakhir."},
                {"type": "image", "src": e_src, "alt": f"Pembahasan {qid}"},
                {"type": "text", "value": f"Sehingga pada gambar (5) terdapat total 5 ruas yang tepat seperti opsi {correct}."},
            ], "key_concept": f"Penambahan kumulatif ruas +{step * 45}°", "tip": "Hitung jumlah total ruas terlebih dahulu (harus 5), lalu cek arah ruas terbaru."},
            "source_basis": "derived_practice",
            "reference_note": "KepmenPANRB 674/2026 — TIU Figural: Serial Gambar",
            "status": "READY",
        })
    return items


# ============================================================
# 3. GENERATE 50 PENALARAN MATRIKS (3x3) — Materi Baru 2026!
# ============================================================
def gen_matriks() -> list:
    items = []

    def render_matrix_q(grid_cells):
        s = 82
        gap = 10
        out = []
        for r in range(3):
            for c in range(3):
                x = 18 + c * (s + gap)
                y = 18 + r * (s + gap)
                if r == 2 and c == 2:
                    out.append(cell_box(x, y, s, "", qmark=True))
                else:
                    out.append(cell_box(x, y, s, grid_cells[r][c]))
        w = 18 * 2 + 3 * s + 2 * gap
        return svg_wrap("".join(out), w, w, BG_Q)

    def render_matrix_exp(grid_cells, rule_text):
        s = 76
        gap = 9
        out = []
        for r in range(3):
            for c in range(3):
                x = 18 + c * (s + gap)
                y = 18 + r * (s + gap)
                out.append(cell_box(x, y, s, grid_cells[r][c], highlight=(r == 2 and c == 2)))
        w = 18 * 2 + 3 * s + 2 * gap
        out.append(f'<text x="{w / 2:.1f}" y="{w + 18:.1f}" text-anchor="middle" font-size="11.5" font-weight="bold" fill="{DARK}">{html.escape(rule_text)}</text>')
        return svg_wrap("".join(out), w, w + 32, BG_Q)

    # Family 1: Latin Square (shape x fill x count) — 15 items
    shape_sets = [
        ["circle", "square", "triangle"],
        ["diamond", "pentagon", "hexagon"],
        ["square", "triangle", "star"],
        ["circle", "diamond", "plus"],
        ["triangle", "hexagon", "circle"],
    ]
    fill_sets = [
        ["none", "light", "dark"],
        ["none", "teal", "dark"],
        ["light", "teal", "none"],
    ]
    for i in range(15):
        qid = f"TIU-FIG-MX-{i + 1:03d}"
        shs = shape_sets[i % len(shape_sets)]
        fls = fill_sets[i % len(fill_sets)]
        rot_row = [0, 90, 180] if i % 2 == 0 else [0, 0, 0]
        # Latin square permutations
        p_sh = [(0,1,2),(1,2,0),(2,0,1)]
        p_fl = [(0,1,2),(2,0,1),(1,2,0)]
        p_dt = [(1,2,3),(2,3,1),(3,1,2)]
        grid = []
        for r in range(3):
            row = []
            for c in range(3):
                sh = shs[p_sh[r][c]]
                fl = fls[p_fl[r][c]]
                dt = p_dt[r][c] if i % 3 != 0 else 0
                cell = draw_shape(sh, 41, 41, 25, rot_row[c], fill_color(fl), DARK, 2.2)
                if dt:
                    cell += draw_dots(41, 41, dt, 3.0, "#FFFFFF" if fl in ("dark", "teal") else DARK, 10)
                row.append(cell)
            grid.append(row)

        ans_sh = shs[p_sh[2][2]]
        ans_fl = fls[p_fl[2][2]]
        ans_dt = p_dt[2][2] if i % 3 != 0 else 0
        def mk_opt(sh, fl, dt, rot=0):
            s = draw_shape(sh, 48, 48, 28, rot, fill_color(fl), DARK, 2.4)
            if dt:
                s += draw_dots(48, 48, dt, 3.4, "#FFFFFF" if fl in ("dark", "teal") else DARK, 11.5)
            return s
        correct_in = mk_opt(ans_sh, ans_fl, ans_dt, rot_row[2])
        dists = [
            mk_opt(shs[(p_sh[2][2] + 1) % 3], ans_fl, ans_dt, rot_row[2]),
            mk_opt(ans_sh, fls[(p_fl[2][2] + 1) % 3], ans_dt, rot_row[2]),
            mk_opt(shs[(p_sh[2][2] + 2) % 3], fls[(p_fl[2][2] + 1) % 3], ans_dt, rot_row[2]),
            mk_opt(ans_sh, fls[(p_fl[2][2] + 2) % 3], (ans_dt % 3) + 1 if ans_dt else 0, rot_row[2]),
            mk_opt(ans_sh, ans_fl, (ans_dt % 3) + 1 if ans_dt else 1, rot_row[2]),
        ]
        options, correct = make_options(correct_in, dists, qid)
        q_src = save_svg(f"{qid}_q.svg", render_matrix_q(grid))
        # Build exp grid with smaller inner coords
        grid_e = []
        for r in range(3):
            row = []
            for c in range(3):
                sh = shs[p_sh[r][c]]
                fl = fls[p_fl[r][c]]
                dt = p_dt[r][c] if i % 3 != 0 else 0
                cell = draw_shape(sh, 38, 38, 23, rot_row[c], fill_color(fl), DARK, 2.0)
                if dt:
                    cell += draw_dots(38, 38, dt, 2.8, "#FFFFFF" if fl in ("dark", "teal") else DARK, 9.2)
                row.append(cell)
            grid_e.append(row)
        e_src = save_svg(f"{qid}_exp.svg", render_matrix_exp(grid_e, "Tiap baris & kolom: 3 bentuk & 3 warna"))
        items.append({
            "id": qid, "category": "TIU", "competency": "Figural", "subcompetency": "Penalaran Matriks",
            "indicator": "Menentukan elemen yang hilang dalam matriks 3×3 menggunakan prinsip kelengkapan atribut baris dan kolom",
            "type": "multiple_choice", "difficulty": "medium",
            "question": {"type": "mixed", "content": [
                {"type": "text", "value": "Perhatikan matriks gambar 3×3 berikut. Tentukan gambar yang tepat untuk mengisi kotak bertanda tanya (?) berdasarkan keteraturan baris dan kolom."},
                {"type": "image", "src": q_src, "alt": f"Penalaran matriks {qid}"},
            ]},
            "options": options, "correct_answer": correct,
            "explanation": {"content": [
                {"type": "text", "value": "Matriks mengikuti prinsip persegi Latin: setiap baris maupun kolom harus berisi tepat satu dari masing-masing bentuk dan masing-masing jenis arsiran tanpa pengulangan."},
                {"type": "image", "src": e_src, "alt": f"Pembahasan matriks {qid}"},
                {"type": "text", "value": f"Pada baris ke-3 dan kolom ke-3, atribut yang belum muncul adalah bentuk {ans_sh} dengan isian {ans_fl}{f' serta {ans_dt} titik' if ans_dt else ''}. Jawaban benar: {correct}."},
            ], "key_concept": "Prinsip distribusi lengkap (Latin Square) baris & kolom", "tip": "Cek atribut yang paling mencolok (bentuk → warna → jumlah titik) untuk mengeliminasi opsi dengan cepat."},
            "source_basis": "derived_practice",
            "reference_note": "KepmenPANRB 674/2026 — TIU Figural: Penalaran Matriks",
            "status": "READY",
        })

    # Family 2: Visual XOR & Union on 8-segment radial masks (20 items)
    for i in range(20):
        qid = f"TIU-FIG-MX-{i + 16:03d}"
        is_xor = i % 2 == 0
        op_name = "XOR (hanya garis yang muncul di salah satu gambar)" if is_xor else "UNION (gabungan seluruh garis)"
        row_pairs = [
            (0b00001101 + (i % 4), 0b00100110 + (i % 3)),
            (0b00010011 + (i % 5), 0b01001010 + (i % 2)),
            (0b00110001 + (i % 3), 0b00001110 + (i % 4)),
        ]
        grid, grid_e = [], []
        last_m3 = 0
        for r, (m1, m2) in enumerate(row_pairs):
            m1 &= 0xFF
            m2 &= 0xFF
            m3 = (m1 ^ m2) if is_xor else (m1 | m2)
            if m3 == 0:
                m1 |= 0b00000001
                m3 = (m1 ^ m2) if is_xor else (m1 | m2)
            last_m3 = m3
            grid.append([draw_segments_grid(41, 41, 25, m, DARK if c < 2 else TEAL, 2.8) for c, m in enumerate((m1, m2, m3))])
            grid_e.append([draw_segments_grid(38, 38, 23, m, DARK if c < 2 else TEAL, 2.6) for c, m in enumerate((m1, m2, m3))])
        m1_l, m2_l = row_pairs[2][0] & 0xFF, row_pairs[2][1] & 0xFF
        correct_in = draw_segments_grid(48, 48, 30, last_m3, TEAL, 3.2)
        alt_op = (m1_l | m2_l) if is_xor else (m1_l ^ m2_l)
        cand_masks = [alt_op, m1_l & m2_l, last_m3 ^ 0b00000001, last_m3 ^ 0b00010000, last_m3 ^ 0b00000100, last_m3 ^ 0b00000010, last_m3 ^ 0b00001000]
        for extra_b in range(8):
            cand_masks.append((last_m3 ^ (1 << extra_b)) & 0xFF)
        seen_m = {last_m3, 0}
        dists = []
        for cm in cand_masks:
            if cm not in seen_m:
                seen_m.add(cm)
                dists.append(draw_segments_grid(48, 48, 30, cm, TEAL, 3.2))
        options, correct = make_options(correct_in, dists, qid)
        q_src = save_svg(f"{qid}_q.svg", render_matrix_q(grid))
        e_src = save_svg(f"{qid}_exp.svg", render_matrix_exp(grid_e, "Kolom 3 = XOR(Kol 1, Kol 2)" if is_xor else "Kolom 3 = Gabungan(Kol 1, Kol 2)"))
        items.append({
            "id": qid, "category": "TIU", "competency": "Figural", "subcompetency": "Penalaran Matriks",
            "indicator": "Menerapkan operasi himpunan visual (gabungan/XOR) pada baris matriks 3×3",
            "type": "multiple_choice", "difficulty": "hard",
            "question": {"type": "mixed", "content": [
                {"type": "text", "value": "Pada setiap baris matriks, kolom ketiga dibentuk dari kombinasi kolom pertama dan kedua. Tentukan gambar yang mengisi tanda tanya (?)."},
                {"type": "image", "src": q_src, "alt": f"Matriks overlay {qid}"},
            ]},
            "options": options, "correct_answer": correct,
            "explanation": {"content": [
                {"type": "text", "value": f"Aturan horizontal pada tiap baris adalah operasi **{op_name}**: ruas yang sama akan {'saling menghilangkan' if is_xor else 'tetap ditampilkan'} pada kolom ke-3."},
                {"type": "image", "src": e_src, "alt": f"Pembahasan {qid}"},
                {"type": "text", "value": f"Menerapkan aturan tersebut pada baris ke-3 menghasilkan konfigurasi ruas pada opsi {correct}."},
            ], "key_concept": "Operasi overlay baris matriks: " + ("XOR" if is_xor else "Gabungan (UNION)"), "tip": "Cek satu ruas yang muncul di KEDUA gambar (kolom 1 dan 2): bila di kolom 3 hilang → XOR; bila tetap ada → UNION."},
            "source_basis": "derived_practice",
            "reference_note": "KepmenPANRB 674/2026 — TIU Figural: Penalaran Matriks",
            "status": "READY",
        })

    # Family 3: Dot count arithmetic matrix (Col1 + Col2 = Col3) — 15 items
    for i in range(15):
        qid = f"TIU-FIG-MX-{i + 36:03d}"
        is_row = i % 2 == 0
        sh_row = [["circle", "square", "triangle"], ["diamond", "pentagon", "hexagon"], ["square", "circle", "pentagon"]][i % 3]
        vals = [
            [1 + (i % 2), 2 + (i % 2), 3 + 2 * (i % 2)],
            [2, 1 + ((i + 1) % 3), 3 + ((i + 1) % 3)],
            [1 + ((i + 1) % 2), 3, 4 + ((i + 1) % 2)],
        ]
        # Cap at 6 dots
        vals = [[min(6, v) for v in row] for row in vals]
        for r in range(3):
            vals[r][2] = vals[r][0] + vals[r][1]
        if max(vals[r][2] for r in range(3)) > 6:
            vals = [[1, 2, 3], [2, 2, 4], [1, 4, 5]] if i % 2 == 0 else [[2, 1, 3], [1, 3, 4], [3, 2, 5]]
        grid, grid_e = [], []
        for r in range(3):
            gr, ge = [], []
            for c in range(3):
                sh = sh_row[r] if is_row else sh_row[c]
                fl = "light" if c == 2 else "none"
                gr.append(draw_shape(sh, 41, 41, 26, 0, fill_color(fl), DARK, 2.0) + draw_dots(41, 41, vals[r][c], 3.0, TEAL if c == 2 else DARK, 11.5))
                ge.append(draw_shape(sh, 38, 38, 24, 0, fill_color(fl), DARK, 1.9) + draw_dots(38, 38, vals[r][c], 2.8, TEAL if c == 2 else DARK, 10.5))
            grid.append(gr)
            grid_e.append(ge)
        ans_sh = sh_row[2]
        ans_n = vals[2][2]
        def dm_opt(sh, n, fl="light"):
            return draw_shape(sh, 48, 48, 30, 0, fill_color(fl), DARK, 2.2) + draw_dots(48, 48, n, 3.4, TEAL if fl == "light" else DARK, 13)
        correct_in = dm_opt(ans_sh, ans_n)
        dists = [
            dm_opt(ans_sh, max(1, ans_n - 1)),
            dm_opt(ans_sh, min(6, ans_n + 1)),
            dm_opt(sh_row[0], ans_n),
            dm_opt(ans_sh, ans_n, "none"),
            dm_opt(sh_row[1], max(1, ans_n - 1)),
        ]
        options, correct = make_options(correct_in, dists, qid)
        q_src = save_svg(f"{qid}_q.svg", render_matrix_q(grid))
        e_src = save_svg(f"{qid}_exp.svg", render_matrix_exp(grid_e, f"Jumlah titik Kol 1 + Kol 2 = Kol 3 ({vals[2][0]}+{vals[2][1]}={vals[2][2]})"))
        items.append({
            "id": qid, "category": "TIU", "competency": "Figural", "subcompetency": "Penalaran Matriks",
            "indicator": "Menghitung penjumlahan kuantitas elemen di dalam bangun sepanjang baris matriks",
            "type": "multiple_choice", "difficulty": "easy" if i < 6 else "medium",
            "question": {"type": "mixed", "content": [
                {"type": "text", "value": "Amati bentuk bangun dan jumlah titik di dalam tiap sel matriks 3×3 berikut. Tentukan gambar yang mengisi tanda tanya (?)."},
                {"type": "image", "src": q_src, "alt": f"Matriks aritmetika titik {qid}"},
            ]},
            "options": options, "correct_answer": correct,
            "explanation": {"content": [
                {"type": "text", "value": f"Pada setiap baris, jumlah titik kolom 3 merupakan hasil penjumlahan kolom 1 dan kolom 2. Baris ke-1: {vals[0][0]}+{vals[0][1]}={vals[0][2]}; baris ke-2: {vals[1][0]}+{vals[1][1]}={vals[1][2]}; maka baris ke-3: {vals[2][0]}+{vals[2][1]}={vals[2][2]} titik dengan bangun {ans_sh} berarsir lembut."},
                {"type": "image", "src": e_src, "alt": f"Pembahasan {qid}"},
                {"type": "text", "value": f"Oleh karena itu, jawaban yang tepat adalah opsi {correct}."},
            ], "key_concept": "Penjumlahan elemen horizontal (Kol 1 + Kol 2 = Kol 3)", "tip": "Konversi elemen visual ke angka sederhana di setiap baris agar pola langsung terbaca."},
            "source_basis": "derived_practice",
            "reference_note": "KepmenPANRB 674/2026 — TIU Figural: Penalaran Matriks",
            "status": "READY",
        })

    return items


def main():
    analogi = gen_analogi()
    serial = gen_serial()
    matriks = gen_matriks()
    all_items = analogi + serial + matriks
    assert len(all_items) == 200, f"Expected 200 figural items, got {len(all_items)}"
    OUT_JSON.write_text(json.dumps(all_items, ensure_ascii=False, indent=2), encoding="utf-8")
    svg_count = len(list(ASSET_DIR.glob("*.svg")))
    print(f"OK: Generated {len(all_items)} TIU Figural questions ({len(analogi)} Analogi, {len(serial)} Serial, {len(matriks)} Matriks)")
    print(f"OK: Created {svg_count} local SVG files in {ASSET_DIR}")


if __name__ == "__main__":
    main()
