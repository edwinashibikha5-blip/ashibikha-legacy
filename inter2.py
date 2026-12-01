import os
lb, rb = chr(91), chr(93)
h = open("index.html").read()

h = h.replace("S.pulse=S.pulse||{};", "S.pulse=S.pulse||{};S.hub=S.hub||" + lb + rb + ";S.prays=S.prays||" + lb + rb + ";S.leads=S.leads||" + lb + "'','',''" + rb + ";")

old_rd = """function rd(){document.getElementById('dList').innerHTML=S.d.map((x,i)=>'<div class="chk" style="justify-content:space-between"><div><b>'+x.n+'</b><div class="sm">'+x.v.toLocaleString()+' KES</div></div><div class="row"><button class="btn-s" onclick="pd('+i+',1000)">-1k</button><button class="btn-s" style="background:#163828;color:#fff" onclick="pd('+i+',0)">Clear</button></div></div>').join('')}"""
new_rd = """function rd(){document.getElementById('dList').innerHTML=S.d.map((x,i)=>'<div class="chk" style="justify-content:space-between"><div><b>'+x.n+'</b><div class="sm">'+x.v.toLocaleString()+' KES</div></div><div class="row"><button class="btn-s" onclick="editFac('+i+')">Edit</button><button class="btn-s" onclick="pd('+i+',1000)">-1k</button><button class="btn-s" style="background:#163828;color:#fff" onclick="pd('+i+',0)">0</button></div></div>').join('')}
function editFac(i){let v=prompt('Enter current balance (KES) for '+S.d"""+lb+"""i"""+rb+""".n+':',S.d"""+lb+"""i"""+rb+""".v);if(v!==null&&!isNaN(+v)){S.d"""+lb+"""i"""+rb+""".v=Math.max(0,+v);save();rd();pushCloud(false)}}
function addFac(){let n=prompt('Facility or Goal name:');if(!n)return;let v=+(prompt('Current balance (KES):','0')||0);S.d.push({n,v});save();rd();pushCloud(false)}
function chgPin(){let p=document.getElementById('newPin').value.trim();if(p.length!==4||isNaN(+p))return alert('Enter 4 digits');S.pin=p;save();document.getElementById('newPin').value='';alert('Family PIN updated!')}
function addLog(){let t=document.getElementById('ordTxt').value.trim();if(!t)return;S.hub.unshift({d:new Date().toLocaleDateString(),t,ok:false});save();document.getElementById('ordTxt').value='';rh();pushCloud(false)}
function togHub(i){S.hub"""+lb+"""i"""+rb+""".ok=!S.hub"""+lb+"""i"""+rb+""".ok;save();rh();pushCloud(false)}
function rh(){document.getElementById('hubList').innerHTML=S.hub.length?S.hub.map((x,i)=>'<div class="chk" style="justify-content:space-between" onclick="togHub('+i+')"><span style="'+(x.ok?'text-decoration:line-through;opacity:.6':'')+'">'+x.t+' <span class="sm">('+x.d+')</span></span><b>'+(x.ok?'Done':'Open')+'</b></div>').join(''):'<div class="sm">No orders or materials logged yet.</div>'}
function svLeads(){S.leads="""+lb+"""document.getElementById('lead1').value,document.getElementById('lead2').value,document.getElementById('lead3').value"""+rb+""";save();pushCloud(false)}
function rl(){"""+lb+"""'lead1','lead2','lead3'"""+rb+""".forEach((id,i)=>{let el=document.getElementById(id);if(el)el.value=(S.leads||"""+lb+rb+""")"""+lb+"""i"""+rb+"""||''})}
function resetSun(){"""+lb+"""'m4','m5','m6'"""+rb+""".forEach(id=>{S.chk"""+lb+"""id"""+rb+"""=false;let el=document.getElementById(id);if(el)el.checked=false});save();pushCloud(false);alert('Sunday checklist ready!')}
function addPray(){let t=document.getElementById('prIn').value.trim();if(!t)return;S.prays.unshift({d:new Date().toLocaleDateString(),t,ans:false});save();document.getElementById('prIn').value='';rp();pushCloud(false)}
function ansPray(i){S.prays"""+lb+"""i"""+rb+""".ans=!S.prays"""+lb+"""i"""+rb+""".ans;save();rp();pushCloud(false)}
function rp(){document.getElementById('prList').innerHTML=S.prays.length?S.prays.map((x,i)=>'<div class="chk" style="justify-content:space-between" onclick="ansPray('+i+')"><div><div style="'+(x.ans?'color:#163828;font-weight:700':'')+'">'+x.t+'</div><div class="sm">'+x.d+'</div></div><span class="pill">'+(x.ans?'Answered 🙏':'Praying')+'</span></div>').join(''):'<div class="sm">Add your first shared family prayer request above.</div>'}"""

h = h.replace(old_rd, new_rd)
h = h.replace("rd();rc();rj();updHome();startLiveSync()", "rd();rc();rj();rh();rl();rp();updHome();startLiveSync()")
h = h.replace("S=remote;save();rd();rc();rj();updHome();", "S=remote;save();rd();rc();rj();rh();rl();rp();updHome();")

open("index.html", "w").write(h)
os.system("git add index.html && git commit -m \"Add full interactive vault, studio logbook, ministry leads & prayer wall\" && git push")
print("ALL_INTERACTIVE_FEATURES_LIVE!")
