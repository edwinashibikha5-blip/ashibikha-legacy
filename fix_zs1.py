h = '''<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0,maximum-scale=1.0,user-scalable=no"><meta name="theme-color" content="#F5F2EA"><link rel="manifest" href="manifest.json"><link rel="icon" href="icon-192.png"><title>The Ashibikha Family Legacy</title><style>
*{box-sizing:border-box;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;-webkit-tap-highlight-color:transparent}
html,body{margin:0;padding:0;height:100dvh;min-height:100dvh;background:#F5F2EA;color:#132638}
.wrap{height:100dvh;display:flex;flex-direction:column;justify-content:space-between;padding:10px 14px 66px;width:100%}
.topbar{display:flex;justify-content:space-between;align-items:center;margin-bottom:4px}
.brand{display:flex;align-items:center;gap:8px;font-weight:800;font-size:1.1rem;color:#163828}
.cross-ic{width:28px;height:28px;border-radius:8px;background:#163828;display:flex;align-items:center;justify-content:center;color:#FBBF24;font-weight:900;font-size:1rem}
.row{display:flex;gap:6px;align-items:center}
.pill{background:#E1EDE5;color:#163828;padding:5px 10px;border-radius:99px;font-size:.75rem;font-weight:700;border:none}
.pill-dark{background:#163828;color:#FEF3C7}
#t0{flex:1;display:flex;flex-direction:column;justify-content:space-between;gap:8px;overflow:hidden}
.greet{margin-bottom:2px}
.greet h2{margin:0;font-size:1.2rem;color:#132638}
.greet p{margin:2px 0 0;font-size:.8rem;color:#4A6B5D;font-weight:500}
.hero{position:relative;overflow:hidden;border-radius:18px;padding:14px 16px;color:#FFFDF9;background:linear-gradient(135deg,#163828 0%,#1D4E6E 55%,#C98A2C 100%);box-shadow:0 8px 20px rgba(22,56,40,.2)}
.hero::after{content:"✝";position:absolute;right:14px;bottom:-10px;font-size:6.2rem;color:rgba(255,255,255,.12);pointer-events:none;line-height:1}
.live-tag{display:inline-flex;align-items:center;gap:5px;background:rgba(0,0,0,.25);padding:3px 9px;border-radius:99px;font-size:.65rem;font-weight:800;letter-spacing:.5px;text-transform:uppercase;margin-bottom:5px;color:#FDE68A}
.hero h3{margin:0 0 4px;font-size:1.15rem}
.hero p{margin:0 0 10px;font-size:.84rem;line-height:1.38;color:#FEF3C7;max-width:88%}
.hero-btn{background:#FFFDF9;color:#163828;border:none;padding:8px 15px;border-radius:10px;font-weight:800;font-size:.82rem}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.qcard{background:#FFFFFF;border:1px solid #D6E2DC;border-left:4px solid #163828;border-radius:13px;padding:10px 11px;display:flex;align-items:center;gap:9px;box-shadow:0 2px 8px rgba(22,56,40,.04)}
.qcard .ic{width:32px;height:32px;border-radius:9px;background:#E1EDE5;display:flex;align-items:center;justify-content:center;font-size:1.1rem;flex-shrink:0}
.qcard b{display:block;font-size:.85rem;color:#132638}
.qcard span{font-size:.7rem;color:#4A6B5D}
.pillar-box{background:linear-gradient(160deg,#163828 0%,#1B4332 100%);color:#FFFDF9;border-radius:16px;padding:13px 14px;box-shadow:0 6px 16px rgba(22,56,40,.16)}
.pillar-box h4{margin:0 0 6px;font-size:.74rem;color:#FBBF24;text-transform:uppercase;letter-spacing:.6px}
.plist div{font-size:.8rem;line-height:1.38;margin-bottom:3px;color:#F3F4F6}
.pulse-row{display:grid;grid-template-columns:repeat(3,1fr);gap:7px;margin-top:8px;padding-top:8px;border-top:1px solid rgba(255,255,255,.15)}
.pbtn{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.2);border-radius:10px;padding:7px 4px;text-align:center;font-size:.74rem;font-weight:700;color:#E5E7EB}
.pbtn.on{background:#C98A2C;border-color:#FBBF24;color:#132638}
.scroll-tab{flex:1;overflow-y:auto;padding-bottom:14px}
.card{background:#FFFFFF;border:1px solid #D6E2DC;border-radius:15px;padding:14px;margin-bottom:12px}
label{display:block;font-size:.74rem;color:#163828;font-weight:800;text-transform:uppercase;margin-bottom:6px}
select,textarea{width:100%;background:#FAF9F5;color:#132638;border:1px solid #C5D4CE;border-radius:10px;padding:10px;font-size:.94rem;margin-bottom:10px}
textarea{min-height:80px}
.verse-card{background:#FDF8EE;border-left:4px solid #C98A2C;padding:11px;border-radius:9px;font-size:.9rem;line-height:1.45;color:#132638;margin-bottom:10px}
.btn{width:100%;padding:13px;border:none;border-radius:11px;font-weight:800;background:#163828;color:#FFFDF9;font-size:.94rem}
.btn-s{background:#E1EDE5;color:#163828;border:none;padding:8px 11px;border-radius:9px;font-weight:700;font-size:.8rem}
.chk{display:flex;align-items:center;gap:9px;background:#FAF9F5;padding:10px;border-radius:10px;margin-bottom:8px;font-size:.88rem;border:1px solid #D6E2DC}
.chk input{width:19px;height:19px;accent-color:#163828}
.bar-bg{background:#E1EDE5;border-radius:99px;height:11px;overflow:hidden;margin:7px 0 10px}
.bar-fg{background:linear-gradient(90deg,#163828,#C98A2C);height:100%}
.nav{position:fixed;bottom:0;left:0;right:0;background:#FFFFFF;border-top:1px solid #D4DFDA;display:flex;padding:6px 4px 8px;z-index:99}
.tab{flex:1;border:none;background:transparent;color:#5F756C;font-weight:700;font-size:.72rem;display:flex;flex-direction:column;align-items:center;gap:2px}
.tab i{font-style:normal;font-size:1.2rem}
.tab.active{color:#163828}
.ent{border-bottom:1px solid #E5ECE8;padding:9px 0}.sm{font-size:.78rem;color:#5F756C}.hide{display:none}
</style></head><body><div class="wrap">
<div class="topbar"><div class="brand"><div class="cross-ic">&#10013;</div><span>Ashibikha Legacy</span></div><div class="row"><button class="pill pill-dark" onclick="hardSync()">&#8635; Sync</button><div class="pill" id="bdg">0 Entries</div></div></div>'''
open("index.html", "w").write(h)
print("ZS_1_OK")
