"""Build Farhan Khalid's Monochrome Slate Binary (0/1) GitHub Profile Suite.

Strictly follows the user's requested 5-color palette:
  - #FFFFFF  Pure White       (primary text, brightest highlights)
  - #B0BEC5  Light Silver     (primary accents, keywords, bright UI)
  - #78909C  Mid Steel Slate  (secondary accents, labels, midtones)
  - #455A64  Deep Slate Gray  (borders, tracks, shadows)
  - #000000  Pure Black       (canvas background)

Generates:
  1. profile_mono_v4.svg    (1440 x 880) — Binary (0/1) waving portrait generated
       directly from farhan.jpg + full unclipped FarhanKhalid.java + console.
  2. profile_details_v4.svg (1440 x 560) — Matching monochrome Bento dashboard.
"""

from __future__ import annotations

import html
import math
from pathlib import Path
from PIL import Image, ImageEnhance, ImageOps

SCRIPT_DIR = Path(__file__).resolve().parent
WORKSPACE_ROOT = SCRIPT_DIR.parent

PHOTO_CANDIDATES = [
    WORKSPACE_ROOT / "old" / "assets" / "farhan.jpg",
    WORKSPACE_ROOT.parent / "old" / "assets" / "farhan.jpg",
]

# User's exact 5-color monochrome slate palette (with subtle surface opacity)
P = {
    "white": "#FFFFFF",
    "black": "#000000",
    "silver": "#B0BEC5",
    "steel": "#78909C",
    "slate": "#455A64",
    # Subtle dark card surfaces strictly derived from #000000 + #455A64
    "card": "#090c0e",
    "header": "#0f1417",
    "chip": "#12181c",
}


def ts(text: str, color: str, weight: str | None = None) -> str:
    w = f' font-weight="{weight}"' if weight else ""
    return f'<tspan fill="{color}"{w}>{html.escape(text)}</tspan>'


def build_binary_portrait(cols: int = 86, rows: int = 66) -> str:
    """Convert farhan.jpg into a crisp, waving SVG portrait made of ONLY 0 and 1."""
    photo_path = next((p for p in PHOTO_CANDIDATES if p.exists()), None)
    if photo_path is None:
        raise FileNotFoundError(
            "Could not find farhan.jpg. Checked:\n"
            + "\n".join(f"  - {p}" for p in PHOTO_CANDIDATES)
        )

    img = Image.open(photo_path).convert("L")
    # Center-tight portrait crop keeping full hair, glasses, face, shirt & suit
    w, h = img.size
    crop_box = (int(w * 0.04), int(h * 0.02), int(w * 0.96), int(h * 0.98))
    img = img.crop(crop_box)
    img = ImageOps.autocontrast(img, cutoff=1)
    img = ImageEnhance.Contrast(img).enhance(1.32)
    img = ImageEnhance.Sharpness(img).enhance(1.30)
    img = img.resize((cols, rows), Image.Resampling.LANCZOS)
    px = img.load()

    # Exact placement inside left portrait panel: inner box x=42, y=126, w=502, h=640
    start_x = 56.0
    start_y = 148.0
    row_h = 9.05
    text_w = 474.0
    font_size = 8.4

    # 4 luminance tiers using ONLY user's exact palette
    def tier_color(lum: int) -> str | None:
        if lum < 24:
            return None  # Pure #000000 void
        if lum < 82:
            return P["slate"]   # #455A64
        if lum < 142:
            return P["steel"]   # #78909C
        if lum < 200:
            return P["silver"]  # #B0BEC5
        return P["white"]       # #FFFFFF

    svg_rows = []
    for r in range(rows):
        y = start_y + r * row_h
        # Run-length encode adjacent characters of the same color for tiny, fast SVG
        segments: list[tuple[str, str]] = []
        cur_color: str | None = None
        cur_buf: list[str] = []

        for c in range(cols):
            lum = int(px[c, r])
            col = tier_color(lum)
            if col is None:
                ch = " "
                col_key = ""
            else:
                # Deterministic pleasing 0/1 binary texture; denser '1' in brights, '0' in shadows
                bit = "1" if ((r * 7 + c * 13 + lum // 32) % 3 != 0 if lum > 155 else (r * 5 + c * 11) % 2 == 0) else "0"
                ch = bit
                col_key = col

            if col_key != cur_color:
                if cur_buf:
                    segments.append((cur_color or "", "".join(cur_buf)))
                cur_color = col_key
                cur_buf = [ch]
            else:
                cur_buf.append(ch)
        if cur_buf:
            segments.append((cur_color or "", "".join(cur_buf)))

        # Skip completely empty rows
        if all(col == "" for col, _ in segments):
            continue

        tspans = []
        for col, txt in segments:
            if not col:
                tspans.append(f"<tspan>{txt}</tspan>")
            else:
                tspans.append(f'<tspan fill="{col}">{txt}</tspan>')

        # Silky, subtle horizontal sine-wave sway (keeps portrait 100% razor-sharp!)
        phase_delay = (r * 0.11) % 3.6
        amp = 2.4
        svg_rows.append(
            f'<g>'
            f'<text x="{start_x:.1f}" y="{y:.1f}" '
            f'font-family="\'JetBrains Mono\', Consolas, \'Courier New\', monospace" '
            f'font-size="{font_size}" font-weight="700" '
            f'textLength="{text_w:.1f}" lengthAdjust="spacing" xml:space="preserve">'
            f'{"".join(tspans)}</text>'
            f'<animateTransform attributeName="transform" type="translate" '
            f'values="-{amp:.1f} 0; {amp:.1f} 0; -{amp:.1f} 0" '
            f'dur="3.6s" begin="-{phase_delay:.2f}s" repeatCount="indefinite" '
            f'calcMode="spline" keySplines="0.45 0 0.55 1; 0.45 0 0.55 1"/>'
            f'</g>'
        )

    return "\n".join(svg_rows)


def build_code_lines() -> list[str]:
    """26 verified Java OOP profile lines in strict monochrome slate hierarchy."""
    return [
        ts("// Full Stack (MERN) | Android & ML Engineer | Delhi, India", P["slate"]),
        ts("public class ", P["silver"], "700") + ts("FarhanKhalid ", P["white"], "700") + ts("{", P["steel"]),
        "",
        ts("    private final ", P["steel"]) + ts("String ", P["silver"]) + ts("role      ", P["white"]) + ts("= ", P["steel"]) + ts('"Full Stack Dev @ PropNex"', P["silver"]) + ts(";", P["steel"]),
        ts("    private final ", P["steel"]) + ts("String ", P["silver"]) + ts("location  ", P["white"]) + ts("= ", P["steel"]) + ts('"Delhi, India"', P["silver"]) + ts(";", P["steel"]),
        ts("    private final ", P["steel"]) + ts("String ", P["silver"]) + ts("portfolio ", P["white"]) + ts("= ", P["steel"]) + ts('"farhan-khalid-portfolio.vercel.app"', P["silver"]) + ts(";", P["steel"]),
        ts("    private final ", P["steel"]) + ts("String ", P["silver"]) + ts("email     ", P["white"]) + ts("= ", P["steel"]) + ts('"farhankhalid17968@gmail.com"', P["silver"]) + ts(";", P["steel"]),
        "",
        ts("    private final ", P["steel"]) + ts("String", P["silver"]) + ts("[] ", P["steel"]) + ts("languages ", P["white"]) + ts("= ", P["steel"]) + ts('{"Java", "Python", "JS", "C++", "SQL"}', P["silver"]) + ts(";", P["steel"]),
        ts("    private final ", P["steel"]) + ts("String", P["silver"]) + ts("[] ", P["steel"]) + ts("webStack  ", P["white"]) + ts("= ", P["steel"]) + ts('{"React", "Node", "Express", "MongoDB"}', P["silver"]) + ts(";", P["steel"]),
        ts("    private final ", P["steel"]) + ts("String", P["silver"]) + ts("[] ", P["steel"]) + ts("mobileAI  ", P["white"]) + ts("= ", P["steel"]) + ts('{"Android", "Flutter", "TFLite", "OpenCV"}', P["silver"]) + ts(";", P["steel"]),
        "",
        ts("    static class ", P["silver"], "700") + ts("Education ", P["white"], "700") + ts("{", P["steel"]),
        ts("        String ", P["steel"]) + ts("bTech   ", P["white"]) + ts("= ", P["steel"]) + ts('"B.Tech AI & DS | Galgotias (2023-26)"', P["silver"]) + ts("; ", P["steel"]) + ts("// 8.21 CGPA", P["slate"]),
        ts("        String ", P["steel"]) + ts("diploma ", P["white"]) + ts("= ", P["steel"]) + ts('"Diploma CS | Jamia Millia (2020-23)"', P["silver"]) + ts("; ", P["steel"]) + ts("// 84%", P["slate"]),
        ts("    }", P["steel"]),
        "",
        ts("    static class ", P["silver"], "700") + ts("Featured ", P["white"], "700") + ts("{", P["steel"]),
        ts("        String ", P["steel"]) + ts("propNexAI ", P["white"]) + ts("= ", P["steel"]) + ts('"Voice AI Platform | 5k+ calls/day"', P["silver"]) + ts(";", P["steel"]),
        ts("        String ", P["steel"]) + ts("isLens    ", P["white"]) + ts("= ", P["steel"]) + ts('"Play Store ISL App | 96% Accuracy"', P["silver"]) + ts(";", P["steel"]),
        ts("    }", P["steel"]),
        "",
        ts("    public static void ", P["silver"], "700") + ts("main", P["white"], "700") + ts("(String[] args) {", P["steel"]),
        ts("        System", P["white"]) + ts(".", P["steel"]) + ts("out", P["silver"]) + ts(".", P["steel"]) + ts("println", P["white"]) + ts("(", P["steel"]) + ts('"Building scalable Web, Android & ML apps."', P["silver"]) + ts(");", P["steel"]),
        ts("    }", P["steel"]),
        ts("}", P["steel"]),
    ]


def generate_hero_svg(binary_portrait: str) -> str:
    """Generate profile_mono_v4.svg (1440 x 880)."""
    W, H = 1440, 880

    code_lines = build_code_lines()
    code_x = 636
    gutter_x = 614
    code_y0 = 148
    line_h = 20.0

    total_dur = 5.4
    step_dur = 0.13
    clip_defs = []
    code_rows = []

    for i, content in enumerate(code_lines):
        y = code_y0 + i * line_h
        code_rows.append(
            f'<text x="{gutter_x}" y="{y:.1f}" text-anchor="end" '
            f'font-family="\'JetBrains Mono\', Consolas, \'Courier New\', monospace" '
            f'font-size="13" fill="{P["slate"]}">{i + 1:02d}</text>'
        )
        if not content:
            continue
        start = 0.30 + i * step_dur
        end = min(start + 0.30, total_dur - 0.15)
        t1 = start / total_dur
        t2 = end / total_dur
        cid = f"cl{i}"
        clip_defs.append(
            f'<clipPath id="{cid}">'
            f'<rect x="{code_x - 4}" y="{y - 16:.1f}" width="0" height="22">'
            f'<animate attributeName="width" values="0;0;765;765" '
            f'keyTimes="0;{t1:.4f};{t2:.4f};1" dur="{total_dur}s" repeatCount="1" fill="freeze"/>'
            f'</rect></clipPath>'
        )
        code_rows.append(
            f'<g clip-path="url(#{cid})">'
            f'<text x="{code_x}" y="{y:.1f}" '
            f'font-family="\'JetBrains Mono\', Consolas, \'Courier New\', monospace" '
            f'font-size="13.8" xml:space="preserve">{content}</text>'
            f'</g>'
        )

    term_x = 602
    term_y0 = 754
    term_lh = 24
    prompt_prefix = (
        ts("farhan@dev", P["white"], "700")
        + ts(":", P["slate"])
        + ts("~/HelloWorld-Farhan", P["silver"], "700")
        + ts(" ❯ ", P["steel"], "700")
    )
    term_rows_data = [
        (4.10, prompt_prefix + ts("javac FarhanKhalid.java && java FarhanKhalid", P["white"])),
        (4.48, ts("  ▸ ", P["silver"]) + ts("Building scalable Web, Android & ML apps.", P["silver"])),
        (4.82, ts("  [✓] BUILD SUCCESSFUL", P["white"], "700") + ts("  •  0 errors  •  Delhi, India  •  MERN | Android | AI-ML", P["steel"])),
        (5.15, prompt_prefix),
    ]
    term_rows = []
    for idx, (delay, content) in enumerate(term_rows_data):
        ty = term_y0 + idx * term_lh
        term_rows.append(
            f'<g opacity="0">'
            f'<text x="{term_x}" y="{ty}" '
            f'font-family="\'JetBrains Mono\', Consolas, \'Courier New\', monospace" '
            f'font-size="13.5" xml:space="preserve">{content}</text>'
            f'<animate attributeName="opacity" from="0" to="1" begin="{delay:.2f}s" dur="0.22s" fill="freeze"/>'
            f'</g>'
        )

    cursor_x = term_x + 271
    cursor_y = term_y0 + 3 * term_lh - 11

    # Subtle slate dot grid on pure black background
    grid_dots = []
    for gx in range(40, W - 20, 48):
        for gy in range(88, H - 20, 48):
            grid_dots.append(f'<circle cx="{gx}" cy="{gy}" r="1" fill="{P["slate"]}" opacity="0.28"/>')

    # Clean silver HUD corner brackets around binary portrait
    bx1, by1, bx2, by2, bl = 48, 134, 538, 760, 18
    brackets = (
        f'<path d="M{bx1} {by1+bl} V{by1} H{bx1+bl} '
        f'M{bx2-bl} {by1} H{bx2} V{by1+bl} '
        f'M{bx1} {by2-bl} V{by2} H{bx1+bl} '
        f'M{bx2-bl} {by2} H{bx2} V{by2-bl}" '
        f'fill="none" stroke="{P["silver"]}" stroke-width="1.6" stroke-opacity="0.65" stroke-linecap="round"/>'
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Farhan Khalid — Monochrome Binary Profile">
  <defs>
    <linearGradient id="accentRule" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{P['slate']}"/>
      <stop offset="50%" stop-color="{P['white']}"/>
      <stop offset="100%" stop-color="{P['slate']}"/>
    </linearGradient>
    <clipPath id="outerClip">
      <rect x="6" y="6" width="{W - 12}" height="{H - 12}" rx="18"/>
    </clipPath>
    <clipPath id="portraitClip">
      <rect x="42" y="126" width="502" height="640" rx="10"/>
    </clipPath>
    {"".join(clip_defs)}
  </defs>

  <g clip-path="url(#outerClip)">
    <!-- Pure Black Canvas -->
    <rect x="6" y="6" width="{W - 12}" height="{H - 12}" fill="{P['black']}"/>
    {"".join(grid_dots)}

    <!-- Top Bar -->
    <rect x="6" y="6" width="{W - 12}" height="58" fill="{P['header']}"/>
    <line x1="6" y1="64" x2="{W - 6}" y2="64" stroke="{P['slate']}" stroke-width="1"/>
    <rect x="6" y="63" width="{W - 12}" height="1.5" fill="url(#accentRule)" opacity="0.75"/>

    <!-- Monochrome Window Dots -->
    <circle cx="36" cy="35" r="6" fill="{P['white']}"/>
    <circle cx="58" cy="35" r="6" fill="{P['silver']}"/>
    <circle cx="80" cy="35" r="6" fill="{P['slate']}"/>

    <!-- Brand Pill -->
    <rect x="112" y="20" width="214" height="30" rx="8" fill="{P['black']}" stroke="{P['slate']}" stroke-width="1"/>
    <text x="128" y="39.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="12.5" font-weight="700" fill="{P['white']}">01</text>
    <text x="150" y="39.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="12.5" font-weight="700" fill="{P['silver']}">FARHAN.DEV</text>
    <text x="238" y="39.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{P['steel']}">// v4.0</text>

    <!-- Active File Tab -->
    <rect x="346" y="18" width="210" height="46" rx="10" fill="{P['black']}" stroke="{P['steel']}" stroke-width="1"/>
    <rect x="346" y="56" width="210" height="10" fill="{P['black']}"/>
    <text x="366" y="40" font-family="'JetBrains Mono', Consolas, monospace" font-size="13" fill="{P['white']}" font-weight="700">J</text>
    <text x="383" y="40" font-family="'JetBrains Mono', Consolas, monospace" font-size="13" fill="{P['silver']}">FarhanKhalid.java</text>

    <!-- Live Status Pill -->
    <rect x="1132" y="20" width="276" height="30" rx="15" fill="{P['black']}" stroke="{P['silver']}" stroke-width="1"/>
    <circle cx="1152" cy="35" r="4" fill="{P['white']}">
      <animate attributeName="opacity" values="1;0.25;1" dur="2s" repeatCount="indefinite"/>
    </circle>
    <text x="1166" y="39.5" font-family="'Segoe UI', -apple-system, sans-serif" font-size="11.8" fill="{P['white']}" font-weight="600">ONLINE • SDE / FULL STACK / AI-ML</text>

    <!-- LEFT PANEL: Crisp Waving Binary (0 / 1) Portrait -->
    <rect x="30" y="82" width="526" height="768" rx="14" fill="{P['black']}" stroke="{P['slate']}" stroke-width="1.2"/>
    <rect x="30" y="82" width="526" height="34" rx="14" fill="{P['header']}"/>
    <rect x="30" y="102" width="526" height="14" fill="{P['header']}"/>
    <line x1="30" y1="116" x2="556" y2="116" stroke="{P['slate']}" stroke-width="1"/>
    <text x="48" y="103.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{P['white']}" font-weight="600">◉ BINARY_PORTRAIT // 0_1.matrix</text>
    <text x="538" y="103.5" text-anchor="end" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" fill="{P['steel']}">WAVE • 86×66</text>

    <g clip-path="url(#portraitClip)">
      <rect x="42" y="126" width="502" height="640" fill="{P['black']}"/>
      {binary_portrait}
    </g>

    {brackets}

    <!-- Portrait Footer -->
    <line x1="30" y1="776" x2="556" y2="776" stroke="{P['slate']}" stroke-width="1"/>
    <text x="48" y="809" font-family="'Segoe UI', -apple-system, sans-serif" font-size="17" font-weight="700" fill="{P['white']}">Farhan Khalid</text>
    <text x="48" y="831" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{P['steel']}">Delhi, India • @HelloWorld-Farhan</text>
    <rect x="434" y="797" width="104" height="28" rx="8" fill="{P['header']}" stroke="{P['silver']}" stroke-width="1"/>
    <text x="486" y="815.5" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" font-weight="700" fill="{P['white']}">AI &amp; DS</text>

    <!-- RIGHT TOP PANEL: Full Unclipped Java Code -->
    <rect x="576" y="82" width="834" height="598" rx="14" fill="{P['card']}" stroke="{P['slate']}" stroke-width="1.2"/>
    <rect x="576" y="82" width="834" height="34" rx="14" fill="{P['header']}"/>
    <rect x="576" y="102" width="834" height="14" fill="{P['header']}"/>
    <line x1="576" y1="116" x2="1410" y2="116" stroke="{P['slate']}" stroke-width="1"/>
    <text x="596" y="103.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{P['white']}" font-weight="600">◆ src/com/farhan/FarhanKhalid.java</text>
    <text x="1390" y="103.5" text-anchor="end" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" fill="{P['steel']}">Java 21 • UTF-8 • 26 lines</text>

    <line x1="624" y1="116" x2="624" y2="680" stroke="{P['slate']}" stroke-width="1" opacity="0.6"/>

    {"".join(code_rows)}

    <!-- RIGHT BOTTOM PANEL: Command Line Console -->
    <rect x="576" y="696" width="834" height="154" rx="14" fill="{P['black']}" stroke="{P['slate']}" stroke-width="1.2"/>
    <rect x="576" y="696" width="834" height="30" rx="14" fill="{P['header']}"/>
    <rect x="576" y="712" width="834" height="14" fill="{P['header']}"/>
    <line x1="576" y1="726" x2="1410" y2="726" stroke="{P['slate']}" stroke-width="1"/>
    <text x="596" y="715.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{P['white']}" font-weight="700">❯ CONSOLE — bash</text>
    <text x="1390" y="715.5" text-anchor="end" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" fill="{P['silver']}">● READY</text>

    {"".join(term_rows)}

    <rect x="{cursor_x}" y="{cursor_y}" width="8.5" height="14" rx="1.5" fill="{P['white']}" opacity="0">
      <animate attributeName="opacity" values="0;0;1;0;1;0" keyTimes="0;0.90;0.91;0.95;0.96;1" dur="5.6s" repeatCount="1" fill="freeze"/>
      <animate attributeName="opacity" values="1;0;1" begin="5.6s" dur="1.05s" repeatCount="indefinite"/>
    </rect>
  </g>

  <rect x="6" y="6" width="{W - 12}" height="{H - 12}" rx="18" fill="none" stroke="{P['steel']}" stroke-width="1.5"/>
</svg>
'''


def _pill(x: float, y: float, label: str, border_color: str) -> tuple[str, float]:
    w = max(56.0, len(label) * 7.6 + 22)
    svg = (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="28" rx="7" '
        f'fill="{P["chip"]}" stroke="{border_color}" stroke-width="1"/>'
        f'<circle cx="{x + 11:.1f}" cy="{y + 14:.1f}" r="3" fill="{P["white"]}"/>'
        f'<text x="{x + 20:.1f}" y="{y + 18:.1f}" '
        f'font-family="\'JetBrains Mono\', Consolas, monospace" font-size="11.5" '
        f'font-weight="600" fill="{P["white"]}">{html.escape(label)}</text>'
    )
    return svg, w


def _pill_row(start_x: float, y: float, items: list[tuple[str, str]], gap: float = 8) -> str:
    out = []
    cx = start_x
    for label, color in items:
        s, w = _pill(cx, y, label, color)
        out.append(s)
        cx += w + gap
    return "".join(out)


def generate_details_svg() -> str:
    """Generate profile_details_v4.svg (1440 x 560) — Monochrome Slate Bento."""
    W, H = 1440, 560

    kpis = [
        ("5,000+", "CALLS / DAY", "PropNexAI Voice Platform", P["white"], 0.90),
        ("96%", "ISL ACCURACY", "ISLens Play Store App", P["silver"], 0.96),
        ("65%", "FASTER LOAD", "PropNex Web (4.2s → 1.4s)", P["steel"], 0.65),
        ("8.21", "B.TECH CGPA", "Galgotias • AI &amp; DS (2026)", P["silver"], 0.821),
    ]
    kpi_svg = []
    tile_w = 330
    gap = 20
    for i, (num, label, sub, color, pct) in enumerate(kpis):
        x = 30 + i * (tile_w + gap)
        y = 30
        bar_w = int((tile_w - 44) * pct)
        kpi_svg.append(f'''
    <rect x="{x}" y="{y}" width="{tile_w}" height="122" rx="14" fill="{P['card']}" stroke="{P['slate']}" stroke-width="1.2"/>
    <rect x="{x}" y="{y}" width="{tile_w}" height="3" rx="2" fill="{color}"/>
    <text x="{x + 22}" y="{y + 30}" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" font-weight="700" fill="{P['silver']}">{label}</text>
    <text x="{x + 22}" y="{y + 72}" font-family="'Segoe UI', -apple-system, sans-serif" font-size="34" font-weight="800" fill="{P['white']}">{num}</text>
    <text x="{x + 22}" y="{y + 94}" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12" fill="{P['steel']}">{sub}</text>
    <rect x="{x + 22}" y="{y + 105}" width="{tile_w - 44}" height="5" rx="2.5" fill="{P['slate']}" opacity="0.45"/>
    <rect x="{x + 22}" y="{y + 105}" width="0" height="5" rx="2.5" fill="{color}">
      <animate attributeName="width" from="0" to="{bar_w}" begin="{0.2 + i * 0.15:.2f}s" dur="1.1s" fill="freeze"/>
    </rect>''')

    row_lang = _pill_row(52, 256, [
        ("Java", P["silver"]), ("Python", P["silver"]), ("JS", P["steel"]),
        ("C++", P["steel"]), ("SQL", P["slate"]),
    ])
    row_web = _pill_row(52, 326, [
        ("React", P["silver"]), ("Node.js", P["silver"]), ("Express", P["steel"]),
        ("MongoDB", P["slate"]),
    ])
    row_web2 = _pill_row(52, 362, [
        ("Django", P["steel"]), ("Firebase", P["silver"]), ("REST APIs", P["slate"]),
    ])
    row_ai = _pill_row(52, 432, [
        ("Android", P["silver"]), ("Flutter", P["steel"]), ("TFLite", P["silver"]),
        ("OpenCV", P["slate"]),
    ])
    row_ai2 = _pill_row(52, 468, [
        ("MediaPipe", P["silver"]), ("LLMs", P["steel"]), ("RAG", P["slate"]),
    ])

    wave_bars = []
    heights = [10, 20, 14, 28, 18, 32, 16, 24, 12, 26, 20, 14, 22, 10]
    for idx, bh in enumerate(heights):
        bx = 812 + idx * 9
        by = 300 - bh // 2
        dur = 0.9 + (idx % 4) * 0.22
        c = P["white"] if idx % 3 == 0 else P["silver"]
        wave_bars.append(
            f'<rect x="{bx}" y="{by}" width="5" height="{bh}" rx="2.5" fill="{c}">'
            f'<animate attributeName="height" values="{bh};{max(6, bh//2)};{min(34, bh+8)};{bh}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{by};{300 - max(6, bh//2)//2};{300 - min(34, bh+8)//2};{by}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
            f'</rect>'
        )

    ring_circ = 163.36
    ring_offset = ring_circ * (1 - 0.96)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Farhan Khalid — Monochrome Bento Dashboard">
  <rect x="6" y="6" width="{W - 12}" height="{H - 12}" rx="18" fill="{P['black']}"/>

  {"".join(kpi_svg)}

  <!-- Card A: Tech Stack Matrix -->
  <rect x="30" y="174" width="460" height="356" rx="14" fill="{P['card']}" stroke="{P['slate']}" stroke-width="1.2"/>
  <rect x="30" y="174" width="460" height="36" rx="14" fill="{P['header']}"/>
  <rect x="30" y="196" width="460" height="14" fill="{P['header']}"/>
  <line x1="30" y1="210" x2="490" y2="210" stroke="{P['slate']}" stroke-width="1"/>
  <text x="52" y="197" font-family="'JetBrains Mono', Consolas, monospace" font-size="12" font-weight="700" fill="{P['white']}">◈ TECH_STACK // matrix</text>

  <text x="52" y="242" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="700" fill="{P['steel']}">LANGUAGES</text>
  {row_lang}

  <text x="52" y="312" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="700" fill="{P['steel']}">FULL STACK &amp; BACKEND</text>
  {row_web}
  {row_web2}

  <text x="52" y="418" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="700" fill="{P['steel']}">MOBILE, AI &amp; COMPUTER VISION</text>
  {row_ai}
  {row_ai2}

  <!-- Card B: Featured Projects -->
  <rect x="510" y="174" width="460" height="356" rx="14" fill="{P['card']}" stroke="{P['slate']}" stroke-width="1.2"/>
  <rect x="510" y="174" width="460" height="36" rx="14" fill="{P['header']}"/>
  <rect x="510" y="196" width="460" height="14" fill="{P['header']}"/>
  <line x1="510" y1="210" x2="970" y2="210" stroke="{P['slate']}" stroke-width="1"/>
  <text x="532" y="197" font-family="'JetBrains Mono', Consolas, monospace" font-size="12" font-weight="700" fill="{P['white']}">◆ FEATURED_PROJECTS // live</text>

  <!-- Project 1: PropNexAI -->
  <rect x="532" y="232" width="416" height="128" rx="12" fill="{P['header']}" stroke="{P['slate']}" stroke-width="1"/>
  <rect x="532" y="232" width="4" height="128" rx="2" fill="{P['white']}"/>
  <text x="554" y="262" font-family="'Segoe UI', -apple-system, sans-serif" font-size="18" font-weight="800" fill="{P['white']}">PropNexAI</text>
  <rect x="658" y="245" width="90" height="20" rx="10" fill="{P['black']}" stroke="{P['silver']}" stroke-width="0.9"/>
  <text x="703" y="259" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="9.5" font-weight="700" fill="{P['silver']}">VOICE AI</text>
  <text x="554" y="286" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12.5" fill="{P['silver']}">Telephony-integrated voice calling platform</text>
  <text x="554" y="305" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12.5" fill="{P['steel']}">5,000+ calls/day • sub-1s latency • 2FA admin</text>
  <text x="554" y="338" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" fill="{P['white']}">MERN • Webhooks • Telephony APIs</text>
  {"".join(wave_bars)}

  <!-- Project 2: ISLens -->
  <rect x="532" y="378" width="416" height="128" rx="12" fill="{P['header']}" stroke="{P['slate']}" stroke-width="1"/>
  <rect x="532" y="378" width="4" height="128" rx="2" fill="{P['silver']}"/>
  <text x="554" y="408" font-family="'Segoe UI', -apple-system, sans-serif" font-size="18" font-weight="800" fill="{P['white']}">ISLens</text>
  <rect x="620" y="391" width="98" height="20" rx="10" fill="{P['black']}" stroke="{P['silver']}" stroke-width="0.9"/>
  <text x="669" y="405" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="9.5" font-weight="700" fill="{P['silver']}">PLAY STORE</text>
  <text x="554" y="432" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12.5" fill="{P['silver']}">Real-time Indian Sign Language recognizer</text>
  <text x="554" y="451" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12.5" fill="{P['steel']}">26 alphabets • 58-language ML Kit translation</text>
  <text x="554" y="484" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" fill="{P['white']}">Java • TFLite • CameraX • MediaPipe</text>
  <circle cx="892" cy="442" r="26" fill="none" stroke="{P['slate']}" stroke-width="5" opacity="0.5"/>
  <circle cx="892" cy="442" r="26" fill="none" stroke="{P['white']}" stroke-width="5" stroke-linecap="round"
    stroke-dasharray="{ring_circ:.2f}" stroke-dashoffset="{ring_circ:.2f}" transform="rotate(-90 892 442)">
    <animate attributeName="stroke-dashoffset" from="{ring_circ:.2f}" to="{ring_offset:.2f}" begin="0.6s" dur="1.2s" fill="freeze"/>
  </circle>
  <text x="892" y="447" text-anchor="middle" font-family="'Segoe UI', -apple-system, sans-serif" font-size="13" font-weight="800" fill="{P['white']}">96%</text>

  <!-- Card C: Experience & Education Timeline -->
  <rect x="990" y="174" width="420" height="356" rx="14" fill="{P['card']}" stroke="{P['slate']}" stroke-width="1.2"/>
  <rect x="990" y="174" width="420" height="36" rx="14" fill="{P['header']}"/>
  <rect x="990" y="196" width="420" height="14" fill="{P['header']}"/>
  <line x1="990" y1="210" x2="1410" y2="210" stroke="{P['slate']}" stroke-width="1"/>
  <text x="1012" y="197" font-family="'JetBrains Mono', Consolas, monospace" font-size="12" font-weight="700" fill="{P['white']}">◉ EXPERIENCE &amp; EDUCATION</text>

  <line x1="1028" y1="248" x2="1028" y2="480" stroke="{P['slate']}" stroke-width="2"/>

  <circle cx="1028" cy="252" r="7" fill="{P['white']}"/>
  <text x="1050" y="248" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="700" fill="{P['silver']}">AUG 2026 – PRESENT</text>
  <text x="1050" y="268" font-family="'Segoe UI', -apple-system, sans-serif" font-size="15" font-weight="700" fill="{P['white']}">Full Stack Developer</text>
  <text x="1050" y="286" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12" fill="{P['steel']}">PropNex Technology • MERN &amp; CI/CD</text>

  <circle cx="1028" cy="342" r="7" fill="{P['silver']}"/>
  <text x="1050" y="338" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="700" fill="{P['silver']}">2023 – 2026 • CGPA 8.21</text>
  <text x="1050" y="358" font-family="'Segoe UI', -apple-system, sans-serif" font-size="15" font-weight="700" fill="{P['white']}">B.Tech — AI &amp; Data Science</text>
  <text x="1050" y="376" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12" fill="{P['steel']}">Galgotias College (AKTU)</text>
  <rect x="1050" y="388" width="330" height="5" rx="2.5" fill="{P['slate']}" opacity="0.45"/>
  <rect x="1050" y="388" width="271" height="5" rx="2.5" fill="{P['white']}"/>

  <circle cx="1028" cy="442" r="7" fill="{P['steel']}"/>
  <text x="1050" y="438" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="700" fill="{P['silver']}">2020 – 2023 • SCORE 84%</text>
  <text x="1050" y="458" font-family="'Segoe UI', -apple-system, sans-serif" font-size="15" font-weight="700" fill="{P['white']}">Diploma in Computer Science</text>
  <text x="1050" y="476" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12" fill="{P['steel']}">Jamia Millia Islamia, New Delhi</text>
  <rect x="1050" y="488" width="330" height="5" rx="2.5" fill="{P['slate']}" opacity="0.45"/>
  <rect x="1050" y="488" width="277" height="5" rx="2.5" fill="{P['silver']}"/>

  <rect x="6" y="6" width="{W - 12}" height="{H - 12}" rx="18" fill="none" stroke="{P['steel']}" stroke-width="1.5"/>
</svg>
'''


def generate_preview_html() -> str:
    return '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Farhan Khalid — Monochrome Binary Profile v4</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      background: #000000;
      color: #FFFFFF;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      align-items: center;
      padding: 24px 16px 48px;
      gap: 16px;
    }
    .toolbar {
      width: 100%;
      max-width: 1180px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 10px;
    }
    .title { font-size: 13.5px; color: #78909C; }
    .title strong { color: #FFFFFF; }
    .actions { display: flex; gap: 10px; }
    button, a.btn {
      background: #0f1417;
      color: #FFFFFF;
      border: 1px solid #455A64;
      padding: 7px 14px;
      border-radius: 8px;
      font-size: 13px;
      cursor: pointer;
      text-decoration: none;
    }
    button:hover, a.btn:hover { border-color: #FFFFFF; }
    .stack {
      width: 100%;
      max-width: 1180px;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }
    .stack img {
      width: 100%;
      height: auto;
      display: block;
      border-radius: 16px;
    }
  </style>
</head>
<body>
  <div class="toolbar">
    <div class="title"><strong>HelloWorld-Farhan</strong> / Monochrome Binary v4</div>
    <div class="actions">
      <button onclick="const t=Date.now();document.getElementById('hero').src='../assets/profile_mono_v4.svg?t='+t;document.getElementById('dash').src='../assets/profile_details_v4.svg?t='+t;">↻ Replay Animations</button>
      <a class="btn" href="https://farhan-khalid-portfolio.vercel.app/" target="_blank" rel="noopener">Open Portfolio ↗</a>
    </div>
  </div>
  <div class="stack">
    <img id="hero" src="../assets/profile_mono_v4.svg" alt="Farhan Khalid Binary Profile" />
    <img id="dash" src="../assets/profile_details_v4.svg" alt="Farhan Khalid Monochrome Dashboard" />
  </div>
</body>
</html>
'''


def main() -> None:
    binary_portrait = build_binary_portrait()
    hero_svg = generate_hero_svg(binary_portrait)
    details_svg = generate_details_svg()

    ws_assets = WORKSPACE_ROOT / "assets"
    ws_previews = WORKSPACE_ROOT / "previews"
    ws_assets.mkdir(parents=True, exist_ok=True)
    ws_previews.mkdir(parents=True, exist_ok=True)

    (ws_assets / "profile_mono_v4.svg").write_text(hero_svg, encoding="utf-8")
    (ws_assets / "profile_details_v4.svg").write_text(details_svg, encoding="utf-8")
    (ws_previews / "profile_preview.html").write_text(generate_preview_html(), encoding="utf-8")

    repo_assets = WORKSPACE_ROOT / "HelloWorld-Farhan" / "assets"
    if repo_assets.parent.exists():
        repo_assets.mkdir(parents=True, exist_ok=True)
        (repo_assets / "profile_mono_v4.svg").write_text(hero_svg, encoding="utf-8")
        (repo_assets / "profile_details_v4.svg").write_text(details_svg, encoding="utf-8")

    print(f"profile_mono_v4.svg:    {len(hero_svg):,} bytes")
    print(f"profile_details_v4.svg: {len(details_svg):,} bytes")
    print(f"profile_preview.html:   written")


if __name__ == "__main__":
    main()
