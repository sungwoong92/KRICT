"""Bundle the simulator into one HTML file, encrypt it with a password and write the gate page
to the homepage repo (sim/index.html). The page text is AES-GCM ciphertext: without the password
nothing of the simulator can be read from the site.
Usage: python3 _build/make_sim.py <password> sim/index.html <folder with the simulator files from the Claude artifact>"""
import sys, re, json, base64, os, pathlib, html
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

SRC = pathlib.Path(sys.argv[3] if len(sys.argv) > 3 else '/home/claude/sim2')
ITER = 310000

def bundle():
    s = (SRC / 'index.html').read_text()
    def inline(m):
        js = (SRC / m.group(1)).read_text().replace('</script', '<\\/script')
        return f'<script>\n{js}\n</script>'
    s = re.sub(r'<script src="([a-z0-9_.]+\.js)"></script>', inline, s)
    assert 'src="model.js"' not in s
    return s

def encrypt(text, pw):
    salt, iv = os.urandom(16), os.urandom(12)
    key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ITER).derive(pw.encode())
    ct = AESGCM(key).encrypt(iv, text.encode(), None)
    b = lambda x: base64.b64encode(x).decode()
    return {'s': b(salt), 'i': b(iv), 'c': b(ct), 'n': ITER}

GATE = '''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>레이저 공정 시뮬레이터 · MMPL</title>
<style>
:root{color-scheme:light dark;--bg:light-dark(#fff,#0f1115);--ink:light-dark(#121418,#eceef2);--mute:light-dark(#4f5866,#a7afbc);--line:light-dark(#e3e6ec,#262a33);--v:light-dark(#4b22e8,#9d86ff)}
*{box-sizing:border-box}body{margin:0;min-height:100vh;display:grid;place-items:center;background:var(--bg);color:var(--ink);font:16px/1.5 Inter,"Noto Sans KR",system-ui,sans-serif;padding:24px}
form{width:min(400px,100%);border:1px solid var(--line);border-radius:18px;padding:32px 28px}
.k{color:var(--v);font-weight:600;font-size:14px;margin:0 0 6px}h1{font-size:26px;line-height:1.2;margin:0 0 8px}p{color:var(--mute);margin:0 0 20px;font-size:15px}
label{display:block;font-size:14px;font-weight:600;margin-bottom:6px}
input[type=password]{width:100%;font:16px inherit;padding:12px 14px;border:1.5px solid var(--line);border-radius:10px;background:var(--bg);color:var(--ink);min-height:48px}
input[type=password]:focus{outline:none;border-color:var(--v)}
.rm{display:flex;gap:8px;align-items:center;margin:12px 0 18px;font-size:14px;color:var(--mute)}.rm input{width:18px;height:18px}
button{width:100%;min-height:48px;border:0;border-radius:10px;background:var(--ink);color:var(--bg);font:600 16px inherit;cursor:pointer}
#m{min-height:22px;margin:12px 0 0;font-size:14px;color:#d23}
a{color:var(--v)}
</style></head><body>
<form id="f" autocomplete="on">
<p class="k">MMPL · Mix-and-Match Processing Lab</p>
<h1>레이저 공정 시뮬레이터</h1>
<p>연구실 구성원 전용입니다. 비밀번호를 넣어 주세요.</p>
<label for="pw">비밀번호</label>
<input id="pw" type="password" name="password" autocomplete="current-password" required autofocus>
<label class="rm"><input type="checkbox" id="keep"> 이 기기에서 기억하기</label>
<button type="submit" id="go">열기</button>
<p id="m" role="alert"></p>
<p style="margin:0;font-size:13px"><a href="../index.html">← 홈페이지</a></p>
</form>
<script>
const D=__DATA__;
const b64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
async function open_(pw){
  const k0=await crypto.subtle.importKey('raw',new TextEncoder().encode(pw),'PBKDF2',false,['deriveKey']);
  const key=await crypto.subtle.deriveKey({name:'PBKDF2',salt:b64(D.s),iterations:D.n,hash:'SHA-256'},k0,{name:'AES-GCM',length:256},false,['decrypt']);
  const pt=await crypto.subtle.decrypt({name:'AES-GCM',iv:b64(D.i)},key,b64(D.c));
  return new TextDecoder().decode(pt);
}
async function tryOpen(pw,keep){
  const html=await open_(pw);
  try{(keep?localStorage:sessionStorage).setItem('mmpl_sim_pw',pw)}catch(e){}
  document.open();document.write(html);document.close();
}
document.getElementById('f').addEventListener('submit',async e=>{e.preventDefault();const m=document.getElementById('m');m.textContent='여는 중…';
  try{await tryOpen(document.getElementById('pw').value,document.getElementById('keep').checked)}catch(err){m.textContent='비밀번호가 맞지 않습니다.'}});
(async()=>{let pw=null;try{pw=sessionStorage.getItem('mmpl_sim_pw')||localStorage.getItem('mmpl_sim_pw')}catch(e){}
  if(pw){try{await tryOpen(pw,!!localStorage.getItem('mmpl_sim_pw'))}catch(e){try{sessionStorage.removeItem('mmpl_sim_pw');localStorage.removeItem('mmpl_sim_pw')}catch(_){}}}})();
</script>
</body></html>'''

if __name__ == '__main__':
    pw = sys.argv[1]
    out = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else '/home/claude/krict/sim/index.html')
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(GATE.replace('__DATA__', json.dumps(encrypt(bundle(), pw))))
    print(out, out.stat().st_size // 1024, 'KB')
