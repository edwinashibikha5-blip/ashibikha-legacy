import os
lb, rb = chr(91), chr(93)
h = open("index.html").read()

old_w = '''<div id="t1" class="scroll-tab hide"><div class="card"><label>Scripture &amp; Legacy Track</label><select id="md" onchange="pop()"><option value="proverbs">Proverbs (31-Day Wisdom)</option><option value="nehemiah">Nehemiah (Builder &amp; Leader)</option><option value="luke">Luke (Servant Leadership)</option><option value="book">All 66 Books (Chapter-by-Chapter)</option></select><div class="row" id="bkRow" style="display:none"><select id="ab" onchange="sb()"></select></div><div class="row"><select id="ch" onchange="rnd()"></select><button class="btn-s" style="margin-bottom:10px" onclick="nxt()">Next &rarr;</button></div><div class="verse-card" id="gb"></div></div>
<div class="card"><label>1. Personal Insight</label><textarea id="tk" placeholder="Capture one clear truth from today's reading..."></textarea><label>2. Kingdom Focus</label><select id="ac"><option>Marriage &amp; Family Covenant</option><option>Generational Stewardship</option><option>Ministry &amp; Team Excellence</option><option>Homestead &amp; Enterprise Vision</option><option>Rest &amp; Gratitude</option></select><div class="chk"><input type="checkbox" id="wp"><span>Shared 2-min insight &amp; prayed with Naomi</span></div><button class="btn" onclick="sv()">Save to Generational Legacy</button></div></div>'''

new_w = '''<div id="t1" class="scroll-tab hide">
<div class="card">
  <div class="row" style="justify-content:space-between;margin-bottom:6px"><label style="margin:0">Scripture &amp; Bible Version</label><select id="bv" onchange="svVer()" style="width:auto;margin:0;padding:5px 9px;font-size:.82rem"><option value="NIV">NIV</option><option value="NKJV">NKJV</option><option value="ESV">ESV</option><option value="NLT">NLT</option><option value="KJV">KJV</option><option value="SUV">Swahili (SUV)</option></select></div>
  <select id="md" onchange="pop()"><option value="proverbs">Proverbs (31-Day Wisdom)</option><option value="nehemiah">Nehemiah (Builder &amp; Leader)</option><option value="luke">Luke (Servant Leadership)</option><option value="book">All 66 Books (Chapter-by-Chapter)</option></select>
  <div class="row" id="bkRow" style="display:none"><select id="ab" onchange="sb()"></select></div>
  <div class="row"><select id="ch" onchange="rnd()"></select><button class="btn-s" style="margin-bottom:10px" onclick="nxt()">Next &rarr;</button></div>
  <div class="verse-card" id="gb"></div>
  <div class="row" style="justify-content:space-between"><button class="btn-s" style="background:#163828;color:#fff" onclick="openBible()">Read Full Chapter &#8599;</button><button class="btn-s" onclick="document.getElementById('dgBox').classList.toggle('hide')">Devotion Guide</button></div>
  <div id="dgBox" class="verse-card hide" style="margin-top:10px;background:#E1EDE5;border-color:#163828"><strong>Daily Devotion Guideline (10–15 Mins):</strong><br>1. <b>Quiet &amp; Pray (1 min):</b> Ask the Holy Spirit for wisdom.<br>2. <b>Read Slowly (5 mins):</b> Read 1 chapter in your chosen version.<br>3. <b>Short Notes (3 mins):</b> Write what God says &amp; 1 action step.<br>4. <b>Covenant Prayer (2 mins):</b> Share your note &amp; pray with Naomi.</div>
</div>
<div class="card">
  <label>Short Study Notes &amp; Takeaway</label>
  <textarea id="tk" placeholder="Write your short study notes, key verse, and what God spoke to you today..."></textarea>
  <label>Kingdom Focus</label>
  <select id="ac"><option>Marriage &amp; Family Covenant</option><option>Generational Stewardship</option><option>Ministry &amp; Team Excellence</option><option>Homestead &amp; Enterprise Vision</option><option>Rest &amp; Gratitude</option></select>
  <div class="chk"><input type="checkbox" id="wp"><span>Shared short notes &amp; prayed with Naomi</span></div>
  <button class="btn" onclick="sv()">Save Short Notes to Legacy</button>
</div>
<div class="card"><label>Recent Short Study Notes</label><div id="wNotes"></div></div>
</div>'''

h = h.replace(old_w, new_w)
h = h.replace("S.b=S.b||'Proverbs';", "S.b=S.b||'Proverbs';S.ver=S.ver||'NIV';")

ver_js = '''
function svVer(){S.ver=document.getElementById('bv').value;save()}
function openBible(){
  const m=document.getElementById('md').value,c=document.getElementById('ch').value,v=document.getElementById('bv').value;
  const bk=m=='book'?S.b:(m=='proverbs'?'Proverbs':(m=='nehemiah'?'Nehemiah':'Luke'));
  window.open('https://biblegateway.com(bk+' '+c)+'&version='+v,'_blank');
}
'''
h = h.replace("function pop(){", ver_js + "function pop(){")
h = h.replace("a.value=S.b;", "a.value=S.b;if(document.getElementById('bv'))document.getElementById('bv').value=S.ver||'NIV';")
h = h.replace("p,t,a:", "p,v:document.getElementById('bv').value,t,a:")

old_rj = """function rj(){document.getElementById('bdg').textContent=S.l.length+' Entries';document.getElementById('jl').innerHTML=S.l.length?S.l.map(x=>'<div class="ent"><b>'+x.p+'</b> <span class="sm">&bull; '+x.d+(x.w?' &bull; Prayed w/ Naomi':'')+'</span><div style="margin:4px 0">'+x.t+'</div><div class="sm">Focus: '+x.a+'</div></div>').join(''):'<div class="sm">No entries yet. Record your first Proverbs 1 wisdom tonight!</div>'}"""
new_rj = """function rj(){
  document.getElementById('bdg').textContent=S.l.length+' Entries';
  let html=S.l.length?S.l.map(x=>'<div class="ent"><b>'+x.p+(x.v?' ('+x.v+')':'')+'</b> <span class="sm">&bull; '+x.d+(x.w?' &bull; Prayed w/ Naomi':'')+'</span><div style="margin:4px 0">'+x.t+'</div><div class="sm">Focus: '+x.a+'</div></div>').join(''):'<div class="sm">No study notes yet. Record your first Proverbs 1 wisdom tonight!</div>';
  document.getElementById('jl').innerHTML=html;
  if(document.getElementById('wNotes'))document.getElementById('wNotes').innerHTML=S.l.slice(0,5).map(x=>'<div class="ent"><b>'+x.p+(x.v?' ('+x.v+')':'')+'</b> <span class="sm">&bull; '+x.d+'</span><div style="margin:3px 0">'+x.t+'</div></div>').join('')||'<div class="sm">Your saved study notes will appear right here after every reading.</div>';
}"""
h = h.replace(old_rj, new_rj)

open("index.html", "w").write(h)
os.system("git add index.html && git commit -m \"Add Bible versions, devotion guideline & study notes feed\" && git push")
print("DEVOTION_GUIDE_AND_VERSIONS_LIVE!")
