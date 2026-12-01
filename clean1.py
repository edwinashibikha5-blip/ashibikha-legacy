h = '''<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0,maximum-scale=1.0,user-scalable=no"><meta name="theme-color" content="#F5F2EA"><link rel="manifest" href="manifest.json"><link rel="icon" href="icon-192.png"><title>The Ashibikha Family Legacy</title><style>
*{box-sizing:border-box;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;-webkit-tap-highlight-color:transparent}
html,body{margin:0;padding:0;min-height:100dvh;background:#F5F2EA;color:#132638}
.wrap{min-height:100dvh;display:flex;flex-direction:column;padding:16px 16px 84px;max-width:600px;margin:0 auto}
.topbar{display:flex;justify-content:space-between;align-items:center;margin-bottom:14px}
.brand{display:flex;align-items:center;gap:9px;font-weight:800;font-size:1.15rem;color:#163828}
.cross-ic{width:32px;height:32px;border-radius:10px;background:#163828;display:flex;align-items:center;justify-content:center;color:#FBBF24;font-weight:900;font-size:1.1rem}
.row{display:flex;gap:8px;align-items:center}
.pill{background:#E1EDE5;color:#163828;padding:6px 12px;border-radius:99px;font-size:.8rem;font-weight:700;border:none}
.pill-dark{background:#163828;color:#FEF3C7}
.greet{margin-bottom:14px}
.greet h2{margin:0;font-size:1.35rem;color:#132638}
.greet p{margin:3px 0 0;font-size:.85rem;color:#4A6B5D;font-weight:500}
.hero{position:relative;overflow:hidden;border-radius:20px;padding:20px;color:#FFFDF9;background:linear-gradient(135deg,#163828 0%,#1D4E6E 55%,#C98A2C 100%);box-shadow:0 10px 24px rgba(22,56,40,.22);margin-bottom:16px}
.hero::after{content:"✝";position:absolute;right:16px;bottom:-12px;font-size:7.5rem;color:rgba(255,255,255,.12);pointer-events:none;line-height:1}
.live-tag{display:inline-flex;align-items:center;gap:6px;background:rgba(0,0,0,.25);padding:4px 10px;border-radius:99px;font-size:.7rem;font-weight:800;letter-spacing:.6px;text-transform:uppercase;margin-bottom:8px;color:#FDE68A}
.hero h3{margin:0 0 6px;font-size:1.3rem}
.hero p{margin:0 0 15px;font-size:.92rem;line-height:1.45;color:#FEF3C7;max-width:88%}
.hero-btn{background:#FFFDF9;color:#163828;border:none;padding:10px 18px;border-radius:11px;font-weight:800;font-size:.88rem;box-shadow:0 4px 12px rgba(0,0,0,.15)}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:16px}
.qcard{background:#FFFFFF;border:1px solid #D6E2DC;border-left:4px solid #163828;border-radius:15px;padding:14px;display:flex;align-items:center;gap:12px;box-shadow:0 3px 10px rgba(22,56,40,.05)}
.qcard .ic{width:38px;height:38px;border-radius:10px;background:#E1EDE5;display:flex;align-items:center;justify-content:center;font-size:1.25rem;flex-shrink:0}
.qcard b{display:block;font-size:.92rem;color:#132638}
.qcard span{font-size:.75rem;color:#4A6B5D}
.pillar-box{background:linear-gradient(160deg,#163828 0%,#1B4332 100%);color:#FFFDF9;border-radius:18px;padding:18px;margin-bottom:14px;box-shadow:0 8px 20px rgba(22,56,40,.18)}
.pillar-box h4{margin:0 0 10px;font-size:.82rem;color:#FBBF24;text-transform:uppercase;letter-spacing:.7px}
.plist div{font-size:.88rem;line-height:1.55;margin-bottom:5px;color:#F3F4F6}
.pulse-row{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:12px;padding-top:12px;border-top:1px solid rgba(255,255,255,.15)}
.pbtn{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.2);border-radius:11px;padding:10px 4px;text-align:center;font-size:.78rem;font-weight:700;color:#E5E7EB}
.pbtn.on{background:#C98A2C;border-color:#FBBF24;color:#132638}
.card{background:#FFFFFF;border:1px solid #D6E2DC;border-radius:16px;padding:16px;margin-bottom:14px;box-shadow:0 4px 12px rgba(22,56,40,.05)}
label{display:block;font-size:.76rem;color:#163828;font-weight:800;text-transform:uppercase;margin-bottom:6px;letter-spacing:.5px}
select,textarea{width:100%;background:#FAF9F5;color:#132638;border:1px solid #C5D4CE;border-radius:11px;padding:11px;font-size:.96rem;margin-bottom:11px}
textarea{min-height:86px;line-height:1.45}
.verse-card{background:#FDF8EE;border-left:4px solid #C98A2C;padding:12px;border-radius:10px;font-size:.92rem;line-height:1.48;color:#132638;margin-bottom:11px}
.btn{width:100%;padding:14px;border:none;border-radius:12px;font-weight:800;background:#163828;color:#FFFDF9;font-size:.96rem}
.btn-s{background:#E1EDE5;color:#163828;border:none;padding:9px 12px;border-radius:10px;font-weight:700;font-size:.82rem}
.chk{display:flex;align-items:center;gap:10px;background:#FAF9F5;padding:11px;border-radius:11px;margin-bottom:9px;font-size:.92rem;border:1px solid #D6E2DC}
.chk input{width:20px;height:20px;accent-color:#163828}
.bar-bg{background:#E1EDE5;border-radius:99px;height:12px;overflow:hidden;margin:8px 0 12px}
.bar-fg{background:linear-gradient(90deg,#163828,#C98A2C);height:100%;transition:.3s}
.nav{position:fixed;bottom:0;left:0;right:0;background:#FFFFFF;border-top:1px solid #D4DFDA;display:flex;padding:8px 4px 10px;z-index:99}
.tab{flex:1;border:none;background:transparent;color:#5F756C;font-weight:700;font-size:.74rem;display:flex;flex-direction:column;align-items:center;gap:2px}
.tab i{font-style:normal;font-size:1.25rem}
.tab.active{color:#163828}
.ent{border-bottom:1px solid #E5ECE8;padding:10px 0}.sm{font-size:.8rem;color:#5F756C}.hide{display:none}
</style></head><body><div class="wrap">
<div class="topbar"><div class="brand"><div class="cross-ic">&#10013;</div><span>Ashibikha Legacy</span></div><div class="row"><button class="pill pill-dark" onclick="hardSync()">&#8635; Sync</button><div class="pill" id="bdg">0 Entries</div></div></div>'''
open("index.html", "w").write(h)
print("CLEAN_1_OK")
