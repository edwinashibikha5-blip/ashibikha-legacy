h = '''<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0,maximum-scale=1.0,user-scalable=no"><meta name="theme-color" content="#F7F5F0"><link rel="manifest" href="manifest.json"><link rel="icon" href="icon-192.png"><title>The Ashibikha Family Legacy</title><style>
*{box-sizing:border-box;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;-webkit-tap-highlight-color:transparent}
html,body{margin:0;padding:0;min-height:100vh;width:100%;background:#F7F5F0;color:#1E1915;display:flex;flex-direction:column}
.wrap{flex:1;padding:16px 16px 88px;width:100%}
.topbar{display:flex;justify-content:space-between;align-items:center;margin-bottom:14px}
.brand{display:flex;align-items:center;gap:8px;font-weight:800;font-size:1.15rem;color:#2C221B}
.cross-ic{width:28px;height:28px;border-radius:8px;background:#EFE9DF;display:flex;align-items:center;justify-content:center;color:#8C5E2A;font-weight:900;font-size:1.1rem}
.pill{background:#EFE9DF;color:#7C5222;padding:5px 12px;border-radius:99px;font-size:.78rem;font-weight:700}
.greet h2{margin:0;font-size:1.25rem;color:#1E1915}
.greet p{margin:3px 0 14px;font-size:.82rem;color:#786E65}
.hero{position:relative;overflow:hidden;border-radius:18px;padding:18px;color:#FFFDF9;background:linear-gradient(135deg,#3E2716 0%,#7A4B24 52%,#D49B4B 100%);box-shadow:0 10px 24px rgba(62,39,22,.22);margin-bottom:18px}
.hero::after{content:"✝";position:absolute;right:18px;bottom:-10px;font-size:7.2rem;color:rgba(30,18,10,.32);pointer-events:none;line-height:1}
.live-tag{display:inline-flex;align-items:center;gap:6px;background:rgba(0,0,0,.28);padding:4px 10px;border-radius:99px;font-size:.68rem;font-weight:800;letter-spacing:.6px;text-transform:uppercase;margin-bottom:8px}
.dot{width:7px;height:7px;border-radius:50%;background:#FBBF24}
.hero h3{margin:0 0 6px;font-size:1.2rem;position:relative;z-index:1}
.hero p{margin:0 0 14px;font-size:.86rem;line-height:1.45;color:#FEF3C7;max-width:85%;position:relative;z-index:1}
.hero-btn{background:#FFFDF9;color:#2C221B;border:none;padding:9px 16px;border-radius:10px;font-weight:800;font-size:.82rem;position:relative;z-index:1;box-shadow:0 4px 10px rgba(0,0,0,.15)}
.sec-hd{display:flex;justify-content:space-between;align-items:center;margin:6px 0 10px}
.sec-hd h4{margin:0;font-size:.98rem;color:#1E1915}
.sec-hd span{font-size:.78rem;color:#8C5E2A;font-weight:700}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-bottom:18px}
.qtile{background:#FFFFFF;border:1px solid #EAE4DA;border-radius:14px;padding:12px 4px;text-align:center;box-shadow:0 3px 10px rgba(30,25,21,.04)}
.qtile div{font-size:1.35rem;margin-bottom:4px}
.qtile span{font-size:.74rem;font-weight:700;color:#3E352E}
.card{background:#FFFFFF;border:1px solid #EAE4DA;border-radius:16px;padding:15px;margin-bottom:14px;box-shadow:0 4px 14px rgba(30,25,21,.05)}
.ev-row{display:flex;align-items:center;gap:12px;padding:10px 0;border-bottom:1px solid #F1ECE3}
.ev-row:last-child{border:none;padding-bottom:0}
.cal-box{width:44px;height:46px;border-radius:11px;background:#F5EFE6;text-align:center;padding-top:5px;flex-shrink:0}
.cal-box b{display:block;font-size:.62rem;color:#8C5E2A;text-transform:uppercase}
.cal-box span{font-size:1rem;font-weight:800;color:#1E1915}
label{display:block;font-size:.72rem;color:#8C5E2A;font-weight:800;text-transform:uppercase;margin-bottom:6px;letter-spacing:.5px}
select,textarea{width:100%;background:#FAF8F5;color:#1E1915;border:1px solid #DDD5C7;border-radius:11px;padding:11px;font-size:.95rem;margin-bottom:11px}
textarea{min-height:86px;line-height:1.45}
.verse-card{background:#FAF6EE;border-left:4px solid #B47B32;padding:12px;border-radius:10px;font-size:.9rem;line-height:1.48;color:#2C221B;margin-bottom:11px}
.row{display:flex;gap:8px;align-items:center}
.btn{width:100%;padding:13px;border:none;border-radius:12px;font-weight:800;background:#2C221B;color:#FFFDF9;font-size:.95rem}
.btn-s{background:#EFE9DF;color:#2C221B;border:none;padding:9px 12px;border-radius:10px;font-weight:700;font-size:.8rem}
.chk{display:flex;align-items:center;gap:10px;background:#FAF8F5;padding:11px;border-radius:11px;margin-bottom:9px;font-size:.9rem;border:1px solid #EAE4DA}
.chk input{width:20px;height:20px;accent-color:#8C5E2A}
.bar-bg{background:#EFE9DF;border-radius:99px;height:12px;overflow:hidden;margin:8px 0 12px}
.bar-fg{background:linear-gradient(90deg,#B47B32,#2E7D32);height:100%;transition:.3s}
.nav{position:fixed;bottom:0;left:0;right:0;background:#FFFFFF;border-top:1px solid #E6DFD3;display:flex;padding:7px 4px 9px;z-index:99}
.tab{flex:1;border:none;background:transparent;color:#8C8278;font-weight:700;font-size:.7rem;display:flex;flex-direction:column;align-items:center;gap:2px}
.tab i{font-style:normal;font-size:1.15rem}
.tab.active{color:#8C5E2A}
.ent{border-bottom:1px solid #F1ECE3;padding:10px 0}.sm{font-size:.78rem;color:#786E65}.hide{display:none}
</style></head><body><div class="wrap">
<div class="topbar"><div class="brand"><div class="cross-ic">&#10013;</div><span>Ashibikha Legacy</span></div><div class="pill" id="bdg">0 Entries</div></div>'''
open("index.html", "w").write(h)
print("FL_1_OK")
