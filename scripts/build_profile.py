"""Build Farhan Khalid's modern AI-themed GitHub Profile SVG Suite & HTML Preview.

Generates two cohesive, GitHub-Camo-safe SVGs:
  1. profile_ai_v2.svg      (1440 x 880) — Modern AI Neural Console:
       Animated grayscale ASCII portrait with HUD reticle & scanline,
       100% unclipped FarhanKhalid.java code editor, and full terminal output.
  2. profile_details_v2.svg (1440 x 560) — Modern AI Bento Dashboard:
       Graphical KPI metric tiles, visual Tech Stack matrix, Featured Project
       cards with sparklines/gauges, and vertical glowing Education timeline.

Uses relative paths so it runs cleanly from either the workspace `src/` or
the repository `scripts/` directory.
"""

from __future__ import annotations

import html
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
WORKSPACE_ROOT = SCRIPT_DIR.parent

SOURCE_CANDIDATES = [
    WORKSPACE_ROOT / "old" / "assets" / "gray_user_svg.txt",
    WORKSPACE_ROOT.parent / "old" / "assets" / "gray_user_svg.txt",
    WORKSPACE_ROOT / "assets" / "portrait_source.txt",
]


def load_ascii_portrait() -> str:
    """Extract the animated grayscale ASCII portrait <g> block."""
    src_path = next((p for p in SOURCE_CANDIDATES if p.exists()), None)
    if src_path is None:
        raise FileNotFoundError(
            "Could not find gray_user_svg.txt. Checked:\n"
            + "\n".join(f"  - {p}" for p in SOURCE_CANDIDATES)
        )
    raw = src_path.read_text(encoding="utf-8")
    start_marker = '<g opacity="0"><text x="28" y="72.0"'
    end_marker = '<g clip-path="url(#c1)">'
    s_idx = raw.find(start_marker)
    e_idx = raw.find(end_marker)
    if s_idx < 0 or e_idx <= s_idx:
        raise ValueError("Could not locate ASCII portrait markers in source file.")
    return raw[s_idx:e_idx].strip()


# Modern AI Obsidian + Cyan / Violet / Emerald Palette
P = {
    "bg": "#060913",
    "bg_deep": "#04060d",
    "card": "#0b1120",
    "card_hi": "#0f172a",
    "header": "#0d1426",
    "border": "#1e293b",
    "border_hi": "#334155",
    "text": "#f1f5f9",
    "muted": "#94a3b8",
    "dim": "#475569",
    "comment": "#64748b",
    "cyan": "#22d3ee",
    "blue": "#60a5fa",
    "violet": "#a78bfa",
    "emerald": "#34d399",
    "amber": "#fbbf24",
    "rose": "#fb7185",
    "punc": "#cbd5e1",
}


def ts(text: str, color: str, weight: str | None = None) -> str:
    w = f' font-weight="{weight}"' if weight else ""
    return f'<tspan fill="{color}"{w}>{html.escape(text)}</tspan>'


def build_code_lines() -> list[str]:
    """26 compact, verified Java OOP profile lines (all guaranteed visible)."""
    return [
        ts("// Full Stack (MERN) | Android & ML Engineer | Delhi, India", P["comment"]),
        ts("public class ", P["violet"]) + ts("FarhanKhalid ", P["amber"]) + ts("{", P["punc"]),
        "",
        ts("    private final ", P["violet"]) + ts("String ", P["amber"]) + ts("role      ", P["cyan"]) + ts("= ", P["punc"]) + ts('"Full Stack Dev @ PropNex"', P["emerald"]) + ts(";", P["punc"]),
        ts("    private final ", P["violet"]) + ts("String ", P["amber"]) + ts("location  ", P["cyan"]) + ts("= ", P["punc"]) + ts('"Delhi, India"', P["emerald"]) + ts(";", P["punc"]),
        ts("    private final ", P["violet"]) + ts("String ", P["amber"]) + ts("portfolio ", P["cyan"]) + ts("= ", P["punc"]) + ts('"farhan-khalid-portfolio.vercel.app"', P["emerald"]) + ts(";", P["punc"]),
        ts("    private final ", P["violet"]) + ts("String ", P["amber"]) + ts("email     ", P["cyan"]) + ts("= ", P["punc"]) + ts('"farhankhalid17968@gmail.com"', P["emerald"]) + ts(";", P["punc"]),
        "",
        ts("    private final ", P["violet"]) + ts("String", P["amber"]) + ts("[] ", P["punc"]) + ts("languages ", P["cyan"]) + ts("= ", P["punc"]) + ts('{"Java", "Python", "JS", "C++", "SQL"}', P["emerald"]) + ts(";", P["punc"]),
        ts("    private final ", P["violet"]) + ts("String", P["amber"]) + ts("[] ", P["punc"]) + ts("webStack  ", P["cyan"]) + ts("= ", P["punc"]) + ts('{"React", "Node", "Express", "MongoDB"}', P["emerald"]) + ts(";", P["punc"]),
        ts("    private final ", P["violet"]) + ts("String", P["amber"]) + ts("[] ", P["punc"]) + ts("mobileAI  ", P["cyan"]) + ts("= ", P["punc"]) + ts('{"Android", "Flutter", "TFLite", "OpenCV"}', P["emerald"]) + ts(";", P["punc"]),
        "",
        ts("    static class ", P["violet"]) + ts("Education ", P["amber"]) + ts("{", P["punc"]),
        ts("        String ", P["amber"]) + ts("bTech   ", P["cyan"]) + ts("= ", P["punc"]) + ts('"B.Tech AI & DS | Galgotias (2023-26)"', P["emerald"]) + ts("; ", P["punc"]) + ts("// 8.21 CGPA", P["comment"]),
        ts("        String ", P["amber"]) + ts("diploma ", P["cyan"]) + ts("= ", P["punc"]) + ts('"Diploma CS | Jamia Millia (2020-23)"', P["emerald"]) + ts("; ", P["punc"]) + ts("// 84%", P["comment"]),
        ts("    }", P["punc"]),
        "",
        ts("    static class ", P["violet"]) + ts("Featured ", P["amber"]) + ts("{", P["punc"]),
        ts("        String ", P["amber"]) + ts("propNexAI ", P["cyan"]) + ts("= ", P["punc"]) + ts('"Voice AI Platform | 5k+ calls/day"', P["emerald"]) + ts(";", P["punc"]),
        ts("        String ", P["amber"]) + ts("isLens    ", P["cyan"]) + ts("= ", P["punc"]) + ts('"Play Store ISL App | 96% Accuracy"', P["emerald"]) + ts(";", P["punc"]),
        ts("    }", P["punc"]),
        "",
        ts("    public static void ", P["violet"]) + ts("main", P["blue"]) + ts("(String[] args) {", P["punc"]),
        ts("        System", P["amber"]) + ts(".", P["punc"]) + ts("out", P["cyan"]) + ts(".", P["punc"]) + ts("println", P["blue"]) + ts("(", P["punc"]) + ts('"Building scalable Web, Android & ML apps."', P["emerald"]) + ts(");", P["punc"]),
        ts("    }", P["punc"]),
        ts("}", P["punc"]),
    ]


def generate_hero_svg(ascii_part: str) -> str:
    """Generate profile_ai_v2.svg (1440 x 880)."""
    W, H = 1440, 880

    # Code panel geometry: x=576..1410, y=82..680 (height=598 -> header 32px -> body y=114..680)
    code_lines = build_code_lines()
    code_x = 636
    gutter_x = 614
    code_y0 = 148
    line_h = 20.0  # Last line (i=25) at y = 148 + 500 = 648 -> 32px clear bottom margin!

    total_dur = 5.4
    step_dur = 0.13
    clip_defs = []
    code_rows = []

    for i, content in enumerate(code_lines):
        y = code_y0 + i * line_h
        code_rows.append(
            f'<text x="{gutter_x}" y="{y:.1f}" text-anchor="end" '
            f'font-family="\'JetBrains Mono\', Consolas, \'Courier New\', monospace" '
            f'font-size="13" fill="{P["dim"]}">{i + 1:02d}</text>'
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

    # Terminal panel geometry: x=576..1410, y=696..850 (height=154)
    term_x = 602
    term_y0 = 754
    term_lh = 24
    prompt_prefix = (
        ts("farhan@ai-node", P["emerald"], "700")
        + ts(":", P["punc"])
        + ts("~/HelloWorld-Farhan", P["cyan"], "700")
        + ts(" ❯ ", P["violet"], "700")
    )
    term_rows_data = [
        (4.10, prompt_prefix + ts("javac FarhanKhalid.java && java FarhanKhalid", P["text"])),
        (4.48, ts("  ▸ ", P["cyan"]) + ts("Building scalable Web, Android & ML apps.", P["text"])),
        (4.82, ts("  [✓] BUILD SUCCESSFUL", P["emerald"], "700") + ts("  •  0 errors  •  Delhi, India  •  MERN | Android | AI-ML", P["muted"])),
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

    # Cursor aligned cleanly right after "farhan@ai-node:~/HelloWorld-Farhan ❯ " (37 chars * ~8.1px ≈ 300px)
    cursor_x = term_x + 303
    cursor_y = term_y0 + 3 * term_lh - 11

    # Left portrait card geometry: x=30..556 (w=526), y=82..850 (h=768)
    # Inner viewport: x=42, y=126, w=502, h=640
    scale = 1.00
    p_w = 484.0 * scale
    p_h = 470.0 * scale
    tx = 42 + (502 - p_w) / 2 - 28.0 * scale
    ty = 126 + (640 - p_h) / 2 - 65.0 * scale

    # Subtle neural dot grid across outer background
    grid_dots = []
    for gx in range(40, W - 20, 48):
        for gy in range(88, H - 20, 48):
            grid_dots.append(f'<circle cx="{gx}" cy="{gy}" r="1" fill="#334155" opacity="0.35"/>')

    # HUD corner brackets for portrait viewport
    bx1, by1, bx2, by2, bl = 52, 136, 534, 756, 20
    brackets = (
        f'<path d="M{bx1} {by1+bl} V{by1} H{bx1+bl} '
        f'M{bx2-bl} {by1} H{bx2} V{by1+bl} '
        f'M{bx1} {by2-bl} V{by2} H{bx1+bl} '
        f'M{bx2-bl} {by2} H{bx2} V{by2-bl}" '
        f'fill="none" stroke="{P["cyan"]}" stroke-width="2" stroke-opacity="0.75" stroke-linecap="round"/>'
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Farhan Khalid — AI Neural Console Profile">
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#050814"/>
      <stop offset="50%" stop-color="#070c1a"/>
      <stop offset="100%" stop-color="#090616"/>
    </linearGradient>
    <radialGradient id="glowCyan" cx="18%" cy="35%" r="38%">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#22d3ee" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowViolet" cx="84%" cy="28%" r="40%">
      <stop offset="0%" stop-color="#a78bfa" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="#a78bfa" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowEmerald" cx="75%" cy="88%" r="34%">
      <stop offset="0%" stop-color="#34d399" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="#34d399" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="neonBar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#22d3ee"/>
      <stop offset="50%" stop-color="#a78bfa"/>
      <stop offset="100%" stop-color="#34d399"/>
    </linearGradient>
    <linearGradient id="scanGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0"/>
      <stop offset="50%" stop-color="#22d3ee" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#22d3ee" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="frameBorder" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="#a78bfa" stop-opacity="0.40"/>
      <stop offset="100%" stop-color="#34d399" stop-opacity="0.45"/>
    </linearGradient>
    <clipPath id="outerClip">
      <rect x="6" y="6" width="{W - 12}" height="{H - 12}" rx="18"/>
    </clipPath>
    <clipPath id="portraitClip">
      <rect x="42" y="126" width="502" height="640" rx="12"/>
    </clipPath>
    {"".join(clip_defs)}
  </defs>

  <g clip-path="url(#outerClip)">
    <!-- Ambient AI Background -->
    <rect x="6" y="6" width="{W - 12}" height="{H - 12}" fill="url(#bgGrad)"/>
    <rect x="6" y="6" width="{W - 12}" height="{H - 12}" fill="url(#glowCyan)"/>
    <rect x="6" y="6" width="{W - 12}" height="{H - 12}" fill="url(#glowViolet)"/>
    <rect x="6" y="6" width="{W - 12}" height="{H - 12}" fill="url(#glowEmerald)"/>
    {"".join(grid_dots)}

    <!-- Top Glass Titlebar -->
    <rect x="6" y="6" width="{W - 12}" height="58" fill="#0b1120" fill-opacity="0.92"/>
    <line x1="6" y1="64" x2="{W - 6}" y2="64" stroke="{P['border']}" stroke-width="1"/>
    <rect x="6" y="63" width="{W - 12}" height="2" fill="url(#neonBar)" opacity="0.85"/>

    <!-- Window Dots -->
    <circle cx="36" cy="35" r="6.5" fill="{P['rose']}"/>
    <circle cx="58" cy="35" r="6.5" fill="{P['amber']}"/>
    <circle cx="80" cy="35" r="6.5" fill="{P['emerald']}"/>

    <!-- AI Brand Pill -->
    <rect x="112" y="20" width="214" height="30" rx="8" fill="#0f172a" stroke="#1e293b" stroke-width="1"/>
    <text x="128" y="39.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="12.5" font-weight="700" fill="{P['cyan']}">◆</text>
    <text x="144" y="39.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="12.5" font-weight="700" fill="{P['text']}">FARHAN.AI</text>
    <text x="225" y="39.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{P['muted']}">// node_v2</text>

    <!-- Active File Tab -->
    <rect x="346" y="18" width="210" height="46" rx="10" fill="{P['bg']}" stroke="#334155" stroke-width="1"/>
    <rect x="346" y="56" width="210" height="10" fill="{P['bg']}"/>
    <text x="366" y="40" font-family="'JetBrains Mono', Consolas, monospace" font-size="13" fill="{P['amber']}" font-weight="700">J</text>
    <text x="383" y="40" font-family="'JetBrains Mono', Consolas, monospace" font-size="13" fill="{P['text']}">FarhanKhalid.java</text>

    <!-- Live Status Pill -->
    <rect x="1132" y="20" width="276" height="30" rx="15" fill="#052e23" stroke="#10b981" stroke-width="1"/>
    <circle cx="1152" cy="35" r="4.5" fill="{P['emerald']}">
      <animate attributeName="opacity" values="1;0.3;1" dur="2s" repeatCount="indefinite"/>
    </circle>
    <text x="1166" y="39.5" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12" fill="#6ee7b7" font-weight="600">ONLINE • SDE / FULL STACK / AI-ML</text>

    <!-- LEFT PANEL: Neural ASCII Portrait Scanner -->
    <rect x="30" y="82" width="526" height="768" rx="14" fill="{P['card']}" fill-opacity="0.92" stroke="{P['border_hi']}" stroke-width="1"/>
    <rect x="30" y="82" width="526" height="34" rx="14" fill="{P['header']}"/>
    <rect x="30" y="102" width="526" height="14" fill="{P['header']}"/>
    <line x1="30" y1="116" x2="556" y2="116" stroke="{P['border']}" stroke-width="1"/>
    <text x="48" y="103.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{P['cyan']}" font-weight="600">◉ NEURAL_SCAN // portrait.asc</text>
    <text x="538" y="103.5" text-anchor="end" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" fill="{P['muted']}">LOCKED • 61L</text>

    <!-- ASCII Portrait with Clip & Subtle Scanline -->
    <g clip-path="url(#portraitClip)">
      <rect x="42" y="126" width="502" height="640" fill="#040711"/>
      <g transform="translate({tx:.2f}, {ty:.2f}) scale({scale})">
{ascii_part}
      </g>
      <!-- Subtle sweeping AI scanline -->
      <rect x="42" y="100" width="502" height="58" fill="url(#scanGrad)">
        <animate attributeName="y" values="68;770;68" dur="7s" repeatCount="indefinite"/>
      </rect>
    </g>

    <!-- HUD Reticle Brackets -->
    {brackets}

    <!-- Portrait Footer Bar -->
    <line x1="30" y1="776" x2="556" y2="776" stroke="{P['border']}" stroke-width="1"/>
    <text x="48" y="809" font-family="'Segoe UI', -apple-system, sans-serif" font-size="17" font-weight="700" fill="{P['text']}">Farhan Khalid</text>
    <text x="48" y="831" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{P['muted']}">Delhi, India • @HelloWorld-Farhan</text>
    <rect x="434" y="797" width="104" height="28" rx="8" fill="#0f172a" stroke="{P['cyan']}" stroke-width="1" stroke-opacity="0.6"/>
    <text x="486" y="815.5" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" font-weight="700" fill="{P['cyan']}">AI &amp; DS</text>

    <!-- RIGHT TOP PANEL: Full Unclipped Java Code Editor -->
    <rect x="576" y="82" width="834" height="598" rx="14" fill="{P['card']}" fill-opacity="0.92" stroke="{P['border_hi']}" stroke-width="1"/>
    <rect x="576" y="82" width="834" height="34" rx="14" fill="{P['header']}"/>
    <rect x="576" y="102" width="834" height="14" fill="{P['header']}"/>
    <line x1="576" y1="116" x2="1410" y2="116" stroke="{P['border']}" stroke-width="1"/>
    <text x="596" y="103.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{P['violet']}" font-weight="600">◆ src/com/farhan/FarhanKhalid.java</text>
    <text x="1390" y="103.5" text-anchor="end" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" fill="{P['muted']}">Java 21 • UTF-8 • 26 lines</text>

    <!-- Gutter line -->
    <line x1="624" y1="116" x2="624" y2="680" stroke="{P['border']}" stroke-width="1"/>

    <!-- All 26 Animated Code Lines (100% visible, 32px bottom padding) -->
    {"".join(code_rows)}

    <!-- RIGHT BOTTOM PANEL: Modern AI Command Line -->
    <rect x="576" y="696" width="834" height="154" rx="14" fill="{P['bg_deep']}" stroke="{P['border_hi']}" stroke-width="1"/>
    <rect x="576" y="696" width="834" height="30" rx="14" fill="{P['header']}"/>
    <rect x="576" y="712" width="834" height="14" fill="{P['header']}"/>
    <line x1="576" y1="726" x2="1410" y2="726" stroke="{P['border']}" stroke-width="1"/>
    <text x="596" y="715.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{P['cyan']}" font-weight="700">❯ AI_CONSOLE — bash</text>
    <text x="1390" y="715.5" text-anchor="end" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" fill="{P['emerald']}">● READY</text>

    {"".join(term_rows)}

    <!-- Blinking Block Cursor -->
    <rect x="{cursor_x}" y="{cursor_y}" width="8.5" height="14" rx="1.5" fill="{P['cyan']}" opacity="0">
      <animate attributeName="opacity" values="0;0;1;0;1;0" keyTimes="0;0.90;0.91;0.95;0.96;1" dur="5.6s" repeatCount="1" fill="freeze"/>
      <animate attributeName="opacity" values="1;0;1" begin="5.6s" dur="1.05s" repeatCount="indefinite"/>
    </rect>
  </g>

  <!-- Subtle Neon Gradient Border -->
  <rect x="6" y="6" width="{W - 12}" height="{H - 12}" rx="18" fill="none" stroke="url(#frameBorder)" stroke-width="1.5"/>
</svg>
'''


def _pill(x: float, y: float, label: str, color: str) -> tuple[str, float]:
    """Render a compact graphical tech pill chip and return (svg, width)."""
    w = max(56.0, len(label) * 7.6 + 22)
    svg = (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="28" rx="7" '
        f'fill="#0f172a" stroke="{color}" stroke-width="1" stroke-opacity="0.55"/>'
        f'<circle cx="{x + 11:.1f}" cy="{y + 14:.1f}" r="3" fill="{color}"/>'
        f'<text x="{x + 20:.1f}" y="{y + 18:.1f}" '
        f'font-family="\'JetBrains Mono\', Consolas, monospace" font-size="11.5" '
        f'font-weight="600" fill="{P["text"]}">{html.escape(label)}</text>'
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
    """Generate profile_details_v2.svg (1440 x 560) — Modern AI Bento Dashboard."""
    W, H = 1440, 560

    # Row 1: 4 Graphical KPI Metric Tiles
    kpis = [
        ("5,000+", "CALLS / DAY", "PropNexAI Voice Platform", P["cyan"], 0.90),
        ("96%", "ISL ACCURACY", "ISLens Play Store App", P["emerald"], 0.96),
        ("65%", "FASTER LOAD", "PropNex Web (4.2s → 1.4s)", P["violet"], 0.65),
        ("8.21", "B.TECH CGPA", "Galgotias • AI &amp; DS (2026)", P["amber"], 0.821),
    ]
    kpi_svg = []
    tile_w = 330
    gap = 20
    for i, (num, label, sub, color, pct) in enumerate(kpis):
        x = 30 + i * (tile_w + gap)
        y = 30
        bar_w = int((tile_w - 44) * pct)
        kpi_svg.append(f'''
    <rect x="{x}" y="{y}" width="{tile_w}" height="122" rx="14" fill="{P['card']}" stroke="{P['border_hi']}" stroke-width="1"/>
    <rect x="{x}" y="{y}" width="{tile_w}" height="3" rx="2" fill="{color}" opacity="0.85"/>
    <text x="{x + 22}" y="{y + 30}" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" font-weight="700" fill="{color}">{label}</text>
    <text x="{x + 22}" y="{y + 72}" font-family="'Segoe UI', -apple-system, sans-serif" font-size="34" font-weight="800" fill="{P['text']}">{num}</text>
    <text x="{x + 22}" y="{y + 94}" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12" fill="{P['muted']}">{sub}</text>
    <rect x="{x + 22}" y="{y + 105}" width="{tile_w - 44}" height="5" rx="2.5" fill="#1e293b"/>
    <rect x="{x + 22}" y="{y + 105}" width="0" height="5" rx="2.5" fill="{color}">
      <animate attributeName="width" from="0" to="{bar_w}" begin="{0.2 + i * 0.15:.2f}s" dur="1.1s" fill="freeze"/>
    </rect>''')

    # Row 2 Left Card: Tech Stack Matrix (x=30, y=174, w=460, h=356)
    row_lang = _pill_row(52, 256, [
        ("Java", P["amber"]), ("Python", P["cyan"]), ("JS", P["amber"]),
        ("C++", P["blue"]), ("SQL", P["violet"]),
    ])
    row_web = _pill_row(52, 326, [
        ("React", P["cyan"]), ("Node.js", P["emerald"]), ("Express", P["muted"]),
        ("MongoDB", P["emerald"]),
    ])
    row_web2 = _pill_row(52, 362, [
        ("Django", P["emerald"]), ("Firebase", P["amber"]), ("REST APIs", P["blue"]),
    ])
    row_ai = _pill_row(52, 432, [
        ("Android", P["emerald"]), ("Flutter", P["cyan"]), ("TFLite", P["amber"]),
        ("OpenCV", P["violet"]),
    ])
    row_ai2 = _pill_row(52, 468, [
        ("MediaPipe", P["cyan"]), ("LLMs", P["violet"]), ("RAG", P["rose"]),
    ])

    # Row 2 Middle Card: Featured Projects (x=510, y=174, w=460, h=356)
    # Row 2 Right Card: Experience & Education Timeline (x=990, y=174, w=420, h=356)

    # Animated waveform path for PropNexAI
    wave_bars = []
    heights = [10, 20, 14, 28, 18, 32, 16, 24, 12, 26, 20, 14, 22, 10]
    for idx, bh in enumerate(heights):
        bx = 812 + idx * 9
        by = 300 - bh // 2
        dur = 0.9 + (idx % 4) * 0.22
        wave_bars.append(
            f'<rect x="{bx}" y="{by}" width="5" height="{bh}" rx="2.5" fill="{P["cyan"]}" opacity="0.85">'
            f'<animate attributeName="height" values="{bh};{max(6, bh//2)};{min(34, bh+8)};{bh}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{by};{300 - max(6, bh//2)//2};{300 - min(34, bh+8)//2};{by}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
            f'</rect>'
        )

    # Circular accuracy ring for ISLens (96%) — circumference of r=26 is 163.36
    ring_circ = 163.36
    ring_offset = ring_circ * (1 - 0.96)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Farhan Khalid — AI Bento Dashboard">
  <defs>
    <linearGradient id="dBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#050814"/>
      <stop offset="100%" stop-color="#090616"/>
    </linearGradient>
    <linearGradient id="dBorder" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0.45"/>
      <stop offset="50%" stop-color="#a78bfa" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#34d399" stop-opacity="0.45"/>
    </linearGradient>
    <radialGradient id="dGlow1" cx="25%" cy="70%" r="35%">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="#22d3ee" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="dGlow2" cx="80%" cy="60%" r="38%">
      <stop offset="0%" stop-color="#a78bfa" stop-opacity="0.11"/>
      <stop offset="100%" stop-color="#a78bfa" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect x="6" y="6" width="{W - 12}" height="{H - 12}" rx="18" fill="url(#dBg)"/>
  <rect x="6" y="6" width="{W - 12}" height="{H - 12}" rx="18" fill="url(#dGlow1)"/>
  <rect x="6" y="6" width="{W - 12}" height="{H - 12}" rx="18" fill="url(#dGlow2)"/>

  <!-- Row 1: KPI Metric Tiles -->
  {"".join(kpi_svg)}

  <!-- Row 2 Card A: Tech Stack Matrix -->
  <rect x="30" y="174" width="460" height="356" rx="14" fill="{P['card']}" stroke="{P['border_hi']}" stroke-width="1"/>
  <rect x="30" y="174" width="460" height="36" rx="14" fill="{P['header']}"/>
  <rect x="30" y="196" width="460" height="14" fill="{P['header']}"/>
  <line x1="30" y1="210" x2="490" y2="210" stroke="{P['border']}" stroke-width="1"/>
  <text x="52" y="197" font-family="'JetBrains Mono', Consolas, monospace" font-size="12" font-weight="700" fill="{P['cyan']}">◈ TECH_STACK // matrix</text>

  <text x="52" y="242" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="700" fill="{P['muted']}">LANGUAGES</text>
  {row_lang}

  <text x="52" y="312" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="700" fill="{P['muted']}">FULL STACK &amp; BACKEND</text>
  {row_web}
  {row_web2}

  <text x="52" y="418" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="700" fill="{P['muted']}">MOBILE, AI &amp; COMPUTER VISION</text>
  {row_ai}
  {row_ai2}

  <!-- Row 2 Card B: Featured Projects -->
  <rect x="510" y="174" width="460" height="356" rx="14" fill="{P['card']}" stroke="{P['border_hi']}" stroke-width="1"/>
  <rect x="510" y="174" width="460" height="36" rx="14" fill="{P['header']}"/>
  <rect x="510" y="196" width="460" height="14" fill="{P['header']}"/>
  <line x1="510" y1="210" x2="970" y2="210" stroke="{P['border']}" stroke-width="1"/>
  <text x="532" y="197" font-family="'JetBrains Mono', Consolas, monospace" font-size="12" font-weight="700" fill="{P['violet']}">◆ FEATURED_PROJECTS // live</text>

  <!-- Project 1: PropNexAI -->
  <rect x="532" y="232" width="416" height="128" rx="12" fill="#0f172a" stroke="#1e293b" stroke-width="1"/>
  <rect x="532" y="232" width="4" height="128" rx="2" fill="{P['cyan']}"/>
  <text x="554" y="262" font-family="'Segoe UI', -apple-system, sans-serif" font-size="18" font-weight="800" fill="{P['text']}">PropNexAI</text>
  <rect x="658" y="245" width="90" height="20" rx="10" fill="#083344" stroke="{P['cyan']}" stroke-width="0.8"/>
  <text x="703" y="259" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="9.5" font-weight="700" fill="{P['cyan']}">VOICE AI</text>
  <text x="554" y="286" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12.5" fill="{P['muted']}">Telephony-integrated voice calling platform</text>
  <text x="554" y="305" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12.5" fill="{P['muted']}">5,000+ calls/day • sub-1s latency • 2FA admin</text>
  <text x="554" y="338" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" fill="{P['cyan']}">MERN • Webhooks • Telephony APIs</text>
  <!-- Animated voice waveform -->
  {"".join(wave_bars)}

  <!-- Project 2: ISLens -->
  <rect x="532" y="378" width="416" height="128" rx="12" fill="#0f172a" stroke="#1e293b" stroke-width="1"/>
  <rect x="532" y="378" width="4" height="128" rx="2" fill="{P['emerald']}"/>
  <text x="554" y="408" font-family="'Segoe UI', -apple-system, sans-serif" font-size="18" font-weight="800" fill="{P['text']}">ISLens</text>
  <rect x="620" y="391" width="98" height="20" rx="10" fill="#052e23" stroke="{P['emerald']}" stroke-width="0.8"/>
  <text x="669" y="405" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="9.5" font-weight="700" fill="{P['emerald']}">PLAY STORE</text>
  <text x="554" y="432" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12.5" fill="{P['muted']}">Real-time Indian Sign Language recognizer</text>
  <text x="554" y="451" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12.5" fill="{P['muted']}">26 alphabets • 58-language ML Kit translation</text>
  <text x="554" y="484" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" fill="{P['emerald']}">Java • TFLite • CameraX • MediaPipe</text>
  <!-- Circular 96% Accuracy Gauge -->
  <circle cx="892" cy="442" r="26" fill="none" stroke="#1e293b" stroke-width="5"/>
  <circle cx="892" cy="442" r="26" fill="none" stroke="{P['emerald']}" stroke-width="5" stroke-linecap="round"
    stroke-dasharray="{ring_circ:.2f}" stroke-dashoffset="{ring_circ:.2f}" transform="rotate(-90 892 442)">
    <animate attributeName="stroke-dashoffset" from="{ring_circ:.2f}" to="{ring_offset:.2f}" begin="0.6s" dur="1.2s" fill="freeze"/>
  </circle>
  <text x="892" y="447" text-anchor="middle" font-family="'Segoe UI', -apple-system, sans-serif" font-size="13" font-weight="800" fill="{P['text']}">96%</text>

  <!-- Row 2 Card C: Career & Education Timeline -->
  <rect x="990" y="174" width="420" height="356" rx="14" fill="{P['card']}" stroke="{P['border_hi']}" stroke-width="1"/>
  <rect x="990" y="174" width="420" height="36" rx="14" fill="{P['header']}"/>
  <rect x="990" y="196" width="420" height="14" fill="{P['header']}"/>
  <line x1="990" y1="210" x2="1410" y2="210" stroke="{P['border']}" stroke-width="1"/>
  <text x="1012" y="197" font-family="'JetBrains Mono', Consolas, monospace" font-size="12" font-weight="700" fill="{P['emerald']}">◉ EXPERIENCE &amp; EDUCATION</text>

  <!-- Vertical Glowing Timeline Line -->
  <line x1="1028" y1="248" x2="1028" y2="480" stroke="#334155" stroke-width="2"/>

  <!-- Node 1: PropNex Technology -->
  <circle cx="1028" cy="252" r="7" fill="{P['cyan']}"/>
  <text x="1050" y="248" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="700" fill="{P['cyan']}">AUG 2026 – PRESENT</text>
  <text x="1050" y="268" font-family="'Segoe UI', -apple-system, sans-serif" font-size="15" font-weight="700" fill="{P['text']}">Full Stack Developer</text>
  <text x="1050" y="286" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12" fill="{P['muted']}">PropNex Technology • MERN &amp; CI/CD</text>

  <!-- Node 2: B.Tech -->
  <circle cx="1028" cy="342" r="7" fill="{P['violet']}"/>
  <text x="1050" y="338" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="700" fill="{P['violet']}">2023 – 2026 • CGPA 8.21</text>
  <text x="1050" y="358" font-family="'Segoe UI', -apple-system, sans-serif" font-size="15" font-weight="700" fill="{P['text']}">B.Tech — AI &amp; Data Science</text>
  <text x="1050" y="376" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12" fill="{P['muted']}">Galgotias College (AKTU)</text>
  <rect x="1050" y="388" width="330" height="5" rx="2.5" fill="#1e293b"/>
  <rect x="1050" y="388" width="271" height="5" rx="2.5" fill="{P['violet']}"/>

  <!-- Node 3: Diploma -->
  <circle cx="1028" cy="442" r="7" fill="{P['amber']}"/>
  <text x="1050" y="438" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="700" fill="{P['amber']}">2020 – 2023 • SCORE 84%</text>
  <text x="1050" y="458" font-family="'Segoe UI', -apple-system, sans-serif" font-size="15" font-weight="700" fill="{P['text']}">Diploma in Computer Science</text>
  <text x="1050" y="476" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12" fill="{P['muted']}">Jamia Millia Islamia, New Delhi</text>
  <rect x="1050" y="488" width="330" height="5" rx="2.5" fill="#1e293b"/>
  <rect x="1050" y="488" width="277" height="5" rx="2.5" fill="{P['amber']}"/>

  <rect x="6" y="6" width="{W - 12}" height="{H - 12}" rx="18" fill="none" stroke="url(#dBorder)" stroke-width="1.5"/>
</svg>
'''


def generate_preview_html() -> str:
    """Create a standalone HTML preview displaying both SVGs stacked seamlessly."""
    return '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Farhan Khalid — Modern AI GitHub Profile Preview</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      background: #02040a;
      color: #f1f5f9;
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
    .title { font-size: 13.5px; color: #94a3b8; }
    .title strong { color: #f1f5f9; }
    .actions { display: flex; gap: 10px; }
    button, a.btn {
      background: #0b1120;
      color: #f1f5f9;
      border: 1px solid #334155;
      padding: 7px 14px;
      border-radius: 8px;
      font-size: 13px;
      cursor: pointer;
      text-decoration: none;
    }
    button:hover, a.btn:hover { border-color: #22d3ee; }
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
    <div class="title"><strong>HelloWorld-Farhan</strong> / Modern AI Profile v2</div>
    <div class="actions">
      <button onclick="const t=Date.now();document.getElementById('hero').src='../assets/profile_ai_v2.svg?t='+t;document.getElementById('dash').src='../assets/profile_details_v2.svg?t='+t;">↻ Replay Animations</button>
      <a class="btn" href="https://farhan-khalid-portfolio.vercel.app/" target="_blank" rel="noopener">Open Portfolio ↗</a>
    </div>
  </div>
  <div class="stack">
    <img id="hero" src="../assets/profile_ai_v2.svg" alt="Farhan Khalid AI Console Profile" />
    <img id="dash" src="../assets/profile_details_v2.svg" alt="Farhan Khalid AI Bento Dashboard" />
  </div>
</body>
</html>
'''


def main() -> None:
    ascii_part = load_ascii_portrait()
    hero_svg = generate_hero_svg(ascii_part)
    details_svg = generate_details_svg()

    ws_assets = WORKSPACE_ROOT / "assets"
    ws_previews = WORKSPACE_ROOT / "previews"
    ws_assets.mkdir(parents=True, exist_ok=True)
    ws_previews.mkdir(parents=True, exist_ok=True)

    (ws_assets / "profile_ai_v2.svg").write_text(hero_svg, encoding="utf-8")
    (ws_assets / "profile_details_v2.svg").write_text(details_svg, encoding="utf-8")
    (ws_previews / "profile_preview.html").write_text(generate_preview_html(), encoding="utf-8")

    repo_assets = WORKSPACE_ROOT / "HelloWorld-Farhan" / "assets"
    if repo_assets.parent.exists():
        repo_assets.mkdir(parents=True, exist_ok=True)
        (repo_assets / "profile_ai_v2.svg").write_text(hero_svg, encoding="utf-8")
        (repo_assets / "profile_details_v2.svg").write_text(details_svg, encoding="utf-8")

    print(f"profile_ai_v2.svg:      {len(hero_svg):,} bytes")
    print(f"profile_details_v2.svg: {len(details_svg):,} bytes")
    print(f"profile_preview.html:   written")


if __name__ == "__main__":
    main()
