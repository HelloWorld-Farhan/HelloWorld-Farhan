"""Build Farhan Khalid's White-Primary Binary (0/1) GitHub Profile Suite (v5).

Strictly uses the user's exact White-Primary palette:
  - #FFFFFF  Pure White       (primary canvas & card background)
  - #F3F4F6  Soft Cloud Gray  (headers, chips, subtle surfaces)
  - #CFD4DA  Border Gray      (hairline borders, tracks, dividers)
  - #555C66  Graphite Gray    (secondary text, comments, muted labels)
  - #0B0F12  Obsidian Black   (primary ink, headings, recessed portrait box)

Portrait: Extracted from `gray_user_svg.txt` keeping ONLY Farhan's face, hair,
glasses, shirt, tie, and suit (background dots stripped completely!), converted
to crisp `0` and `1` characters with a silky horizontal sine-wave sway.
"""

from __future__ import annotations

import html
import re
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
WORKSPACE_ROOT = SCRIPT_DIR.parent

SOURCE_CANDIDATES = [
    WORKSPACE_ROOT / "old" / "assets" / "gray_user_svg.txt",
    WORKSPACE_ROOT.parent / "old" / "assets" / "gray_user_svg.txt",
]

# Exact user-uploaded White-Primary palette
P = {
    "white": "#FFFFFF",
    "cloud": "#F3F4F6",
    "border": "#CFD4DA",
    "graphite": "#555C66",
    "ink": "#0B0F12",
}


def ts(text: str, color: str, weight: str | None = None) -> str:
    w = f' font-weight="{weight}"' if weight else ""
    return f'<tspan fill="{color}"{w}>{html.escape(text)}</tspan>'


def build_isolated_binary_portrait() -> str:
    """Convert gray_user_svg.txt portrait to ONLY 0/1 of face & suit (no background)."""
    src_path = next((p for p in SOURCE_CANDIDATES if p.exists()), None)
    if src_path is None:
        raise FileNotFoundError(
            "Could not find gray_user_svg.txt. Checked:\n"
            + "\n".join(f"  - {p}" for p in SOURCE_CANDIDATES)
        )
    raw = src_path.read_text(encoding="utf-8")
    s_idx = raw.find('<g opacity="0"><text x="28" y="72.0"')
    e_idx = raw.find('<g clip-path="url(#c1)">')
    part = raw[s_idx:e_idx]

    # Match each original row <text ...>...</text>
    row_matches = re.findall(r'<text[^>]*y="([0-9.]+)"[^>]*>(.*?)</text>', part, re.S)
    keep_chars = {"+", "*", "%", "#", "@", "=", "-"}

    # Transform to center cleanly inside x=42..544 (w=502), y=126..766 (h=640)
    # Original portrait bounds: x=28..512 (w=484), y=72..534 (h=462)
    scale = 1.00
    tx = 42 + (502 - 484.0 * scale) / 2 - 28.0 * scale
    ty = 126 + (640 - 470.0 * scale) / 2 - 65.0 * scale

    svg_rows = []
    for r_idx, (y_str, inner) in enumerate(row_matches):
        y_orig = float(y_str)
        # Extract each tspan (optional fill="#XXXXXX")
        spans = re.findall(r'<tspan(?:\s+fill="#([0-9a-fA-F]{6})")?>([^<]*)</tspan>', inner)
        new_spans = []
        col_idx = 0
        has_visible = False

        for hx, txt in spans:
            lum = int(hx[0:2], 16) if hx else 0
            out_buf = []
            for ch in txt:
                # Keep ONLY portrait (face/hair/glasses/shirt/suit), drop faint background ':' and '.'
                is_portrait = (hx != "") and (
                    ch in keep_chars
                    or (ch == "." and lum >= 185)
                    or (ch == ":" and lum >= 195)
                )
                if is_portrait:
                    has_visible = True
                    # Deterministic pleasing 0 / 1 binary mapping
                    bit = "1" if ((r_idx * 7 + col_idx * 13 + lum // 28) % 2 == 0 or ch in {"@", "#", "%"}) else "0"
                    out_buf.append(bit)
                else:
                    out_buf.append(" ")
                col_idx += 1

            seg = "".join(out_buf)
            if not seg.strip():
                new_spans.append(f"<tspan>{seg}</tspan>")
            else:
                if lum >= 225:
                    col = P["white"]
                elif lum >= 185:
                    col = P["cloud"]
                elif lum >= 140:
                    col = P["border"]
                else:
                    col = P["graphite"]
                new_spans.append(f'<tspan fill="{col}">{seg}</tspan>')

        if not has_visible:
            continue

        # Gentle horizontal sine-wave sway (razor-sharp, zero distortion!)
        phase = (r_idx * 0.11) % 3.6
        amp = 2.1
        svg_rows.append(
            f'<g>'
            f'<text x="28" y="{y_orig:.1f}" '
            f'font-family="\'JetBrains Mono\', Consolas, \'Courier New\', monospace" '
            f'font-size="7.6" font-weight="700" '
            f'textLength="484.0" lengthAdjust="spacing" xml:space="preserve">'
            f'{"".join(new_spans)}</text>'
            f'<animateTransform attributeName="transform" type="translate" '
            f'values="-{amp:.1f} 0; {amp:.1f} 0; -{amp:.1f} 0" '
            f'dur="3.6s" begin="-{phase:.2f}s" repeatCount="indefinite" '
            f'calcMode="spline" keySplines="0.45 0 0.55 1; 0.45 0 0.55 1"/>'
            f'</g>'
        )

    return f'<g transform="translate({tx:.2f}, {ty:.2f}) scale({scale})">\n' + "\n".join(svg_rows) + "\n</g>"


def build_code_lines() -> list[str]:
    """26 verified Java OOP profile lines in crisp dark ink on white."""
    return [
        ts("// Full Stack (MERN) | Android & ML Engineer | Delhi, India", P["graphite"]),
        ts("public class ", P["graphite"], "700") + ts("FarhanKhalid ", P["ink"], "800") + ts("{", P["graphite"]),
        "",
        ts("    private final ", P["graphite"]) + ts("String ", P["ink"], "700") + ts("role      ", P["ink"]) + ts("= ", P["graphite"]) + ts('"Full Stack Dev @ PropNex"', P["graphite"], "600") + ts(";", P["graphite"]),
        ts("    private final ", P["graphite"]) + ts("String ", P["ink"], "700") + ts("location  ", P["ink"]) + ts("= ", P["graphite"]) + ts('"Delhi, India"', P["graphite"], "600") + ts(";", P["graphite"]),
        ts("    private final ", P["graphite"]) + ts("String ", P["ink"], "700") + ts("portfolio ", P["ink"]) + ts("= ", P["graphite"]) + ts('"farhan-khalid-portfolio.vercel.app"', P["graphite"], "600") + ts(";", P["graphite"]),
        ts("    private final ", P["graphite"]) + ts("String ", P["ink"], "700") + ts("email     ", P["ink"]) + ts("= ", P["graphite"]) + ts('"farhankhalid17968@gmail.com"', P["graphite"], "600") + ts(";", P["graphite"]),
        "",
        ts("    private final ", P["graphite"]) + ts("String", P["ink"], "700") + ts("[] ", P["graphite"]) + ts("languages ", P["ink"]) + ts("= ", P["graphite"]) + ts('{"Java", "Python", "JS", "C++", "SQL"}', P["ink"], "600") + ts(";", P["graphite"]),
        ts("    private final ", P["graphite"]) + ts("String", P["ink"], "700") + ts("[] ", P["graphite"]) + ts("webStack  ", P["ink"]) + ts("= ", P["graphite"]) + ts('{"React", "Node", "Express", "MongoDB"}', P["ink"], "600") + ts(";", P["graphite"]),
        ts("    private final ", P["graphite"]) + ts("String", P["ink"], "700") + ts("[] ", P["graphite"]) + ts("mobileAI  ", P["ink"]) + ts("= ", P["graphite"]) + ts('{"Android", "Flutter", "TFLite", "OpenCV"}', P["ink"], "600") + ts(";", P["graphite"]),
        "",
        ts("    static class ", P["graphite"], "700") + ts("Education ", P["ink"], "800") + ts("{", P["graphite"]),
        ts("        String ", P["ink"], "700") + ts("bTech   ", P["ink"]) + ts("= ", P["graphite"]) + ts('"B.Tech AI & DS | Galgotias (2023-26)"', P["graphite"], "600") + ts("; ", P["graphite"]) + ts("// 8.21 CGPA", P["graphite"]),
        ts("        String ", P["ink"], "700") + ts("diploma ", P["ink"]) + ts("= ", P["graphite"]) + ts('"Diploma CS | Jamia Millia (2020-23)"', P["graphite"], "600") + ts("; ", P["graphite"]) + ts("// 84%", P["graphite"]),
        ts("    }", P["graphite"]),
        "",
        ts("    static class ", P["graphite"], "700") + ts("Featured ", P["ink"], "800") + ts("{", P["graphite"]),
        ts("        String ", P["ink"], "700") + ts("propNexAI ", P["ink"]) + ts("= ", P["graphite"]) + ts('"Voice AI Platform | 5k+ calls/day"', P["graphite"], "600") + ts(";", P["graphite"]),
        ts("        String ", P["ink"], "700") + ts("isLens    ", P["ink"]) + ts("= ", P["graphite"]) + ts('"Play Store ISL App | 96% Accuracy"', P["graphite"], "600") + ts(";", P["graphite"]),
        ts("    }", P["graphite"]),
        "",
        ts("    public static void ", P["graphite"], "700") + ts("main", P["ink"], "800") + ts("(String[] args) {", P["graphite"]),
        ts("        System", P["ink"], "700") + ts(".", P["graphite"]) + ts("out", P["ink"]) + ts(".", P["graphite"]) + ts("println", P["ink"], "700") + ts("(", P["graphite"]) + ts('"Building scalable Web, Android & ML apps."', P["graphite"], "600") + ts(");", P["graphite"]),
        ts("    }", P["graphite"]),
        ts("}", P["graphite"]),
    ]


def generate_hero_svg(binary_portrait: str) -> str:
    """Generate profile_light_v5.svg (1440 x 880) — White Primary."""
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
            f'font-size="13" fill="{P["graphite"]}" opacity="0.65">{i + 1:02d}</text>'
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
        + ts(":", P["graphite"])
        + ts("~/HelloWorld-Farhan", P["border"], "700")
        + ts(" ❯ ", P["cloud"], "700")
    )
    term_rows_data = [
        (4.10, prompt_prefix + ts("javac FarhanKhalid.java && java FarhanKhalid", P["white"])),
        (4.48, ts("  ▸ ", P["border"]) + ts("Building scalable Web, Android & ML apps.", P["cloud"])),
        (4.82, ts("  [✓] BUILD SUCCESSFUL", P["white"], "700") + ts("  •  0 errors  •  Delhi, India  •  MERN | Android | AI-ML", P["border"])),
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

    # Subtle dot grid on crisp white canvas
    grid_dots = []
    for gx in range(40, W - 20, 48):
        for gy in range(88, H - 20, 48):
            grid_dots.append(f'<circle cx="{gx}" cy="{gy}" r="1" fill="{P["border"]}" opacity="0.55"/>')

    # Crisp corner brackets inside dark recessed portrait panel
    bx1, by1, bx2, by2, bl = 48, 134, 538, 760, 18
    brackets = (
        f'<path d="M{bx1} {by1+bl} V{by1} H{bx1+bl} '
        f'M{bx2-bl} {by1} H{bx2} V{by1+bl} '
        f'M{bx1} {by2-bl} V{by2} H{bx1+bl} '
        f'M{bx2-bl} {by2} H{bx2} V{by2-bl}" '
        f'fill="none" stroke="{P["border"]}" stroke-width="1.5" stroke-opacity="0.7" stroke-linecap="round"/>'
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Farhan Khalid — White-Primary Binary Profile">
  <defs>
    <clipPath id="outerClip">
      <rect x="6" y="6" width="{W - 12}" height="{H - 12}" rx="18"/>
    </clipPath>
    <clipPath id="portraitClip">
      <rect x="42" y="126" width="502" height="640" rx="10"/>
    </clipPath>
    {"".join(clip_defs)}
  </defs>

  <g clip-path="url(#outerClip)">
    <!-- Pure White Primary Canvas -->
    <rect x="6" y="6" width="{W - 12}" height="{H - 12}" fill="{P['white']}"/>
    {"".join(grid_dots)}

    <!-- Cloud Gray Top Bar -->
    <rect x="6" y="6" width="{W - 12}" height="58" fill="{P['cloud']}"/>
    <line x1="6" y1="64" x2="{W - 6}" y2="64" stroke="{P['border']}" stroke-width="1.2"/>

    <!-- Monochrome Window Dots -->
    <circle cx="36" cy="35" r="6" fill="{P['ink']}"/>
    <circle cx="58" cy="35" r="6" fill="{P['graphite']}"/>
    <circle cx="80" cy="35" r="6" fill="{P['border']}"/>

    <!-- Brand Pill -->
    <rect x="112" y="20" width="214" height="30" rx="8" fill="{P['white']}" stroke="{P['border']}" stroke-width="1"/>
    <text x="128" y="39.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="12.5" font-weight="800" fill="{P['ink']}">01</text>
    <text x="150" y="39.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="12.5" font-weight="700" fill="{P['ink']}">FARHAN.DEV</text>
    <text x="238" y="39.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{P['graphite']}">// v5.0</text>

    <!-- Active File Tab -->
    <rect x="346" y="18" width="210" height="46" rx="10" fill="{P['white']}" stroke="{P['border']}" stroke-width="1.2"/>
    <rect x="346" y="56" width="210" height="10" fill="{P['white']}"/>
    <text x="366" y="40" font-family="'JetBrains Mono', Consolas, monospace" font-size="13" fill="{P['ink']}" font-weight="800">J</text>
    <text x="383" y="40" font-family="'JetBrains Mono', Consolas, monospace" font-size="13" fill="{P['ink']}" font-weight="600">FarhanKhalid.java</text>

    <!-- Live Status Pill -->
    <rect x="1132" y="20" width="276" height="30" rx="15" fill="{P['ink']}"/>
    <circle cx="1152" cy="35" r="4" fill="{P['white']}">
      <animate attributeName="opacity" values="1;0.3;1" dur="2s" repeatCount="indefinite"/>
    </circle>
    <text x="1166" y="39.5" font-family="'Segoe UI', -apple-system, sans-serif" font-size="11.8" fill="{P['white']}" font-weight="600">ONLINE • SDE / FULL STACK / AI-ML</text>

    <!-- LEFT PANEL: Dark Recessed Card for Isolated 0/1 Face & Suit Portrait -->
    <rect x="30" y="82" width="526" height="768" rx="14" fill="{P['ink']}" stroke="{P['border']}" stroke-width="1.2"/>
    <rect x="30" y="82" width="526" height="34" rx="14" fill="#14191e"/>
    <rect x="30" y="102" width="526" height="14" fill="#14191e"/>
    <line x1="30" y1="116" x2="556" y2="116" stroke="{P['graphite']}" stroke-width="1" opacity="0.5"/>
    <text x="48" y="103.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{P['white']}" font-weight="600">◉ PORTRAIT // 0_1.matrix</text>
    <text x="538" y="103.5" text-anchor="end" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" fill="{P['border']}">WAVE • FACE + SUIT</text>

    <g clip-path="url(#portraitClip)">
      <rect x="42" y="126" width="502" height="640" fill="{P['ink']}"/>
      {binary_portrait}
    </g>

    {brackets}

    <!-- Portrait Footer -->
    <line x1="30" y1="776" x2="556" y2="776" stroke="{P['graphite']}" stroke-width="1" opacity="0.5"/>
    <text x="48" y="809" font-family="'Segoe UI', -apple-system, sans-serif" font-size="17" font-weight="700" fill="{P['white']}">Farhan Khalid</text>
    <text x="48" y="831" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{P['border']}">Delhi, India • @HelloWorld-Farhan</text>
    <rect x="434" y="797" width="104" height="28" rx="8" fill="{P['white']}"/>
    <text x="486" y="815.5" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" font-weight="800" fill="{P['ink']}">AI &amp; DS</text>

    <!-- RIGHT TOP PANEL: Clean White Java Code Editor -->
    <rect x="576" y="82" width="834" height="598" rx="14" fill="{P['white']}" stroke="{P['border']}" stroke-width="1.4"/>
    <rect x="576" y="82" width="834" height="34" rx="14" fill="{P['cloud']}"/>
    <rect x="576" y="102" width="834" height="14" fill="{P['cloud']}"/>
    <line x1="576" y1="116" x2="1410" y2="116" stroke="{P['border']}" stroke-width="1.2"/>
    <text x="596" y="103.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{P['ink']}" font-weight="700">◆ src/com/farhan/FarhanKhalid.java</text>
    <text x="1390" y="103.5" text-anchor="end" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" fill="{P['graphite']}">Java 21 • UTF-8 • 26 lines</text>

    <line x1="624" y1="116" x2="624" y2="680" stroke="{P['border']}" stroke-width="1"/>

    {"".join(code_rows)}

    <!-- RIGHT BOTTOM PANEL: High-Contrast Obsidian Console -->
    <rect x="576" y="696" width="834" height="154" rx="14" fill="{P['ink']}" stroke="{P['border']}" stroke-width="1.2"/>
    <rect x="576" y="696" width="834" height="30" rx="14" fill="#14191e"/>
    <rect x="576" y="712" width="834" height="14" fill="#14191e"/>
    <line x1="576" y1="726" x2="1410" y2="726" stroke="{P['graphite']}" stroke-width="1" opacity="0.5"/>
    <text x="596" y="715.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{P['white']}" font-weight="700">❯ CONSOLE — bash</text>
    <text x="1390" y="715.5" text-anchor="end" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" fill="{P['border']}">● READY</text>

    {"".join(term_rows)}

    <rect x="{cursor_x}" y="{cursor_y}" width="8.5" height="14" rx="1.5" fill="{P['white']}" opacity="0">
      <animate attributeName="opacity" values="0;0;1;0;1;0" keyTimes="0;0.90;0.91;0.95;0.96;1" dur="5.6s" repeatCount="1" fill="freeze"/>
      <animate attributeName="opacity" values="1;0;1" begin="5.6s" dur="1.05s" repeatCount="indefinite"/>
    </rect>
  </g>

  <rect x="6" y="6" width="{W - 12}" height="{H - 12}" rx="18" fill="none" stroke="{P['border']}" stroke-width="1.5"/>
</svg>
'''


def _pill(x: float, y: float, label: str) -> tuple[str, float]:
    w = max(56.0, len(label) * 7.6 + 22)
    svg = (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="28" rx="7" '
        f'fill="{P["cloud"]}" stroke="{P["border"]}" stroke-width="1"/>'
        f'<circle cx="{x + 11:.1f}" cy="{y + 14:.1f}" r="3" fill="{P["ink"]}"/>'
        f'<text x="{x + 20:.1f}" y="{y + 18:.1f}" '
        f'font-family="\'JetBrains Mono\', Consolas, monospace" font-size="11.5" '
        f'font-weight="600" fill="{P["ink"]}">{html.escape(label)}</text>'
    )
    return svg, w


def _pill_row(start_x: float, y: float, items: list[str], gap: float = 8) -> str:
    out = []
    cx = start_x
    for label in items:
        s, w = _pill(cx, y, label)
        out.append(s)
        cx += w + gap
    return "".join(out)


def generate_details_svg() -> str:
    """Generate profile_details_v5.svg (1440 x 560) — White-Primary Bento."""
    W, H = 1440, 560

    kpis = [
        ("5,000+", "CALLS / DAY", "PropNexAI Voice Platform", 0.90),
        ("96%", "ISL ACCURACY", "ISLens Play Store App", 0.96),
        ("65%", "FASTER LOAD", "PropNex Web (4.2s → 1.4s)", 0.65),
        ("8.21", "B.TECH CGPA", "Galgotias • AI &amp; DS (2026)", 0.821),
    ]
    kpi_svg = []
    tile_w = 330
    gap = 20
    for i, (num, label, sub, pct) in enumerate(kpis):
        x = 30 + i * (tile_w + gap)
        y = 30
        bar_w = int((tile_w - 44) * pct)
        kpi_svg.append(f'''
    <rect x="{x}" y="{y}" width="{tile_w}" height="122" rx="14" fill="{P['white']}" stroke="{P['border']}" stroke-width="1.4"/>
    <rect x="{x}" y="{y}" width="{tile_w}" height="3" rx="2" fill="{P['ink']}"/>
    <text x="{x + 22}" y="{y + 30}" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" font-weight="700" fill="{P['graphite']}">{label}</text>
    <text x="{x + 22}" y="{y + 72}" font-family="'Segoe UI', -apple-system, sans-serif" font-size="34" font-weight="800" fill="{P['ink']}">{num}</text>
    <text x="{x + 22}" y="{y + 94}" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12" fill="{P['graphite']}">{sub}</text>
    <rect x="{x + 22}" y="{y + 105}" width="{tile_w - 44}" height="5" rx="2.5" fill="{P['cloud']}"/>
    <rect x="{x + 22}" y="{y + 105}" width="0" height="5" rx="2.5" fill="{P['ink']}">
      <animate attributeName="width" from="0" to="{bar_w}" begin="{0.2 + i * 0.15:.2f}s" dur="1.1s" fill="freeze"/>
    </rect>''')

    row_lang = _pill_row(52, 256, ["Java", "Python", "JS", "C++", "SQL"])
    row_web = _pill_row(52, 326, ["React", "Node.js", "Express", "MongoDB"])
    row_web2 = _pill_row(52, 362, ["Django", "Firebase", "REST APIs"])
    row_ai = _pill_row(52, 432, ["Android", "Flutter", "TFLite", "OpenCV"])
    row_ai2 = _pill_row(52, 468, ["MediaPipe", "LLMs", "RAG"])

    wave_bars = []
    heights = [10, 20, 14, 28, 18, 32, 16, 24, 12, 26, 20, 14, 22, 10]
    for idx, bh in enumerate(heights):
        bx = 812 + idx * 9
        by = 300 - bh // 2
        dur = 0.9 + (idx % 4) * 0.22
        c = P["ink"] if idx % 3 == 0 else P["graphite"]
        wave_bars.append(
            f'<rect x="{bx}" y="{by}" width="5" height="{bh}" rx="2.5" fill="{c}">'
            f'<animate attributeName="height" values="{bh};{max(6, bh//2)};{min(34, bh+8)};{bh}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{by};{300 - max(6, bh//2)//2};{300 - min(34, bh+8)//2};{by}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
            f'</rect>'
        )

    ring_circ = 163.36
    ring_offset = ring_circ * (1 - 0.96)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Farhan Khalid — White-Primary Bento Dashboard">
  <rect x="6" y="6" width="{W - 12}" height="{H - 12}" rx="18" fill="{P['white']}"/>

  {"".join(kpi_svg)}

  <!-- Card A: Tech Stack Matrix -->
  <rect x="30" y="174" width="460" height="356" rx="14" fill="{P['white']}" stroke="{P['border']}" stroke-width="1.4"/>
  <rect x="30" y="174" width="460" height="36" rx="14" fill="{P['cloud']}"/>
  <rect x="30" y="196" width="460" height="14" fill="{P['cloud']}"/>
  <line x1="30" y1="210" x2="490" y2="210" stroke="{P['border']}" stroke-width="1.2"/>
  <text x="52" y="197" font-family="'JetBrains Mono', Consolas, monospace" font-size="12" font-weight="700" fill="{P['ink']}">◈ TECH_STACK // matrix</text>

  <text x="52" y="242" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="700" fill="{P['graphite']}">LANGUAGES</text>
  {row_lang}

  <text x="52" y="312" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="700" fill="{P['graphite']}">FULL STACK &amp; BACKEND</text>
  {row_web}
  {row_web2}

  <text x="52" y="418" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="700" fill="{P['graphite']}">MOBILE, AI &amp; COMPUTER VISION</text>
  {row_ai}
  {row_ai2}

  <!-- Card B: Featured Projects -->
  <rect x="510" y="174" width="460" height="356" rx="14" fill="{P['white']}" stroke="{P['border']}" stroke-width="1.4"/>
  <rect x="510" y="174" width="460" height="36" rx="14" fill="{P['cloud']}"/>
  <rect x="510" y="196" width="460" height="14" fill="{P['cloud']}"/>
  <line x1="510" y1="210" x2="970" y2="210" stroke="{P['border']}" stroke-width="1.2"/>
  <text x="532" y="197" font-family="'JetBrains Mono', Consolas, monospace" font-size="12" font-weight="700" fill="{P['ink']}">◆ FEATURED_PROJECTS // live</text>

  <!-- Project 1: PropNexAI -->
  <rect x="532" y="232" width="416" height="128" rx="12" fill="{P['cloud']}" stroke="{P['border']}" stroke-width="1"/>
  <rect x="532" y="232" width="4" height="128" rx="2" fill="{P['ink']}"/>
  <text x="554" y="262" font-family="'Segoe UI', -apple-system, sans-serif" font-size="18" font-weight="800" fill="{P['ink']}">PropNexAI</text>
  <rect x="658" y="245" width="90" height="20" rx="10" fill="{P['ink']}"/>
  <text x="703" y="259" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="9.5" font-weight="700" fill="{P['white']}">VOICE AI</text>
  <text x="554" y="286" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12.5" fill="{P['graphite']}">Telephony-integrated voice calling platform</text>
  <text x="554" y="305" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12.5" fill="{P['graphite']}">5,000+ calls/day • sub-1s latency • 2FA admin</text>
  <text x="554" y="338" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" font-weight="700" fill="{P['ink']}">MERN • Webhooks • Telephony APIs</text>
  {"".join(wave_bars)}

  <!-- Project 2: ISLens -->
  <rect x="532" y="378" width="416" height="128" rx="12" fill="{P['cloud']}" stroke="{P['border']}" stroke-width="1"/>
  <rect x="532" y="378" width="4" height="128" rx="2" fill="{P['graphite']}"/>
  <text x="554" y="408" font-family="'Segoe UI', -apple-system, sans-serif" font-size="18" font-weight="800" fill="{P['ink']}">ISLens</text>
  <rect x="620" y="391" width="98" height="20" rx="10" fill="{P['ink']}"/>
  <text x="669" y="405" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="9.5" font-weight="700" fill="{P['white']}">PLAY STORE</text>
  <text x="554" y="432" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12.5" fill="{P['graphite']}">Real-time Indian Sign Language recognizer</text>
  <text x="554" y="451" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12.5" fill="{P['graphite']}">26 alphabets • 58-language ML Kit translation</text>
  <text x="554" y="484" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" font-weight="700" fill="{P['ink']}">Java • TFLite • CameraX • MediaPipe</text>
  <circle cx="892" cy="442" r="26" fill="none" stroke="{P['border']}" stroke-width="5"/>
  <circle cx="892" cy="442" r="26" fill="none" stroke="{P['ink']}" stroke-width="5" stroke-linecap="round"
    stroke-dasharray="{ring_circ:.2f}" stroke-dashoffset="{ring_circ:.2f}" transform="rotate(-90 892 442)">
    <animate attributeName="stroke-dashoffset" from="{ring_circ:.2f}" to="{ring_offset:.2f}" begin="0.6s" dur="1.2s" fill="freeze"/>
  </circle>
  <text x="892" y="447" text-anchor="middle" font-family="'Segoe UI', -apple-system, sans-serif" font-size="13" font-weight="800" fill="{P['ink']}">96%</text>

  <!-- Card C: Experience & Education Timeline -->
  <rect x="990" y="174" width="420" height="356" rx="14" fill="{P['white']}" stroke="{P['border']}" stroke-width="1.4"/>
  <rect x="990" y="174" width="420" height="36" rx="14" fill="{P['cloud']}"/>
  <rect x="990" y="196" width="420" height="14" fill="{P['cloud']}"/>
  <line x1="990" y1="210" x2="1410" y2="210" stroke="{P['border']}" stroke-width="1.2"/>
  <text x="1012" y="197" font-family="'JetBrains Mono', Consolas, monospace" font-size="12" font-weight="700" fill="{P['ink']}">◉ EXPERIENCE &amp; EDUCATION</text>

  <line x1="1028" y1="248" x2="1028" y2="480" stroke="{P['border']}" stroke-width="2"/>

  <circle cx="1028" cy="252" r="7" fill="{P['ink']}"/>
  <text x="1050" y="248" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="700" fill="{P['graphite']}">AUG 2026 – PRESENT</text>
  <text x="1050" y="268" font-family="'Segoe UI', -apple-system, sans-serif" font-size="15" font-weight="700" fill="{P['ink']}">Full Stack Developer</text>
  <text x="1050" y="286" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12" fill="{P['graphite']}">PropNex Technology • MERN &amp; CI/CD</text>

  <circle cx="1028" cy="342" r="7" fill="{P['graphite']}"/>
  <text x="1050" y="338" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="700" fill="{P['graphite']}">2023 – 2026 • CGPA 8.21</text>
  <text x="1050" y="358" font-family="'Segoe UI', -apple-system, sans-serif" font-size="15" font-weight="700" fill="{P['ink']}">B.Tech — AI &amp; Data Science</text>
  <text x="1050" y="376" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12" fill="{P['graphite']}">Galgotias College (AKTU)</text>
  <rect x="1050" y="388" width="330" height="5" rx="2.5" fill="{P['cloud']}"/>
  <rect x="1050" y="388" width="271" height="5" rx="2.5" fill="{P['ink']}"/>

  <circle cx="1028" cy="442" r="7" fill="{P['border']}"/>
  <text x="1050" y="438" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="700" fill="{P['graphite']}">2020 – 2023 • SCORE 84%</text>
  <text x="1050" y="458" font-family="'Segoe UI', -apple-system, sans-serif" font-size="15" font-weight="700" fill="{P['ink']}">Diploma in Computer Science</text>
  <text x="1050" y="476" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12" fill="{P['graphite']}">Jamia Millia Islamia, New Delhi</text>
  <rect x="1050" y="488" width="330" height="5" rx="2.5" fill="{P['cloud']}"/>
  <rect x="1050" y="488" width="277" height="5" rx="2.5" fill="{P['graphite']}"/>

  <rect x="6" y="6" width="{W - 12}" height="{H - 12}" rx="18" fill="none" stroke="{P['border']}" stroke-width="1.5"/>
</svg>
'''


def generate_preview_html() -> str:
    return '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Farhan Khalid — White-Primary Binary Profile v5</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      background: #F3F4F6;
      color: #0B0F12;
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
    .title { font-size: 13.5px; color: #555C66; }
    .title strong { color: #0B0F12; }
    .actions { display: flex; gap: 10px; }
    button, a.btn {
      background: #FFFFFF;
      color: #0B0F12;
      border: 1px solid #CFD4DA;
      padding: 7px 14px;
      border-radius: 8px;
      font-size: 13px;
      cursor: pointer;
      text-decoration: none;
    }
    button:hover, a.btn:hover { border-color: #0B0F12; }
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
      box-shadow: 0 8px 30px rgba(11, 15, 18, 0.08);
    }
  </style>
</head>
<body>
  <div class="toolbar">
    <div class="title"><strong>HelloWorld-Farhan</strong> / White-Primary Binary v5</div>
    <div class="actions">
      <button onclick="const t=Date.now();document.getElementById('hero').src='../assets/profile_light_v5.svg?t='+t;document.getElementById('dash').src='../assets/profile_details_v5.svg?t='+t;">↻ Replay Animations</button>
      <a class="btn" href="https://farhan-khalid-portfolio.vercel.app/" target="_blank" rel="noopener">Open Portfolio ↗</a>
    </div>
  </div>
  <div class="stack">
    <img id="hero" src="../assets/profile_light_v5.svg" alt="Farhan Khalid Profile" />
    <img id="dash" src="../assets/profile_details_v5.svg" alt="Farhan Khalid Dashboard" />
  </div>
</body>
</html>
'''


def main() -> None:
    binary_portrait = build_isolated_binary_portrait()
    hero_svg = generate_hero_svg(binary_portrait)
    details_svg = generate_details_svg()

    ws_assets = WORKSPACE_ROOT / "assets"
    ws_previews = WORKSPACE_ROOT / "previews"
    ws_assets.mkdir(parents=True, exist_ok=True)
    ws_previews.mkdir(parents=True, exist_ok=True)

    (ws_assets / "profile_light_v5.svg").write_text(hero_svg, encoding="utf-8")
    (ws_assets / "profile_details_v5.svg").write_text(details_svg, encoding="utf-8")
    (ws_previews / "profile_preview.html").write_text(generate_preview_html(), encoding="utf-8")

    repo_assets = WORKSPACE_ROOT / "HelloWorld-Farhan" / "assets"
    if repo_assets.parent.exists():
        repo_assets.mkdir(parents=True, exist_ok=True)
        (repo_assets / "profile_light_v5.svg").write_text(hero_svg, encoding="utf-8")
        (repo_assets / "profile_details_v5.svg").write_text(details_svg, encoding="utf-8")

    print(f"profile_light_v5.svg:   {len(hero_svg):,} bytes")
    print(f"profile_details_v5.svg: {len(details_svg):,} bytes")
    print(f"profile_preview.html:   written")


if __name__ == "__main__":
    main()
