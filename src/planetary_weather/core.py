"""ARA 1446 — Planetary Weather core.

Published planetary averages (NASA fact-sheet style), fixed reference data.
No live feed: this is an educational comparison of weather and atmospheres.
"""
from __future__ import annotations

VERSION = "1.0.0"
PORT = 14460
REFERENCE_DATE = "2026-12-18"

# name, mean_c, min_c, max_c, pressure_bar (surface or 1-bar level for giants),
# peak wind km/h, atmosphere, gravity m/s2, day_hours, color
_PLANETS = [
    ("Mercury", 167, -173, 427, 0.0, 0, "exosphere: O, Na, H", 3.7, 4222.6, "#a8a29e"),
    ("Venus", 464, 437, 497, 92.0, 360, "CO2 96.5%, N2 3.5%, H2SO4 clouds", 8.9, 2802.0, "#f59e0b"),
    ("Earth", 15, -89, 58, 1.0, 408, "N2 78%, O2 21%, Ar 1%", 9.8, 24.0, "#38bdf8"),
    ("Mars", -63, -140, 30, 0.006, 100, "CO2 95%, N2 2.7%, Ar 1.6%", 3.7, 24.7, "#f87171"),
    ("Jupiter", -110, -160, -100, 1.0, 620, "H2 90%, He 10%", 24.8, 9.9, "#fdba74"),
    ("Saturn", -140, -175, -110, 1.0, 1800, "H2 96%, He 3%", 10.4, 10.7, "#fde68a"),
    ("Uranus", -195, -224, -180, 1.0, 900, "H2 83%, He 15%, CH4 2%", 8.9, 17.2, "#67e8f9"),
    ("Neptune", -200, -218, -190, 1.0, 2100, "H2 80%, He 19%, CH4 1%", 11.2, 16.1, "#818cf8"),
]
_KEYS = ("name", "mean_c", "min_c", "max_c", "pressure_bar", "wind_kmh",
         "atmosphere", "gravity_ms2", "day_hours", "color")
PLANETS = [dict(zip(_KEYS, row)) for row in _PLANETS]
_BY_NAME = {p["name"].lower(): p for p in PLANETS}


def get_planet(name):
    p = _BY_NAME.get(str(name).strip().lower())
    if p is None:
        raise ValueError(f"unknown planet: {name!r} (choose from {[p['name'] for p in PLANETS]})")
    return dict(p)


def wind_category(kmh):
    if kmh <= 0:
        return "airless"
    if kmh < 60:
        return "breeze"
    if kmh < 120:
        return "storm"
    if kmh < 500:
        return "hurricane-plus"
    return "supersonic-jet"


def suit_note(p):
    if p["name"] == "Earth":
        return "shirt sleeves (mostly)"
    if p["pressure_bar"] > 10:
        return "crushing pressure: armored bathyscaphe, not a suit"
    if p["pressure_bar"] < 0.01:
        return "full pressure suit, own oxygen"
    if p["mean_c"] < -100:
        return "no surface to stand on: floating habitat only"
    return "pressure suit with thermal control"


def enrich(p):
    out = dict(p)
    out["temp_span_c"] = p["max_c"] - p["min_c"]
    out["pressure_vs_earth"] = round(p["pressure_bar"] / 1.0, 4)
    out["wind_category"] = wind_category(p["wind_kmh"])
    out["suit_note"] = suit_note(p)
    return out


def compare(names):
    if not names:
        raise ValueError("choose at least one planet")
    seen, rows = set(), []
    for name in names:
        p = get_planet(name)
        if p["name"] not in seen:
            seen.add(p["name"])
            rows.append(enrich(p))
    hottest = max(rows, key=lambda r: r["mean_c"])
    coldest = min(rows, key=lambda r: r["mean_c"])
    windiest = max(rows, key=lambda r: r["wind_kmh"])
    widest = max(rows, key=lambda r: r["temp_span_c"])
    return {
        "reference_date": REFERENCE_DATE,
        "planets": rows,
        "summary": {
            "count": len(rows),
            "hottest": hottest["name"], "hottest_mean_c": hottest["mean_c"],
            "coldest": coldest["name"], "coldest_mean_c": coldest["mean_c"],
            "mean_temp_gap_c": hottest["mean_c"] - coldest["mean_c"],
            "windiest": windiest["name"], "windiest_kmh": windiest["wind_kmh"],
            "widest_span": widest["name"], "widest_span_c": widest["temp_span_c"],
        },
    }


def demo_data():
    return compare([p["name"] for p in PLANETS])


def chart_svg():
    rows = PLANETS
    width, height, left, top, plot_h = 960, 460, 90, 60, 300
    lo, hi = -250.0, 550.0
    zero_y = top + plot_h * (hi / (hi - lo))
    slot = (width - left - 30) / len(rows)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" font-family="sans-serif">',
             f'<rect width="{width}" height="{height}" fill="#0b1020"/>',
             '<text x="90" y="36" font-size="22" fill="#e2e8f0">Mean temperature by planet (°C) — ARA 1446</text>',
             f'<line x1="{left}" y1="{zero_y:.1f}" x2="{width-30}" y2="{zero_y:.1f}" stroke="#475569" stroke-width="2"/>']
    for i, p in enumerate(rows):
        x = left + i * slot + 12
        bw = slot - 24
        y = top + plot_h * (hi - p["mean_c"]) / (hi - lo)
        y0, y1 = min(y, zero_y), max(y, zero_y)
        parts.append(f'<rect x="{x:.1f}" y="{y0:.1f}" width="{bw:.1f}" height="{max(2.0, y1-y0):.1f}" rx="6" fill="{p["color"]}"/>')
        label_y = y0 - 8 if p["mean_c"] >= 0 else y1 + 20
        parts.append(f'<text x="{x+bw/2:.1f}" y="{label_y:.1f}" font-size="15" text-anchor="middle" fill="#e2e8f0">{p["mean_c"]}°</text>')
        parts.append(f'<text x="{x+bw/2:.1f}" y="{top+plot_h+28}" font-size="15" text-anchor="middle" fill="#94a3b8">{p["name"]}</text>')
    parts.append(f'<text x="90" y="{height-18}" font-size="13" fill="#64748b">Published planetary averages · reference {REFERENCE_DATE} · generated by ARA 1446</text></svg>')
    return "\n".join(parts) + "\n"
