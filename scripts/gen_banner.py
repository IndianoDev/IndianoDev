import random
random.seed(7)
W, H = 1200, 320
o = []
a = o.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Juan Indiano - banner cyberpunk">')
a('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05050a"/><stop offset="0.55" stop-color="#1b0638"/><stop offset="1" stop-color="#5b0f5f"/></linearGradient>
<linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FDE047"/><stop offset="0.5" stop-color="#FB7185"/><stop offset="1" stop-color="#D946EF"/></linearGradient>
<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="glow2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<clipPath id="sunclip"><circle cx="985" cy="190" r="85"/></clipPath>
<clipPath id="reveal"><rect x="330" y="170" width="0" height="40"><animate attributeName="width" values="0;560;560;0" keyTimes="0;0.35;0.9;1" dur="8s" repeatCount="indefinite"/></rect></clipPath>
</defs>''')
a(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
# stars
for _ in range(60):
    x, y = random.randint(0, W), random.randint(0, 150)
    d = round(random.uniform(1.5, 4), 1)
    a(f'<circle cx="{x}" cy="{y}" r="{random.choice([0.8,1,1.3])}" fill="#fff"><animate attributeName="opacity" values="0.2;1;0.2" dur="{d}s" repeatCount="indefinite"/></circle>')
# sun
a('<g clip-path="url(#sunclip)"><circle cx="985" cy="190" r="85" fill="url(#sun)" opacity="0.95"/>')
for i in range(6):
    a(f'<rect x="890" y="{200+i*13}" width="190" height="{2+i*1.6}" fill="#1b0638"/>')
a('</g>')
# far skyline
x = 0
a('<g fill="#2a0b4a" opacity="0.9">')
while x < W:
    w = random.randint(40, 90); h = random.randint(60, 150)
    a(f'<rect x="{x}" y="{H-h-40}" width="{w}" height="{h+40}"/>')
    x += w + random.randint(0, 8)
a('</g>')
# near skyline
x = 0
a('<g>')
wins = []
while x < W:
    w = random.randint(50, 110); h = random.randint(40, 120)
    y = H - h - 20
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h+20}" fill="#0b0716"/>')
    a(f'<rect x="{x}" y="{y}" width="{w}" height="2" fill="#A855F7" opacity="0.6"/>')
    for wx in range(x+6, x+w-8, 12):
        for wy in range(y+10, H-24, 14):
            if random.random() < 0.28:
                c = random.choice(["#67E8F9", "#F0ABFC", "#FDE047"])
                d = round(random.uniform(2, 7), 1)
                a(f'<rect x="{wx}" y="{wy}" width="5" height="7" fill="{c}"><animate attributeName="opacity" values="1;{random.choice(["0.15","0.4"])};1" dur="{d}s" begin="{round(random.uniform(0,5),1)}s" repeatCount="indefinite"/></rect>')
    x += w + random.randint(2, 12)
a('</g>')
# rooftop + samurai
a('<rect x="60" y="262" width="230" height="60" fill="#05050a"/><rect x="60" y="262" width="230" height="2" fill="#67E8F9" filter="url(#glow)"/>')
a('''<g id="samurai" fill="#05050a" stroke="#D946EF" stroke-width="1">
<animateTransform attributeName="transform" type="translate" values="0 0;0 -1.5;0 0" dur="2.4s" repeatCount="indefinite"/>
<path d="M150 262 L158 262 L160 226 L148 226 Z M162 262 L171 262 L168 226 L158 226 Z"/>
<path d="M145 226 L173 226 L169 186 L151 186 Z"/>
<circle cx="160" cy="175" r="9"/>
<path d="M153 172 C140 168 128 176 112 172 C126 184 140 184 153 180 Z"><animate attributeName="d" dur="1.2s" repeatCount="indefinite" values="M153 172 C140 168 128 176 112 172 C126 184 140 184 153 180 Z;M153 172 C140 176 128 168 106 176 C124 190 140 180 153 180 Z;M153 172 C140 168 128 176 112 172 C126 184 140 184 153 180 Z"/></path>
<path d="M168 196 L180 214" fill="none" stroke="#05050a" stroke-width="5"/>
<line x1="176" y1="206" x2="226" y2="158" stroke="#67E8F9" stroke-width="2.2" filter="url(#glow)"/>
</g>''')
# slash
a('''<g filter="url(#glow2)" fill="none" stroke-linecap="round">
<path d="M70 110 L320 250" stroke="#67E8F9" stroke-width="3" stroke-dasharray="320" stroke-dashoffset="320" opacity="0"><animate attributeName="stroke-dashoffset" values="320;0;0" keyTimes="0;0.06;1" dur="6s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.01;0.08;0.14;1" dur="6s" repeatCount="indefinite"/></path>
</g>
<rect width="1200" height="320" fill="#67E8F9" opacity="0"><animate attributeName="opacity" values="0;0;0.25;0;0" keyTimes="0;0.04;0.06;0.12;1" dur="6s" repeatCount="indefinite"/></rect>''')
# title with glitch
a('<rect x="310" y="92" width="600" height="158" fill="#05050a" opacity="0.55" rx="6"/>')
title = 'JUAN INDIANO'
ff = 'font-family="Orbitron, Consolas, Courier New, monospace"'
fs = ff + ' font-weight="900"'
a(f'<text x="332" y="150" font-size="64" {fs} fill="#D946EF" opacity="0.8"><animate attributeName="x" values="332;336;330;332;332" keyTimes="0;0.02;0.04;0.06;1" dur="6s" repeatCount="indefinite"/>{title}</text>')
a(f'<text x="332" y="150" font-size="64" {fs} fill="#67E8F9" opacity="0.8"><animate attributeName="x" values="332;327;334;332;332" keyTimes="0;0.02;0.04;0.06;1" dur="6s" repeatCount="indefinite"/>{title}</text>')
a(f'<text x="332" y="150" font-size="64" {fs} fill="#ffffff" filter="url(#glow)">{title}</text>')
a(f'<g clip-path="url(#reveal)"><text x="334" y="198" font-size="22" {ff} font-weight="700" fill="#67E8F9" letter-spacing="4" filter="url(#glow)">DATABASE // AI // BACKEND</text></g>')
a(f'<text x="334" y="232" font-size="13" {ff} font-weight="400" fill="#F0ABFC" letter-spacing="3">UnB &#183; ENGENHARIA DE SOFTWARE &#183; ADS @ IESB<animate attributeName="opacity" values="1;0.3;1;1" keyTimes="0;0.5;0.55;1" dur="3s" repeatCount="indefinite"/></text>')
# rain
for _ in range(90):
    x = random.randint(0, W); y = random.randint(-H, 0); l = random.randint(10, 22)
    dur = round(random.uniform(0.6, 1.2), 2)
    a(f'<line x1="{x}" y1="{y}" x2="{x-4}" y2="{y+l}" stroke="#A5F3FC" stroke-width="1" opacity="0.35"><animateTransform attributeName="transform" type="translate" values="0 0;-30 {H+40}" dur="{dur}s" begin="{round(random.uniform(0,1),2)}s" repeatCount="indefinite"/></line>')
# scanlines
a(f'<rect width="{W}" height="{H}" fill="url(#scan)" opacity="0.18"/>')
a('<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000"/></pattern>')
a(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" fill="none" stroke="#A855F7" stroke-width="2" opacity="0.7"/>')
a('</svg>')
open(r'c:\Users\Juan\Desktop\Pessoal\IndianoDev\assets\banner.svg', 'w', encoding='utf-8').write('\n'.join(o))


