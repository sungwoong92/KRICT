# Pull visitor counts and locations from GoatCounter and write them encrypted with the Management password.
# Run by .github/workflows/visitors.yml every 3 hours. Needs two repository secrets:
#   GOATCOUNTER_TOKEN  API key from GoatCounter (Settings → API, permission "Read statistics" is enough)
#   MG_PASSWORD        the same password that opens the Management page
# Output: <out> (default visitors.enc.json) = {"v":1,"kdf":"PBKDF2-SHA256","it":250000,"salt","iv","ct"}, the same scheme
# as management.enc.json, so only someone with the Management password can read the numbers.
# usage: python _build/visitors.py [out.json]        (python _build/visitors.py --demo out.json writes made-up data for testing)
import os, sys, json, time, base64, datetime, urllib.request, urllib.parse, urllib.error

SITE = os.environ.get('GOATCOUNTER_SITE', 'mmpl-krict')      # https://<SITE>.goatcounter.com
TZ = datetime.timezone(datetime.timedelta(hours=9))           # Asia/Seoul; set the same zone in GoatCounter settings
TOKEN = os.environ.get('GOATCOUNTER_TOKEN', '')
PW = os.environ.get('MG_PASSWORD', '')

def api(path, **q):
    url = f'https://{SITE}.goatcounter.com/api/v0/{path}?' + urllib.parse.urlencode(q)
    for attempt in range(5):
        req = urllib.request.Request(url, headers={'Authorization': f'Bearer {TOKEN}', 'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                time.sleep(0.3)                                       # API limit: 4 requests per second
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 4: time.sleep(2 + attempt * 2); continue
            raise SystemExit(f'GoatCounter API {path}: HTTP {e.code} {e.read()[:200]!r}')

def day_range(a, b):  # GoatCounter takes RFC 3339 times; whole local days
    return {'start': f'{a.isoformat()}T00:00:00+09:00', 'end': f'{b.isoformat()}T23:59:59+09:00'}

def daily(today, n_days=400):
    """visitors per local day for the last n_days, fetched month by month"""
    out = {}
    start = today - datetime.timedelta(days=n_days - 1)
    a = start
    while a <= today:
        b = min(today, a + datetime.timedelta(days=30))
        j = api('stats/total', **day_range(a, b))
        rows = j.get('stats') or []
        if rows:
            for s in rows:
                d = str(s.get('day', ''))[:10]
                v = s.get('daily')
                if v is None: v = sum(s.get('hourly') or [])
                if d: out[d] = out.get(d, 0) + int(v or 0)
        else:  # older API without per-day totals: sum the per-page daily rows
            h = api('stats/hits', daily='true', limit=100, **day_range(a, b))
            for p in h.get('hits') or []:
                for s in p.get('stats') or []:
                    d = str(s.get('day', ''))[:10]
                    if d: out[d] = out.get(d, 0) + int(s.get('daily') or 0)
        a = b + datetime.timedelta(days=1)
    return [[(start + datetime.timedelta(days=i)).isoformat(), out.get((start + datetime.timedelta(days=i)).isoformat(), 0)] for i in range(n_days)]

def rows(j):
    return [[s.get('id') or '', s.get('name') or '', int(s.get('count') or 0)] for s in (j.get('stats') or [])]

def locations(today):
    loc, reg = {}, {}
    for p in (7, 30, 365):
        r = day_range(today - datetime.timedelta(days=p - 1), today)
        loc[str(p)] = rows(api('stats/locations', limit=100, **r))
        try: reg[str(p)] = rows(api('stats/locations/KR', limit=100, **r))   # regions inside Korea (KR-11 Seoul, KR-30 Daejeon ...)
        except SystemExit: reg[str(p)] = []
        for x in reg[str(p)]:
            if not x[1] and x[0]: x[1] = x[0]
    return loc, reg

def demo(today):
    import random; random.seed(7)
    days = [[(today - datetime.timedelta(days=399 - i)).isoformat(), int(20 + 15 * random.random() + (12 if (today - datetime.timedelta(days=399 - i)).weekday() < 5 else 0))] for i in range(400)]
    co = [['KR', 'South Korea', 900], ['US', 'United States', 120], ['JP', 'Japan', 45], ['CN', 'China', 30], ['DE', 'Germany', 12], ['', '(unknown)', 5]]
    kr = [['KR-30', 'Daejeon', 520], ['KR-11', 'Seoul', 210], ['KR-41', 'Gyeonggi-do', 110], ['KR-26', 'Busan', 30], ['KR-44', 'Chungcheongnam-do', 20]]
    f = {'7': 0.05, '30': 0.25, '365': 1}
    return days, {k: [[a, b, max(1, int(c * v))] for a, b, c in co] for k, v in f.items()}, {k: [[a, b, max(1, int(c * v))] for a, b, c in kr] for k, v in f.items()}

def encrypt(obj, pw):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    from cryptography.hazmat.primitives import hashes
    salt, iv, it = os.urandom(16), os.urandom(12), 250000
    key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=it).derive(pw.encode())
    ct = AESGCM(key).encrypt(iv, json.dumps(obj, ensure_ascii=False, separators=(',', ':')).encode(), None)
    e = lambda b: base64.b64encode(b).decode()
    return {'v': 1, 'kdf': 'PBKDF2-SHA256', 'it': it, 'salt': e(salt), 'iv': e(iv), 'ct': e(ct)}

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    out = args[0] if args else 'visitors.enc.json'
    today = datetime.datetime.now(TZ).date()
    if '--demo' in sys.argv:
        PW = PW or 'demo'; days, loc, reg = demo(today)
    else:
        if not TOKEN or not PW:
            print('GOATCOUNTER_TOKEN or MG_PASSWORD secret is not set; nothing to do.'); sys.exit(0)
        days, (loc, reg) = daily(today), locations(today)
    data = {'kind': 'mmpl-visitors', 'site': SITE, 'updated': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
            'today': today.isoformat(), 'tz': 'Asia/Seoul', 'days': days, 'loc': loc, 'region': reg}
    with open(out, 'w') as f: json.dump(encrypt(data, PW), f)
    print(f'wrote {out}: {sum(v for _, v in days[-30:])} visitors in the last 30 days, {len(loc.get("30", []))} countries')
