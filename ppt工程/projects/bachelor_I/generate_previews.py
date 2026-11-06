# -*- coding: utf-8 -*-
"""
Generate HTML preview files for Deck 1, Deck 2, and combined view.
Embeds SVG directly for 100% crystal-clear vector rendering in any browser.
"""

import os

PROJECT_DIR = r"C:\Users\alone\OneDrive\Desktop\tools\projects\bachelor_I"
OUTPUT_DIR = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\output\20261101_bachelor-alloy-selection\drafts\I-narrative-decks"

def generate_preview_html(svg_dir, title, subtitle):
    svg_files = sorted([f for f in os.listdir(svg_dir) if f.endswith(".svg")])
    slides_html = []
    for idx, f in enumerate(svg_files, 1):
        path = os.path.join(svg_dir, f)
        with open(path, "r", encoding="utf-8") as fp:
            svg_content = fp.read()
        slides_html.append(f'''
        <div class="slide-container" id="slide-{idx}">
            <div class="slide-header">
                <span class="slide-num">Slide {idx:02d} / {len(svg_files):02d}</span>
                <span class="slide-file">{f}</span>
            </div>
            <div class="svg-wrapper">
                {svg_content}
            </div>
        </div>
        ''')
    
    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <title>{title}</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            background-color: #0F172A;
            color: #F8FAFC;
            margin: 0;
            padding: 40px 20px;
            display: flex;
            flex-direction: column;
            align-items: center;
        }}
        .header {{
            text-align: center;
            max-width: 1280px;
            margin-bottom: 30px;
        }}
        h1 {{
            font-size: 32px;
            margin: 0 0 10px 0;
            color: #38BDF8;
        }}
        p.subtitle {{
            font-size: 18px;
            color: #94A3B8;
            margin: 0 0 20px 0;
        }}
        .slide-container {{
            background: #1E293B;
            border-radius: 12px;
            box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.5);
            margin-bottom: 40px;
            width: 1280px;
            overflow: hidden;
            border: 1px solid #334155;
        }}
        .slide-header {{
            padding: 12px 24px;
            background: #0F172A;
            border-bottom: 1px solid #334155;
            display: flex;
            justify-content: space-between;
            font-size: 16px;
            font-weight: bold;
        }}
        .slide-num {{ color: #38BDF8; }}
        .slide-file {{ color: #94A3B8; font-family: monospace; }}
        .svg-wrapper {{
            width: 1280px;
            height: 720px;
            background: #FFFFFF;
        }}
        .svg-wrapper svg {{
            width: 100%;
            height: 100%;
            display: block;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>{title}</h1>
        <p class="subtitle">{subtitle} · 独立批次 I (bachelor_I)</p>
    </div>
    {"".join(slides_html)}
</body>
</html>'''
    return html

# Generate Deck 1 HTML
d1_dir = os.path.join(PROJECT_DIR, "deck1_conclusion_svg")
d1_html = generate_preview_html(d1_dir, "批次 I 候选稿 1：结论-证据-对比-方案 (12页完整汇报)", "北航材料学院本科毕设材料选型论证 · 结论优先型汇报")
with open(os.path.join(PROJECT_DIR, "preview_deck1.html"), "w", encoding="utf-8") as f:
    f.write(d1_html)
with open(os.path.join(OUTPUT_DIR, "preview_deck1.html"), "w", encoding="utf-8") as f:
    f.write(d1_html)

# Generate Deck 2 HTML
d2_dir = os.path.join(PROJECT_DIR, "deck2_screening_svg")
d2_html = generate_preview_html(d2_dir, "批次 I 候选稿 2：课题需求-筛选-直接实验对照-结论 (12页完整汇报)", "北航材料学院本科毕设材料选型论证 · 工程筛选型汇报")
with open(os.path.join(PROJECT_DIR, "preview_deck2.html"), "w", encoding="utf-8") as f:
    f.write(d2_html)
with open(os.path.join(OUTPUT_DIR, "preview_deck2.html"), "w", encoding="utf-8") as f:
    f.write(d2_html)

# Generate Combined HTML
def generate_combined_html():
    svgs1 = sorted([os.path.join(d1_dir, f) for f in os.listdir(d1_dir) if f.endswith(".svg")])
    svgs2 = sorted([os.path.join(d2_dir, f) for f in os.listdir(d2_dir) if f.endswith(".svg")])
    all_svgs = [(s, f"Deck 1 (结论先行) - Page {i:02d}") for i, s in enumerate(svgs1, 1)] + \
               [(s, f"Deck 2 (工程筛选) - Page {i:02d}") for i, s in enumerate(svgs2, 1)]
    
    slides_html = []
    for idx, (path, label) in enumerate(all_svgs, 1):
        with open(path, "r", encoding="utf-8") as fp:
            svg_content = fp.read()
        slides_html.append(f'''
        <div class="slide-container" id="slide-{idx}">
            <div class="slide-header">
                <span class="slide-num">Candidate {idx:02d} / {len(all_svgs):02d} ({label})</span>
                <span class="slide-file">{os.path.basename(path)}</span>
            </div>
            <div class="svg-wrapper">
                {svg_content}
            </div>
        </div>
        ''')
    
    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <title>独立候选池批次 I：双叙事 24 页全景候选池预览</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            background-color: #0F172A;
            color: #F8FAFC;
            margin: 0;
            padding: 40px 20px;
            display: flex;
            flex-direction: column;
            align-items: center;
        }}
        .header {{
            text-align: center;
            max-width: 1280px;
            margin-bottom: 30px;
        }}
        h1 {{
            font-size: 32px;
            margin: 0 0 10px 0;
            color: #38BDF8;
        }}
        p.subtitle {{
            font-size: 18px;
            color: #94A3B8;
            margin: 0 0 20px 0;
        }}
        .slide-container {{
            background: #1E293B;
            border-radius: 12px;
            box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.5);
            margin-bottom: 40px;
            width: 1280px;
            overflow: hidden;
            border: 1px solid #334155;
        }}
        .slide-header {{
            padding: 12px 24px;
            background: #0F172A;
            border-bottom: 1px solid #334155;
            display: flex;
            justify-content: space-between;
            font-size: 16px;
            font-weight: bold;
        }}
        .slide-num {{ color: #38BDF8; }}
        .slide-file {{ color: #94A3B8; font-family: monospace; }}
        .svg-wrapper {{
            width: 1280px;
            height: 720px;
            background: #FFFFFF;
        }}
        .svg-wrapper svg {{
            width: 100%;
            height: 100%;
            display: block;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>独立候选池批次 I：双叙事 24 页全景候选池预览</h1>
        <p class="subtitle">两套完整 12 页选型汇报（Deck 1 结论先行 + Deck 2 工程筛选）· 供 Codex 择页拼装 10 页终稿</p>
    </div>
    {"".join(slides_html)}
</body>
</html>'''
    return html

comb_html = generate_combined_html()
with open(os.path.join(PROJECT_DIR, "preview_all.html"), "w", encoding="utf-8") as f:
    f.write(comb_html)
with open(os.path.join(OUTPUT_DIR, "preview_all.html"), "w", encoding="utf-8") as f:
    f.write(comb_html)

print("Generated preview HTML files successfully!")
