h = '''<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0,maximum-scale=1.0,user-scalable=no"><meta name="theme-color" content="#0b132b"><link rel="manifest" href="manifest.json"><link rel="icon" href="icon-192.png"><title>Family Legacy OS</title><style>
*{box-sizing:border-box;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;-webkit-tap-highlight-color:transparent}
html,body{margin:0;padding:0;min-height:100vh;width:100%;background:linear-gradient(180deg,#0b132b 0%,#111827 100%);color:#f8fafc;display:flex;flex-direction:column}
.wrap{flex:1;display:flex;flex-direction:column;padding:16px 16px 86px;width:100%}
header{display:flex;justify-content:space-between;align-items:center;padding-bottom:14px;border-bottom:1px solid rgba(251,191,36,.2)}
h1{font-size:1.3rem;margin:0;letter-spacing:.3px;color:#fff}
.sub{font-size:.82rem;color:#94a3b8;margin-top:2px}
.badge{background:linear-gradient(135deg,#d97706,#f59e0b);color:#0b132b;padding:6px 12px;border-radius:99px;font-size:.82rem;font-weight:800;box-shadow:0 4px 12px rgba(245,158,11,.25)}
.banner{background:linear-gradient(135deg,#1e3a8a 0%,#172554 100%);border:1px solid rgba(251,191,36,.35);border-radius:16px;padding:14px 16px;margin:14px 0;box-shadow:0 8px 20px rgba(0,0,0,.3)}
.banner-q{font-style:italic;font-size:.95rem;line-height:1.45;color:#fef3c7}
.banner-r{font-size:.75rem;font-weight:700;color:#fbbf24;text-transform:uppercase;margin-top:6px;letter-spacing:.6px}
.card{background:rgba(30,41,59,.85);border-radius:16px;padding:16px;margin-bottom:14px;border:1px solid rgba(148,163,184,.18);box-shadow:0 6px 18px rgba(0,0,0,.22)}
label{display:block;font-size:.76rem;color:#fbbf24;font-weight:800;text-transform:uppercase;margin-bottom:7px;letter-spacing:.6px}
select,textarea{width:100%;background:#0f172a;color:#fff;border:1px solid #475569;border-radius:12px;padding:12px;font-size:1rem;margin-bottom:12px}
textarea{min-height:95px;line-height:1.45}
.box{background:#0f172a;border-left:4px solid #f59e0b;padding:13px;border-radius:10px;font-size:.95rem;line-height:1.5;color:#e2e8f0}
.row{display:flex;gap:8px;align-items:center}
.btn{width:100%;padding:14px;border:none;border-radius:12px;font-weight:800;background:linear-gradient(135deg,#10b981,#059669);color:#fff;font-size:1rem;letter-spacing:.3px;box-shadow:0 6px 16px rgba(16,185,129,.28)}
.btn-s{background:#334155;color:#fff;padding:10px 13px;width:auto;font-size:.85rem;border-radius:10px;font-weight:700}
.chk{display:flex;align-items:center;gap:11px;background:#0f172a;padding:12px;border-radius:12px;margin-bottom:10px;font-size:.94rem;border:1px solid rgba(71,85,105,.5)}
.chk input{width:22px;height:22px;accent-color:#f59e0b}
.bar-bg{background:#0f172a;border-radius:99px;height:14px;overflow:hidden;margin:8px 0 12px;border:1px solid #334155}
.bar-fg{background:linear-gradient(90deg,#f59e0b,#10b981);height:100%;transition:.3s}
.nav{position:fixed;bottom:0;left:0;right:0;background:rgba(15,23,42,.97);border-top:1px solid #334155;display:flex;padding:8px 6px;gap:4px;z-index:99}
.tab{flex:1;padding:10px 2px;border:none;border-radius:10px;background:transparent;color:#94a3b8;font-weight:700;font-size:.78rem}
.tab.active{background:#1e3a8a;color:#fde68a}
.ent{border-bottom:1px solid #334155;padding:11px 0}.sm{font-size:.8rem;color:#94a3b8}.hide{display:none}
</style></head><body><div class="wrap">
<header><div><h1>Family Legacy OS</h1><div class="sub" id="dt"></div></div><div class="badge" id="bdg">0 Entries</div></header>
<div class="banner"><div class="banner-q">"By wisdom a house is built, and through understanding it is established; through knowledge its rooms are filled with rare and beautiful treasures."</div><div class="banner-r">Proverbs 24:3–4 &bull; Generational Covenant</div></div>'''
open("index.html", "w").write(h)
print("PRO_1_DONE")
