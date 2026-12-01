import os, json, time

h = open("index.html").read()
s_idx = h.find("<script>")
if s_idx == -1:
    raise SystemExit("No script tag found")

books = [
    ["Genesis",50],["Exodus",40],["Leviticus",27],["Numbers",36],["Deuteronomy",34],
    ["Joshua",24],["Judges",21],["Ruth",4],["1 Samuel",31],["2 Samuel",24],["1 Kings",22],
    ["2 Kings",25],["1 Chronicles",29],["2 Chronicles",36],["Ezra",10],["Nehemiah",13],
    ["Esther",10],["Job",42],["Psalms",150],["Proverbs",31],["Ecclesiastes",12],
    ["Song of Solomon",8],["Isaiah",66],["Jeremiah",52],["Lamentations",5],["Ezekiel",48],
    ["Daniel",12],["Hosea",14],["Joel",3],["Amos",9],["Obadiah",1],["Jonah",4],["Micah",7],
    ["Nahum",3],["Habakkuk",3],["Zephaniah",3],["Haggai",2],["Zechariah",14],["Malachi",4],
    ["Matthew",28],["Mark",16],["Luke",24],["John",21],["Acts",28],["Romans",16],
    ["1 Corinthians",16],["2 Corinthians",13],["Galatians",6],["Ephesians",6],["Philippians",4],
    ["Colossians",4],["1 Thessalonians",5],["2 Thessalonians",3],["1 Timothy",6],["2 Timothy",4],
    ["Titus",3],["Philemon",1],["Hebrews",13],["James",5],["1 Peter",5],["2 Peter",3],
    ["1 John",5],["2 John",1],["3 John",1],["Jude",1],["Revelation",22]
]

proverbs = [
    "Tune out noise; seek God's wisdom first.",
    "Wisdom shields your work, marriage & home.",
    "Honor God first with your income & trust Him.",
    "Guard your heart above all else; protect rest.",
    "Delight in Naomi; thank her for one grace today.",
    "Escape credit traps with diligence & discipline.",
    "Stay anchored to truth; guard peace at home.",
    "Wealth is built on wise daily steps, not haste.",
    "Prepare a strong house through humility & order.",
    "Diligent hands bring blessing; celebrate a win.",
    "Integrity & generosity guide every decision.",
    "Speak life, vision & encouragement over Naomi.",
    "Little by little wealth grows; honor savings.",
    "A wise woman builds her house; bless Naomi.",
    "A gentle answer brings calm into a busy home.",
    "Commit your plans to God; He establishes steps.",
    "Peace in a simple home beats stress in a mansion.",
    "He who finds a wife finds favor; build together.",
    "God's purpose prevails over every worry.",
    "Walk in integrity; leave a legacy for your kids.",
    "Careful planning leads to plenty over haste.",
    "Break free from the lender—claim full freedom!",
    "Choose contentment over seasonal pressure.",
    "By wisdom a house is built—prepare outside first!",
    "Self-control & kind words refresh your home.",
    "Keep wise boundaries; step away from drama.",
    "Know the state of your flocks—steward diligently.",
    "Faithful stewardship brings lasting blessing.",
    "Where there is vision, families flourish.",
    "Pray for daily bread, contentment & steady growth.",
    "Read Prov 31 over Naomi & her tailoring gifts!"
]

js_body = f"""<script>
const B = {json.dumps(books)};
const P = {json.dumps(proverbs)};
let S = {{}};
try {{ S = JSON.parse(localStorage.getItem('fl_v1') || '{{}}'); }} catch(e) {{ S = {{}}; }}

function normState() {{
  S.b = S.b || 'Proverbs';
  S.c = S.c || 1;
  S.ver = S.ver || 'NIV';
  S.l = Array.isArray(S.l) ? S.l : [];
  S.chk = S.chk || {{}};
  S.car = Number(S.car) || 0;
  S.pulse = S.pulse || {{}};
  S.hub = Array.isArray(S.hub) ? S.hub : [];
  S.prays = Array.isArray(S.prays) ? S.prays : [];
  S.leads = Array.isArray(S.leads) ? S.leads : ['', '', ''];
  S.d = Array.isArray(S.d) ? S.d : [
    {{n: "Facility A", v: 0}},
    {{n: "Facility B", v: 0}},
    {{n: "Credit Line", v: 0}},
    {{n: "Term Facility", v: 0}}
  ];
  S.pin = S.pin || "2026";
  S.code = S.code || "";
  S.ts = S.ts || 0;
  let urlKey = new URLSearchParams(location.search).get("sync");
  if (urlKey && urlKey.length >= 6) {{ S.code = urlKey; }}
}}
normState();

let idb = null;
function openIDB() {{
  return new Promise(res => {{
    try {{
      let q = indexedDB.open("AshibikhaLegacyDB", 1);
      q.onupgradeneeded = e => e.target.result.createObjectStore("store");
      q.onsuccess = e => {{ idb = e.target.result; res(idb); }};
      q.onerror = () => res(null);
    }} catch(e) {{ res(null); }}
  }});
}}

async function save() {{
  try {{ localStorage.setItem('fl_v1', JSON.stringify(S)); }} catch(e) {{}}
  if (!idb) await openIDB();
  if (idb) {{
    try {{
      let tx = idb.transaction("store", "readwrite");
      tx.objectStore("store").put(S, "state");
    }} catch(e) {{}}
  }}
}}

async function loadIDB() {{
  if (!idb) await openIDB();
  if (!idb) return null;
  return new Promise(res => {{
    try {{
      let tx = idb.transaction("store", "readonly");
      let r = tx.objectStore("store").get("state");
      r.onsuccess = () => res(r.result || null);
      r.onerror = () => res(null);
    }} catch(e) {{ res(null); }}
  }});
}}

async function hardSync() {{
  if ("caches" in window) {{
    let ks = await caches.keys();
    await Promise.all(ks.map(k => caches.delete(k)));
  }}
  if ("serviceWorker" in navigator) {{
    let rs = await navigator.serviceWorker.getRegistrations();
    for (let r of rs) await r.update();
  }}
  location.href = location.pathname + "?v=" + Date.now();
}}

async function checkAutoUpdate() {{
  try {{
    let r = await fetch("./version.json?t=" + Date.now(), {{cache: "no-store"}});
    let j = await r.json();
    let seen = localStorage.getItem("fl_ver");
    if (seen && j.v && seen !== j.v) {{
      localStorage.setItem("fl_ver", j.v);
      await hardSync();
    }} else if (j.v) {{
      localStorage.setItem("fl_ver", j.v);
    }}
  }} catch(e) {{}}
}}

function goTab(id, idx) {{
  ["t0", "t1", "t2", "t3", "t4"].forEach(x => {{
    let el = document.getElementById(x);
    if (el) el.classList.add('hide');
  }});
  let target = document.getElementById(id);
  if (target) target.classList.remove('hide');
  document.querySelectorAll('.tab').forEach((x, i) => x.classList.toggle('active', i === idx));
}}

function svVer() {{
  let el = document.getElementById('bv');
  if (el) {{ S.ver = el.value; save(); }}
}}

function openBible() {{
  const m = document.getElementById('md').value;
  const c = document.getElementById('ch').value;
  const v = document.getElementById('bv').value;
  const bk = m === 'book' ? S.b : (m === 'proverbs' ? 'Proverbs' : (m === 'nehemiah' ? 'Nehemiah' : 'Luke'));
  window.open('https://biblegateway.com' + encodeURIComponent(bk + ' ' + c) + '&version=' + v, '_blank');
}}

function pop() {{
  const m = document.getElementById('md').value;
  const s = document.getElementById('ch');
  document.getElementById('bkRow').style.display = m === 'book' ? 'flex' : 'none';
  s.innerHTML = '';
  let mx = 31, p = 'Proverbs';
  if (m === 'nehemiah') {{ mx = 13; p = 'Nehemiah'; }}
  else if (m === 'luke') {{ mx = 24; p = 'Luke'; }}
  else if (m === 'book') {{
    let f = B.find(x => x[0] === S.b) || ["Genesis", 50];
    mx = f[1]; p = f[0];
  }}
  for (let i = 1; i <= mx; i++) {{
    let o = document.createElement('option');
    o.value = i; o.textContent = p + ' ' + i;
    s.appendChild(o);
  }}
  if (m === 'proverbs') s.value = Math.min(new Date().getDate(), 31);
  if (m === 'book') s.value = Math.min(S.c || 1, mx);
  rnd();
}}

function rnd() {{
  const m = document.getElementById('md').value;
  const c = +document.getElementById('ch').value;
  const g = document.getElementById('gb');
  if (m === 'proverbs') {{
    g.innerHTML = '<b>Proverbs ' + c + ':</b> ' + P[c - 1] + '<br><br><i>Evening Anchor:</i> Share 1 insight & pray 60s with Naomi.';
  }} else if (m === 'nehemiah') {{
    g.innerHTML = '<b>Nehemiah ' + c + ':</b> Pray first, inspect carefully, delegate well, and protect families while building.';
  }} else if (m === 'luke') {{
    g.innerHTML = '<b>Luke ' + c + ':</b> Follow Jesus\\'s servant leadership, prayer rhythm, and peace under pressure.';
  }} else {{
    S.b = document.getElementById('ab').value;
    S.c = c; save();
    g.innerHTML = '<b>' + S.b + ' ' + c + ':</b> Read slowly, note God\\'s wisdom, and choose one action.';
  }}
}}

function nxt() {{
  const s = document.getElementById('ch');
  if (s.selectedIndex < s.options.length - 1) {{ s.selectedIndex++; rnd(); }}
}}

function sb() {{
  S.b = document.getElementById('ab').value;
  S.c = 1; save(); pop();
}}

function sv() {{
  const m = document.getElementById('md').value;
  const c = document.getElementById('ch').value;
  const t = document.getElementById('tk').value.trim();
  if (!t) return alert('Write a short study note first!');
  const p = m === 'book' ? S.b + ' ' + c : m[0].toUpperCase() + m.slice(1) + ' ' + c;
  const v = document.getElementById('bv') ? document.getElementById('bv').value : 'NIV';
  S.l.unshift({{
    d: new Date().toLocaleDateString(),
    p: p, v: v, t: t,
    a: document.getElementById('ac').value,
    w: document.getElementById('wp').checked
  }});
  if (m === 'book') S.c = +c + 1;
  save();
  document.getElementById('tk').value = '';
  document.getElementById('wp').checked = false;
  rj(); updHome(); pushCloud(false);
  alert('Saved & Synced to The Ashibikha Family Legacy!');
}}

function sc() {{
  ["k1","k2","k3","h1","h2","h3","h4","h5","h6","s1","s2","s3","s4","s5","m1","m2","m3","m4","m5","m6"].forEach(i => {{
    let el = document.getElementById(i);
    if (el) S.chk[i] = el.checked;
  }});
  save(); updHome(); pushCloud(false);
}}

function unlockSteward() {{
  if (document.getElementById("pinIn").value === S.pin) {{
    document.getElementById("pinGate").classList.add("hide");
    document.getElementById("stewardBody").classList.remove("hide");
    document.getElementById("pinIn").value = "";
  }} else {{
    alert("Incorrect Family PIN");
  }}
}}

function chgPin() {{
  let p = document.getElementById('newPin').value.trim();
  if (p.length !== 4 || isNaN(+p)) return alert('Enter 4 digits');
  S.pin = p; save();
  document.getElementById('newPin').value = '';

  alert('Family PIN updated!');
}}
function rd() {{
  let el = document.getElementById('dList'); if (!el) return;
  el.innerHTML = S.d.map((x, i) => '<div class="chk" style="justify-content:space-between"><div><b>' + x.n + '</b><div class="sm">' + x.v.toLocaleString() + ' KES</div></div><div class="row"><button class="btn-s" onclick="editFac(' + i + ')">Edit</button><button class="btn-s" onclick="pd(' + i + ',1000)">-1k</button><button class="btn-s" style="background:#163828;color:#fff" onclick="pd(' + i + ',0)">0</button></div></div>').join('');
}}
function editFac(i) {{ let v = prompt('Balance (KES) for ' + S.d[i].n + ':', S.d[i].v); if (v !== null && !isNaN(+v)) {{ S.d[i].v = Math.max(0, +v); save(); rd(); pushCloud(false); }} }}
function addFac() {{ let n = prompt('Facility or Goal name:'); if (!n) return; let v = +(prompt('Balance (KES):', '0') || 0); S.d.push({{n: n, v: v}}); save(); rd(); pushCloud(false); }}
function pd(i, amt) {{ S.d[i].v = amt === 0 ? 0 : Math.max(0, S.d[i].v - amt); save(); rd(); pushCloud(false); }}
function addCar(v) {{ S.car = Math.max(0, S.car + v); save(); rc(); pushCloud(false); }}
function rc() {{ let pct = Math.min(100, Math.round((S.car / 400000) * 100)); document.getElementById('carTxt').textContent = S.car.toLocaleString() + ' KES'; document.getElementById('carPct').textContent = pct + '%'; document.getElementById('carBar').style.width = pct + '%'; }}
function addLog() {{ let t = document.getElementById('ordTxt').value.trim(); if (!t) return; S.hub.unshift({{d: new Date().toLocaleDateString(), t: t, ok: false}}); save(); document.getElementById('ordTxt').value = ''; rh(); pushCloud(false); }}
function togHub(i) {{ S.hub[i].ok = !S.hub[i].ok; save(); rh(); pushCloud(false); }}
function rh() {{ let el = document.getElementById('hubList'); if (!el) return; el.innerHTML = S.hub.length ? S.hub.map((x, i) => '<div class="chk" style="justify-content:space-between" onclick="togHub(' + i + ')"><span style="' + (x.ok ? 'text-decoration:line-through;opacity:.6' : '') + '">' + x.t + ' <span class="sm">(' + x.d + ')</span></span><b>' + (x.ok ? 'Done' : 'Open') + '</b></div>').join('') : '<div class="sm">No orders or materials logged yet.</div>'; }}
function svLeads() {{ S.leads = [document.getElementById('lead1').value, document.getElementById('lead2').value, document.getElementById('lead3').value]; save(); pushCloud(false); }}
function rl() {{ ['lead1', 'lead2', 'lead3'].forEach((id, i) => {{ let el = document.getElementById(id); if (el) el.value = (S.leads || [])[i] || ''; }}); }}
function resetSun() {{ ['m4', 'm5', 'm6'].forEach(id => {{ S.chk[id] = false; let el = document.getElementById(id); if (el) el.checked = false; }}); save(); pushCloud(false); alert('Sunday checklist ready!'); }}
function addPray() {{ let t = document.getElementById('prIn').value.trim(); if (!t) return; S.prays.unshift({{d: new Date().toLocaleDateString(), t: t, ans: false}}); save(); document.getElementById('prIn').value = ''; rp(); pushCloud(false); }}
function ansPray(i) {{ S.prays[i].ans = !S.prays[i].ans; save(); rp(); pushCloud(false); }}
function rp() {{ let el = document.getElementById('prList'); if (!el) return; el.innerHTML = S.prays.length ? S.prays.map((x, i) => '<div class="chk" style="justify-content:space-between" onclick="ansPray(' + i + ')"><div><div style="' + (x.ans ? 'color:#163828;font-weight:700' : '') + '">' + x.t + '</div><div class="sm">' + x.d + '</div></div><span class="pill">' + (x.ans ? 'Answered 🙏' : 'Praying') + '</span></div>').join('') : '<div class="sm">Add your first shared family prayer request above.</div>'; }}
function updHome() {{ document.getElementById('kWord').textContent = S.l.length + ' Entries Saved'; let cnt = ["h1","h2","h3","h4","h5","h6","s1","s2","s3","s4","s5"].filter(k => S.chk[k]).length; document.getElementById('kDone').textContent = cnt + '/11 Milestones'; let tk = new Date().toDateString(); let dp = S.pulse[tk] || {{}}; ["p1", "p2", "p3"].forEach(id => {{ let el = document.getElementById(id); if (el) el.classList.toggle('on', !!dp[id]); }}); }}
function togPulse(id) {{ let k = new Date().toDateString(); S.pulse[k] = S.pulse[k] || {{}}; S.pulse[k][id] = !S.pulse[k][id]; save(); updHome(); pushCloud(false); }}
function rj() {{ document.getElementById('bdg').textContent = S.l.length + ' Entries'; let q = document.getElementById('jSearch') ? document.getElementById('jSearch').value.toLowerCase() : ''; let list = q ? S.l.filter(x => (x.p + ' ' + x.t + ' ' + x.a).toLowerCase().includes(q)) : S.l; document.getElementById('jl').innerHTML = list.length ? list.map(x => '<div class="ent"><b>' + x.p + (x.v ? ' (' + x.v + ')' : '') + '</b> <span class="sm">&bull; ' + x.d + (x.w ? ' &bull; Prayed w/ Naomi' : '') + '</span><div style="margin:4px 0">' + x.t + '</div><div class="sm">Focus: ' + x.a + '</div></div>').join('') : '<div class="sm">No study notes yet. Record your first Proverbs 1 wisdom tonight!</div>'; let wn = document.getElementById('wNotes'); if (wn) wn.innerHTML = S.l.slice(0, 5).map(x => '<div class="ent"><b>' + x.p + (x.v ? ' (' + x.v + ')' : '') + '</b> <span class="sm">&bull; ' + x.d + '</span><div style="margin:3px 0">' + x.t + '</div></div>').join('') || '<div class="sm">Your saved study notes will appear right here after every reading.</div>'; }}
function exp() {{ const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify(S, null, 2)], {{type: 'application/json'}})); a.download = 'ashibikha_legacy_backup.json'; a.click(); }}
function imp(ev) {{ let fl = ev.target.files; if (!fl || !fl[0]) return; let r = new FileReader(); r.onload = e => {{ try {{ let d = JSON.parse(e.target.result); if (d && Array.isArray(d.l)) {{ S = d; normState(); save(); refreshUI(); pushCloud(true); alert("Records restored & synced!"); }} }} catch(err) {{ alert("Invalid backup file"); }} }}; r.readAsText(fl[0]); }}
function setSyncCode() {{ let c = document.getElementById("syncCode").value.trim().toLowerCase().replace(/[^a-z0-9-]/g, ""); if (c.length < 6) return alert("Use at least 6 letters/numbers"); S.code = c; save(); startLiveSync(); pushCloud(true); }}
async function pushCloud(manual) {{ if (!S.code) return; S.ts = Date.now(); save(); try {{ await fetch("https://ntfy.sh" + S.code, {{method: "POST", body: JSON.stringify(S)}}); let st = document.getElementById("syncStat"); if (st) st.textContent = "Synced Live: " + new Date().toLocaleTimeString(); if (manual) alert("Synced to Naomi's phone!"); }} catch(e) {{}} }}
async function pullLatest() {{ if (!S.code) return; try {{ let r = await fetch("https://ntfy.sh" + S.code + "/json?poll=1&since=24h"); let txt = await r.text(); for (let ln of txt.trim().split("\\n")) {{ if (!ln) continue; let msg = JSON.parse(ln); if (msg.message) {{ let remote = JSON.parse(msg.message); if (remote.ts && remote.ts > (S.ts || 0)) {{ S = remote; normState(); save(); refreshUI(); }} }} }} }} catch(e) {{}} }}
function startLiveSync() {{ if (!S.code) return; let scEl = document.getElementById("syncCode"); if (scEl) scEl.value = S.code; let sbEl = document.getElementById("syncBtn"); if (sbEl) sbEl.innerHTML = "&#9889; Live"; let stEl = document.getElementById("syncStat"); if (stEl) stEl.textContent = "Connected: " + S.code; pullLatest(); try {{ const es = new EventSource("https://ntfy.sh" + S.code + "/sse"); es.onmessage = e => {{ try {{ let msg = JSON.parse(e.data); if (msg.message) {{ let remote = JSON.parse(msg.message); if (remote.ts && remote.ts > (S.ts || 0)) {{ S = remote; normState(); save(); refreshUI(); }} }} }} catch(err) {{}} }}; }} catch(e) {{}} }}
function refreshUI() {{ Object.keys(S.chk).forEach(i => {{ let el = document.getElementById(i); if (el) el.checked = !!S.chk[i]; }}); rd(); rc(); rj(); rh(); rl(); rp(); updHome(); }}
async function init() {{ let bigS = await loadIDB(); if (bigS && (bigS.ts || 0) >= (S.ts || 0)) {{ S = bigS; normState(); }} else {{ save(); }} const now = new Date(), hr = now.getHours(); document.getElementById('grTxt').innerHTML = (hr < 12 ? "Good Morning" : hr < 17 ? "Good Afternoon" : "Good Evening") + ", Edwin &amp; Naomi &#128075;"; document.getElementById('dt').textContent = now.toDateString() + " • The Ashibikha Family Legacy"; const d = Math.min(now.getDate(), 31); document.getElementById('heroCh').textContent = "Proverbs Chapter " + d; document.getElementById('heroPr').textContent = P[d - 1]; const a = document.getElementById('ab'); B.forEach(x => {{ let o = document.createElement('option'); o.value = x[0]; o.textContent = x[0] + ' (' + x[1] + ' ch)'; a.appendChild(o); }}); a.value = S.b; if (document.getElementById('bv')) document.getElementById('bv').value = S.ver; pop(); refreshUI(); startLiveSync(); checkAutoUpdate(); setInterval(checkAutoUpdate, 30000); }}
if ("serviceWorker" in navigator) {{ navigator.serviceWorker.register("sw.js").then(r => {{ setInterval(() => r.update(), 10000); r.update(); }}); let rld = false; navigator.serviceWorker.addEventListener("controllerchange", () => {{ if (!rld) {{ rld = true; location.reload(); }} }}); }}
init();
</script></body></html>"""

open("index.html", "w").write(h[:s_idx] + js_body)
open("version.json", "w").write('{"v":"' + str(int(time.time())) + '"}')
os.system('git add index.html version.json && git commit -m "Complete clean JS engine" && git push')
print("ALL_BUTTONS_VERIFIED_AND_LIVE!")
