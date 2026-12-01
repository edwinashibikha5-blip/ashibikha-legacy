import re, json, time

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

# 1. Update Home 2x2 Quick Action Card for Legacy
html = html.replace("Ministry", "Legacy")
html = html.replace("Roles &amp; Resilience", "Growth &amp; Generations")
html = html.replace("Roles & Resilience", "Growth & Generations")

# 2. Build the new Personal Growth & Generational Legacy block
new_legacy_sections = """
<div class="card">
  <div class="card-title" style="display:flex;justify-content:space-between;align-items:center;">
    <span>🌱 Personal Growth &amp; Mastery (Edwin &amp; Naomi)</span>
    <button class="btn-sm" onclick="resetGrowthCycle()">New Quarter ↻</button>
  </div>
  <p style="font-size:12px;color:#556;margin-bottom:10px;">
    Becoming who God called us to be—so our lives preach before our words do.
  </p>
  <div id="growthChecklist">
    <label class="chk-row"><input type="checkbox" data-key="gr_edwin_word" onchange="saveState()"> <span><strong>Edwin:</strong> Deepen Scripture, prayer discipline &amp; spiritual leadership</span></label>
    <label class="chk-row"><input type="checkbox" data-key="gr_edwin_skill" onchange="saveState()"> <span><strong>Edwin:</strong> Sharpen technical, financial &amp; stewardship mastery</span></label>
    <label class="chk-row"><input type="checkbox" data-key="gr_naomi_craft" onchange="saveState()"> <span><strong>Naomi:</strong> Advance tailoring excellence, design &amp; enterprise leadership</span></label>
    <label class="chk-row"><input type="checkbox" data-key="gr_naomi_grace" onchange="saveState()"> <span><strong>Naomi:</strong> Nurture peace, wisdom &amp; joyful home culture</span></label>
    <label class="chk-row"><input type="checkbox" data-key="gr_couple_book" onchange="saveState()"> <span><strong>Together:</strong> Read, learn &amp; review one growth goal every month</span></label>
    <label class="chk-row"><input type="checkbox" data-key="gr_mentor" onchange="saveState()"> <span><strong>Generosity:</strong> Mentor, encourage &amp; pour into someone coming behind us</span></label>
  </div>
</div>

<div class="card">
  <div class="card-title">💌 Letters &amp; Wisdom for Our Children</div>
  <p style="font-size:12px;color:#556;margin-bottom:10px;">
    Write prayers, milestones, and life lessons today for your children to read when they grow up.
  </p>
  <select id="childLetterAudience" style="width:100%;padding:8px;border-radius:8px;border:1px solid #ccc;margin-bottom:8px;background:#fff;">
    <option value="To Our Future Children">To Our Future Children</option>
    For Teenage Years (Wisdom &amp; Identity)</option>
    <option value="For Adulthood &amp; Marriage">For Adulthood &amp; Marriage</option>
    <option value="Family Story &amp; Values">Family Story &amp; Values</option>
  </select>
  <input id="childLetterTitle" type="text" placeholder="Title (e.g., How God Built Our Home)" style="width:100%;padding:8px;border-radius:8px;border:1px solid #ccc;margin-bottom:8px;">
  <textarea id="childLetterBody" rows="3" placeholder="Write a blessing, story, or lesson from Edwin &amp; Naomi..." style="width:100%;padding:8px;border-radius:8px;border:1px solid #ccc;margin-bottom:8px;"></textarea>
  <button class="btn-primary" style="width:100%;" onclick="saveChildLetter()">Seal Letter into Family Legacy ✨</button>
  <div id="childLettersList" style="margin-top:12px;"></div>
</div>
"""

# 3. Replace the old 3-Pillar Ministry + 30-Min Sunday sections cleanly
pattern = re.compile(
    r'<div[^>]*>\s*.*?3-Pillar Ministry Leads.*?30-Min Sunday Pre-Service Standard.*?</div>\s*</div>',
    re.DOTALL
)

if pattern.search(html):
    html = pattern.sub(new_legacy_sections, html, count=1)
    print("Replaced Ministry sections with Personal Growth & Children's Legacy.")
else:
    # Fallback anchor right before Real-Time Spouse Sync
    anchor = "Real-Time Spouse Sync"
    idx = html.find(anchor)
    if idx != -1:
        card_start = html.rfind("<div", 0, idx)
        html = html[:card_start] + new_legacy_sections + "\n" + html[card_start:]
        print("Inserted Personal Growth & Children's Legacy before Spouse Sync.")
    else:
        print("Anchor not found; inspect Legacy section markers.")

# 4. Inject JS helpers for Child Letters & Growth Cycle reset before closing </script>
js_addition = """
function resetGrowthCycle() {
  if (!confirm("Start a fresh personal growth cycle? Your saved letters and records stay untouched.")) return;
  document.querySelectorAll('#growthChecklist input[type="checkbox"]').forEach(cb => cb.checked = false);
  if (typeof saveState === "function") saveState();
}

function saveChildLetter() {
  const aud = document.getElementById("childLetterAudience").value;
  const title = document.getElementById("childLetterTitle").value.trim();
  const body = document.getElementById("childLetterBody").value.trim();
  if (!title || !body) { alert("Please add both a title and your message."); return; }
  const letters = JSON.parse(localStorage.getItem("ashibikha_child_letters") || "[]");
  const entry = {
    id: Date.now(),
    date: new Date().toLocaleDateString("en-KE", { year: "numeric", month: "short", day: "numeric" }),
    audience: aud,
    title: title,
    body: body
  };
  letters.unshift(entry);
  localStorage.setItem("ashibikha_child_letters", JSON.stringify(letters));
  document.getElementById("childLetterTitle").value = "";
  document.getElementById("childLetterBody").value = "";
  renderChildLetters();
  if (typeof saveState === "function") saveState();
}

function renderChildLetters() {
  const box = document.getElementById("childLettersList");
  if (!box) return;
  const letters = JSON.parse(localStorage.getItem("ashibikha_child_letters") || "[]");
  if (!letters.length) {
    box.innerHTML = '<div style="font-size:12px;color:#777;font-style:italic;">No letters sealed yet. Write your first message above.</div>';
    return;
  }
  box.innerHTML = letters.map(l => `
    <div style="background:#F5F2EA;border-left:3px solid #C98A2C;padding:10px;border-radius:8px;margin-bottom:8px;">
      <div style="display:flex;justify-content:space-between;font-size:11px;color:#163828;font-weight:600;">
        <span>${l.audience}</span>
        <span>${l.date}</span>
      </div>
      <div style="font-weight:700;color:#1D4E6E;margin:3px 0;">${l.title}</div>
      <div style="font-size:13px;color:#222;white-space:pre-wrap;">${l.body}</div>
    </div>
  `).join("");
}

window.addEventListener("DOMContentLoaded", renderChildLetters);
setTimeout(renderChildLetters, 400);
"""

if "saveChildLetter" not in html:
    last_script = html.rfind("</script>")
    if last_script != -1:
        html = html[:last_script] + js_addition + "\n</script>" + html[last_script + 9:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

# 5. Bump version.json to trigger silent PWA update
with open("version.json", "w", encoding="utf-8") as f:
    json.dump({"version": str(int(time.time()))}, f)

print("Done! index.html and version.json updated.")
