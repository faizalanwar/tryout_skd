"""Idempotently merge scripts/data/extra_5/*.json into the 14 base scripts/data/*.json banks."""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
EXTRA = DATA / "extra_5"

PAIRS = [
    ("twk_nasionalisme.json", "twk_nasionalisme_extra.json", 180),
    ("twk_integritas.json", "twk_integritas_extra.json", 180),
    ("twk_bela_negara.json", "twk_bela_negara_extra.json", 150),
    ("twk_konsensus.json", "twk_konsensus_extra.json", 240),
    ("twk_bahasa_indonesia.json", "twk_bahasa_indonesia_extra.json", 150),
    ("tiu_verbal.json", "tiu_verbal_extra.json", 330),
    ("tiu_numerik.json", "tiu_numerik_extra.json", 480),
    ("tiu_figural.json", "tiu_figural_extra.json", 240),
    ("tkp_pelayanan_publik.json", "tkp_pelayanan_publik_extra.json", 240),
    ("tkp_jejaring_kerja.json", "tkp_jejaring_kerja_extra.json", 210),
    ("tkp_sosial_budaya.json", "tkp_sosial_budaya_extra.json", 210),
    ("tkp_tik.json", "tkp_tik_extra.json", 240),
    ("tkp_profesionalisme.json", "tkp_profesionalisme_extra.json", 240),
    ("tkp_anti_radikalisme.json", "tkp_anti_radikalisme_extra.json", 210),
]

total = 0
for base_fn, extra_fn, expected in PAIRS:
    base = json.loads((DATA / base_fn).read_text(encoding="utf-8"))
    extra = json.loads((EXTRA / extra_fn).read_text(encoding="utf-8"))
    seen = {q["id"] for q in base}
    added = 0
    for q in extra:
        if q["id"] not in seen:
            base.append(q)
            seen.add(q["id"])
            added += 1
    assert len(base) == expected, f"{base_fn}: got {len(base)}, expected {expected}"
    (DATA / base_fn).write_text(json.dumps(base, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{base_fn}: +{added} -> {len(base)}")
    total += len(base)
assert total == 3300, f"Expected 3300, got {total}"
print(f"MERGED OK: TOTAL = {total}")
