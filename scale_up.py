import os, time

v_stamp = str(int(time.time()))
open("version.json", "w").write('{"v":"' + v_stamp + '"}')

sw = """const C="fl-""" + v_stamp + """";
self.addEventListener("install",e=>{self.skipWaiting()});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.map(k=>caches.delete(k)))).then(()=>clients.claim()))});
self.addEventListener("fetch",e=>{if(e.request.method!=="GET")return;e.respondWith(fetch(e.request,{cache:"no-store"}).then(r=>{const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp));return r}).catch(()=>caches.match(e.request)))});"""
open("sw.js", "w").write(sw)

h = open("index.html").read()

# Add Search & Restore JSON UI to Legacy tab
old_leg = """<div class="card"><div class="row" style="justify-content:space-between"><button class="btn-s" onclick="exp()">Backup JSON</button><button class="btn-s" onclick="hardSync()">App Update</button><button class="btn-s" style="background:#163828;color:#fff" onclick="document.getElementById('pb').classList.toggle('hide')">Resilience Protocol</button></div>"""
new_leg = """<div class="card"><div class="row" style="justify-content:space-between"><button class="btn-s" onclick="exp()">Backup JSON</button><button class="btn-s" onclick="document.getElementById('impF').click()">Restore JSON</button><button class="btn-s" style="background:#163828;color:#fff" onclick="document.getElementById('pb').classList.toggle('hide')">Plan B</button><input type="file" id="impF" accept=".json" class="hide" onchange="imp(event)"></div>"""
h = h.replace(old_leg, new_leg)

h = h.replace("""<div class="card"><label>Generational Journal</label><div id="jl"></div></div>""",
"""<div class="card"><div class="row" style="justify-content:space-between;margin-bottom:8px"><label style="margin:0">Generational Records &amp; Journal</label><span class="sm" id="recCap">IndexedDB Active</span></div><input id="jSearch" oninput="rj()" placeholder="Search records, Bible books, prayers..." style="width:100%;padding:9px;border-radius:9px;border:1px solid #C5D4CE;margin-bottom:8px;font-size:.88rem"><div id="jl"></div></div>""")

# Add IndexedDB High-Capacity Engine, Search Filter, Restore JSON & Silent Auto-Updater
db_js = """
const APP_VER=\"""" + v_stamp + """\";
let idb=null;
function openIDB(){
  return new Promise(res=>{
    let req=indexedDB.open("AshibikhaLegacyDB",1);
    req.onupgradeneeded=e=>e.target.result.createObjectStore("store");
    req.onsuccess=e=>{idb=e.target.result;res(idb)};
    req.onerror=()=>res(null);
  });
}
async function saveIDB(data){
  try{
    localStorage.setItem('fl_v1',JSON.stringify(data));
  }catch(e){}
  if(!idb)await openIDB();
  if(idb){
    let tx=idb.transaction("store","readwrite");
    tx.objectStore("store").put(data,"state");
  }
}
async function loadIDB(){
  if(!idb)await openIDB();
  if(!idb)return null;
  return new Promise(res=>{
    let tx=idb.transaction("store","readonly");
    let r=tx.objectStore("store").get("state");
    r.onsuccess=()=>res(r.result||null);
    r.onerror=()=>res(null);
  });
}
function imp(ev){
  let f=ev.target.files[0];if(!f)return;
  let r=new FileReader();
  r.onload=e=>{
    try{
      let d=JSON.parse(e.target.result);
      if(d&&d.l){S=d;save();rd();rc();rj();rh();rl();rp();updHome();pushCloud(true);alert("Records restored & synced!")}
    }catch(err){alert("Invalid backup file")}
  };
  r.readAsText(f);
}
async function checkAutoUpdate(){
  try{
    let r=await fetch("./version.json?t="+Date.now(),{cache:"no-store"});
    let j=await r.json();
    let seen=localStorage.getItem("fl_ver");
    if(seen && j.v && seen!==j.v){
      localStorage.setItem("fl_ver",j.v);
      await hardSync();
    }else if(j.v){localStorage.setItem("fl_ver",j.v)}
  }catch(e){}
}
"""

h = h.replace("const save=()=>{localStorage.setItem('fl_v1',JSON.stringify(S))};", db_js + "\nconst save=()=>{saveIDB(S)};")
h = h.replace("let html=S.l.length?S.l.map(", "let q=(document.getElementById('jSearch')?document.getElementById('jSearch').value.toLowerCase():'');let list=q?S.l.filter(x=>(x.p+' '+x.t+' '+x.a).toLowerCase().includes(q)):S.l;let html=list.length?list.map(")
h = h.replace("function init(){", "async function init(){let bigS=await loadIDB();if(bigS&&bigS.ts>=(S.ts||0)){S=bigS}else{saveIDB(S)}checkAutoUpdate();setInterval(checkAutoUpdate,30000);")

open("index.html", "w").write(h)
os.system("git add version.json sw.js index.html && git commit -m \"Add silent auto-update, IndexedDB large storage & record search\" && git push")
print("AUTO_UPDATE_AND_INDEXEDDB_LIVE!")
