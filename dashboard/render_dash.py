# Usage: python3 render_dash.py data.json "Tableau de bord ELOA.png"
# data.json: {"date":"15/12","rows":[{"nom":"📸 Instagram","hier":412,"sept":2380,"abo":14,"total":318,"tendance":"up"}...],
#             "total":{"hier":..,"sept":..,"abo":..,"total":..},"meilleure":"...","retenir":"...","erreurs":"..."}
import json, sys
d = json.load(open(sys.argv[1]))
f = lambda v: "—" if v in (None, "") else (f"{v:,}".replace(",", " ") if isinstance(v, (int, float)) else str(v))
fa = lambda v: "—" if v in (None, "") else (("+" if isinstance(v, (int, float)) and v >= 0 else "") + f(v))
rows = ""
for i, r in enumerate(d["rows"]):
    t = r.get("tendance")
    arrow = '<span style="color:#2fbf71">▲</span>' if t == "up" else ('<span style="color:#E4572E">▼</span>' if t == "down" else "—")
    bg = "#f7f7fb" if i % 2 else "#fff"
    rows += f'<tr style="background:{bg}"><td style="padding:10px">{r["nom"]}</td><td align=center>{f(r.get("hier"))}</td><td align=center>{f(r.get("sept"))}</td><td align=center>{fa(r.get("abo"))}</td><td align=center>{f(r.get("total"))}</td><td align=center>{arrow}</td></tr>'
T = d.get("total", {})
html = f'''<html><head><meta charset=utf-8></head><body style="margin:0;background:#F6F1EA;font-family:system-ui,sans-serif;padding:24px;width:760px">
<div style="font-size:24px;font-weight:800;color:#1B2550;margin-bottom:14px">📊 ELOA – Tableau de bord du {d["date"]}</div>
<table style="border-collapse:collapse;width:100%;background:#fff;font-size:15px">
<tr style="background:#1B2550;color:#fff"><th style="padding:10px;text-align:left">Plateforme</th><th>Vues hier</th><th>Vues 7 j</th><th>Nouveaux abonnés 7 j</th><th>Total abonnés</th><th>Tendance</th></tr>
{rows}
<tr style="background:#E4572E;color:#fff;font-weight:800"><td style="padding:10px">TOTAL</td><td align=center>{f(T.get("hier"))}</td><td align=center>{f(T.get("sept"))}</td><td align=center>{fa(T.get("abo"))}</td><td align=center>{f(T.get("total"))}</td><td></td></tr></table>
<p style="font-size:16px;color:#1B2550">🏆 <b>Meilleure vidéo (7 j)</b> : {d.get("meilleure","—")}<br>💡 <b>À retenir</b> : {d.get("retenir","—")}</p>
{('<p style="font-size:13px;color:#888">'+d["erreurs"]+'</p>') if d.get("erreurs") else ""}
</body></html>'''
open("/tmp/dash.html", "w").write(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 810, "height": 400})
    pg.goto("file:///tmp/dash.html"); pg.screenshot(path=sys.argv[2], full_page=True); b.close()
print("ok", sys.argv[2])
