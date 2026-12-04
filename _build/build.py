import html, re, pathlib
from pubs import INPREP, REVIEW, Y2026, Y2025, BEFORE, GROUP, METRICS
from content import *

OUT = pathlib.Path(__file__).resolve().parent.parent
NAME = 'MMPL'
FULL = 'Mix-and-Match Processing Lab'
TAG = 'Non-equilibrium materials processing with laser, plasma, and beyond'

def mark(cls=''):
    return f'''<svg class="{cls}" viewBox="0 0 64 64" aria-hidden="true">
<path d="M4 3 L22 3 L30.6 39 L28.6 39 Z" fill="var(--v)" opacity=".92"/>
<path d="M37 38 C37 29 43 21 53 19" fill="none" stroke="var(--v)" stroke-width="2.8" stroke-linecap="round" opacity=".5"/>
<path d="M41 39 C42 32 47 27 57 25.5" fill="none" stroke="var(--v)" stroke-width="2.8" stroke-linecap="round" opacity=".78"/>
<path d="M45 39.5 C47 35.5 51 33 60 32.5" fill="none" stroke="var(--v)" stroke-width="2.8" stroke-linecap="round"/>
<rect x="4" y="42" width="56" height="4.6" rx="1.5" fill="var(--film)"/>
<rect x="4" y="48.5" width="56" height="4" rx="1.5" fill="var(--film)" opacity=".6"/>
<rect x="4" y="54.5" width="56" height="3.4" rx="1.5" fill="var(--film)" opacity=".3"/>
<circle cx="29.6" cy="42" r="4.4" fill="var(--o)"/></svg>'''

LANG = {'news.html': 'ko', 'join.html': 'ko'}
PAGES = [('index.html','Home'),('research.html','Research'),('team.html','Team'),('publications.html','Publications'),('news.html','Life'),('data.html','Data'),('join.html','Join us')]

FAVICON = ('data:image/svg+xml,' + re.sub(r'\s+',' ',mark().replace('var(--v)','%234b22e8').replace('var(--film)','%23121418').replace('var(--o)','%23f2541b').replace('class=""','xmlns="http://www.w3.org/2000/svg"')).replace('"',"'"))

def page(fname, title, body, desc):
    cur = 'data.html' if fname=='dataset.html' else fname
    nav = ''.join(f'<a href="{f}"{" aria-current=\"page\"" if f==cur else ""}>{t}</a>' for f,t in PAGES)
    return f'''<!DOCTYPE html>
<html lang="{LANG.get(fname, "en")}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · {NAME}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Noto+Sans+KR:wght@400;500;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="index.html" aria-label="{NAME} home">{mark()}<span>{NAME} <small>{FULL}</small></span></a>
<nav aria-label="Main">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<div><strong>{NAME} · {FULL}</strong>{TAG}.</div>
<div><strong>Address</strong>Thin Film Materials Research Center, Bldg N1, Room 312<br>Korea Research Institute of Chemical Technology (KRICT)<br>141 Gajeong-ro, Yuseong-gu, Daejeon 34114, Korea</div>
<div><strong>Contact</strong>Sungwoong Park, Ph.D.<br><a href="mailto:swpark@krict.re.kr">swpark@krict.re.kr</a><br>Office +82-42-860-7365</div>
</div></footer>
</body>
</html>
'''

# ---------- shared bits ----------
def fig(src,alt,cap=None,cls='fig-img'):
    c=f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'<figure class="{cls}"><img src="assets/img/{src}" alt="{html.escape(alt)}" loading="lazy">{c}</figure>'

VERBS = [
 ('erase','Erase','Remove a chosen layer, or part of one, without touching what lies beneath — selective laser erasing and thinning of 2D and dielectric films.',
  ['Ultraviolet-enabled selective laser erasing (in preparation)','Layer-selective MoS₂/WS₂ synthesis — ACS Nano 2020']),
 ('write','Write &amp; convert','Turn a precursor or an amorphous film into a crystalline phase exactly where the energy lands — graphene, transition-metal dichalcogenides, carbides.',
  ['Grain-boundary control in Mo₂C — Adv. Funct. Mater. 2025 (front cover)','Laser-induced graphene for triboelectric and energy devices — J. Mater. Chem. A 2020']),
 ('sculpt','Sculpt','Shape films in three dimensions — crumples, domes and vertical networks — to add stretchability, surface area or new acoustic and optical function.',
  ['Hemispherical MoS₂ for self-powered image sensors — Adv. Sci. 2025 (inside cover)','Photothermally crumpled MoS₂ — Small Methods 2022']),
 ('weld','Weld','Join fillers and networks into continuous paths for heat and charge, for packaging materials that survive severe thermal cycling.',
  ['Filler welding for thermal management (ongoing)','Molecular design of carbon fillers — Composites Part B (submitted)']),
 ('seed','Seed','Plant a crystal with light, then grow on it — laser-defined seeds that set the phase and orientation of films deposited later at low temperature.',
  ['Crystallographic inheritance from buried laser seeds (in preparation)']),
]

SHORT={'erase':'Remove a chosen layer and leave the one beneath intact.','write':'Turn a precursor into a crystalline phase where the energy lands.','sculpt':'Shape films into crumples, domes and vertical networks.','weld':'Join fillers into continuous paths for heat and charge.','seed':'Plant a crystal with light, then grow on it at low temperature.'}
def verb_icon(k):
    d = {
     'erase':'<rect x="6" y="36" width="52" height="8" rx="2" fill="var(--film)"/><rect x="6" y="26" width="18" height="8" rx="2" fill="var(--film)" opacity=".5"/><rect x="40" y="26" width="18" height="8" rx="2" fill="var(--film)" opacity=".5"/><path d="M26 4 L38 4 L33 30 L31 30 Z" fill="var(--v)"/>',
     'write':'<rect x="6" y="36" width="52" height="8" rx="2" fill="var(--film)" opacity=".35"/><rect x="20" y="36" width="24" height="8" rx="2" fill="var(--film)"/><path d="M26 4 L38 4 L33 34 L31 34 Z" fill="var(--v)"/>',
     'sculpt':'<path d="M6 44 C14 44 16 24 24 24 C32 24 32 44 40 44 C46 44 48 32 52 32 C56 32 58 44 58 44" fill="none" stroke="var(--film)" stroke-width="5" stroke-linecap="round"/><path d="M20 4 L28 4 L24.8 20 L23.2 20 Z" fill="var(--v)"/>',
     'weld':'<circle cx="18" cy="36" r="9" fill="var(--film)" opacity=".5"/><circle cx="46" cy="36" r="9" fill="var(--film)" opacity=".5"/><rect x="18" y="33" width="28" height="6" rx="3" fill="var(--film)"/><path d="M27 4 L37 4 L33 30 L31 30 Z" fill="var(--v)"/>',
     'seed':'<rect x="6" y="44" width="52" height="6" rx="2" fill="var(--film)" opacity=".35"/><path d="M32 22 L40 36 L24 36 Z" fill="var(--film)"/><path d="M32 30 L44 44 L20 44 Z" fill="var(--film)" opacity=".6"/><circle cx="32" cy="44" r="3.5" fill="var(--o)"/><path d="M28 4 L36 4 L32.8 18 L31.2 18 Z" fill="var(--v)"/>',
    }[k]
    return f'<svg viewBox="0 0 64 54" aria-hidden="true">{d}</svg>'

HERO_SVG = '''<svg viewBox="0 0 640 460" role="img" aria-label="Illustration: a laser beam and a plasma glow acting on one spot of a multilayer film on a wafer">
<defs>
<radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#f2541b" stop-opacity=".9"/><stop offset=".35" stop-color="#f2541b" stop-opacity=".35"/><stop offset="1" stop-color="#f2541b" stop-opacity="0"/></radialGradient>
<radialGradient id="pl" cx="50%" cy="100%" r="80%"><stop offset="0" stop-color="var(--v)" stop-opacity=".35"/><stop offset="1" stop-color="var(--v)" stop-opacity="0"/></radialGradient>
<pattern id="hex" width="24" height="13.86" patternUnits="userSpaceOnUse" patternTransform="matrix(1 0 -0.9 0.5 0 0)"><path d="M0 6.93 L4 0 L12 0 L16 6.93 L12 13.86 L4 13.86 Z" fill="none" stroke="var(--line)" stroke-width="1.2"/></pattern>
</defs>
<g>
<path d="M40 380 L400 380 L600 300 L240 300 Z" fill="var(--film)" opacity=".12"/>
<path d="M40 380 L400 380 L400 404 L40 404 Z" fill="var(--film)" opacity=".55"/>
<path d="M400 380 L600 300 L600 324 L400 404 Z" fill="var(--film)" opacity=".35"/>
<path d="M60 350 L400 350 L590 274 L250 274 Z" fill="var(--panel)"/>
<path d="M60 350 L400 350 L400 362 L60 362 Z" fill="var(--film)" opacity=".75"/>
<path d="M400 350 L590 274 L590 286 L400 362 Z" fill="var(--film)" opacity=".5"/>
<path d="M60 350 L400 350 L590 274 L250 274 Z" fill="url(#hex)"/>
<path d="M60 336 L400 336 L590 260 L250 260 Z" fill="var(--v)" opacity=".10"/>
<path d="M60 336 L400 336 L400 342 L60 342 Z" fill="var(--v)" opacity=".55"/>
<path d="M400 336 L590 260 L590 266 L400 342 Z" fill="var(--v)" opacity=".4"/>
<path d="M70 336 L180 336 L212 312 L102 312 Z" fill="var(--film)" opacity=".12"/>
</g>
<path d="M190 20 L330 20 L292 304 L284 304 Z" fill="var(--v)" opacity=".85"/>
<path d="M226 20 L294 20 L289.5 304 L286.5 304 Z" fill="#fff" opacity=".22"/>
<ellipse cx="470" cy="250" rx="150" ry="120" fill="url(#pl)"/>
<g fill="none" stroke="var(--v)" stroke-linecap="round" stroke-width="5">
<path d="M330 296 C340 236 400 186 500 170" opacity=".35"/>
<path d="M360 296 C372 248 420 212 520 202" opacity=".6"/>
<path d="M392 296 C404 264 444 240 540 234"/>
</g>
<ellipse cx="288" cy="304" rx="70" ry="30" fill="url(#glow)"/>
<ellipse cx="288" cy="304" rx="12" ry="6" fill="#f2541b"/>
<g fill="var(--film)" opacity=".55"><circle cx="120" cy="230" r="4"/><circle cx="150" cy="200" r="3"/><circle cx="96" cy="190" r="3.5"/><circle cx="132" cy="160" r="2.5"/><circle cx="160" cy="250" r="2.5"/></g>
</svg>'''

def bold_group(a):
    a = html.escape(a, quote=False)
    for n in GROUP:
        a = re.sub(r'(?<![\w-])' + re.escape(n) + r'(?=[†*,\s]|$)', f'<b>{n}</b>', a)
    return a

def role(au):
    r = []
    if au.startswith('Sungwoong Park') : r.append('First author')
    elif 'Sungwoong Park†' in au: r.append('Co-first author')
    if 'Sungwoong Park*' in au: r.append('Corresponding author')
    return r

def pub_li(p):
    t, venue, det, au, tags = p
    tg = ''.join(f' <span class="tag hot">{x}</span>' for x in tags) + ''.join(f' <span class="tag role">{x}</span>' for x in role(au))
    det = f' · {html.escape(det)}' if det else ''
    m = next((v for k,v in METRICS.items() if t.startswith(k)), None)
    mt = ''
    if m:
        IF, cat, pct, q = m
        if pct!='—':
            mt = (f'<p class="pm"><span class="if">IF {IF}</span><span class="q {q.lower()}">{q}</span>'
                  f'<span class="jcr">JCR top {pct}% · {html.escape(cat)}</span></p>')
        else:
            mt = (f'<p class="pm">' + (f'<span class="if">IF {IF}</span>' if IF!='—' else '') +
                  f'<span class="jcr">{html.escape(cat)}</span></p>')
    return f'<li><p class="pt">{html.escape(t)}{tg}</p><p class="pv"><i>{html.escape(venue)}</i>{det}</p>{mt}<p class="pa">{bold_group(au)}</p></li>'

# ---------- HOME ----------
home = f'''<style>
.hero{{padding:clamp(36px,5vw,72px) 0 clamp(28px,4vw,56px)}}
.hero .wrap{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:clamp(24px,4vw,56px);align-items:center}}
.hero p.lead{{font-size:18px;color:var(--mute);margin-top:18px;max-width:52ch}}
.hero .cta{{display:flex;flex-wrap:wrap;gap:12px;margin-top:28px}}
.hero .pic svg{{width:100%;height:auto;display:block}}
.kick{{font-weight:600;color:var(--v);margin-bottom:14px;font-size:15px}}
@media(max-width:820px){{.hero .wrap{{grid-template-columns:1fr}}}}
.verbs{{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px;margin-top:28px}}
.verbs a{{display:block;padding:20px 18px;border:1px solid var(--line);border-radius:14px;text-decoration:none;color:var(--ink);background:var(--bg)}}
.verbs a:hover{{border-color:var(--v)}}
.verbs svg{{width:56px;height:48px;display:block;margin-bottom:12px}}
.verbs b{{font:600 18px/1.2 "Space Grotesk",sans-serif;display:block;margin-bottom:6px}}
.verbs span{{font-size:14px;color:var(--mute);line-height:1.5}}
@media(max-width:980px){{.verbs{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media(max-width:520px){{.verbs{{grid-template-columns:1fr}}}}
.sec-h{{display:flex;justify-content:space-between;align-items:end;gap:16px;flex-wrap:wrap}}
.feat{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;margin-top:28px}}
.feat article{{border-top:3px solid var(--ink);padding-top:16px}}
.feat .j{{font-size:14px;color:var(--mute);margin:8px 0 10px}}
.feat p{{font-size:15px}}
.newsl{{list-style:none;padding:0;margin:24px 0 0;display:grid;gap:0}}
.newsl li{{display:grid;grid-template-columns:110px minmax(0,1fr);gap:16px;padding:14px 0;border-bottom:1px solid var(--line)}}
.newsl time{{color:var(--mute);font-size:14px;white-space:nowrap}}
.wide{{margin:32px 0 0}}.wide img{{width:100%;height:auto;display:block;border-radius:14px;border:1px solid var(--line)}}.wide figcaption,.fig-img figcaption{{font-size:14px;color:var(--mute);margin-top:10px}}
.feat .cv{{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:10px;margin-bottom:14px;display:block;background:var(--panel)}}
.mine{{list-style:none;padding:0;margin:32px 0 0;border-top:1px solid var(--line)}}
.mine li{{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr) auto;gap:6px 20px;padding:14px 0;border-bottom:1px solid var(--line);align-items:baseline}}
.mine .t{{font-weight:600}}.mine .v{{font-size:14.5px;color:var(--mute)}}.mine .r{{font-size:12.5px;font-weight:600;color:var(--v);white-space:nowrap}}
@media(max-width:760px){{.mine li{{grid-template-columns:1fr}}}}
.pib{{display:grid;grid-template-columns:minmax(0,380px) minmax(0,1fr);gap:clamp(28px,4vw,64px);align-items:center}}
.pib img{{width:100%;aspect-ratio:1;object-fit:cover;border-radius:20px;display:block}}
.pib h2{{font-size:clamp(30px,3.6vw,42px)}}.pin{{margin:16px 0 0;padding-left:18px;color:var(--mute)}}.pin li{{margin:4px 0}}
@media(max-width:820px){{.pib{{grid-template-columns:1fr}}.pib img{{max-width:380px}}}}
.joinband{{background:var(--ink);color:var(--bg)}}
.joinband .wrap{{display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap}}
.joinband p{{color:color-mix(in srgb,var(--bg) 75%,transparent);margin-top:10px;max-width:56ch}}
.joinband .btn{{background:var(--bg);color:var(--ink)}}
</style>
<section class="hero"><div class="wrap">
<div>
<p class="kick">{FULL} · KRICT</p>
<h1>We make thin&#8209;film materials far from equilibrium.</h1>
<p class="lead">Laser and plasma deliver energy in short, local bursts; ALD, CVD and coating build the layers they act on. We mix and match these processes to erase, write, sculpt, weld and seed materials at low temperature — and carry them to wafer-scale devices.</p>
<div class="cta"><a class="btn" href="research.html">Our research</a><a class="btn ghost" href="join.html">Join us</a></div>
</div>
<div class="pic">{HERO_SVG}</div>
</div></section>

<section class="band panel"><div class="wrap">
<div class="sec-h"><h2>Five operations, one platform</h2><a href="research.html">How we combine them →</a></div>
<div class="verbs">{''.join(f'<a href="research.html#{k}">{verb_icon(k)}<b>{n}</b><span>{SHORT[k]}</span></a>' for k,n,d,_ in VERBS)}</div>
{fig('research/process-mix-match.png','Process Mix and Match: erasing, writing/converting, structuring and seeding joined in one processing platform','Process Mix &amp; Match — discrete processing steps joined into one platform.','wide')}
</div></section>

<section class="band"><div class="wrap">
<div class="sec-h"><h2>Research highlights</h2><a href="publications.html">All publications →</a></div>
<div class="feat">
<article><span class="tag hot">Inside cover</span> <span class="tag">Corresponding author</span><h3 style="margin-top:12px">Laser-induced photothermal conversion to hemispherical MoS₂</h3><p class="j"><i>Advanced Science</i> 12, e13887 (2025) · the lab’s first paper</p><p>Domes of MoS₂ written by light make a non-contact, self-powered image sensor.</p></article>
<article><span class="tag">First author</span><h3 style="margin-top:12px">Photothermally crumpled MoS₂ as an omnidirectionally stretchable platform</h3><p class="j"><i>Small Methods</i> 6, 2200116 (2022)</p><p>Laser heating crumples a MoS₂ film into a platform that stretches in every direction.</p></article>
<article><span class="tag">First author</span><h3 style="margin-top:12px">Layer-selective synthesis of MoS₂ and WS₂ in ambient air</h3><p class="j"><i>ACS Nano</i> 14, 8485 (2020)</p><p>Laser synthesis of TMD layers where they are needed, for customized electronics.</p></article>
</div>
</div></section>

<section class="band panel"><div class="wrap">
<div class="sec-h"><h2>Life</h2><a href="news.html">연구실 소식 전체 보기 →</a></div>
<ul class="newsl">
<li><time>2026.09</time><span>K-GRC 국제협력사업 수행 in Saint Louis — 배상훈 교수님 (WashU)</span></li>
<li><time>2026.04</time><span>백승원 학생 합류 (UNIST 석사과정)</span></li>
<li><time>2025.12</time><span>연구실 첫 논문 — C.-J. Kim et al., <i>Adv. Sci.</i>, Inside Front Cover 선정</span></li>
</ul>
</div></section>

<section class="band joinband"><div class="wrap">
<div><h2>Reach wide. Build a strong core.</h2><p>Students and researchers in chemistry, materials science and chemical engineering are welcome to talk with us about M.S., Ph.D., internship and postdoctoral positions.</p></div>
<a class="btn" href="join.html">How to apply</a>
</div></section>'''

# ---------- RESEARCH ----------
OPFIG={
 'erase':fig('research/mapping.png','Photo-mapping response of a laser-patterned SnSe sensor array','Laser-erased SnSe arrays read out as a strain photo-map.'),
 'write':fig('research/mos2-tem.png','Cross-sectional TEM of few-layer MoS2 written on SiO2 by laser thermolysis','Few-layer MoS₂ written on SiO₂ by laser thermolysis (TEM).'),
 'sculpt':fig('research/wrinkled.png','Laser-crumpled MoS2 film on a flexible substrate','Photothermally crumpled MoS₂ — stretchable in every direction.'),
 'weld':fig('research/composites-1.png','Rendering of welded filler networks carrying heat out of a chip package','Welded filler networks route heat out of the package.'),
}
research = f'''<style>
.hub{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:clamp(24px,4vw,56px);align-items:center;padding:36px 0;border-top:1px solid var(--line)}}
.hub:nth-child(even) .hf{{order:-1}}
.hub .n{{font-weight:600;color:var(--v);font-size:15px;margin-bottom:8px}}
.hub h3{{font-size:clamp(24px,2.6vw,30px);margin-bottom:6px}}
.hub .sub{{color:var(--mute);font-size:17px;margin-bottom:14px}}
.hub ul{{margin:16px 0 0;padding-left:18px;font-size:15px;color:var(--mute)}}.hub li{{margin-bottom:4px}}
.hub .hf img{{width:100%;aspect-ratio:16/10;object-fit:cover;border-radius:14px;display:block;background:#000;border:1px solid var(--line)}}
@media(max-width:820px){{.hub{{grid-template-columns:1fr}}.hub:nth-child(even) .hf{{order:0}}}}
.ints{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:24px}}
.ints div{{background:var(--bg);border:1px solid var(--line);border-radius:14px;padding:18px 20px;font-weight:500}}
.ints b{{display:block;font:700 28px/1 "Space Grotesk",sans-serif;color:var(--v);margin-bottom:10px}}
@media(max-width:820px){{.ints{{grid-template-columns:1fr}}}}
.op{{display:grid;grid-template-columns:120px minmax(0,1fr) minmax(0,.9fr);gap:28px;padding:28px 0;border-top:1px solid var(--line);align-items:start}}
.op svg{{width:96px;height:81px}}
.op h3{{font-size:24px;margin-bottom:10px}}
.op ul{{margin:0;padding-left:18px;font-size:15px;color:var(--mute)}}.op li{{margin-bottom:6px}}
.op .k{{font-size:13px;font-weight:600;color:var(--mute);margin-bottom:6px}}
@media(max-width:820px){{.op{{grid-template-columns:1fr;gap:14px}}}}
.tools{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:24px}}
.tools div{{padding:22px;border-radius:14px;background:var(--panel)}}
.tools h3{{margin-bottom:8px}}.tools p{{font-size:15px;color:var(--mute)}}
@media(max-width:820px){{.tools{{grid-template-columns:1fr}}}}
.fac{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-top:24px}}
.fac div{{border:1px solid var(--line);border-radius:14px;padding:20px;background:var(--bg)}}
.fac h3{{font-size:18px;margin-bottom:10px}}.fac ul{{margin:0;padding-left:18px;font-size:14.5px;color:var(--mute)}}.fac li{{margin-bottom:6px}}
@media(max-width:980px){{.fac{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}@media(max-width:560px){{.fac{{grid-template-columns:1fr}}}}
.pj{{width:100%;border-collapse:collapse;margin-top:24px;font-size:15px}}
.pj th{{text-align:left;font-size:13px;color:var(--mute);font-weight:600;padding:10px 12px;border-bottom:2px solid var(--ink)}}
.pj td{{padding:14px 12px;border-bottom:1px solid var(--line);vertical-align:top}}
.pj td:first-child{{font-weight:700;white-space:nowrap}}.pj td:last-child{{white-space:nowrap;color:var(--mute)}}
.pj .pg{{display:block;font-size:13px;color:var(--mute);margin-top:2px}}
.wide{{margin:28px 0 0}}.wide img{{width:100%;height:auto;display:block;border-radius:14px;border:1px solid var(--line)}}figcaption{{font-size:14px;color:var(--mute);margin-top:10px}}
.op figure{{margin:14px 0 0}}.op figure img{{width:100%;max-width:420px;border-radius:10px;display:block}}
</style>
<section class="ph"><div class="wrap">
<h1>Research</h1>
<p>{TAGLINE}. {PLATFORM} Most of the materials we make cannot be reached by slow heating in a furnace, so we deliver energy in short, local bursts — with lasers and plasma — and build the layers they act on at low temperature with ALD, CVD and coating.</p>
<div class="ints">{''.join(f'<div><b>0{i+1}</b>{x}</div>' for i,x in enumerate(INTERESTS))}</div>
{fig('research/process-mix-match.png','Process Mix and Match: erasing, writing/converting, structuring and seeding joined in one processing platform','Process Mix &amp; Match — replacing discrete processing steps with one unified processing platform.','wide')}
</div></section>

<section class="band" id="hubs"><div class="wrap">
<h2>Three research hubs</h2>
<p class="mute" style="margin-top:10px;max-width:70ch">The applications branch out, but each hub stands on one material foundation — and the same processes move between them.</p>
<div>{''.join(f'<article class="hub" id="{k}"><div><p class="n">Hub {i+1}</p><h3>{t}</h3><p class="sub">{st}</p><p>{d}</p><ul>{"".join(f"<li>{x}</li>" for x in ex)}</ul></div><figure class="hf" style="margin:0"><img src="assets/img/{im}" alt="{alt}" loading="lazy"></figure></article>' for i,(k,t,st,d,ex,im,alt) in enumerate(HUBS))}</div>
</div></section>

<section class="band panel"><div class="wrap">
<h2>Five operations</h2>
<p class="mute" style="margin-top:10px;max-width:70ch">The verbs we use to plan a process. Each hub picks the ones it needs.</p>
{''.join(f'<div class="op" id="{k}">{verb_icon(k)}<div><h3>{n}</h3><p>{d}</p></div><div><p class="k">Representative work</p><ul>{"".join(f"<li>{x}</li>" for x in ex)}</ul>{OPFIG.get(k,"")}</div></div>' for k,n,d,ex in VERBS)}
</div></section>

<section class="band"><div class="wrap">
<h2>Our toolbox</h2>
<div class="tools">
<div><h3>Laser</h3><p>Photothermal and pyrolytic reactions, tuned by wavelength (depth and resolution), pulse duration (reaction time), repetition rate (heat accumulation) and beam shape (Gaussian or flat-top).</p></div>
<div><h3>Plasma</h3><p>Reactive species that treat, etch and densify films at low substrate temperature — for interface and density control.</p></div>
<div><h3>Low-temperature deposition</h3><p>ALD, CVD, sputtering and solution coating (dip, bar, spin, slot-die) to build the films, precursors and composite layers for the energy step.</p></div>
</div>
{fig('research/laser-schematic.png','Laser irradiation of a thin film: beam parameters, environment, precursor films and material properties','What we tune: the beam, the environment, the film and its optical properties.','wide')}
</div></section>

<section class="band panel" id="facilities"><div class="wrap">
<h2>Facilities</h2>
<p class="mute" style="margin-top:10px;max-width:70ch">Shared infrastructure of the KRICT Thin Film Materials Research Center and its Coating-based Solution Center for scale-up.</p>
<div class="fac">{''.join(f'<div><h3>{h}</h3><ul>{"".join(f"<li>{x}</li>" for x in L)}</ul></div>' for h,L in FACILITIES)}</div>
</div></section>

<section class="band" id="projects"><div class="wrap">
<h2>Ongoing projects</h2>
<p class="mute" style="margin-top:10px">{len(PROJECTS)} projects as of December 2026.</p>
<div class="scroll"><table class="pj stack"><thead><tr><th>Sponsor</th><th>Project</th><th>Period</th></tr></thead><tbody>
{''.join(f'<tr><td>{s}</td><td>{t}<span class="pg">{g}</span></td><td>{p}</td></tr>' for s,g,t,p in PROJECTS)}
</tbody></table></div>
<p class="mute" style="margin-top:14px;font-size:14px">MSIT: Ministry of Science and ICT · MOTIE: Ministry of Trade, Industry and Energy · NRF: National Research Foundation of Korea · KRICT: institutional programs.</p>
</div></section>'''


# ---------- TEAM ----------
MEMBERS = [
 ('Chan-Jin Kim','Integrated M.S./Ph.D. student','Structure engineering and machine learning','Dept. of Chemistry, Seoul National University · co-advisor Prof. Byung Hee Hong','bnbbbb1902@snu.ac.kr'),
 ('Chaeyeong Ryu','Postdoctoral researcher','Filler materials','Ph.D., UNIST · co-advisor Dr. Ki-Seok An','co05549@krict.re.kr'),
 ('Chaehyeon Park','Post-master’s researcher','Filler welding and thermal management','M.S., Chonnam National University · previously KIMS','ch19@krict.re.kr'),
 ('Seunghoon Lee','M.S. student','Laser etching and sensors','Dept. of MSE, Korea University · co-advisor Prof. Yun Chan Kang','shlee@krict.re.kr'),
 ('Seongyeon Oh','M.S. student','Micro- and nanostructures','Dept. of MSE, Korea University · co-advisor Prof. Yun Chan Kang','syeon43@krict.re.kr'),
 ('Seong Won Baek','M.S. student','ALD and film densification','Dept. of MSE, UNIST · advisor Prof. Soo Hyun Kim, co-advisor Dr. Ki-Seok An','rlend0308@unist.ac.kr'),
]
PHOTO={'Chan-Jin Kim':'chan-jin-kim.jpg','Seunghoon Lee':'seunghoon-lee.jpg','Seongyeon Oh':'seongyeon-oh.jpg','Chaehyeon Park':'chaehyeon-park.jpg','Seong Won Baek':'seong-won-baek.jpg'}
def initials(n): return ''.join(w[0] for w in n.replace('-',' ').split()[:2])
team = f'''<style>
.pi{{display:grid;grid-template-columns:minmax(0,420px) minmax(0,1fr);gap:clamp(28px,4vw,56px);align-items:start}}
.pip{{width:100%;aspect-ratio:1;object-fit:cover;border-radius:20px;display:block;background:var(--panel)}}
.ri{{margin-top:24px;padding:20px 22px;background:var(--panel);border-radius:14px}}.ri h3{{font-size:16px;margin-bottom:8px}}.ri ol{{margin:0;padding-left:20px}}.ri li{{margin:4px 0}}
.cvg{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(28px,4vw,56px);margin-top:56px;padding-top:40px;border-top:1px solid var(--line)}}
.cvg h3{{font-size:20px;margin-bottom:6px}}
.tlx{{list-style:none;padding:0;margin:0}}.tlx li{{display:grid;grid-template-columns:150px minmax(0,1fr);gap:14px;padding:12px 0;border-bottom:1px solid var(--line);font-size:15px}}
.tlx time{{color:var(--mute);font-size:14px;white-space:nowrap}}.tlx span{{display:block;color:var(--mute);font-size:14px;margin-top:2px}}.tlx .tag{{display:inline-block;margin:0 0 0 6px;font-size:11.5px}}
@media(max-width:860px){{.pi,.cvg{{grid-template-columns:1fr}}.pip{{max-width:420px}}}}
@media(max-width:520px){{.tlx li{{grid-template-columns:1fr;gap:2px}}}}
.av{{aspect-ratio:1;border-radius:18px;background:var(--panel);display:grid;place-items:center;font:700 40px "Space Grotesk",sans-serif;color:var(--v);border:1px solid var(--line)}}
.pi h2{{margin-bottom:6px}}
.pi blockquote{{margin:18px 0 0;font:500 19px/1.4 "Space Grotesk",sans-serif;border:0;padding:0}}
.cv h3{{font-size:15px;color:var(--mute);margin:0 0 8px;font-family:Inter,sans-serif;font-weight:600}}
.cv ul{{list-style:none;padding:0;margin:0 0 20px}}
.cv li{{padding:7px 0;border-bottom:1px solid var(--line);font-size:15px}}
@media(max-width:860px){{.pi{{grid-template-columns:120px minmax(0,1fr)}}.pi .cv{{grid-column:1/-1}}}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:18px;margin-top:28px}}
.m{{border:1px solid var(--line);border-radius:16px;padding:20px;background:var(--bg)}}
.m img.av{{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;object-position:top;border-radius:12px;margin-bottom:14px;display:block}}
img.av{{width:100%;height:auto;object-fit:cover;display:block}}
.m .av{{width:64px;font-size:22px;border-radius:12px;margin-bottom:14px}}
.m h3{{margin-bottom:2px}}
.m .r{{color:var(--v);font-weight:600;font-size:14px}}
.m .t{{margin:10px 0 6px;font-weight:500}}
.m .a{{font-size:14px;color:var(--mute)}}
.m a{{font-size:14px;overflow-wrap:anywhere}}
</style>
<section class="ph"><div class="wrap"><h1>Team</h1><p>A focused team with a strong core — researchers at KRICT and students co-advised with Seoul National University, Korea University and UNIST.</p></div></section>
<section class="band"><div class="wrap">
<div class="pi">
<img class="pip" src="assets/img/team/sungwoong-park-portrait.jpg" alt="Portrait of Sungwoong Park">
<div>
<p class="kick" style="font-weight:600;color:var(--v);margin-bottom:10px">Principal Investigator</p>
<h2 style="font-size:clamp(32px,4vw,44px)">Sungwoong Park, Ph.D.</h2>
<p class="mute" style="margin-top:8px;font-size:17px">Senior Researcher, Thin Film Materials Research Center<br>Korea Research Institute of Chemical Technology (KRICT)</p>
<blockquote>“The wider you reach, the stronger your core must be.”</blockquote>
<p style="margin-top:18px;max-width:62ch">Sungwoong Park works on how heat and matter diffuse through thin films and composites — and how to steer that diffusion with lasers, plasma and low-temperature deposition. He trained in polymer engineering at Chonnam National University and in physical chemistry at Seoul National University with Prof. Byung Hee Hong, then took laser and thermal processing into mass production as a DRAM process engineer at Samsung Electronics. After postdoctoral research on remote epitaxy and van der Waals stacking at Sungkyunkwan University and semiconductor-materials research at POSCO-RIST, he joined KRICT in 2024 and founded MMPL to build a process platform for low-dimensional composite materials.</p>
<p style="margin-top:16px"><a href="mailto:swpark@krict.re.kr">swpark@krict.re.kr</a> · Office +82-42-860-7365</p>
<div class="ri"><h3>Research interests</h3><ol>{''.join(f'<li>{x}</li>' for x in INTERESTS)}</ol></div>
</div>
</div>
</div></section>
<section class="band panel"><div class="wrap">
<h2>Members</h2>
<div class="grid">{''.join(f'<article class="m">{PHOTO.get(n) and f"<img class=\"av\" src=\"assets/img/team/{PHOTO[n]}\" alt=\"Photo of {n}\" loading=\"lazy\">" or f"<div class=\"av\" aria-hidden=\"true\">{initials(n)}</div>"}<h3>{n}</h3><p class="r">{r}</p><p class="t">{t}</p><p class="a">{a}</p><a href="mailto:{e}">{e}</a></article>' for n,r,t,a,e in MEMBERS)}
<article class="m" style="border-style:dashed;display:flex;flex-direction:column;justify-content:center"><h3>You?</h3><p class="a" style="margin:8px 0 12px">We are looking for graduate students, interns and postdocs.</p><a href="join.html">How to join →</a></article>
</div>
</div></section>
<section class="band"><div class="wrap">
<h2>Alumni</h2>
<div class="grid"><article class="m"><h3>Yong-Jun Cho</h3><p class="r">Research intern</p><p class="a">B.S., Jeonbuk National University → Engineer, Hyundai Motor Company</p></article></div>
</div></section>'''

# ---------- PUBLICATIONS ----------
KEY = [p for p in Y2026+Y2025+BEFORE if role(p[3])]
def metric(p):
    return next((v for k,v in METRICS.items() if p[0].startswith(k)), None)
def ifv(p):
    m=metric(p)
    try: return float(m[0])
    except: return -1.0
def pctv(p):
    m=metric(p)
    try: return float(m[2])
    except: return 999.0
PUBLISHED = Y2026+Y2025+BEFORE
def tier(p):
    x=pctv(p)
    return 't5' if x<=5 else 't10' if x<=10 else 'q1' if x<=25 else 'q2' if x<=50 else 'oth'
TIERS=[(k,t,n,sorted([p for p in PUBLISHED if tier(p)==k],key=lambda p:-ifv(p))) for k,t,n in [
 ('t5','JCR top 5%','Journal in the top 5% of its best Web of Science category.'),
 ('t10','JCR top 10%','Top 5–10% of the category.'),
 ('q1','Q1','Top 10–25% of the category.'),
 ('q2','Q2','Top 25–50% of the category.'),
 ('oth','Other venues','ESCI, KCI and SCIE journals without a listed rank.')]]
TIERS += [('t-review','Under review','Not yet ranked.',REVIEW),('t-prep','In preparation','Not yet ranked.',INPREP)]
NQ1=sum(1 for p in PUBLISHED if pctv(p)<=25); NT10=sum(1 for p in PUBLISHED if pctv(p)<=10)
NFC=sum(1 for p in PUBLISHED if role(p[3])); TOPIF=max(ifv(p) for p in PUBLISHED)
AVGIF=sum(ifv(p) for p in PUBLISHED if ifv(p)>0)/sum(1 for p in PUBLISHED if ifv(p)>0)
groups = [('prep','In preparation',INPREP),('review','Under review',REVIEW),('y2026','2026',Y2026),('y2025','2025',Y2025),('before','Before KRICT (2017–2024)',BEFORE)]
pubs = f'''<style>
.jump{{display:flex;gap:8px;flex-wrap:wrap;margin-top:22px}}
.jump a{{padding:8px 14px;border-radius:99px;border:1px solid var(--line);text-decoration:none;color:var(--ink);font-size:14px;font-weight:500;min-height:40px;display:inline-flex;align-items:center}}
.jump a:hover{{border-color:var(--v);color:var(--v)}}
.find{{margin-top:18px;max-width:420px}}
.find input{{width:100%;font:16px Inter,sans-serif;padding:12px 14px;border-radius:10px;border:1.5px solid var(--line);background:var(--bg);color:var(--ink);min-height:46px}}
.find input:focus{{border-color:var(--v);outline:none}}
.pg h2{{padding-top:40px;margin-bottom:6px;display:flex;align-items:baseline;gap:10px}}
.pg h2 small{{font:500 15px Inter,sans-serif;color:var(--mute)}}
ol.pl{{list-style:none;margin:0;padding:0}}
ol.pl li{{padding:18px 0;border-bottom:1px solid var(--line)}}
.pt{{font-weight:600;font-size:17px;line-height:1.4}}
.pv{{font-size:15px;color:var(--ink);margin-top:4px}}
.pa{{font-size:14px;color:var(--mute);margin-top:4px}}
.pm{{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px;font-size:12.5px;font-weight:600}}
.pm span{{padding:2px 9px;border-radius:99px;white-space:nowrap}}
.pm .if{{background:var(--ink);color:var(--bg)}}
.pm .q{{background:var(--v);color:#fff}}.pm .q2{{background:var(--mute)}}
.pm .jcr{{border:1px solid var(--line);color:var(--mute);font-weight:500}}
.stats{{display:flex;flex-wrap:wrap;gap:28px;margin-top:22px}}
.stats b{{display:block;font:700 30px/1 "Space Grotesk",sans-serif}}.stats span{{font-size:14px;color:var(--mute)}}
.pa b{{color:var(--ink);font-weight:600}}
.tag.role{{background:color-mix(in srgb,var(--v) 12%,var(--bg));color:var(--v);border-color:color-mix(in srgb,var(--v) 30%,var(--bg))}}
.pg.key{{background:var(--panel);border-radius:18px;padding:4px clamp(16px,3vw,32px) 12px;margin-top:32px}}.pg.key h2{{padding-top:28px}}
.pg.key ol.pl li:last-child{{border-bottom:0}}
.empty{{padding:24px 0;color:var(--mute);display:none}}
.view{{display:inline-flex;border:1.5px solid var(--line);border-radius:12px;overflow:hidden;margin-top:28px}}
.view button{{border:0;background:none;padding:0 20px;min-height:44px;font:600 15px Inter,sans-serif;color:var(--ink);cursor:pointer}}
.view button[aria-selected=true]{{background:var(--ink);color:var(--bg)}}
.tn{{font-size:14px;color:var(--mute);margin:0 0 4px}}
</style>
<section class="ph"><div class="wrap"><h1>Publications</h1>
<p>Group members in bold · † equal contribution · * corresponding author. IF and JCR category rank are those of the journal in the year of publication (Clarivate Journal Citation Reports); sorted by JCR rank, then by IF.</p>
<div class="stats"><div><b>{len(PUBLISHED)}</b><span>published papers</span></div><div><b>{NQ1}</b><span>in JCR Q1</span></div><div><b>{NT10}</b><span>in JCR top 10%</span></div><div><b>{NFC}</b><span>as first or corresponding author</span></div><div><b>{TOPIF:g}</b><span>highest IF</span></div><div><b>{AVGIF:.1f}</b><span>mean IF</span></div></div>

<nav class="jump" aria-label="Jump to rank">{''.join(f'<a href="#{i}">{t}</a>' for i,t,n,L in TIERS if L)}</nav>
<div class="find"><label for="q" class="mute" style="font-size:14px">Search titles, journals or authors</label><input id="q" type="search" placeholder="e.g. MoS₂, Nano Energy, Hong" autocomplete="off"></div>
</div></section>
<section style="padding-bottom:64px"><div class="wrap">
<div class="view" role="tablist" aria-label="정렬"><button type="button" role="tab" id="vb-jcr" aria-selected="true" data-v="jcr">JCR rank</button><button type="button" role="tab" id="vb-year" aria-selected="false" data-v="year">Year</button></div>
<div id="v-jcr">{''.join(f'<div class="pg" id="{i}"><h2>{t} <small>{len(L)}</small></h2><p class="tn">{n}</p><ol class="pl">{"".join(pub_li(p) for p in L)}</ol></div>' for i,t,n,L in TIERS if L)}</div>
<div id="v-year" hidden>{''.join(f'<div class="pg" id="{i}"><h2>{t} <small>{len(L)}</small></h2><ol class="pl">{"".join(pub_li(p) for p in L)}</ol></div>' for i,t,L in groups)}</div>
<p class="empty" id="none">No papers match that search.</p>
</div></section>
<script>{{
const q=document.getElementById('q'),none=document.getElementById('none');
const items=[...document.querySelectorAll('ol.pl li')];
q.addEventListener('input',()=>{{const v=q.value.trim().toLowerCase();let n=0;
for(const li of items){{const hit=!v||li.textContent.toLowerCase().includes(v);li.hidden=!hit;if(hit)n++}}
for(const g of document.querySelectorAll('.pg')){{g.hidden=![...g.querySelectorAll('li')].some(l=>!l.hidden)}}
none.style.display=n?'none':'block'}});
for(const b of document.querySelectorAll('.view button'))b.addEventListener('click',()=>{{for(const x of document.querySelectorAll('.view button'))x.setAttribute('aria-selected',x===b);document.getElementById('v-jcr').hidden=b.dataset.v!=='jcr';document.getElementById('v-year').hidden=b.dataset.v!=='year'}});
}}</script>'''

# ---------- NEWS ----------
# Each year: newest first, in the order of the old site's LIFE / 2026 pages.
# (date or '', tag, text, [photos])
YEARS = [
 ('2026', [
  ('2026.04','합류','백승원 학생이 연구실에 합류했습니다. (UNIST 석사과정, ALD·박막 치밀화)',[]),
  ('2026.03','합류','박채현 연구원이 연구실에 합류했습니다. (석사후연구원, 필러 웰딩·방열)',[]),
  ('2026.02','합류','오성연 학생이 연구실에 합류했습니다. (고려대 석사과정, 마이크로·나노 구조)',[]),
  ('','초청 강연','KIST 전북분원 초청세미나 — 레이저 공정을 활용한 복합소재 구조제어 기술 발표',['kist-jeonbuk.jpg']),
  ('','초청 강연','경기대학교 초청세미나 — 학부생 대상 저온 박막 공정 기술 발표',['kyonggi-lecture.jpg']),
  ('','초청 세미나','2차원 소재 분야 전문가 초청 세미나 — 문지윤 교수님 (동국대)',['seminar-2d.jpg']),
  ('','학회','NST–NIMS Joint Workshop in Tsukuba',['nims-talk.jpg','nims-1.jpg','nims-2.jpg']),
  ('','연구실 생활','그룹 식사 — 승훈, 성연, 준호',['group-meal.jpg']),
  ('','공동연구','RIST 본원 방문 — 송한덕 수석님 (RIST)',['rist-visit.jpg']),
  ('','공동연구','포항 그래핀스퀘어 공장 방문 및 공동연구 협의 — 홍병희 교수님 (서울대) & 채현',['graphene-square.jpg']),
  ('2026.09','국제협력','K-GRC 국제협력사업 수행 in Saint Louis — 배상훈 교수님 (Washington University in St. Louis), 임순민·강세원 박사님',['washu-meeting.jpg','washu-dinner.jpg','washu-gate.jpg']),
  ('','초청 세미나','방열 분석 분야 전문가 초청 세미나 — 김남렬 박사님 (KIST)',['seminar-thermal.jpg']),
  ('','공동연구','공동연구 협의 이후 뒤풀이 — 이승기 교수님·남태원 교수님 (부산대), 배수강 박사님 (KIST)',['meetup-pnu.jpg']),
  ('','연구실 생활','스승의 날 — 승훈, 채현, 성연, 감사합니다!',['teachers-day.jpg']),
  ('','공동연구','공동연구 협의 이후 뒤풀이 — 박상기 박사님 (KIST), 조유장 박사님 (KAIST)',['mrs-hawaii.jpg']),
  ('','학회','MRS Spring Meeting 2026 in Hawaii 참석',['meetup-kist.jpg']),
  ('','연구실 생활','봄 캠핑 — 승훈, 채현, 성연',['camping.jpg','gathering.jpg']),
 ]),
 ('2025', [
  ('2025.12.23','연구실 생활','연말 Home Coming Day',['homecoming-2025.jpg']),
  ('2025.12','논문','연구실 첫 연구 논문 게재 — C.-J. Kim et al., <i>Adv. Sci.</i> 12, 47, e13887. Inside Front Cover 선정! 찬진 학생 첫 논문 축하합니다.',['inside-cover.png']),
  ('','연구실 생활','오피스 셋업 — N1동 312호',['office.jpg']),
  ('','연구실 생활','홈페이지 런칭',[]),
  ('2025.03','합류','이승훈 학생이 연구실에 합류했습니다. (고려대 석사과정, 레이저 식각·센서)',[]),
  ('2025.03','논문','김찬진 학생 리뷰 논문 게재 — <i>Applied Science and Convergence Technology</i>',[]),
 ]),
 ('2024', [
  ('2024.07','합류','김찬진 학생이 연구실에 합류했습니다. (서울대 화학부 석·박사 통합과정)',[]),
 ]),
]

def news_item(d,k,t,ims):
    date = f'<time>{d}</time>' if d else ''
    if ims:
        alt = html.escape(re.sub('<[^>]+>','',t))
        pics = ''.join(f'<img src="assets/img/news/{i}" alt="{alt}" loading="lazy">' for i in ims)
        return f'<article class="pc"><div class="ph{len(ims)}">{pics}</div><div class="tx"><span class="tag">{k}</span>{date}<p>{t}</p></div></article>'
    return f'<article class="nt"><div class="tx"><span class="tag">{k}</span>{date}<p>{t}</p></div></article>'

news = f"""<style>
.yr{{padding:clamp(28px,4vw,48px) 0;border-top:1px solid var(--line)}}
.yr:first-of-type{{border-top:0}}
.yr h2{{font-size:clamp(34px,4vw,48px);margin-bottom:22px}}
.ev{{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:20px;align-items:start}}
.ev article{{background:var(--bg);border-radius:16px;overflow:hidden;border:1px solid var(--line)}}
.ev .pc>div:first-child{{display:grid;gap:2px;aspect-ratio:4/3}}
.ev .ph2{{grid-template-columns:1fr 1fr}}.ev .ph3{{grid-template-columns:2fr 1fr;grid-template-rows:1fr 1fr}}.ev .ph3 img:first-child{{grid-row:1/3}}
.ev img{{width:100%;height:100%;object-fit:cover;display:block;min-height:0}}
.ev .ph1 img[src$=".png"]{{object-fit:contain;background:var(--panel)}}
.ev .tx{{padding:14px 16px 16px}}
.ev time{{font-size:13px;color:var(--mute);margin-left:8px}}
.ev p{{margin-top:8px;font-size:15px}}
.ev .nt{{background:var(--panel);display:flex;align-items:flex-start}}
</style>
<section class="ph"><div class="wrap"><h1>Life</h1><p>연구실 소식 — 사람, 논문, 강연, 그리고 가끔의 캠핑. 최신 소식이 위에 있습니다.</p>
<nav class="jump" aria-label="연도 바로가기" style="display:flex;gap:8px;margin-top:18px;flex-wrap:wrap">{''.join(f'<a class="btn ghost" href="#y{y}" style="min-height:40px">{y}</a>' for y,_ in YEARS)}</nav></div></section>
<div class="wrap">{''.join(f'<section class="yr" id="y{y}"><h2>{y}</h2><div class="ev">{"".join(news_item(*it) for it in items)}</div></section>' for y,items in YEARS)}</div>
"""

# ---------- JOIN ----------
join = f'''<style>
.jg{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;margin-top:8px}}
.jg section{{border:1px solid var(--line);border-radius:16px;padding:24px}}
.jg h2{{font-size:22px;margin-bottom:12px}}
.jg ul{{margin:0;padding-left:18px}}
.jg li{{margin-bottom:8px}}
@media(max-width:760px){{.jg{{grid-template-columns:1fr}}}}
.contact{{background:var(--panel);border-radius:18px;padding:clamp(22px,4vw,40px);display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:28px;margin-top:28px}}
@media(max-width:760px){{.contact{{grid-template-columns:1fr}}}}
</style>
<section class="ph"><div class="wrap"><h1>Join us</h1><p>손으로 직접 만들고, 물리와 화학으로 이해하는 연구를 좋아하는 분을 기다립니다. 모집 인원은 연구과제와 시기에 따라 달라지니 지원 전에 먼저 이메일로 연락 주세요. 모든 지원은 상담에서 시작합니다.</p></div></section>
<section class="band"><div class="wrap">
<div class="jg">
<section><h2>모집 과정</h2><ul><li>석사과정 / 박사과정 / 석·박사 통합과정</li><li>인턴 / 석사후연구원 / 박사후연구원</li></ul><p class="mute" style="margin-top:10px;font-size:15px">모집 인원은 연구과제 및 시기에 따라 수시로 변동됩니다.</p></section>
<section><h2>지원 자격</h2><ul><li>이학계열(화학 등) 학사 이상 학위 소지자 또는 취득 예정자</li><li>공학계열(신소재공학, 화학공학 등) 학사 이상 학위 소지자 또는 취득 예정자</li></ul></section>
<section><h2>제출 서류</h2><ul><li>이력서 1부 (학력 사항 및 간단한 자기소개 포함)</li></ul><p class="mute" style="margin:10px 0 6px;font-size:15px">합격 후 제출</p><ul><li>졸업증명서</li><li>성적증명서</li><li>영어 성적증명서</li></ul></section>
<section><h2>전형 일정</h2><ul><li>서류 접수 전 개별 상담 필수</li><li>봄학기 입학: 전년도 7월 면접 (예정)</li><li>가을학기 입학: 당해년도 1월 면접 (예정)</li></ul></section>
</div>
<div class="contact">
<div><h2>문의</h2><p style="margin-top:12px">궁금한 사항은 이메일로 자유롭게 상담 문의해 주세요.</p><p style="margin-top:20px"><a class="btn" href="mailto:swpark@krict.re.kr">swpark@krict.re.kr</a></p><p class="mute" style="margin-top:14px;font-size:14px">International applicants are welcome to write in English.</p></div>
<div><p><strong>박성웅 박사 (Sungwoong Park, Ph.D.)</strong></p><p class="mute" style="margin-top:6px">한국화학연구원 박막재료연구센터<br>N1동 312호<br>대전광역시 유성구 가정로 141 (34114)<br>Tel. 042-860-7365</p></div>
</div>
</div></section>'''


# ---------- DATA (members only) ----------
SIM_URL = 'https://claude.ai/artifact/NydsUSCGh9HL2pYsK8RH1R'
data = f'''<style>
.lk{{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(24px,4vw,48px);align-items:center;border:1px solid var(--line);border-radius:20px;padding:clamp(22px,4vw,40px);background:var(--panel)}}
@media(max-width:820px){{.lk{{grid-template-columns:1fr}}}}
.lk h2{{margin:10px 0 12px}}
.lk ul{{margin:16px 0 0;padding-left:18px;color:var(--mute)}}.lk li{{margin:4px 0}}
.lock{{display:inline-flex;align-items:center;gap:8px;font-size:13px;font-weight:600;color:var(--o)}}
.lock svg{{width:16px;height:16px}}
.pv{{aspect-ratio:16/10;border-radius:14px;background:var(--bg);border:1px solid var(--line);display:grid;place-items:center;position:relative;overflow:hidden}}
.pv svg.curve{{width:86%;height:auto}}
.pv .veil{{position:absolute;inset:0;backdrop-filter:blur(6px);background:color-mix(in srgb,var(--bg) 40%,transparent);display:grid;place-items:center;font-weight:600;color:var(--mute)}}
</style>
<section class="ph"><div class="wrap"><h1>Data</h1><p>Internal tools and datasets for MMPL members. The simulator and its data inbox open only for people invited by the PI; the dataset guide below is open to everyone.</p></div></section>
<section class="band"><div class="wrap">
<article class="lk">
<div>
<span class="lock"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>Members only</span>
<h2>Laser Process Simulator</h2>
<p>Choose a process and a film stack, and the simulator returns the fluence window that reaches the target temperature, with pulse energy, average power and scan speed. It uses a thin-film and interface thermal model — absorption depth, thermal diffusion length, substrate effusivity, Kapitza resistance, heat accumulation and time–temperature equivalence — and can be calibrated with measured thresholds.</p>
<ul><li>Process recipes for erasing, writing, sculpting, welding and seeding</li><li>Live temperature–fluence curve with the process window</li><li>Learns from the lab’s uploaded runs: measured thresholds set the calibration factor η and the incubation exponent S for each stack</li></ul>
<p style="margin-top:22px;display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="{SIM_URL}" rel="noopener">Open simulator (sign-in required)</a><a class="btn ghost" href="dataset.html">Dataset guide</a></p>
<p class="mute" style="margin-top:12px;font-size:14px">Opens in Claude. Only members the PI has shared it with can view it. 연구실 구성원은 박성웅 박사에게 접근 권한을 요청하세요.</p>
</div>
<div class="pv" aria-hidden="true">
<svg class="curve" viewBox="0 0 400 240"><rect x="150" y="20" width="110" height="190" fill="var(--o)" opacity=".14"/><path d="M20 210 C120 205 170 150 220 95 S320 30 380 22" fill="none" stroke="var(--v)" stroke-width="4"/><line x1="20" y1="210" x2="380" y2="210" stroke="var(--line)" stroke-width="2"/><line x1="20" y1="20" x2="20" y2="210" stroke="var(--line)" stroke-width="2"/></svg>
<div class="veil">Sign in to view</div>
</div>
</article>
<article class="lk" style="margin-top:22px">
<div>
<span class="lock"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>Members only</span>
<h2>Process dataset — drop your run here</h2>
<p>Every laser run the lab does becomes one row of a shared dataset. Drag in your Raman or XRD file, photo or PDF, write one line about the conditions, and press upload: Claude fills in the fields and you confirm. The simulator re-fits itself the moment a row is saved.</p>
<p style="margin-top:22px;display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="{SIM_URL}" rel="noopener">Open data inbox (inside the simulator)</a><a class="btn ghost" href="dataset.html">What to record</a></p>
<p class="mute" style="margin-top:12px;font-size:14px">시뮬레이터를 열고 “실험 데이터 올리기”를 누르세요. 올리려면 Contributor 권한이 필요합니다.</p>
</div>
<div class="pv" aria-hidden="true"><svg class="curve" viewBox="0 0 400 240"><rect x="40" y="30" width="320" height="180" rx="16" fill="none" stroke="var(--v)" stroke-width="3" stroke-dasharray="10 8"/><path d="M200 150 V80 M170 108 L200 78 L230 108" fill="none" stroke="var(--v)" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><rect x="150" y="160" width="100" height="10" rx="5" fill="var(--o)" opacity=".7"/></svg></div>
</article>
</div></section>'''

# ---------- DATASET GUIDE (public) ----------
FIELDS_SPEC = [
 ('Run','Required',[('Process','Erase · Write/convert · Sculpt · Weld · Seed','—'),('Date, sample ID','The sample as labelled on the box','—'),('Purpose','One line: what the run tests','—')]),
 ('Laser','Required',[('Wavelength','355, 532, 1064 or 10 600 nm','nm'),('Pulse width','20 ns for our pulsed lasers; CW for CO₂ CW','ns'),('Repetition rate','At the sample, not the seed oscillator','kHz'),('Beam radius w₀ (1/e²)','From a Liu D² plot if possible; say how it was measured','µm'),('Average power at the sample','Measured after the scanner and window','W'),('Scan speed, hatch, passes','Sets pulses per spot N = 2w₀·f/v','mm/s, µm'),('Focus offset, atmosphere, preheat','z from best focus; air, N₂, Ar or vacuum; stage temperature','mm, °C')]),
 ('Stack','Required',[('Top film and thickness','Material and state (e.g. ALD a-TiO₂, 30 nm)','nm'),('Interface','Native oxide, thermal oxide, 2D interlayer, transferred film','—'),('Substrate and thickness','p-Si, PI, quartz, soda-lime, sapphire …','µm'),('Optical constants n, k','At the laser wavelength; ellipsometry beats literature','—'),('Irradiation side','Front, or back through the substrate','—')]),
 ('Result','Required',[('Outcome','No change · modified · crystallized · converted · structured · welded · removed · damaged','—'),('Window position','Below threshold · lower threshold · inside window · upper threshold · over (damage)','—'),('Measured threshold fluence','Peak fluence, single-shot where possible','J/cm²'),('Evidence','Raman, XRD, SEM, OM, XPS, sheet resistance, AFM','—'),('Files','Spectra as CSV, images as PNG/JPG, reports as PDF (≤ 20 MB each)','—')]),
]
PRIORITY = [
 ('Single-shot thresholds for each stack','Five or more pulse energies on one sample; fit D² = 2w₀²·ln(E/E_th). This sets the calibration factor η.'),
 ('The same threshold at N = 1, 10, 100, 1000','Lets the simulator fit the incubation exponent S, or the activation energy for crystallization.'),
 ('The upper edge too','A window needs both edges: log the first damaged condition, not only the good ones.'),
 ('n, k of the film at the laser wavelength','Absorption is the largest single error in the model.'),
 ('A furnace reference for thermally activated steps','Temperature and time that crystallize the same film in a furnace, plus DSC if available.'),
]
dataset = f'''<style>
.spec{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px;margin-top:26px}}
@media(max-width:900px){{.spec{{grid-template-columns:1fr}}}}
.spec section{{border-top:3px solid var(--ink);padding-top:12px}}
.spec h3{{display:flex;justify-content:space-between;align-items:baseline}}.spec h3 small{{font:600 12.5px Inter,sans-serif;color:var(--o)}}
.spec table{{width:100%;border-collapse:collapse;margin-top:8px;font-size:14.5px}}
.spec td{{padding:8px 6px;border-bottom:1px solid var(--line);vertical-align:top}}.spec td:first-child{{font-weight:600;width:38%}}.spec td:last-child{{white-space:nowrap;color:var(--mute);text-align:right}}
.flow{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:24px;counter-reset:s}}
.flow div{{background:var(--panel);border-radius:14px;padding:18px}}.flow b{{display:block;font:700 26px/1 "Space Grotesk",sans-serif;color:var(--v);margin-bottom:8px}}
@media(max-width:820px){{.flow{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
.pri{{margin:18px 0 0;padding-left:22px}}.pri li{{margin:10px 0}}.pri span{{display:block;color:var(--mute);font-size:15px}}
</style>
<section class="ph"><div class="wrap"><h1>Process dataset</h1>
<p>What we record for every laser run, so the lab’s process simulator can learn from real thresholds instead of handbook numbers. Uploading takes one line and a file; this page lists what that line should ideally contain.</p>
<div class="flow"><div><b>1</b>Drop the file — Raman, XRD, image or PDF.</div><div><b>2</b>Write one line: laser, power, speed, stack, what happened.</div><div><b>3</b>Claude fills the fields; you check and save.</div><div><b>4</b>The simulator re-fits η and S for that stack.</div></div>
<p style="margin-top:24px;display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="{SIM_URL}" rel="noopener">Open data inbox (members)</a><a class="btn ghost" href="assets/data/mmpl_process_dataset_template.csv">CSV template</a></p>
</div></section>
<section class="band"><div class="wrap">
<h2>Fields</h2>
<div class="spec">{''.join(f'<section><h3>{h} <small>{r}</small></h3><table>{"".join(f"<tr><td>{a}</td><td>{b}</td><td>{u}</td></tr>" for a,b,u in rows)}</table></section>' for h,r,rows in FIELDS_SPEC)}</div>
<p class="mute" style="margin-top:16px;font-size:14px">Only the process, wavelength, beam radius, power, stack and outcome are needed to save a row. Everything else sharpens the fit.</p>
</div></section>
<section class="band panel"><div class="wrap">
<h2>Most valuable data</h2>
<ol class="pri">{''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in PRIORITY)}</ol>
<p class="mute" style="margin-top:20px;font-size:14px">Peak fluence F = 2E/(πw₀²) is twice the average fluence; please report peak values. Unpublished results stay inside the members-only inbox and are never shown on this site.</p>
</div></section>'''

DESC = f'{NAME} ({FULL}) at KRICT: {TAG}.'
for (f,t),b in zip(PAGES+[('dataset.html','Process dataset')],[home,research,team,pubs,news,data,join,dataset]):
    (OUT/f).write_text(page(f, t if f!='index.html' else FULL, b, DESC))
print('ok')
