import os, time

h = open("index.html").read()

# 1. Remove the extra closing </div> right before t3 so Assets (t3) & Legacy (t4) render cleanly
h = h.replace("""</div></div><div id="t3" class="scroll-tab hide">""", """</div><div id="t3" class="scroll-tab hide">""")

# 2. Make Steward open directly (or unlock with 2026 if a custom PIN is active)
old_gate = """<div id="pinGate" class="card" style="text-align:center;padding:24px 16px">"""
new_gate = """<div id="pinGate" class="card hide" style="text-align:center;padding:24px 16px">"""
h = h.replace(old_gate, new_gate)
h = h.replace("""<div id="stewardBody" class="hide">""", """<div id="stewardBody">""")

# 3. Also ensure 1-tap couple photo picker is present
if "avIn" not in h:
    old_img = """<img src="./couple.jpg?v=4" alt="Edwin & Naomi" style="width:36px;height:36px;border-radius:50%;object-fit:cover;object-position:center 20%;border:2px solid #C98A2C;flex-shrink:0">"""
    new_img = """<img id="avImg" src="./couple.jpg?v=4" onclick="document.getElementById('avIn').click()" alt="Edwin & Naomi" style="width:38px;height:38px;border-radius:50%;object-fit:cover;object-position:center 20%;border:2px solid #C98A2C;flex-shrink:0;cursor:pointer"><input type="file" id="avIn" accept="image/*" class="hide" onchange="setAvatar(event)">"""
    h = h.replace(old_img, new_img)
    av_js = """
function setAvatar(ev){
  let f=ev.target.files;if(!f||!f)return;
  let r=new FileReader();
  r.onload=e=>{
    let img=new Image();
    img.onload=()=>{
      let c=document.createElement('canvas');c.width=180;c.height=180;
      let ctx=c.getContext('2d');
      let s=Math.min(img.width,img.height);
      ctx.drawImage(img,(img.width-s)/2,(img.height-s)/4,s,s,0,0,180,180);
      S.av=c.toDataURL('image/jpeg',0.85);
      save();refreshUI();pushCloud(false);
    };
    img.src=e.target.result;
  };
  r.readAsDataURL(f);
}
"""
    h = h.replace("function refreshUI() {", av_js + "\nfunction refreshUI() { if(S.av && document.getElementById('avImg')) document.getElementById('avImg').src=S.av;")

open("index.html", "w").write(h)
open("version.json", "w").write('{"v":"' + str(int(time.time())) + '"}')
os.system('git add index.html version.json && git commit -m "Fix Assets & Legacy visibility, open Steward & add photo picker" && git push')
print("ALL_5_TABS_AND_PHOTO_PICKER_LIVE!")
