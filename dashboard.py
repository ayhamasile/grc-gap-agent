"""Render findings as an HTML dashboard."""
from html import escape

COLORS = {"covered": "#16a34a", "partial": "#d97706", "missing": "#dc2626"}
RANK = {"high": 0, "medium": 1, "low": 2}

def build_html(findings, controls, iso):
    esc = lambda v: escape(str(v or "-"))
    stats = [(len(controls), "controls in scope", "#0f172a")]
    stats += [(sum(f["status"] == s for f in findings.values()), s, c) for s, c in COLORS.items()]
    stats += [(len(controls) - len(findings), "not assessed", "#64748b")]
    boxes = "".join(f'<div class="box"><b style="color:{c}">{n}</b><br>{l}</div>' for n, l, c in stats)
    cards = ""
    for cid, f in sorted(findings.items(), key=lambda x: (x[1]["status"] == "covered", RANK.get(x[1].get("priority"), 3))):
        cards += f'''<div class="card" style="border-color:{COLORS[f["status"]]}">
<h3>{cid} · {esc(controls[cid])}</h3>
<small>ISO A: {esc(iso[cid])} | {esc(f["status"])} | priority: {esc(f.get("priority"))}</small>
<p><b>Evidence:</b> {esc(f.get("evidence"))}</p><p><b>Gap:</b> {esc(f.get("gap"))}</p>
<p><b>Action:</b> {esc(f.get("recommendation"))}</p></div>'''
    return f'''<!doctype html><meta charset="utf-8"><title>GRC Gap Analysis</title>
<style>body{{font-family:sans-serif;background:#f1f5f9;color:#0f172a;max-width:900px;margin:auto;padding:16px}}
header{{background:#0f172a;color:#fff;padding:20px;border-radius:12px}}
.row{{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}}.box,.card{{background:#fff;border-radius:12px;padding:14px}}
.box{{flex:1;text-align:center}}.box b{{font-size:32px}}.card{{border-left:8px solid;margin-bottom:12px}}</style>
<header><h1>GRC Gap Analysis Agent</h1>NIST CSF 2.0 · ISO/IEC 27001:2022</header>
<div class="row">{boxes}</div>{cards}'''
