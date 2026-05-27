#!/usr/bin/env python3
"""
Decoder Series — Issue Builder v2.0
Generates 5 HTML slides from YAML config + shared eucomplyhub-brand CSS.

Usage:
  python3 build_issue.py config/issue_02_annex_iv.yaml output/issue_02/
"""
import sys
import yaml
from pathlib import Path

SHARED_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');
:root {
  --bg-0: #06080f;
  --emerald: #10b981;
  --emerald-glow: rgba(16,185,129,0.4);
  --amber: #f59e0b;
  --amber-glow: rgba(245,158,11,0.4);
  --text: #e8ecf5;
  --text-mute: #9ba8c4;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
html { width: 1080px; height: 1350px; overflow: hidden; }
body {
  width: 1080px;
  height: 1350px;
  font-family: 'Inter', sans-serif;
  background-color: var(--bg-0);
  color: var(--text);
  position: relative;
  overflow: hidden;
}
.grid-texture {
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(rgba(255,255,255,0.025) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,0.025) 1px, transparent 1px);
  background-size: 56px 56px;
  mask-image: radial-gradient(ellipse 80% 60% at 50% 30%, black 30%, transparent 80%);
  -webkit-mask-image: radial-gradient(ellipse 80% 60% at 50% 30%, black 30%, transparent 80%);
}
.container { position: relative; height: 100%; padding: 80px; display: flex; flex-direction: column; z-index: 2; }
.footer {
  position: absolute; bottom: 50px; left: 80px; right: 80px;
  display: flex; justify-content: space-between; align-items: flex-end;
  font-size: 16px; color: var(--text-mute);
}
.footer .brand-name { font-weight: 700; color: var(--text); }
.footer .accent { color: var(--emerald); text-shadow: 0 0 8px var(--emerald-glow); }
.footer .slide-num { font-weight: 600; letter-spacing: 0.08em; }
"""

# ============= SLIDE 1 — HOOK =============
SLIDE_1_TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>Slide 1 — Hook</title>
<style>{shared_css}
body {{ background-image: radial-gradient(ellipse 80% 50% at 15% 12%, rgba(16,185,129,0.22), transparent 60%), radial-gradient(ellipse 60% 40% at 88% 35%, rgba(245,158,11,0.14), transparent 60%); }}
.container {{ justify-content: center; }}
.badge {{ display: inline-block; padding: 12px 26px; background: rgba(16,185,129,0.12); border: 1px solid rgba(16,185,129,0.5); border-radius: 999px; color: var(--emerald); font-size: 18px; font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase; width: fit-content; margin-bottom: 50px; }}
.hero {{ font-size: 110px; font-weight: 900; line-height: 1.0; letter-spacing: -0.04em; margin-bottom: 40px; }}
.hero .gradient {{ background: linear-gradient(135deg, var(--emerald) 0%, #34d399 35%, var(--amber) 100%); -webkit-background-clip: text; background-clip: text; -webkit-text-fill-color: transparent; }}
.subtitle {{ font-size: 36px; font-weight: 500; line-height: 1.4; color: var(--text-mute); margin-bottom: 60px; }}
.subtitle strong {{ color: var(--amber); font-weight: 700; }}
.divider {{ width: 100px; height: 4px; background: linear-gradient(90deg, var(--emerald), var(--amber)); border-radius: 2px; margin: 40px 0; }}
</style></head><body><div class="grid-texture"></div>
<div class="container">
  <div class="badge">{badge}</div>
  <h1 class="hero">{hero_main}<br><span class="gradient">{hero_gradient}</span></h1>
  <div class="divider"></div>
  <p class="subtitle"><strong>{subtitle_strong}</strong><br>{subtitle_rest}</p>
</div>
<div class="footer">
  <div><span class="brand-name">eucomply<span class="accent">hub</span></span> &middot; Audit-in-a-Box&trade;</div>
  <div class="slide-num">{issue_number} / 05</div>
</div></body></html>"""

def build_slide_1(cfg):
    return SLIDE_1_TEMPLATE.format(
        shared_css=SHARED_CSS,
        badge=cfg['slide_1']['badge'],
        hero_main=cfg['slide_1']['hero_main'],
        hero_gradient=cfg['slide_1']['hero_gradient'],
        subtitle_strong=cfg['slide_1']['subtitle_strong'],
        subtitle_rest=cfg['slide_1']['subtitle_rest'],
        issue_number="01",
    )

# ============= SLIDE 2 — CLUSTER A (emerald list) =============
SLIDE_2_TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>Slide 2 — Cluster A</title>
<style>{shared_css}
body {{ background-image: radial-gradient(ellipse 100% 60% at 30% 15%, rgba(16,185,129,0.28), transparent 60%), radial-gradient(ellipse 60% 40% at 88% 90%, rgba(245,158,11,0.10), transparent 60%); }}
.tag {{ display: inline-block; padding: 10px 22px; background: rgba(16,185,129,0.18); border: 1px solid rgba(16,185,129,0.6); border-radius: 999px; color: var(--emerald); font-size: 16px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; width: fit-content; margin-bottom: 24px; }}
.title {{ font-size: 70px; font-weight: 800; line-height: 1.05; letter-spacing: -0.03em; margin-bottom: 18px; }}
.title .gradient {{ background: linear-gradient(135deg, var(--emerald) 0%, #34d399 100%); -webkit-background-clip: text; background-clip: text; -webkit-text-fill-color: transparent; }}
.subtitle {{ font-size: 26px; font-weight: 500; color: var(--text-mute); margin-bottom: 36px; line-height: 1.4; }}
.cluster-list {{ display: flex; flex-direction: column; gap: 13px; flex: 1; }}
.item {{ display: flex; gap: 22px; align-items: flex-start; padding: 18px 24px; background: rgba(16,185,129,0.06); border-left: 4px solid var(--emerald); border-radius: 8px; box-shadow: -2px 0 16px -10px var(--emerald-glow); }}
.item-num {{ font-size: 32px; font-weight: 900; color: var(--emerald); min-width: 100px; letter-spacing: -0.03em; text-shadow: 0 0 12px rgba(16,185,129,0.4); }}
.item-text {{ flex: 1; padding-top: 6px; }}
.item-text .label {{ font-size: 22px; font-weight: 700; color: var(--text); margin-bottom: 3px; }}
.item-text .desc {{ font-size: 16px; font-weight: 400; color: var(--text-mute); line-height: 1.35; }}
</style></head><body><div class="grid-texture"></div>
<div class="container">
  <div class="tag">{tag}</div>
  <h2 class="title"><span class="gradient">{title_gradient}</span></h2>
  <p class="subtitle">{subtitle}</p>
  <div class="cluster-list">{items_html}</div>
</div>
<div class="footer">
  <div><span class="brand-name">eucomply<span class="accent">hub</span></span> &middot; {issue_label}</div>
  <div class="slide-num">02 / 05</div>
</div></body></html>"""

def build_slide_2(cfg, issue_label):
    items_html = ""
    for item in cfg['slide_2']['items']:
        items_html += f"""
  <div class="item">
    <div class="item-num">{item['num']}</div>
    <div class="item-text">
      <div class="label">{item['label']}</div>
      <div class="desc">{item['desc']}</div>
    </div>
  </div>"""
    return SLIDE_2_TEMPLATE.format(
        shared_css=SHARED_CSS,
        tag=cfg['slide_2']['tag'],
        title_gradient=cfg['slide_2']['title_gradient'],
        subtitle=cfg['slide_2']['subtitle'],
        items_html=items_html,
        issue_label=issue_label,
    )

# ============= SLIDE 3 — CLUSTER B (amber list with WHEN/WHERE triggers) =============
SLIDE_3_TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>Slide 3 — Cluster B</title>
<style>{shared_css}
body {{ background-image: radial-gradient(ellipse 100% 60% at 70% 15%, rgba(245,158,11,0.22), transparent 60%), radial-gradient(ellipse 60% 40% at 12% 90%, rgba(16,185,129,0.08), transparent 60%); }}
.tag {{ display: inline-block; padding: 10px 22px; background: rgba(245,158,11,0.18); border: 1px solid rgba(245,158,11,0.6); border-radius: 999px; color: var(--amber); font-size: 16px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; width: fit-content; margin-bottom: 22px; }}
.title {{ font-size: 70px; font-weight: 800; line-height: 1.05; letter-spacing: -0.03em; margin-bottom: 16px; }}
.title .gradient {{ background: linear-gradient(135deg, var(--amber) 0%, #fbbf24 100%); -webkit-background-clip: text; background-clip: text; -webkit-text-fill-color: transparent; }}
.subtitle {{ font-size: 24px; font-weight: 500; color: var(--text-mute); margin-bottom: 30px; line-height: 1.4; }}
.subtitle strong {{ color: var(--amber); font-weight: 700; }}
.cluster-list {{ display: flex; flex-direction: column; gap: 13px; flex: 1; }}
.item {{ display: flex; gap: 22px; align-items: center; padding: 18px 24px; background: rgba(245,158,11,0.06); border-left: 4px solid var(--amber); border-radius: 8px; box-shadow: -2px 0 16px -10px var(--amber-glow); }}
.item-num {{ font-size: 30px; font-weight: 900; color: var(--amber); min-width: 95px; letter-spacing: -0.03em; text-shadow: 0 0 12px rgba(245,158,11,0.4); }}
.item-text {{ flex: 1; }}
.item-text .label {{ font-size: 21px; font-weight: 700; color: var(--text); margin-bottom: 2px; }}
.item-text .desc {{ font-size: 16px; font-weight: 400; color: var(--text-mute); line-height: 1.35; }}
.item-text .when {{ color: var(--amber); font-weight: 600; }}
</style></head><body><div class="grid-texture"></div>
<div class="container">
  <div class="tag">{tag}</div>
  <h2 class="title"><span class="gradient">{title_gradient}</span></h2>
  <p class="subtitle">{subtitle}</p>
  <div class="cluster-list">{items_html}</div>
</div>
<div class="footer">
  <div><span class="brand-name">eucomply<span class="accent">hub</span></span> &middot; {issue_label}</div>
  <div class="slide-num">03 / 05</div>
</div></body></html>"""

def build_slide_3(cfg, issue_label):
    items_html = ""
    for item in cfg['slide_3']['items']:
        when_html = f'<span class="when">{item["when"]}</span> ' if 'when' in item else ''
        items_html += f"""
  <div class="item">
    <div class="item-num">{item['num']}</div>
    <div class="item-text">
      <div class="label">{item['label']}</div>
      <div class="desc">{when_html}{item['desc']}</div>
    </div>
  </div>"""
    return SLIDE_3_TEMPLATE.format(
        shared_css=SHARED_CSS,
        tag=cfg['slide_3']['tag'],
        title_gradient=cfg['slide_3']['title_gradient'],
        subtitle=cfg['slide_3']['subtitle'],
        items_html=items_html,
        issue_label=issue_label,
    )

# ============= SLIDE 4 — DECODER APPLIED (3 buckets profile) =============
SLIDE_4_TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>Slide 4 — Profile</title>
<style>{shared_css}
body {{ background-image: radial-gradient(ellipse 80% 50% at 20% 18%, rgba(16,185,129,0.18), transparent 60%), radial-gradient(ellipse 80% 50% at 80% 80%, rgba(245,158,11,0.15), transparent 60%); }}
.tag {{ display: inline-block; padding: 10px 22px; background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.2); border-radius: 999px; color: var(--text); font-size: 15px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; width: fit-content; margin-bottom: 28px; }}
.title {{ font-size: 60px; font-weight: 800; line-height: 1.0; letter-spacing: -0.03em; color: var(--text); margin-bottom: 14px; }}
.subtitle {{ font-size: 24px; font-weight: 500; color: var(--text-mute); margin-bottom: 50px; }}
.row {{ margin-bottom: 32px; padding: 28px 32px; border-radius: 12px; position: relative; }}
.row.always {{ background: rgba(16,185,129,0.10); border: 1px solid rgba(16,185,129,0.4); box-shadow: 0 0 24px rgba(16,185,129,0.12); }}
.row.maybe {{ background: rgba(245,158,11,0.10); border: 1px solid rgba(245,158,11,0.4); box-shadow: 0 0 24px rgba(245,158,11,0.12); }}
.row.no {{ background: rgba(255,255,255,0.04); border: 1px solid rgba(255,255,255,0.12); }}
.row-label {{ font-size: 18px; font-weight: 800; letter-spacing: 0.08em; text-transform: uppercase; margin-bottom: 12px; }}
.row.always .row-label {{ color: var(--emerald); }}
.row.maybe .row-label {{ color: var(--amber); }}
.row.no .row-label {{ color: var(--text-mute); }}
.cluster-row {{ font-size: 30px; font-weight: 800; color: var(--text); letter-spacing: -0.02em; margin-bottom: 8px; }}
.row-detail {{ font-size: 17px; font-weight: 400; color: var(--text-mute); line-height: 1.4; }}
</style></head><body><div class="grid-texture"></div>
<div class="container">
  <div class="tag">{tag}</div>
  <h2 class="title">{title}</h2>
  <p class="subtitle">{subtitle}</p>
  {buckets_html}
</div>
<div class="footer">
  <div><span class="brand-name">eucomply<span class="accent">hub</span></span> &middot; {issue_label}</div>
  <div class="slide-num">04 / 05</div>
</div></body></html>"""

def build_slide_4(cfg, issue_label):
    buckets_html = ""
    for bucket in cfg['slide_4']['buckets']:
        buckets_html += f"""
  <div class="row {bucket['status']}">
    <div class="row-label">{bucket['label']}</div>
    <div class="cluster-row">{bucket['cluster_row']}</div>
    <div class="row-detail">{bucket['detail']}</div>
  </div>"""
    return SLIDE_4_TEMPLATE.format(
        shared_css=SHARED_CSS,
        tag=cfg['slide_4']['tag'],
        title=cfg['slide_4']['title'],
        subtitle=cfg['slide_4']['subtitle'],
        buckets_html=buckets_html,
        issue_label=issue_label,
    )

# ============= SLIDE 5 — CTA =============
SLIDE_5_TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>Slide 5 — CTA</title>
<style>{shared_css}
body {{ background-image: radial-gradient(ellipse 100% 70% at 50% 30%, rgba(16,185,129,0.30), transparent 60%), radial-gradient(ellipse 60% 40% at 50% 95%, rgba(245,158,11,0.20), transparent 60%); }}
.container {{ align-items: center; justify-content: center; text-align: center; }}
.logo {{ width: 110px; height: 110px; margin-bottom: 40px; filter: drop-shadow(0 0 24px var(--emerald-glow)); }}
.title {{ font-size: 90px; font-weight: 900; line-height: 1.0; letter-spacing: -0.04em; margin-bottom: 30px; }}
.title .gradient {{ background: linear-gradient(135deg, var(--emerald) 0%, #34d399 35%, var(--amber) 100%); -webkit-background-clip: text; background-clip: text; -webkit-text-fill-color: transparent; filter: drop-shadow(0 0 30px rgba(16,185,129,0.4)); }}
.subtitle {{ font-size: 28px; font-weight: 500; line-height: 1.5; color: var(--text-mute); margin-bottom: 60px; max-width: 720px; }}
.divider {{ width: 120px; height: 4px; background: linear-gradient(90deg, var(--emerald), var(--amber)); border-radius: 2px; margin: 16px 0 48px; }}
.url-line {{ font-size: 32px; font-weight: 700; color: var(--text); letter-spacing: -0.01em; }}
.url-line .accent {{ color: var(--emerald); text-shadow: 0 0 16px var(--emerald-glow); }}
.footer-meta {{ position: absolute; bottom: 60px; left: 80px; right: 80px; text-align: center; font-size: 16px; color: var(--text-mute); }}
</style></head><body><div class="grid-texture"></div>
<div class="container">
  <svg class="logo" viewBox="0 0 48 48" xmlns="http://www.w3.org/2000/svg">
    <defs><linearGradient id="logoGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#10b981"/><stop offset="100%" stop-color="#f59e0b"/>
    </linearGradient></defs>
    <path d="M24 4L8 10v14c0 9.5 7 18.5 16 20 9-1.5 16-10.5 16-20V10L24 4z" fill="url(#logoGrad)"/>
    <path d="M16 24l5 5 11-11" stroke="white" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
  </svg>
  <h2 class="title">{title_main}<br><span class="gradient">{title_gradient}</span></h2>
  <div class="divider"></div>
  <p class="subtitle">{subtitle}</p>
  <div class="url-line">eucomply<span class="accent">hub</span>.com</div>
</div>
<div class="footer-meta">{footer_meta}</div>
</body></html>"""

def build_slide_5(cfg):
    return SLIDE_5_TEMPLATE.format(
        shared_css=SHARED_CSS,
        title_main=cfg['slide_5']['title_main'],
        title_gradient=cfg['slide_5']['title_gradient'],
        subtitle=cfg['slide_5']['subtitle'],
        footer_meta=cfg['slide_5']['footer_meta'],
    )

# ============= MAIN =============
def main():
    if len(sys.argv) < 3:
        print("Usage: python3 build_issue.py <config.yaml> <output_dir>")
        sys.exit(1)

    config_path = Path(sys.argv[1])
    output_dir = Path(sys.argv[2])
    output_dir.mkdir(parents=True, exist_ok=True)

    with open(config_path) as f:
        cfg = yaml.safe_load(f)

    issue_num = cfg['issue_number']
    issue_total = cfg['issue_total']
    issue_label = f"Issue #{issue_num} Decoder"

    print(f"📂 Config: {config_path}")
    print(f"📦 Issue #{issue_num} of {issue_total}")
    print(f"🗓  Post: {cfg['post_date']} {cfg['post_time']}")

    # Verification flags
    ver = cfg.get('verification', {})
    print(f"\n🔍 Verification: {ver.get('status', '⚠️ NIE verified')}")
    print(f"   Source: {ver.get('source', 'TBD')}")
    if 'facts' in ver:
        print(f"   Facts: {ver['facts']}")

    # Build all 5 slides
    slides = [
        ("slide_1.html", build_slide_1(cfg)),
        ("slide_2.html", build_slide_2(cfg, issue_label)),
        ("slide_3.html", build_slide_3(cfg, issue_label)),
        ("slide_4.html", build_slide_4(cfg, issue_label)),
        ("slide_5.html", build_slide_5(cfg)),
    ]

    print(f"\n✅ Generated:")
    for filename, html in slides:
        path = output_dir / filename
        path.write_text(html)
        print(f"   {path} ({len(html)} bytes)")

    print(f"\n🎨 Next: Render via Playwright → {output_dir}/png/")
    print(f"📝 LinkedIn body: see config['linkedin_post_body']")

if __name__ == "__main__":
    main()
