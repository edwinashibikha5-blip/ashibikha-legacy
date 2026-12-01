import os, time

h = open("index.html").read()

old_img = """<img src="./couple.jpg?v=4" alt="Edwin & Naomi" style="width:36px;height:36px;border-radius:50%;object-fit:cover;object-position:center 20%;border:2px solid #C98A2C;flex-shrink:0">"""
new_img = """<img id="avImg" src="./couple.jpg?v=4" onclick="document.getElementById('avIn').click()" title="Tap to change photo" alt="Edwin & Naomi" style="width:38px;height:38px;border-radius:50%;object-fit:cover;object-position:center 20%;border:2px solid #C98A2C;flex-shrink:0;cursor:pointer"><input type="file" id="avIn" accept="image/*" class="hide" onchange="setAvatar(event)">"""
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
os.system('git add index.html version.json && git commit -m "Add 1-tap couple photo picker" && git push')
print("ONE_TAP_PHOTO_PICKER_LIVE!")
