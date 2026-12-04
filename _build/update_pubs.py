"""Weekly publication sync (run by .github/workflows/pubs.yml).

Source: OpenAlex works for the PI's ORCID (Google Scholar has no API and blocks automated access;
OpenAlex indexes the same journal papers through Crossref).
- Finds the DOI of every published paper already listed in pubs.py (title match), so titles link out.
- Adds newly published journal papers (2025 and later) that are not listed yet.
Writes pubs_links.json and pubs_auto.json; build.py reads both. Edit pubs_exclude.txt to block a DOI.
"""
import json, re, pathlib, urllib.request, urllib.parse, difflib, time, sys

ORCID = '0000-0002-5958-4050'
MAILTO = 'swpark@krict.re.kr'
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from pubs import INPREP, REVIEW, Y2026, Y2025, BEFORE

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': f'MMPL-site/1.0 (mailto:{MAILTO})'})
    for k in range(4):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.load(r)
        except Exception as e:
            print('retry', k, e); time.sleep(3 * (k + 1))
    raise RuntimeError(url)

def norm(t):
    t = re.sub(r'<[^>]+>', '', t or '')
    t = t.replace('₂', '2').replace('₃', '3').replace('₄', '4').replace('₀', '0').replace('–', '-').replace('…', '')
    return re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()

def sim(a, b):
    a, b = norm(a), norm(b)
    if not a or not b: return 0
    if a.startswith(b) or b.startswith(a): return 0.99 if min(len(a), len(b)) > 25 else 0.5
    return difflib.SequenceMatcher(None, a, b).ratio()

def works():
    out, cursor = [], '*'
    while cursor:
        d = get('https://api.openalex.org/works?' + urllib.parse.urlencode(
            {'filter': f'author.orcid:{ORCID}', 'per-page': 200, 'cursor': cursor, 'mailto': MAILTO}))
        out += d['results']; cursor = d['meta'].get('next_cursor')
        if not d['results']: break
    return out

def crossref_doi(title):
    d = get('https://api.crossref.org/works?' + urllib.parse.urlencode({'query.bibliographic': title, 'rows': 3, 'mailto': MAILTO}))
    best = max(((sim(title, (it.get('title') or [''])[0]), it.get('DOI')) for it in d['message']['items']), default=(0, None))
    return best[1] if best[0] >= 0.9 else None

def entry(w):
    loc = w.get('primary_location') or {}
    src = (loc.get('source') or {})
    b = w.get('biblio') or {}
    vol, iss, fp, lp = b.get('volume'), b.get('issue'), b.get('first_page'), b.get('last_page')
    det = ''
    if vol: det = vol + (f' ({iss})' if iss else '')
    if fp: det += (', ' if det else '') + fp + (f'–{lp}' if lp and lp != fp else '')
    det = (det + f' ({w["publication_year"]})').strip() if det else str(w['publication_year'])
    names = []
    for a in w.get('authorships', []):
        au = a.get('author') or {}
        n = au.get('display_name') or ''
        if (au.get('orcid') or '').endswith(ORCID) or norm(n) in ('seoungwoong park', 'sung woong park'): n = 'Sungwoong Park'
        names.append(n + ('*' if a.get('is_corresponding') else ''))
    au = ', '.join(names[:-1]) + (', and ' if len(names) > 2 else ' and ' if len(names) == 2 else '') + names[-1] if names else ''
    title = re.sub(r'<[^>]+>', '', w.get('title') or w.get('display_name') or '')
    return {'title': title, 'venue': src.get('display_name') or '', 'details': det, 'authors': au,
            'year': w['publication_year'], 'doi': re.sub(r'\.s\d+$', '', (w.get('doi') or '').replace('https://doi.org/', ''))}

def main():
    exclude = {l.strip().lower() for l in (HERE / 'pubs_exclude.txt').read_text().splitlines() if l.strip() and not l.startswith('#')} if (HERE / 'pubs_exclude.txt').exists() else set()
    ws = [w for w in works() if w.get('doi') and (w.get('type') in ('article', 'review', 'letter'))
          and ((w.get('primary_location') or {}).get('source') or {}).get('type') == 'journal']
    print('openalex journal works:', len(ws))
    links = json.loads((HERE / 'pubs_links.json').read_text()) if (HERE / 'pubs_links.json').exists() else {}
    listed = Y2026 + Y2025 + BEFORE
    for p in listed:
        k = norm(p[0])
        if links.get(k): continue
        best = max(((sim(p[0], w.get('title')), w) for w in ws), key=lambda x: x[0], default=(0, None))
        doi = best[1]['doi'].replace('https://doi.org/', '') if best[0] >= 0.9 else None
        if not doi and '…' not in p[0]:
            try: doi = crossref_doi(p[0])
            except Exception as e: print('crossref', e)
        if doi: links[k] = doi
        print(('OK ' if doi else '-- ') + p[0][:70], doi or '')
    auto = []
    known = [p[0] for p in listed]
    for w in ws:
        e = entry(w)
        if e['year'] < 2025 or e['doi'].lower() in exclude: continue
        if any(sim(e['title'], t) >= 0.9 for t in known): continue
        if any(e['doi'].lower() == v.lower() for v in links.values()): continue
        auto.append(e); known.append(e['title'])
        print('NEW', e['year'], e['venue'], e['title'][:70])
    auto.sort(key=lambda e: (-e['year'], e['title']))
    links = {k: re.sub(r'\.s\d+$', '', v) for k, v in links.items()}  # supporting-information DOIs → article
    (HERE / 'pubs_links.json').write_text(json.dumps(links, ensure_ascii=False, indent=1, sort_keys=True))
    (HERE / 'pubs_auto.json').write_text(json.dumps(auto, ensure_ascii=False, indent=1))

if __name__ == '__main__':
    main()
