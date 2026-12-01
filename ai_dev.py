import os, time

h = open("index.html").read()

s_t1 = h.find('<div id="t1" class="scroll-tab hide">')
e_t1 = h.find('<div id="t2" class="scroll-tab hide">')

new_t1 = """<div id="t1" class="scroll-tab hide">
<div class="card">
  <div class="row" style="justify-content:space-between;margin-bottom:6px"><label style="margin:0">Scripture &amp; Bible Version</label><select id="bv" onchange="svVer()" style="width:auto;margin:0;padding:5px 9px;font-size:.82rem"><option value="NIV">NIV</option><option value="NKJV">NKJV</option><option value="ESV">ESV</option><option value="NLT">NLT</option><option value="KJV">KJV</option><option value="SUV">Swahili (SUV)</option></select></div>
  <select id="md" onchange="pop()"><option value="proverbs">Proverbs (31-Day Wisdom)</option><option value="nehemiah">Nehemiah (Builder &amp; Leader)</option><option value="luke">Luke (Servant Leadership)</option><option value="book">All 66 Books (Chapter-by-Chapter)</option></select>
  <div class="row" id="bkRow" style="display:none"><select id="ab" onchange="sb()"></select></div>
  <div class="row"><select id="ch" onchange="rnd()"></select><button class="btn-s" style="margin-bottom:10px" onclick="nxt()">Next &rarr;</button></div>
  <div class="verse-card" id="gb"></div>
  <div class="row" style="justify-content:space-between"><button class="btn-s" style="background:#163828;color:#fff" onclick="openBible()">Read Full Chapter &#8599;</button><button class="btn-s" onclick="genAI(true)">&#10024; New Angle</button></div>
</div>
<div class="card" style="background:#FAF9F5;border-left:4px solid #163828">
  <div class="row" style="justify-content:space-between;margin-bottom:6px"><label style="margin:0">&#10024; Offline Devotional AI Helper</label><button class="btn-s" onclick="useAI()">+ Add to Notes</button></div>
  <div id="aiBox" style="font-size:.86rem;line-height:1.48;color:#132638"></div>
</div>
<div class="card">
  <div class="chk" style="background:#FDF8EE;border-color:#C98A2C"><input type="checkbox" id="readFull"><span><b>I have read the full chapter</b> (Required before saving)</span></div>
  <label>My Study Notes &amp; Takeaway</label>
  <textarea id="tk" placeholder="Write what God spoke to you after reading the full chapter..."></textarea>
  <label>Kingdom Focus</label>
  <select id="ac"><option>Marriage &amp; Family Covenant</option><option>Generational Stewardship</option><option>Ministry &amp; Team Excellence</option><option>Homestead &amp; Enterprise Vision</option><option>Rest &amp; Gratitude</option></select>
  <div class="chk"><input type="checkbox" id="wp"><span>Shared notes &amp; prayed with Naomi</span></div>
  <button class="btn" onclick="sv()">Save Study Notes to Legacy</button>
</div>
<div class="card"><label>Recent Short Study Notes</label><div id="wNotes"></div></div>
</div>
"""

h = h[:s_t1] + new_t1 + h[e_t1:]

ai_js = """
let aiIdx = 0;
let lastAI = "";
const AI_ANGLES = [
  {tag:"Marriage & Family Covenant", q:"What truth in this chapter strengthens love, patience, and unity between Edwin and Naomi?", act:"Speak one affirming blessing over Naomi and your children tonight.", pr:"Lord, anchor our marriage and children in the truth of this chapter."},
  {tag:"Wise Stewardship & Home", q:"How does this passage guide wise decisions with money, work, and building our home?", act:"Identify one disciplined step in stewardship or work to apply tomorrow.", pr:"Father, grant us wisdom to steward every resource faithfully without haste."},
  {tag:"Leadership & Service", q:"What example of humility, courage, or teamwork stands out for leading others well?", act:"Encourage or equip one teammate or family member this week.", pr:"Jesus, shape our hearts to lead with gentleness, excellence, and strength."},
  {tag:"Faith & Peace Under Pressure", q:"What promise or warning here helps us guard peace and trust God in every season?", act:"Release one worry in prayer and rest in God's faithfulness tonight.", pr:"Holy Spirit, quiet every distraction and fill our home with Your peace."}
];
function genAI(step) {
  if (step) aiIdx = (aiIdx + 1) % AI_ANGLES.length;
  const m = document.getElementById('md').value;
  const c = +document.getElementById('ch').value;
  const bk = m === 'book' ? S.b : (m === 'proverbs' ? 'Proverbs' : (m === 'nehemiah' ? 'Nehemiah' : 'Luke'));
  const ang = AI_ANGLES[(c + aiIdx) % AI_ANGLES.length];
  const core = m === 'proverbs' ? P[c - 1] : ("Seek God's voice, character, and instruction in " + bk + " " + c + ".");
  lastAI = bk + " " + c + " (" + ang.tag + "): " + core + " | Action: " + ang.act;
  let box = document.getElementById('aiBox');
  if (box) {
    box.innerHTML = "<div><b>Focus (" + ang.tag + "):</b> " + core + "</div>" +
      "<div style='margin-top:5px'><b>1. Heart Check:</b> " + ang.q + "</div>" +
      "<div style='margin-top:4px'><b>2. Family Step:</b> " + ang.act + "</div>" +
      "<div style='margin-top:4px'><b>3. Prayer:</b> <i>" + ang.pr + "</i></div>";
  }
}
function useAI() {
  let tk = document.getElementById('tk');
  if (!tk) return;
  tk.value = tk.value ? (tk.value + "\\n" + lastAI) : lastAI;
}
"""

h = h.replace("function rnd() {", ai_js + "\nfunction rnd() {")
h = h.replace("if (m === 'proverbs') {", "genAI(false);\n  if (m === 'proverbs') {")
h = h.replace("const t = document.getElementById('tk').value.trim();", "const rf = document.getElementById('readFull'); if (rf && !rf.checked) return alert('Please read the full chapter first and tick the confirmation box!'); const t = document.getElementById('tk').value.trim();")
h = h.replace("document.getElementById('wp').checked = false;", "document.getElementById('wp').checked = false; if (document.getElementById('readFull')) document.getElementById('readFull').checked = false;")

open("index.html", "w").write(h)
open("version.json", "w").write('{"v":"' + str(int(time.time())) + '"}')
os.system('git add index.html version.json && git commit -m "Add offline Devotional AI helper & mandatory full-chapter check" && git push')
print("OFFLINE_AI_HELPER_LIVE!")
