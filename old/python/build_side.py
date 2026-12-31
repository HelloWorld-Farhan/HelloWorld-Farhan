import os

with open(r"d:\Documentation\Github_Design\gray_user_svg.txt", "r", encoding="utf-8") as f:
    full_svg = f.read()

start_idx = full_svg.find('<g opacity="0"><text x="28" y="72.0"')
end_idx = full_svg.find('<g clip-path="url(#c1)">')
if start_idx >= 0 and end_idx > start_idx:
    ascii_part = full_svg[start_idx:end_idx]

ripple_filter = '''
<defs>
<filter id="ripple">
  <feTurbulence type="fractalNoise" baseFrequency="0.012 0.02" numOctaves="1" result="turbulence">
    <animate attributeName="baseFrequency" values="0.012 0.02; 0.018 0.025; 0.012 0.02" dur="4s" repeatCount="indefinite" />
  </feTurbulence>
  <feDisplacementMap in="SourceGraphic" in2="turbulence" scale="5" xChannelSelector="R" yChannelSelector="G" />
</filter>
</defs>
'''

KW = "#c678dd"    
CL = "#e5c07b"    
VAR = "#61afef"   
STR = "#98c379"   
PUNC = "#abb2bf"  
NUM = "#d19a66"
TERM_P = "#61afef" 
TERM_T = "#abb2bf" 
TERM_S = "#98c379" 

rows_anim = []
rows_anim.append(f'''<tspan fill="{KW}">public class </tspan><tspan fill="{CL}">FarhanKhalid </tspan><tspan fill="{PUNC}">{{</tspan>''')
rows_anim.append(''' ''')
rows_anim.append(f'''<tspan fill="{KW}">    private </tspan><tspan fill="{CL}">String</tspan><tspan fill="{PUNC}">[] </tspan><tspan fill="{VAR}">skills </tspan><tspan fill="{PUNC}">= {{</tspan>''')
rows_anim.append(f'''<tspan fill="{STR}">        "Java"</tspan><tspan fill="{PUNC}">, </tspan><tspan fill="{STR}">"Python"</tspan><tspan fill="{PUNC}">, </tspan><tspan fill="{STR}">"JS"</tspan><tspan fill="{PUNC}">, </tspan><tspan fill="{STR}">"C++"</tspan><tspan fill="{PUNC}">, </tspan><tspan fill="{STR}">"SQL"</tspan>''')
rows_anim.append(f'''<tspan fill="{PUNC}">    }};</tspan>''')
rows_anim.append(''' ''')
rows_anim.append(f'''<tspan fill="{KW}">    private </tspan><tspan fill="{CL}">String</tspan><tspan fill="{PUNC}">[] </tspan><tspan fill="{VAR}">mobile </tspan><tspan fill="{PUNC}">= {{</tspan>''')
rows_anim.append(f'''<tspan fill="{STR}">        "Android (Java)"</tspan><tspan fill="{PUNC}">, </tspan><tspan fill="{STR}">"Flutter (Dart)"</tspan>''')
rows_anim.append(f'''<tspan fill="{PUNC}">    }};</tspan>''')
rows_anim.append(''' ''')
rows_anim.append(f'''<tspan fill="{KW}">    private </tspan><tspan fill="{CL}">String</tspan><tspan fill="{PUNC}">[] </tspan><tspan fill="{VAR}">ai_ml </tspan><tspan fill="{PUNC}"> = {{</tspan>''')
rows_anim.append(f'''<tspan fill="{STR}">        "TensorFlow Lite"</tspan><tspan fill="{PUNC}">, </tspan><tspan fill="{STR}">"OpenCV"</tspan>''')
rows_anim.append(f'''<tspan fill="{PUNC}">    }};</tspan>''')
rows_anim.append(''' ''')
rows_anim.append(f'''<tspan fill="{KW}">    private </tspan><tspan fill="{CL}">String </tspan><tspan fill="{VAR}">website</tspan><tspan fill="{PUNC}"> = </tspan><tspan fill="{STR}">"farhan-khalid-portfolio.vercel.app"</tspan><tspan fill="{PUNC}">;</tspan>''')
rows_anim.append(f'''<tspan fill="{KW}">    private </tspan><tspan fill="{CL}">String </tspan><tspan fill="{VAR}">email</tspan><tspan fill="{PUNC}">   = </tspan><tspan fill="{STR}">"farhankhalid17968@gmail.com"</tspan><tspan fill="{PUNC}">;</tspan>''')
rows_anim.append(f'''<tspan fill="{KW}">    private </tspan><tspan fill="{CL}">String </tspan><tspan fill="{VAR}">phone</tspan><tspan fill="{PUNC}">   = </tspan><tspan fill="{STR}">"+91 8851860838"</tspan><tspan fill="{PUNC}">;</tspan>''')
rows_anim.append(''' ''')
rows_anim.append(f'''<tspan fill="{KW}">    public void </tspan><tspan fill="{VAR}">runProfile</tspan><tspan fill="{PUNC}">() {{</tspan>''')
rows_anim.append(f'''<tspan fill="{CL}">        System</tspan><tspan fill="{PUNC}">.</tspan><tspan fill="{VAR}">out</tspan><tspan fill="{PUNC}">.</tspan><tspan fill="{VAR}">println</tspan><tspan fill="{PUNC}">(</tspan><tspan fill="{STR}">"Running Profile for: Farhan Khalid"</tspan><tspan fill="{PUNC}">);</tspan>''')
rows_anim.append(f'''<tspan fill="{CL}">        System</tspan><tspan fill="{PUNC}">.</tspan><tspan fill="{VAR}">out</tspan><tspan fill="{PUNC}">.</tspan><tspan fill="{VAR}">println</tspan><tspan fill="{PUNC}">(</tspan><tspan fill="{STR}">"Status: SDE / Android / ML"</tspan><tspan fill="{PUNC}">);</tspan>''')
rows_anim.append(f'''<tspan fill="{PUNC}">    }}</tspan>''')
rows_anim.append(''' ''')
rows_anim.append(f'''<tspan fill="{KW}">    public static void </tspan><tspan fill="{VAR}">main</tspan><tspan fill="{PUNC}">(String[] args) {{</tspan>''')
rows_anim.append(f'''<tspan fill="{KW}">        new </tspan><tspan fill="{CL}">FarhanKhalid</tspan><tspan fill="{PUNC}">().</tspan><tspan fill="{VAR}">runProfile</tspan><tspan fill="{PUNC}">();</tspan>''')
rows_anim.append(f'''<tspan fill="{PUNC}">    }}</tspan>''')
rows_anim.append(f'''<tspan fill="{PUNC}">}}</tspan>''')
rows_anim.append(''' ''')
rows_anim.append(f'''<tspan fill="{TERM_P}">C:\\Users\\farhan khalid&gt; </tspan><tspan fill="{TERM_T}">javac FarhanKhalid.java</tspan>''')
rows_anim.append(f'''<tspan fill="{TERM_P}">C:\\Users\\farhan khalid&gt; </tspan><tspan fill="{TERM_T}">java FarhanKhalid</tspan>''')
rows_anim.append(f'''<tspan fill="{TERM_T}">Running Profile for: Farhan Khalid</tspan>''')
rows_anim.append(f'''<tspan fill="{TERM_S}" font-weight="700">[+] BUILD SUCCESSFUL - 0ms</tspan>''')

rows_static = []
rows_static.append(f'''<tspan fill="#505050">// ─── EDUCATION ───────────────────────────────────────────────</tspan>''')
rows_static.append(f'''<tspan fill="{KW}">public class </tspan><tspan fill="{CL}">Education </tspan><tspan fill="{PUNC}">{{</tspan>''')
rows_static.append(f'''<tspan fill="{KW}">    String </tspan><tspan fill="{VAR}">bTech   </tspan><tspan fill="{PUNC}"> = </tspan><tspan fill="{STR}">"B.Tech - AI &amp; Data Science"</tspan><tspan fill="{PUNC}">;</tspan>''')
rows_static.append(f'''<tspan fill="{KW}">    String </tspan><tspan fill="{VAR}">univ1   </tspan><tspan fill="{PUNC}"> = </tspan><tspan fill="{STR}">"Galgotias College (2023-2026) | CGPA: 8.21"</tspan><tspan fill="{PUNC}">;</tspan>''')
rows_static.append(''' ''')
rows_static.append(f'''<tspan fill="{KW}">    String </tspan><tspan fill="{VAR}">diploma </tspan><tspan fill="{PUNC}"> = </tspan><tspan fill="{STR}">"Diploma in Computer Science"</tspan><tspan fill="{PUNC}">;</tspan>''')
rows_static.append(f'''<tspan fill="{KW}">    String </tspan><tspan fill="{VAR}">univ2   </tspan><tspan fill="{PUNC}"> = </tspan><tspan fill="{STR}">"Jamia Millia Islamia (2020-2023) | Score: 84%"</tspan><tspan fill="{PUNC}">;</tspan>''')
rows_static.append(f'''<tspan fill="{PUNC}">}}</tspan>''')

# Put code extremely far to the right to guarantee 0 overlap.
X_POS = 780 
y_start = 50

TYPE_DUR = 0.2
N = len(rows_anim)
D = (N * TYPE_DUR) + 1.0 

right_panel = ""
MAX_TEXT_WIDTH = 1000
FONT_SIZE = 19
LINE_HEIGHT = 27

for i, content in enumerate(rows_anim):
    type_start = i * TYPE_DUR
    type_end = type_start + 0.3
    
    t1 = type_start / D
    t2 = min((type_end / D), 0.999)
    
    kt = f"0; {t1:.4f}; {t2:.4f}; 1"
    vw = f"{MAX_TEXT_WIDTH}; {MAX_TEXT_WIDTH}; 0; 0"
    vx = f"{X_POS}; {X_POS}; {X_POS+MAX_TEXT_WIDTH}; {X_POS+MAX_TEXT_WIDTH}"
    
    right_panel += f'''<text x="{X_POS}" y="{y_start}" font-family="Consolas, 'Courier New', monospace" font-size="{FONT_SIZE}" xml:space="preserve">{content}</text>\n'''
    
    # Masking rects
    right_panel += f'''<rect x="{X_POS}" y="{y_start-20}" width="{MAX_TEXT_WIDTH}" height="30" fill="#0d1117">
        <animate attributeName="x" values="{vx}" keyTimes="{kt}" dur="{D}s" repeatCount="1" fill="freeze" />
        <animate attributeName="width" values="{vw}" keyTimes="{kt}" dur="{D}s" repeatCount="1" fill="freeze" />
    </rect>\n'''
    y_start += LINE_HEIGHT

y_start += 40
for content in rows_static:
    right_panel += f'''<text x="{X_POS}" y="{y_start}" font-family="Consolas, 'Courier New', monospace" font-size="{FONT_SIZE}" xml:space="preserve">{content}</text>\n'''
    y_start += LINE_HEIGHT

# Width 1800 so everything fits horizontally
final_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="1100" viewBox="0 0 1800 1100" role="img" aria-label="Farhan Khalid Profile">
{ripple_filter}
<rect width="1800" height="1100" fill="#0d1117" stroke="none"/>

<!-- Java Code rendered FIRST (so if they touch, code is underneath the image) -->
{right_panel}

<!-- Image scaled 1.4x and rendered LAST so its Z-index is TOP, ensuring nothing slices it -->
<g transform="translate(-10, 80) scale(1.4)" filter="url(#ripple)">
{ascii_part}
</g>
</svg>'''

with open(r"d:\Documentation\Github_Design\HelloWorld-Farhan\profile_fixed.svg", "w", encoding="utf-8") as f:
    f.write(final_svg)

print("Generated Correct Side-by-Side SVG!")
