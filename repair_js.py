import os, time

h = open("index.html").read()

# 1. Bust couple.jpg cache to v=2
h = h.replace("couple.jpg?v=1", "couple.jpg?v=2")

# 2. Repair the IndexedDB & file-import syntax cleanly
bad_block_start = h.find("const APP_VER=")
bad_block_end = h.find("const save=")
if bad_block_start != -1 and bad_block_end != -1:
    clean_db = """let idb=null;
function openIDB(){return new Promise(res=>{try{let q=indexedDB.open("AshibikhaLegacyDB",1);q.onupgradeneeded=e=>e.target.result.createObjectStore("store");q.onsuccess=e=>{idb=e.target.result;res(idb)};q.onerror=()=>res(null)}catch(e){res(null)}})}
async function saveIDB(d){try{localStorage.setItem('fl_v1',JSON.stringify(d))}catch(e){}if(!idb)await openIDB();if(idb){let tx=idb.transaction("store","readwrite");tx.objectStore("store").put(d,"state")}}
async function loadIDB(){if(!idb)await openIDB();if(!idb)return null;return new Promise(res=>{let tx=idb.transaction("store","readonly");let r=tx.objectStore("store").get("state");r.onsuccess=()=>res(r.result||null);r.onerror=()=>res(null)})}
function imp(ev){let fl=ev.target.files;if(!fl||!fl[0])return;let r=new FileReader();r.onload=e=>{try{let d=JSON.parse(e.target.result);if(d&&d.l){S=d;save();rd();rc();rj();rh();rl();rp();updHome();pushCloud(true);alert("Records restored & synced!")}}catch(err){alert("Invalid backup file")}};r.readAsText(fl[0])}
async function checkAutoUpdate(){try{let r=await fetch("./version.json?t="+Date.now(),{cache:"no-store"});let j=await r.json();let seen=localStorage.getItem("fl_ver");if(seen&&j.v&&seen!==j.v){localStorage.setItem("fl_ver",j.v);await hardSync()}else if(j.v){localStorage.setItem("fl_ver",j.v)}}catch(e){}}
"""
    h = h[:bad_block_start] + clean_db + h[bad_block_end:]

v_stamp = str(int(time.time()))
open("version.json", "w").write('{"v":"' + v_stamp + '"}')
open("index.html", "w").write(h)
os.system("git add couple.jpg index.html version.json && git commit -m \"Fix JS syntax & update couple avatar\" && git push")
print("REPAIRED_AND_LIVE!")
