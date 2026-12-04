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
