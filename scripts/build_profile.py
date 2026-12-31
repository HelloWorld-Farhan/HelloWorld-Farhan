"""Build Farhan Khalid's professional GitHub Profile SVG & HTML Preview.

Same iconic concept (Grayscale Animated ASCII Portrait + Java OOP Class +
Integrated Terminal Build Output), upgraded with clean IDE window chrome,
line numbers, balanced 1440x800 layout, crisp clip-paths, and verified
resume data. Uses relative paths so it works cleanly inside both the
design workspace and the HelloWorld-Farhan GitHub repository.
"""

from __future__ import annotations

import html
from pathlib import Path

# Resolve paths relative to this script
SCRIPT_DIR = Path(__file__).resolve().parent
WORKSPACE_ROOT = SCRIPT_DIR.parent

# Locate grayscale ASCII source (supports workspace src/ and repo scripts/)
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


# One Dark Pro / GitHub Dark palette
PALETTE = {
    "bg": "#0d1117",
    "surface": "#161b22",
    "surface_alt": "#11161d",
    "border": "#30363d",
    "border_soft": "#21262d",
    "text": "#e6edf3",
    "muted": "#8b949e",
    "gutter": "#484f58",
    "comment": "#6e7681",
    "kw": "#c678dd",
    "cls": "#e5c07b",
    "var": "#61afef",
    "str": "#98c379",
    "num": "#d19a66",
    "punc": "#abb2bf",
    "accent": "#58a6ff",
    "green": "#3fb950",
    "yellow": "#d29922",
    "red": "#f85149",
}


def tspan(text: str, color: str, weight: str | None = None) -> str:
    w_attr = f' font-weight="{weight}"' if weight else ""
    return f'<tspan fill="{color}"{w_attr}>{html.escape(text)}</tspan>'


def build_code_lines() -> list[str]:
    """Return syntax-highlighted Java OOP profile lines (verified from F-Resume.pdf)."""
    c = PALETTE
    lines = [
        tspan("// Full Stack (MERN) | Android & ML Engineer | Delhi, India", c["comment"]),
        tspan("public class ", c["kw"]) + tspan("FarhanKhalid ", c["cls"]) + tspan("{", c["punc"]),
        "",
        tspan("    private final ", c["kw"]) + tspan("String ", c["cls"]) + tspan("role      ", c["var"]) + tspan("= ", c["punc"]) + tspan('"Full Stack Dev @ PropNex"', c["str"]) + tspan(";", c["punc"]),
        tspan("    private final ", c["kw"]) + tspan("String ", c["cls"]) + tspan("location  ", c["var"]) + tspan("= ", c["punc"]) + tspan('"Delhi, India"', c["str"]) + tspan(";", c["punc"]),
        tspan("    private final ", c["kw"]) + tspan("String ", c["cls"]) + tspan("portfolio ", c["var"]) + tspan("= ", c["punc"]) + tspan('"farhan-khalid-portfolio.vercel.app"', c["str"]) + tspan(";", c["punc"]),
        tspan("    private final ", c["kw"]) + tspan("String ", c["cls"]) + tspan("email     ", c["var"]) + tspan("= ", c["punc"]) + tspan('"farhankhalid17968@gmail.com"', c["str"]) + tspan(";", c["punc"]),
        "",
        tspan("    private final ", c["kw"]) + tspan("String", c["cls"]) + tspan("[] ", c["punc"]) + tspan("languages ", c["var"]) + tspan("= ", c["punc"]) + tspan('{"Java", "Python", "JS", "C++", "SQL"}', c["str"]) + tspan(";", c["punc"]),
        tspan("    private final ", c["kw"]) + tspan("String", c["cls"]) + tspan("[] ", c["punc"]) + tspan("webStack  ", c["var"]) + tspan("= ", c["punc"]) + tspan('{"React", "Node", "Express", "MongoDB"}', c["str"]) + tspan(";", c["punc"]),
        tspan("    private final ", c["kw"]) + tspan("String", c["cls"]) + tspan("[] ", c["punc"]) + tspan("mobileAI  ", c["var"]) + tspan("= ", c["punc"]) + tspan('{"Android", "Flutter", "TFLite", "OpenCV"}', c["str"]) + tspan(";", c["punc"]),
        "",
        tspan("    static class ", c["kw"]) + tspan("Education ", c["cls"]) + tspan("{", c["punc"]),
        tspan("        String ", c["cls"]) + tspan("bTech   ", c["var"]) + tspan("= ", c["punc"]) + tspan('"B.Tech AI & DS | Galgotias (2023-26)"', c["str"]) + tspan("; ", c["punc"]) + tspan("// 8.21 CGPA", c["comment"]),
        tspan("        String ", c["cls"]) + tspan("diploma ", c["var"]) + tspan("= ", c["punc"]) + tspan('"Diploma CS | Jamia Millia (2020-23)"', c["str"]) + tspan("; ", c["punc"]) + tspan("// 84%", c["comment"]),
        tspan("    }", c["punc"]),
        "",
        tspan("    static class ", c["kw"]) + tspan("Featured ", c["cls"]) + tspan("{", c["punc"]),
        tspan("        String ", c["cls"]) + tspan("propNexAI ", c["var"]) + tspan("= ", c["punc"]) + tspan('"Voice AI Platform | 5k+ calls/day"', c["str"]) + tspan(";", c["punc"]),
        tspan("        String ", c["cls"]) + tspan("isLens    ", c["var"]) + tspan("= ", c["punc"]) + tspan('"Play Store ISL App | 96% Accuracy"', c["str"]) + tspan(";", c["punc"]),
        tspan("    }", c["punc"]),
        "",
        tspan("    public static void ", c["kw"]) + tspan("main", c["var"]) + tspan("(String[] args) {", c["punc"]),
        tspan("        System", c["cls"]) + tspan(".", c["punc"]) + tspan("out", c["var"]) + tspan(".", c["punc"]) + tspan("println", c["var"]) + tspan("(", c["punc"]) + tspan('"Building scalable Web, Android & ML apps."', c["str"]) + tspan(");", c["punc"]),
        tspan("    }", c["punc"]),
        tspan("}", c["punc"]),
    ]
    return lines


def generate_svg(ascii_part: str) -> str:
    """Compose the full 1440x800 IDE-style GitHub profile SVG."""
    c = PALETTE
    W, H = 1440, 800

    code_lines = build_code_lines()
    code_x = 640
    gutter_x = 618
    code_y0 = 132
    line_h = 20.5

    # Build clip-path reveal animations (smooth left-to-right typing without ugly opaque cover rects)
    total_anim_dur = 5.6
    step_dur = 0.14
    clip_defs = []
    code_svg_rows = []

    for i, content in enumerate(code_lines):
        y = code_y0 + i * line_h
        ln = f"{i + 1:02d}"
        code_svg_rows.append(
            f'<text x="{gutter_x}" y="{y:.1f}" text-anchor="end" '
            f'font-family="\'JetBrains Mono\', Consolas, \'Courier New\', monospace" '
            f'font-size="13.5" fill="{c["gutter"]}">{ln}</text>'
        )
        if not content:
            continue

        start = 0.35 + i * step_dur
        end = min(start + 0.32, total_anim_dur - 0.1)
        t1 = start / total_anim_dur
        t2 = end / total_anim_dur
        clip_id = f"ln{i}"
        clip_defs.append(
            f'<clipPath id="{clip_id}">'
            f'<rect x="{code_x - 4}" y="{y - 16:.1f}" width="0" height="22">'
            f'<animate attributeName="width" values="0;0;760;760" '
            f'keyTimes="0;{t1:.4f};{t2:.4f};1" dur="{total_anim_dur}s" '
            f'repeatCount="1" fill="freeze"/>'
            f'</rect></clipPath>'
        )
        code_svg_rows.append(
            f'<g clip-path="url(#{clip_id})">'
            f'<text x="{code_x}" y="{y:.1f}" '
            f'font-family="\'JetBrains Mono\', Consolas, \'Courier New\', monospace" '
            f'font-size="14" xml:space="preserve">{content}</text>'
            f'</g>'
        )

    # Integrated terminal output rows (fade/slide in after code finishes)
    term_y0 = 674
    term_lines = [
        (4.30, f'{tspan("farhan@github", c["green"], "700")}{tspan(":", c["punc"])}{tspan("~/HelloWorld-Farhan", c["accent"], "700")}{tspan("$ ", c["punc"])}{tspan("javac FarhanKhalid.java && java FarhanKhalid", c["text"])}'),
        (4.65, f'{tspan("▸ ", c["accent"])}{tspan("Building scalable Web, Android & ML apps.", c["text"])}'),
        (4.95, f'{tspan("[+] BUILD SUCCESSFUL", c["green"], "700")}{tspan("  •  Delhi, India  •  MERN • Android • TensorFlow Lite", c["muted"])}'),
        (5.25, f'{tspan("farhan@github", c["green"], "700")}{tspan(":", c["punc"])}{tspan("~/HelloWorld-Farhan", c["accent"], "700")}{tspan("$ ", c["punc"])}'),
    ]
    term_svg_rows = []
    for idx, (delay, content) in enumerate(term_lines):
        ty = term_y0 + idx * 23
        term_svg_rows.append(
            f'<g opacity="0">'
            f'<text x="{code_x - 28}" y="{ty}" '
            f'font-family="\'JetBrains Mono\', Consolas, \'Courier New\', monospace" '
            f'font-size="13.5" xml:space="preserve">{content}</text>'
            f'<animate attributeName="opacity" from="0" to="1" begin="{delay:.2f}s" dur="0.22s" fill="freeze"/>'
            f'</g>'
        )

    # Blinking cursor at end of last prompt
    cursor_y = term_y0 + 3 * 23 - 11
    cursor_x = code_x - 28 + 279

    # Portrait placement: source ASCII bounds x=28..512 (w=484), y=65..535 (h=470)
    # Inner card area: x=36, y=108, w=518, h=602
    scale = 1.03
    p_w = 484.0 * scale
    p_h = 470.0 * scale
    tx = 36 + (518 - p_w) / 2 - 28.0 * scale
    ty = 108 + (602 - p_h) / 2 - 65.0 * scale

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Farhan Khalid — Full Stack, Android &amp; ML Developer Profile">
  <defs>
    <linearGradient id="headerGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#161b22"/>
      <stop offset="100%" stop-color="#1c2128"/>
    </linearGradient>
    <linearGradient id="accentLine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#58a6ff" stop-opacity="0"/>
      <stop offset="25%" stop-color="#58a6ff" stop-opacity="0.85"/>
      <stop offset="75%" stop-color="#c678dd" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="#3fb950" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="portraitGlow" cx="50%" cy="45%" r="55%">
      <stop offset="0%" stop-color="#58a6ff" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#0d1117" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="outerClip">
      <rect x="8" y="8" width="{W - 16}" height="{H - 16}" rx="16"/>
    </clipPath>
    <clipPath id="portraitClip">
      <rect x="36" y="108" width="518" height="602" rx="10"/>
    </clipPath>
    {"".join(clip_defs)}
  </defs>

  <!-- Outer Window Frame -->
  <g clip-path="url(#outerClip)">
    <rect x="8" y="8" width="{W - 16}" height="{H - 16}" fill="{c['bg']}"/>

    <!-- Top IDE Titlebar -->
    <rect x="8" y="8" width="{W - 16}" height="52" fill="url(#headerGrad)"/>
    <line x1="8" y1="60" x2="{W - 8}" y2="60" stroke="{c['border']}" stroke-width="1"/>
    <rect x="8" y="59" width="{W - 16}" height="2" fill="url(#accentLine)"/>

    <!-- Window Traffic Lights -->
    <circle cx="38" cy="34" r="7" fill="{c['red']}"/>
    <circle cx="62" cy="34" r="7" fill="{c['yellow']}"/>
    <circle cx="86" cy="34" r="7" fill="{c['green']}"/>

    <!-- Active File Tab -->
    <rect x="122" y="18" width="210" height="42" rx="8" fill="{c['bg']}" stroke="{c['border']}" stroke-width="1"/>
    <rect x="122" y="54" width="210" height="8" fill="{c['bg']}"/>
    <text x="142" y="40" font-family="'JetBrains Mono', Consolas, monospace" font-size="13.5" fill="{c['cls']}" font-weight="600">J</text>
    <text x="159" y="40" font-family="'JetBrains Mono', Consolas, monospace" font-size="13.5" fill="{c['text']}">FarhanKhalid.java</text>

    <!-- Secondary Tab -->
    <text x="358" y="40" font-family="'JetBrains Mono', Consolas, monospace" font-size="13" fill="{c['muted']}">portrait.asc</text>

    <!-- Right Status Pill -->
    <rect x="1158" y="21" width="246" height="26" rx="13" fill="#0f2417" stroke="#238636" stroke-width="1"/>
    <circle cx="1176" cy="34" r="4.5" fill="{c['green']}">
      <animate attributeName="opacity" values="1;0.35;1" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <text x="1189" y="38.5" font-family="'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif" font-size="12" fill="#7ee787" font-weight="600">Open to SDE / Full Stack / ML</text>

    <!-- LEFT PANEL: ASCII Portrait Card -->
    <rect x="32" y="80" width="526" height="688" rx="12" fill="{c['surface_alt']}" stroke="{c['border']}" stroke-width="1"/>
    <rect x="32" y="80" width="526" height="28" rx="12" fill="{c['surface']}"/>
    <rect x="32" y="96" width="526" height="12" fill="{c['surface']}"/>
    <line x1="32" y1="108" x2="558" y2="108" stroke="{c['border_soft']}" stroke-width="1"/>
    <text x="48" y="98.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{c['muted']}">ASCII_PORTRAIT // farhan_khalid.asc</text>
    <text x="542" y="98.5" text-anchor="end" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{c['gutter']}">grayscale</text>

    <!-- Subtle glow behind ASCII portrait -->
    <rect x="36" y="108" width="518" height="602" fill="url(#portraitGlow)"/>

    <!-- Clipped, centered animated ASCII Portrait -->
    <g clip-path="url(#portraitClip)">
      <g transform="translate({tx:.2f}, {ty:.2f}) scale({scale})">
{ascii_part}
      </g>
    </g>

    <!-- Portrait Footer Bar -->
    <line x1="32" y1="720" x2="558" y2="720" stroke="{c['border_soft']}" stroke-width="1"/>
    <text x="48" y="746" font-family="'JetBrains Mono', Consolas, monospace" font-size="12" fill="{c['text']}" font-weight="600">Farhan Khalid</text>
    <text x="542" y="746" text-anchor="end" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{c['accent']}">@HelloWorld-Farhan</text>

    <!-- RIGHT PANEL: Code Editor Card -->
    <rect x="578" y="80" width="830" height="546" rx="12" fill="{c['surface_alt']}" stroke="{c['border']}" stroke-width="1"/>
    <rect x="578" y="80" width="830" height="28" rx="12" fill="{c['surface']}"/>
    <rect x="578" y="96" width="830" height="12" fill="{c['surface']}"/>
    <line x1="578" y1="108" x2="1408" y2="108" stroke="{c['border_soft']}" stroke-width="1"/>
    <text x="594" y="98.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{c['muted']}">src/com/farhan/FarhanKhalid.java</text>
    <text x="1392" y="98.5" text-anchor="end" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{c['gutter']}">UTF-8  •  Java 21</text>

    <!-- Gutter Divider -->
    <line x1="628" y1="108" x2="628" y2="626" stroke="{c['border_soft']}" stroke-width="1"/>

    <!-- Animated Java Code Lines -->
    {"".join(code_svg_rows)}

    <!-- RIGHT BOTTOM PANEL: Integrated Terminal -->
    <rect x="578" y="640" width="830" height="128" rx="12" fill="#090d12" stroke="{c['border']}" stroke-width="1"/>
    <rect x="578" y="640" width="830" height="24" rx="12" fill="{c['surface']}"/>
    <rect x="578" y="652" width="830" height="12" fill="{c['surface']}"/>
    <line x1="578" y1="664" x2="1408" y2="664" stroke="{c['border_soft']}" stroke-width="1"/>
    <text x="594" y="656.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" fill="{c['muted']}" font-weight="600">TERMINAL — bash</text>
    <text x="1392" y="656.5" text-anchor="end" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" fill="{c['green']}">● ready</text>

    {"".join(term_svg_rows)}

    <!-- Blinking Terminal Cursor -->
    <rect x="{cursor_x}" y="{cursor_y}" width="8" height="14" fill="{c['accent']}" opacity="0">
      <animate attributeName="opacity" values="0;0;1;0;1;0" keyTimes="0;0.90;0.91;0.95;0.96;1" dur="5.8s" repeatCount="1" fill="freeze"/>
      <animate attributeName="opacity" values="1;0;1" begin="5.8s" dur="1.05s" repeatCount="indefinite"/>
    </rect>
  </g>

  <!-- Crisp Outer Border Stroke -->
  <rect x="8" y="8" width="{W - 16}" height="{H - 16}" rx="16" fill="none" stroke="{c['border']}" stroke-width="1.5"/>
</svg>
'''
    return svg


def generate_preview_html() -> str:
    """Create a sleek standalone HTML preview page for inspecting profile_pro.svg."""
    return '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Farhan Khalid — GitHub Profile Preview</title>
  <style>
    :root {
      --bg: #010409;
      --card: #0d1117;
      --border: #30363d;
      --text: #e6edf3;
      --muted: #8b949e;
      --accent: #58a6ff;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      background: var(--bg);
      color: var(--text);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      align-items: center;
      padding: 28px 18px 48px;
      transition: background 0.25s ease, color 0.25s ease;
    }
    body.light {
      --bg: #f6f8fa;
      --card: #ffffff;
      --border: #d0d7de;
      --text: #1f2328;
      --muted: #656d76;
    }
    .toolbar {
      width: 100%;
      max-width: 1200px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 16px;
      gap: 12px;
      flex-wrap: wrap;
    }
    .title { font-size: 14px; color: var(--muted); }
    .title strong { color: var(--text); }
    .actions { display: flex; gap: 10px; }
    button, a.btn {
      background: var(--card);
      color: var(--text);
      border: 1px solid var(--border);
      padding: 7px 14px;
      border-radius: 8px;
      font-size: 13px;
      cursor: pointer;
      text-decoration: none;
    }
    button:hover, a.btn:hover { border-color: var(--accent); }
    .frame {
      width: 100%;
      max-width: 1200px;
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 18px;
      box-shadow: 0 20px 60px rgba(0, 0, 0, 0.35);
    }
    .frame img {
      width: 100%;
      height: auto;
      display: block;
      border-radius: 10px;
    }
    .meta {
      margin-top: 16px;
      text-align: center;
      font-size: 13px;
      color: var(--muted);
    }
    .meta a { color: var(--accent); text-decoration: none; }
    .meta a:hover { text-decoration: underline; }
  </style>
</head>
<body>
  <div class="toolbar">
    <div class="title"><strong>HelloWorld-Farhan</strong> / README.md — Profile Preview</div>
    <div class="actions">
      <button onclick="document.getElementById('hero').src='../assets/profile_pro.svg?t='+Date.now()">↻ Replay Animation</button>
      <button onclick="document.body.classList.toggle('light')">◐ Toggle Light/Dark</button>
      <a class="btn" href="https://farhan-khalid-portfolio.vercel.app/" target="_blank" rel="noopener">Open Portfolio ↗</a>
    </div>
  </div>

  <div class="frame">
    <a href="https://farhan-khalid-portfolio.vercel.app/" target="_blank" rel="noopener">
      <img id="hero" src="../assets/profile_pro.svg" alt="Farhan Khalid Profile" />
    </a>
    <div class="meta">
      Built from <code>src/build_profile.py</code> &nbsp;•&nbsp;
      <a href="https://github.com/HelloWorld-Farhan" target="_blank" rel="noopener">GitHub</a> &nbsp;•&nbsp;
      <a href="https://www.linkedin.com/in/farhan-khalid-117514259" target="_blank" rel="noopener">LinkedIn</a> &nbsp;•&nbsp;
      <a href="mailto:farhankhalid17968@gmail.com">Email</a>
    </div>
  </div>
</body>
</html>
'''


def main() -> None:
    ascii_part = load_ascii_portrait()
    svg_content = generate_svg(ascii_part)

    # Save into workspace assets/ and previews/
    ws_assets = WORKSPACE_ROOT / "assets"
    ws_previews = WORKSPACE_ROOT / "previews"
    ws_assets.mkdir(parents=True, exist_ok=True)
    ws_previews.mkdir(parents=True, exist_ok=True)

    svg_out = ws_assets / "profile_pro.svg"
    svg_out.write_text(svg_content, encoding="utf-8")

    html_out = ws_previews / "profile_preview.html"
    html_out.write_text(generate_preview_html(), encoding="utf-8")

    # Also save directly into HelloWorld-Farhan repo if present alongside workspace root
    repo_assets = WORKSPACE_ROOT / "HelloWorld-Farhan" / "assets"
    if repo_assets.parent.exists():
        repo_assets.mkdir(parents=True, exist_ok=True)
        (repo_assets / "profile_pro.svg").write_text(svg_content, encoding="utf-8")
        print(f"Saved repo SVG: {repo_assets / 'profile_pro.svg'}")

    print(f"Saved workspace SVG: {svg_out}")
    print(f"Saved preview HTML:  {html_out}")
    print(f"SVG size: {len(svg_content):,} bytes")


if __name__ == "__main__":
    main()
