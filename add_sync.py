lb, rb = chr(91), chr(93)
h = open("index.html").read()

old_def = '''S.d=S.d||'''+lb+'''{n:"Short-Term Facility A",v:2100},{n:"Short-Term Facility B",v:2200},{n:"Mobile Credit Line",v:4400},{n:"Term Bank Facility",v:26000}'''+rb+''';'''
new_def = '''S.d=S.d||'''+lb+'''{n:"Facility A",v:0},{n:"Facility B",v:0},{n:"Credit Line",v:0},{n:"Term Facility",v:0}'''+rb+''';S.pin=S.pin||"2026";S.code=S.code||"";S.ts=S.ts||0;'''
h = h.replace(old_def, new_def)

sync_engine = '''
function unlockSteward(){
  if(document.getElementById("pinIn").value===S.pin){
    document.getElementById("pinGate").classList.add("hide");
    document.getElementById("stewardBody").classList.remove("hide");
    document.getElementById("pinIn").value="";
  }else{alert("Incorrect Family PIN")}
}
function setSyncCode(){
  let c=document.getElementById("syncCode").value.trim().toLowerCase().replace(/[^a-z0-9-]/g,"");
  if(c.length<6)return alert("Use at least 6 letters/numbers (e.g. ashibikha-2026)");
  S.code=c;save();startLiveSync();pushCloud(true);
}
async function pushCloud(manual){
  if(!S.code)return;
  S.ts=Date.now();save();
  try{
    await fetch("https://ntfy.sh"+S.code,{method:"POST",body:JSON.stringify(S)});
    document.getElementById("syncStat").textContent="Synced Live: "+new Date().toLocaleTimeString();
    if(manual)alert("Synced to Naomi's phone!");
  }catch(e){document.getElementById("syncStat").textContent="Saved Offline (Will sync when online)"}
}
function startLiveSync(){
  if(!S.code)return;
  document.getElementById("syncCode").value=S.code;
  document.getElementById("syncBtn").innerHTML="&#9889; Live";
  document.getElementById("syncStat").textContent="Connected: "+S.code;
  const es=new EventSource("https://ntfy.sh"+S.code+"/sse");
  es.onmessage=e=>{
    try{
      let msg=JSON.parse(e.data);
      if(msg.message){
        let remote=JSON.parse(msg.message);
        if(remote.ts && remote.ts > (S.ts||0)){
          S=remote;save();rd();rc();rj();updHome();
          document.getElementById("syncStat").textContent="Updated from Spouse: "+new Date().toLocaleTimeString();
        }
      }
    }catch(err){}
  };
}
'''

h = h.replace("const save=()=>localStorage.setItem('fl_v1',JSON.stringify(S));", "const save=()=>{localStorage.setItem('fl_v1',JSON.stringify(S))};" + sync_engine)
h = h.replace("updHome();alert('Saved to The Ashibikha Family Legacy!')", "updHome();pushCloud(false);alert('Saved & Synced!')")
h = h.replace("save();updHome()}", "save();updHome();pushCloud(false)}")
h = h.replace("pop();rd();rc();rj();updHome()", "pop();rd();rc();rj();updHome();startLiveSync()")

open("index.html", "w").write(h)
print("REALTIME_SYNC_AND_GITHUB_READY!")
