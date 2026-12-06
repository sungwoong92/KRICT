// Management · visitor statistics (members only).
// Counts come from GoatCounter (no cookies, no personal data). A scheduled GitHub Action pulls the totals and
// locations every 3 hours, encrypts them with the Management password (AES-GCM, PBKDF2-SHA256) and puts the file
// on the repo's "stats" branch, so the public site never shows the numbers. Unlocking Management decrypts them here.
(function(){
const SRC=['https://raw.githubusercontent.com/sungwoong92/krict/stats/visitors.enc.json','assets/visitors.enc.json'];
const b64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
async function decrypt(d,pw){const base=await crypto.subtle.importKey('raw',new TextEncoder().encode(pw),'PBKDF2',false,['deriveKey']);
  const key=await crypto.subtle.deriveKey({name:'PBKDF2',salt:b64(d.salt),iterations:d.it,hash:'SHA-256'},base,{name:'AES-GCM',length:256},false,['decrypt']);
  return JSON.parse(new TextDecoder().decode(await crypto.subtle.decrypt({name:'AES-GCM',iv:b64(d.iv)},key,b64(d.ct))))}
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const fmt=n=>Number(n||0).toLocaleString('ko-KR');
let regionName=id=>id;try{const dn=new Intl.DisplayNames(['ko'],{type:'region'});regionName=id=>{try{return dn.of(id)||id}catch(_){return id}}}catch(_){}
// dates are the site's local days (Asia/Seoul) as 'YYYY-MM-DD'
const KR={'KR-11':'서울','KR-26':'부산','KR-27':'대구','KR-28':'인천','KR-29':'광주','KR-30':'대전','KR-31':'울산','KR-50':'세종','KR-41':'경기','KR-42':'강원','KR-51':'강원','KR-43':'충북','KR-44':'충남','KR-45':'전북','KR-52':'전북','KR-46':'전남','KR-47':'경북','KR-48':'경남','KR-49':'제주'};
const D=s=>{const [y,m,d]=s.split('-').map(Number);return new Date(Date.UTC(y,m-1,d))};
const iso=t=>t.toISOString().slice(0,10);
const addDays=(s,n)=>{const t=D(s);t.setUTCDate(t.getUTCDate()+n);return iso(t)};
const monday=s=>{const t=D(s),w=(t.getUTCDay()+6)%7;t.setUTCDate(t.getUTCDate()-w);return iso(t)};

const CSS=`.vs{margin-top:40px;border-top:2px solid var(--ink);padding-top:18px}.vs h2{margin:0 0 4px;font-size:22px}.vs .vsU{margin:0 0 16px;font-size:13px}
.vs .vsK{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:0 0 22px}.vs .vsK div{border:1px solid var(--line);border-radius:12px;padding:12px 14px;background:var(--panel)}
.vs .vsK b{display:block;font:700 28px/1.1 "Space Grotesk","Noto Sans KR",sans-serif;font-variant-numeric:tabular-nums}.vs .vsK span{font-size:13px;color:var(--mute)}.vs .vsK small{display:block;font-size:12px;margin-top:2px;color:var(--mute)}.vs .up{color:#1a9e5c}.vs .dn{color:var(--o)}
.vs .vsH{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin:22px 0 8px}.vs .vsH h3{margin:0;font-size:17px}
.vs .seg{display:inline-flex;border:1.5px solid var(--line);border-radius:999px;overflow:hidden}.vs .seg button{all:unset;cursor:pointer;padding:5px 14px;font-size:14px}.vs .seg button[aria-pressed=true]{background:var(--ink);color:var(--bg)}.vs .seg button:focus-visible{outline:2px solid var(--v);outline-offset:-2px}
.vs svg{width:100%;height:230px;display:block}.vs svg text{fill:var(--mute);font-size:11px}.vs svg .bar{fill:var(--v)}.vs svg .bar.now{fill:var(--o)}.vs svg .bar:hover{opacity:.75}
.vs .vsL{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:12px 36px}.vs .vsL h4{margin:4px 0 6px;font-size:14px;color:var(--mute)}
.vs .row{display:grid;grid-template-columns:minmax(0,1fr) 64px;gap:4px 10px;align-items:center;font-size:14px;padding:5px 0;border-top:1px solid var(--line)}.vs .row .nm{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.vs .row .ct{text-align:right;font-variant-numeric:tabular-nums}
.vs .row .br{grid-column:1/-1;height:5px;border-radius:3px;background:var(--line)}.vs .row .br i{display:block;height:100%;border-radius:3px;background:var(--v)}
.vs .empty{font-size:14px;color:var(--mute);padding:8px 0}`;

function bars(svg,rows,lab){const W=svg.clientWidth||600,H=230,l=40,r=8,t=10,b=28,iw=W-l-r,ih=H-t-b,mx=Math.max(1,...rows.map(x=>x[1]));
  const step=Math.pow(10,Math.floor(Math.log10(mx))),nice=Math.max(1,[0.2,0.5,1,2,5,10].map(k=>k*step).find(s=>mx/s<=5)||step*10);let h='';
  for(let v=0;v<=mx*1.001;v+=nice){const y=t+ih-v/mx*ih;h+=`<line x1="${l}" x2="${W-r}" y1="${y}" y2="${y}" stroke="var(--line)"/><text x="${l-6}" y="${y+4}" text-anchor="end">${fmt(Math.round(v))}</text>`}
  const bw=iw/rows.length,every=Math.ceil(rows.length/Math.max(1,Math.floor(iw/46)));
  rows.forEach(([k,v],i)=>{const x=l+i*bw,hh=v/mx*ih;h+=`<rect class="bar${i===rows.length-1?' now':''}" x="${x+bw*0.15}" y="${t+ih-hh}" width="${Math.max(1,bw*0.7)}" height="${hh}"><title>${esc(lab(k,true))}: ${fmt(v)}명</title></rect>`;
    if(i%every===0||i===rows.length-1&&(rows.length-1)%every>every/2)h+=`<text x="${x+bw/2}" y="${H-10}" text-anchor="middle">${esc(lab(k,false))}</text>`});
  svg.innerHTML=h}

function list(el,rows,name){if(!rows||!rows.length){el.innerHTML='<p class="empty">아직 기록이 없습니다.</p>';return}
  const tot=rows.reduce((a,x)=>a+x[2],0)||1,mx=rows[0][2]||1;
  el.innerHTML=rows.slice(0,12).map(([id,nm,c])=>`<div class="row"><span class="nm">${esc(name(id,nm))}</span><span class="ct">${fmt(c)} <small class="mute">${Math.round(c/tot*100)}%</small></span><span class="br"><i style="width:${(c/mx*100).toFixed(1)}%"></i></span></div>`).join('')+(rows.length>12?`<p class="empty">외 ${rows.length-12}곳 · ${fmt(rows.slice(12).reduce((a,x)=>a+x[2],0))}명</p>`:'')}

function render(box,S){
  const days=new Map(S.days||[]),today=S.today||(S.days&&S.days.length?S.days[S.days.length-1][0]:iso(new Date()));
  const sum=(a,b)=>{let n=0;for(let d=a;d<=b;d=addDays(d,1))n+=days.get(d)||0;return n};
  const k=(lab,cur,prev,sub)=>{const ch=prev>0?Math.round((cur/prev-1)*100):null;return `<div><span>${lab}</span><b>${fmt(cur)}</b><small>${sub}${ch==null?'':` · 직전 대비 <span class="${ch>=0?'up':'dn'}">${ch>=0?'+':''}${ch}%</span>`}</small></div>`};
  const wk=monday(today),mo=today.slice(0,8)+'01';
  // same days of the previous month (1st .. today's day, capped at that month's last day)
  const prevMonth=()=>{const pe=addDays(mo,-1),ps=pe.slice(0,8)+'01',n=Math.min(Number(today.slice(8)),Number(pe.slice(8)));return sum(ps,addDays(ps,n-1))};
  box.innerHTML=`<style>${CSS}</style><h2>방문자 통계</h2><p class="vsU mute">${S.updated?`${new Date(S.updated).toLocaleString('ko-KR',{timeZone:'Asia/Seoul'})} 기준 · `:''}3시간마다 갱신 · 방문자 = 그날 처음 온 사람(같은 사람이 여러 쪽을 봐도 1명) · 쿠키·개인정보 없이 GoatCounter로 집계</p>
  <div class="vsK">${k('오늘',days.get(today)||0,days.get(addDays(today,-1))||0,'어제 '+fmt(days.get(addDays(today,-1))||0))}${k('이번 주',sum(wk,today),sum(addDays(wk,-7),addDays(today,-7)),'월요일부터')}${k('이번 달',sum(mo,today),prevMonth(),'1일부터')}${k('최근 365일',sum(addDays(today,-364),today),0,'1년 합계')}</div>
  <div class="vsH"><h3>방문자 수</h3><div class="seg" role="group" aria-label="단위" id="vsT"><button type="button" data-k="d" aria-pressed="true">일</button><button type="button" data-k="w" aria-pressed="false">주</button><button type="button" data-k="m" aria-pressed="false">월</button></div></div>
  <svg id="vsC" role="img" aria-label="방문자 수 막대 그래프"></svg>
  <div class="vsH"><h3>접속 위치</h3><div class="seg" role="group" aria-label="기간" id="vsP"><button type="button" data-k="7" aria-pressed="false">7일</button><button type="button" data-k="30" aria-pressed="true">30일</button><button type="button" data-k="365" aria-pressed="false">1년</button></div></div>
  <div class="vsL"><div><h4>나라</h4><div id="vsCo"></div></div><div><h4>국내 지역 (시·도)</h4><div id="vsRe"></div></div></div>
  <p class="vsU mute" style="margin-top:14px">위치는 접속 IP로 추정한 나라·시도입니다(정확한 주소는 알 수 없고 저장하지도 않습니다). VPN·회사망은 다른 지역으로 잡힐 수 있습니다.</p>`;
  const chart=t=>{let rows=[],lab;
    if(t==='d'){for(let i=29;i>=0;i--){const d=addDays(today,-i);rows.push([d,days.get(d)||0])}lab=(d,f)=>f?d:(Number(d.slice(8))===1||d===addDays(today,-29)?`${Number(d.slice(5,7))}/${Number(d.slice(8))}`:String(Number(d.slice(8))))}
    else if(t==='w'){for(let i=11;i>=0;i--){const a=addDays(wk,-7*i);rows.push([a,sum(a,i?addDays(a,6):today)])}lab=(d,f)=>f?`${d} 주`:`${Number(d.slice(5,7))}/${Number(d.slice(8))}`}
    else{let y=Number(today.slice(0,4)),m=Number(today.slice(5,7));const L=[];for(let i=0;i<12;i++){L.unshift([y,m]);m--;if(!m){m=12;y--}}
      rows=L.map(([y,m])=>{const a=`${y}-${String(m).padStart(2,'0')}-01`,e=addDays(m===12?`${y+1}-01-01`:`${y}-${String(m+1).padStart(2,'0')}-01`,-1);return [a,sum(a,e<today?e:today)]});lab=(d,f)=>f?d.slice(0,7):`${Number(d.slice(5,7))}월`}
    bars(box.querySelector('#vsC'),rows,lab)};
  const loc=p=>{list(box.querySelector('#vsCo'),(S.loc||{})[p],(id,nm)=>id&&/^[A-Z]{2}$/.test(id)?regionName(id):(!nm||/unknown/i.test(nm)?'알 수 없음':nm));list(box.querySelector('#vsRe'),(S.region||{})[p],(id,nm)=>KR[id]||nm||id||'알 수 없음')};
  const seg=(id,fn)=>{const g=box.querySelector(id);g.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;g.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));fn(b.dataset.k)})};
  seg('#vsT',chart);seg('#vsP',loc);chart('d');loc('30');
  let rt;window.addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(()=>chart(box.querySelector('#vsT [aria-pressed=true]').dataset.k),150)});
}

window.mmplVisitors=async function(pw){
  const host=document.getElementById('mgBody');if(!host)return;let box=document.getElementById('vsBox');
  if(!box){box=document.createElement('section');box.id='vsBox';box.className='vs';host.after(box)}
  box.innerHTML='<p class="mute">방문자 통계를 불러오는 중…</p>';
  let d=null;for(const u of SRC){try{const r=await fetch(u+(u.startsWith('http')?'?t='+Date.now():''),{cache:'no-store'});if(r.ok){d=await r.json();break}}catch(_){}}
  if(!d||!d.ct){box.innerHTML=`<style>${CSS}</style><h2>방문자 통계</h2><p class="mute">아직 집계된 통계가 없습니다. GoatCounter 연결 후 3시간 안에 첫 집계가 올라옵니다.</p>`;return}
  try{render(box,await decrypt(d,pw))}catch(e){box.innerHTML=`<style>${CSS}</style><h2>방문자 통계</h2><p class="mute">통계 파일을 열지 못했습니다. 통계용 비밀번호(GitHub 설정의 MG_PASSWORD)가 Management 비밀번호와 같은지 확인해 주세요.</p>`}
};
})();
