"""Hero illustration for the lab homepage: a cutaway of a thin-film stack under a focused pulsed laser.
Isometric scene, drawn as self-contained SVG (no external assets). Run directly to write _build/hero.svg."""
import math, pathlib

C30, S30 = math.cos(math.radians(30)), math.sin(math.radians(30))
OX, OY = 366, 232          # screen origin of 3-D (0,0,0)
SC = 0.9

def P(x, y, z):
    return (OX + (x - y) * C30 * SC, OY + (x + y) * S30 * SC - z * SC)

def pts(*xyz):
    return ' '.join(f'{a:.1f},{b:.1f}' for a, b in (P(*p) for p in xyz))

def poly(points, **kw):
    attrs = ' '.join(f'{k.replace("_", "-")}="{v}"' for k, v in kw.items())
    return f'<polygon points="{points}" {attrs}/>'

# block and cut
LX, LY = 360, 250
CX, CY = 205, 125            # cut corner = laser spot
LAY = [  # name, z0, z1, fill (side), light (top-face) — bottom to top
    ('Si', 0, 66, 'url(#gSi)'),
    ('SiO2', 66, 80, 'url(#gOx)'),
    ('2D', 80, 84, '#a993ff'),
    ('film', 84, 98, 'url(#gFilm)'),
]
H = LAY[-1][2]

def side_y(y, x0, x1, shade):
    """face on plane y=const (normal +y, faces lower-left)"""
    out = []
    for name, z0, z1, f in LAY:
        out.append(poly(pts((x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)), fill=f))
    out.append(poly(pts((x0, y, 0), (x1, y, 0), (x1, y, H), (x0, y, H)), fill='#000', opacity=shade))
    return out

def side_x(x, y0, y1, shade):
    out = []
    for name, z0, z1, f in LAY:
        out.append(poly(pts((x, y0, z0), (x, y1, z0), (x, y1, z1), (x, y0, z1)), fill=f))
    out.append(poly(pts((x, y0, 0), (x, y1, 0), (x, y1, H), (x, y0, H)), fill='#000', opacity=shade))
    return out

def arc_x(x, a, b, n=40):   # quarter ellipse on plane x=CX going +y and down
    return ' '.join(f'{P(x, CY + a * math.cos(t), H - b * math.sin(t))[0]:.1f},{P(x, CY + a * math.cos(t), H - b * math.sin(t))[1]:.1f}'
                    for t in [i / n * math.pi / 2 for i in range(n + 1)])

def arc_y(y, a, b, n=40):
    return ' '.join(f'{P(CX + a * math.cos(t), y, H - b * math.sin(t))[0]:.1f},{P(CX + a * math.cos(t), y, H - b * math.sin(t))[1]:.1f}'
                    for t in [i / n * math.pi / 2 for i in range(n + 1)])

def ellipse_top(cx, cy, r):   # circle on the top plane → ellipse in screen space
    sx, sy = P(cx, cy, H)
    return sx, sy, r * math.sqrt(2) * C30, r * math.sqrt(2) * S30

def build():
    o = []
    W, Hh = 720, 560
    o.append(f'<svg viewBox="0 0 {W} {Hh}" xmlns="http://www.w3.org/2000/svg" role="img" '
             'aria-label="Illustration: a focused pulsed laser writes tracks on a thin-film stack; the cutaway shows heat held in the top film above a 2D interlayer, oxide and silicon">')
    sx, sy = P(CX, CY, H)
    o.append(f'''<defs>
<linearGradient id="gBg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d0f1c"/><stop offset=".55" stop-color="#141733"/><stop offset="1" stop-color="#0a0b14"/></linearGradient>
<radialGradient id="gHalo" cx="{sx/W:.3f}" cy="{sy/Hh:.3f}" r=".75"><stop offset="0" stop-color="#4b22e8" stop-opacity=".45"/><stop offset=".45" stop-color="#4b22e8" stop-opacity=".08"/><stop offset="1" stop-color="#4b22e8" stop-opacity="0"/></radialGradient>
<linearGradient id="gSi" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a4157"/><stop offset="1" stop-color="#1c2030"/></linearGradient>
<linearGradient id="gOx" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#b9c4e6"/><stop offset="1" stop-color="#8e9cc8"/></linearGradient>
<linearGradient id="gFilm" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5b4fd1"/><stop offset="1" stop-color="#3a2fa8"/></linearGradient>
<linearGradient id="gTop" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6c62e6"/><stop offset=".6" stop-color="#4c40c4"/><stop offset="1" stop-color="#3a2fa0"/></linearGradient>
<linearGradient id="gBeam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9d86ff" stop-opacity="0"/><stop offset=".35" stop-color="#9d86ff" stop-opacity=".55"/><stop offset="1" stop-color="#c9bcff" stop-opacity=".95"/></linearGradient>
<linearGradient id="gCore" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>
<radialGradient id="gHeat" gradientUnits="userSpaceOnUse" cx="{sx:.1f}" cy="{sy:.1f}" r="130" gradientTransform="translate({sx:.1f} {sy:.1f}) scale(1 .5) translate({-sx:.1f} {-sy:.1f})"><stop offset="0" stop-color="#fff6d8"/><stop offset=".12" stop-color="#ffd166"/><stop offset=".3" stop-color="#f2541b"/><stop offset=".55" stop-color="#b3172e" stop-opacity=".75"/><stop offset=".8" stop-color="#5a0f3a" stop-opacity=".25"/><stop offset="1" stop-color="#5a0f3a" stop-opacity="0"/></radialGradient>
<radialGradient id="gSpot"><stop offset="0" stop-color="#fff"/><stop offset=".25" stop-color="#ffe7a3"/><stop offset=".5" stop-color="#f2541b" stop-opacity=".85"/><stop offset="1" stop-color="#f2541b" stop-opacity="0"/></radialGradient>
<radialGradient id="gPlume" cx="50%" cy="85%" r="70%"><stop offset="0" stop-color="#ffb36b" stop-opacity=".55"/><stop offset=".4" stop-color="#9d86ff" stop-opacity=".22"/><stop offset="1" stop-color="#9d86ff" stop-opacity="0"/></radialGradient>
<linearGradient id="gTrack" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#ffb04d"/><stop offset=".12" stop-color="#e88a3c"/><stop offset=".45" stop-color="#b8834f"/><stop offset="1" stop-color="#9c7a5a"/></linearGradient>
<linearGradient id="gOld" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8f7663"/><stop offset="1" stop-color="#a98a6a"/></linearGradient>
<pattern id="pHex" width="10" height="17.32" patternUnits="userSpaceOnUse" patternTransform="matrix({C30:.4f} {S30:.4f} {-C30:.4f} {S30:.4f} 0 0)"><path d="M0 0 L5 8.66 L0 17.32 M5 8.66 L10 8.66" fill="none" stroke="#2a1a0e" stroke-opacity=".16" stroke-width=".7"/></pattern>
<pattern id="pDots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r=".9" fill="#ffffff" fill-opacity=".07"/></pattern>
<filter id="fBlur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="fBlur2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2"/></filter>
<filter id="fGlow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<clipPath id="cCutX"><polygon points="{pts((CX, CY, 0), (CX, LY, 0), (CX, LY, H), (CX, CY, H))}"/></clipPath>
<clipPath id="cCutY"><polygon points="{pts((CX, CY, 0), (LX, CY, 0), (LX, CY, H), (CX, CY, H))}"/></clipPath>
<clipPath id="cTop"><polygon points="{pts((0, 0, H), (LX, 0, H), (LX, CY, H), (CX, CY, H), (CX, LY, H), (0, LY, H))}"/></clipPath>
<clipPath id="cCard"><rect width="{W}" height="{Hh}" rx="22"/></clipPath>
</defs>''')
    o.append('''<style>
.hb{animation:hbP 1.6s ease-in-out infinite}
@keyframes hbP{0%,100%{opacity:.62}6%{opacity:1}22%{opacity:.82}}
.hs{transform-box:fill-box;transform-origin:center;animation:hsP 1.6s ease-in-out infinite}
@keyframes hsP{0%,100%{transform:scale(.86);opacity:.85}6%{transform:scale(1.22);opacity:1}30%{transform:scale(.98)}}
.hh{animation:hhP 1.6s ease-in-out infinite}
@keyframes hhP{0%,100%{opacity:.72}10%{opacity:1}45%{opacity:.86}}
.hi{animation:hiP 2.4s linear infinite}
@keyframes hiP{to{stroke-dashoffset:-24}}
.hp{animation:hpP 1.6s cubic-bezier(.5,0,.9,.6) infinite;opacity:0}
@keyframes hpP{0%{transform:translateY(0);opacity:0}12%{opacity:.95}100%{transform:translateY(var(--dy));opacity:.9}}
.hx{animation:hxP 2.2s ease-out infinite;opacity:0}
@keyframes hxP{0%{transform:translate(0,0);opacity:0}10%{opacity:.95}100%{transform:translate(var(--x),var(--y));opacity:0}}
.hf{stroke-dasharray:7 11;animation:hfP 1.1s linear infinite}
@keyframes hfP{to{stroke-dashoffset:-36}}
.hd{animation:hdP 5s linear infinite;opacity:0}
@keyframes hdP{0%{opacity:0}4%{opacity:var(--o)}82%{opacity:var(--o)}92%,100%{opacity:0}}
@media (prefers-reduced-motion:reduce){.hb,.hs,.hh,.hi,.hp,.hx,.hf,.hd{animation:none!important;opacity:1!important}.hp,.hx{opacity:0!important}}
</style>''')
    o.append('<g clip-path="url(#cCard)">')
    o.append(f'<rect width="{W}" height="{Hh}" fill="url(#gBg)"/><rect width="{W}" height="{Hh}" fill="url(#pDots)"/><rect width="{W}" height="{Hh}" fill="url(#gHalo)"/>')

    # floor shadow
    sh = pts((-20, -10, -14), (LX + 30, -10, -14), (LX + 30, LY + 30, -14), (-20, LY + 30, -14))
    o.append(f'<polygon points="{sh}" fill="#000" opacity=".45" filter="url(#fBlur)"/>')

    # outer visible side faces
    o += side_x(LX, 0, CY, .10)          # right face, back part
    o += side_y(LY, 0, CX, .32)          # front-left face
    # cut faces (lighter: freshly cut, plus heat)
    o += side_x(CX, CY, LY, .06)
    o += side_y(CY, CX, LX, .26)
    for cid in ('cCutX', 'cCutY'):
        o.append(f'<g clip-path="url(#{cid})" class="hh"><rect x="0" y="0" width="{W}" height="{Hh}" fill="url(#gHeat)" style="mix-blend-mode:screen"/></g>')
    # isotherms on the cut faces (wide and shallow: heat stays in the film above the interlayer)
    for a, b, op in [(26, 12, .9), (52, 17, .65), (88, 26, .45), (130, 44, .28)]:
        o.append(f'<polyline points="{arc_x(CX, a, b)}" fill="none" stroke="#fff3d6" stroke-opacity="{op}" stroke-width="1.1" stroke-dasharray="3 3" clip-path="url(#cCutX)" class="hi"/>')
        o.append(f'<polyline points="{arc_y(CY, a, b)}" fill="none" stroke="#fff3d6" stroke-opacity="{op}" stroke-width="1.1" stroke-dasharray="3 3" clip-path="url(#cCutY)" class="hi"/>')
    # layer edge highlights on the cut faces
    for _, z0, z1, _f in LAY:
        o.append(f'<polyline points="{pts((CX, LY, z1), (CX, CY, z1), (LX, CY, z1))}" fill="none" stroke="#fff" stroke-opacity=".18" stroke-width=".8"/>')

    # top surface
    top = pts((0, 0, H), (LX, 0, H), (LX, CY, H), (CX, CY, H), (CX, LY, H), (0, LY, H))
    o.append(f'<polygon points="{top}" fill="url(#gTop)"/>')
    # earlier raster tracks (done), across the full width behind the cut
    g = ['<g clip-path="url(#cTop)">']
    for y in (26, 56, 86):
        g.append(poly(pts((14, y - 11, H), (LX - 14, y - 11, H), (LX - 14, y + 11, H), (14, y + 11, H)), fill='url(#gOld)', opacity='.92'))
        g.append(poly(pts((14, y - 11, H), (LX - 14, y - 11, H), (LX - 14, y + 11, H), (14, y + 11, H)), fill='url(#pHex)'))
    # current track, glowing near the spot
    y = CY - 11
    g.append(poly(pts((14, y - 11, H), (CX, y - 11, H), (CX, y + 11, H), (14, y + 11, H)), fill='url(#gTrack)'))
    g.append(poly(pts((14, y - 11, H), (CX, y - 11, H), (CX, y + 11, H), (14, y + 11, H)), fill='url(#pHex)'))
    # small written domes along the current track
    xs = list(range(30, CX - 20, 22))
    for i, x in enumerate(xs):
        dx, dy, rx, ry = ellipse_top(x, y, 5.2)
        g.append(f'<ellipse class="hd" style="--o:{0.25 + 0.6 * x / CX:.2f};animation-delay:{i * 0.42:.2f}s" cx="{dx:.1f}" cy="{dy - 2:.1f}" rx="{rx:.1f}" ry="{ry + 1.5:.1f}" fill="#ffe2b0"/>')
    # specular sheen across the film
    g.append(poly(pts((0, 150, H), (LX, 150, H), (LX, 190, H), (0, 190, H)), fill='#fff', opacity='.05'))
    g.append('</g>')
    o += g
    # top edges
    o.append(f'<polyline points="{pts((0, LY, H), (CX, LY, H), (CX, CY, H), (LX, CY, H), (LX, 0, H))}" fill="none" stroke="#c9bcff" stroke-opacity=".55" stroke-width="1.2"/>')

    # beam
    bw_top, top_y = 70, 14
    o.append(f'<polygon points="{sx - bw_top:.1f},{top_y} {sx + bw_top:.1f},{top_y} {sx + 3:.1f},{sy:.1f} {sx - 3:.1f},{sy:.1f}" fill="url(#gBeam)" class="hb"/>')
    o.append(f'<polygon points="{sx - 16:.1f},{top_y} {sx + 16:.1f},{top_y} {sx + 1:.1f},{sy:.1f} {sx - 1:.1f},{sy:.1f}" fill="url(#gCore)" filter="url(#fBlur2)" class="hb"/>')
    # travelling pulse packets down the beam
    for i in range(3):
        o.append(f'<ellipse class="hp" style="--dy:{sy - top_y - 30:.1f}px;animation-delay:{-i * 0.53:.2f}s" cx="{sx:.1f}" cy="{top_y + 24}" rx="14" ry="3.2" fill="#fff" filter="url(#fBlur2)"/>')
    # pulse train marks on the beam
    for i, yy in enumerate((70, 108, 146)):
        wdt = bw_top * (1 - (yy - top_y) / (sy - top_y))
        o.append(f'<line x1="{sx - wdt:.1f}" y1="{yy}" x2="{sx + wdt:.1f}" y2="{yy}" stroke="#fff" stroke-opacity="{.15 + .12 * i:.2f}" stroke-width="2"/>')

    # plume
    o.append(f'<ellipse cx="{sx + 46:.1f}" cy="{sy - 62:.1f}" rx="92" ry="74" fill="url(#gPlume)"/>')
    for k, (dx1, dy1, dx2, dy2, op) in enumerate([(30, -40, 96, -88, .55), (46, -26, 130, -58, .38), (12, -52, 54, -118, .3)]):
        o.append(f'<path d="M{sx + 4:.1f},{sy - 4:.1f} C{sx + dx1:.1f},{sy + dy1:.1f} {sx + dx2 - 30:.1f},{sy + dy2 + 20:.1f} {sx + dx2:.1f},{sy + dy2:.1f}" fill="none" stroke="#ffcf9a" stroke-opacity="{op}" stroke-width="{2.4 - .5 * k:.1f}" stroke-linecap="round" class="hf"/>')
    import random
    random.seed(7)
    for _ in range(26):
        a = random.uniform(-1.9, -0.25); r = random.uniform(18, 120)
        px, py = sx + r * math.cos(a) * 1.15, sy + r * math.sin(a)
        o.append(f'<circle class="hx" style="--x:{px - sx:.1f}px;--y:{py - sy:.1f}px;animation-delay:{-random.uniform(0, 2.2):.2f}s" cx="{sx:.1f}" cy="{sy - 2:.1f}" r="{random.uniform(.7, 2.1):.1f}" fill="{random.choice(["#ffd9a8", "#c9bcff", "#ffffff"])}"/>')
    # hot spot
    ex, ey, rx, ry = ellipse_top(CX, CY, 30)
    o.append(f'<ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="url(#gSpot)" class="hs"/>')
    o.append(f'<ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="7" ry="3.6" fill="#fff" filter="url(#fGlow)" class="hs"/>')

    # annotations (monospace, thin leaders)
    mono = 'font-family="ui-monospace,SFMono-Regular,Menlo,monospace" font-size="16" letter-spacing=".01em"'
    def label(x, y, tx, ty, text, anchor='start', col='#c7cbe0'):
        return (f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{col}" stroke-opacity=".45" stroke-width=".8"/>'
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2" fill="{col}"/>'
                f'<text x="{tx + (6 if anchor == "start" else -6):.1f}" y="{ty + 4:.1f}" text-anchor="{anchor}" fill="{col}" {mono}>{text}</text>')
    lx = 104
    for name, z0, z1, _f in LAY[::-1]:
        zz = (z0 + z1) / 2
        px, py = P(0, LY, zz)
        txt = {'film': 'thin film', '2D': '2D interlayer', 'SiO2': 'oxide', 'Si': 'silicon'}[name]
        o.append(label(px - 2, py, lx + 60, py + {'film': -34, '2D': -12, 'SiO2': 10, 'Si': 40}[name], txt, 'end'))
    o.append(label(sx + 36, 70, sx + 86, 70, 'pulsed laser · ns', 'start', '#d9ceff'))
    hx, hy = P(CX, CY + 40, H - 10)
    o.append(label(hx, hy, 430, 478, 'heat held in the film', 'start', '#ffcf9a'))
    tx_, ty_ = P(70, CY - 11, H)
    o.append(label(tx_, ty_ - 2, tx_ - 10, ty_ - 70, 'written track', 'end', '#ffd9a8'))
    # caption mark
    o.append(f'<text x="28" y="{Hh - 24}" fill="#8f95b2" font-family="ui-monospace,SFMono-Regular,Menlo,monospace" font-size="14" letter-spacing=".03em">far from equilibrium · nanoseconds · nanometres</text>')
    o.append('</g></svg>')
    return '\n'.join(o)

if __name__ == '__main__':
    out = pathlib.Path(__file__).with_name('hero.svg')
    out.write_text(build())
    print(out, len(out.read_text()))
