import csv
import math
import os
import fitz  # PyMuPDF

FIG_DIR = "output/周一汇报_反重力派单/03_各牌号定量性能与数据可比性/revision_01/figures"
os.makedirs(FIG_DIR, exist_ok=True)

def svg_to_png(svg_path, png_path, dpi=200):
    doc = fitz.open(svg_path)
    page = doc[0]
    zoom = dpi / 72.0
    mat = fitz.Matrix(zoom, zoom)
    pix = page.get_pixmap(matrix=mat, alpha=False)
    pix.save(png_path)
    print(f"Rendered: {png_path} ({pix.width}x{pix.height})")

# =========================================================================
# 1. GENERATE P3 MASTER FACET CHART (Bs vs Ms(T) by Grade)
# =========================================================================
def generate_p3_chart():
    csv_path = "input/fe-soft-magnetic-composition-research/01-codex-research/data/02-saturation-coercivity-plotted-data.csv"
    with open(csv_path, 'r', encoding='utf-8-sig') as f:
        rows = list(csv.DictReader(f))

    W, H = 1600, 960
    pad_top = 110
    pad_bot = 95
    pad_side = 80
    gap = 80
    panel_w = (W - 2 * pad_side - gap) / 2  # 680 px
    panel_h = H - pad_top - pad_bot         # 755 px

    x_min, x_max = 1.10, 2.05
    y_min, y_max = 0.3, 120.0
    log_y_min, log_y_max = math.log10(y_min), math.log10(y_max)

    def to_coords(panel_idx, sat, hc):
        left_base = pad_side if panel_idx == 0 else pad_side + panel_w + gap
        px = left_base + (sat - x_min) / (x_max - x_min) * panel_w
        log_hc = math.log10(max(0.3, min(120.0, hc)))
        py = (pad_top + panel_h) - (log_hc - log_y_min) / (log_y_max - log_y_min) * panel_h
        return px, py

    def get_grade_info(g_str):
        g = g_str.upper()
        if '1K107' in g:
            return '1K107 系列', '#005BAC', '1K107'
        elif '1K101' in g:
            return '1K101 系列', '#0D9488', '1K101'
        elif '1K109' in g:
            return '1K109 系列', '#D97706', '1K109'
        elif '1K112' in g:
            return '1K112 系列', '#7C3AED', '1K112'
        elif '1K114' in g:
            return '1K114 系列', '#2563EB', '1K114'
        elif '1K108' in g or '1K401' in g or 'CO' in g:
            return '1K108/高Co', '#DC2626', '1K108'
        elif '1K106' in g:
            return '1K106 系列', '#475569', '1K106'
        elif '1K104' in g:
            return '1K104 系列', '#B45309', '1K104'
        else:
            return '其他探索', '#64748B', 'OTHER'

    def render_marker(cx, cy, state, color, tier, r=8):
        stroke_w = "2.5" if 'direct' in tier or 'original' in tier else "1.5"
        stroke_col = "#0F172A" if 'direct' in tier or 'original' in tier else color
        fill_col = color if 'related' not in tier else "#FFFFFF"
        dash = 'stroke-dasharray="3,2"' if 'related' in tier else ''

        s_lower = state.lower()
        if 'nano' in s_lower:
            d = f"M {cx} {cy-r*1.3} L {cx+r*1.3} {cy} L {cx} {cy+r*1.3} L {cx-r*1.3} {cy} Z"
            return f'<path d="{d}" fill="{fill_col}" stroke="{stroke_col}" stroke-width="{stroke_w}" {dash} />'
        elif 'as-quenched' in s_lower or 'transitional' in s_lower or 'composite' in s_lower:
            d = f"M {cx} {cy-r*1.3} L {cx+r*1.2} {cy+r*1.1} L {cx-r*1.2} {cy+r*1.1} Z"
            return f'<path d="{d}" fill="{fill_col}" stroke="{stroke_col}" stroke-width="{stroke_w}" {dash} />'
        else:
            return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill_col}" stroke="{stroke_col}" stroke-width="{stroke_w}" {dash} />'

    svg = []
    svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
    svg.append('<defs>')
    svg.append('<style>')
    svg.append("text { font-family: 'Microsoft YaHei', 'PingFang SC', Arial, sans-serif; }")
    svg.append('.axis-title { font-size: 20px; font-weight: bold; fill: #1E293B; text-anchor: middle; }')
    svg.append('.panel-title { font-size: 22px; font-weight: bold; fill: #0352A4; }')
    svg.append('.panel-subtitle { font-size: 15px; fill: #64748B; }')
    svg.append('.tick-text { font-size: 16px; fill: #475569; }')
    svg.append('.grid-line { stroke: #E2E8F0; stroke-width: 1; stroke-dasharray: 4,4; }')
    svg.append('.axis-line { stroke: #94A3B8; stroke-width: 2; }')
    svg.append('.badge-text { font-size: 15px; font-weight: bold; }')
    svg.append('</style>')
    svg.append('</defs>')

    svg.append(f'<rect width="{W}" height="{H}" fill="#FFFFFF" rx="12" />')

    # Top Global Legend Box (Centered, perfectly placed)
    svg.append('<g transform="translate(420, 16)">')
    svg.append('<rect x="0" y="0" width="760" height="44" fill="#F1F5F9" rx="8" stroke="#CBD5E1" stroke-width="1.2" />')
    items = [
        ("1K107 系列", "#005BAC"),
        ("1K101 系列", "#0D9488"),
        ("1K109 系列", "#D97706"),
        ("1K112 系列", "#7C3AED"),
        ("1K114 系列", "#2563EB"),
        ("1K108/Co", "#DC2626")
    ]
    cur_x = 20
    for name, col in items:
        svg.append(f'<circle cx="{cur_x+8}" cy="22" r="6" fill="{col}" stroke="#0F172A" stroke-width="1.2" />')
        svg.append(f'<text x="{cur_x+20}" y="27" font-size="14px" font-weight="bold" fill="#334155">{name}</text>')
        cur_x += 92

    # Shapes in legend
    svg.append(f'<path d="M {cur_x+6} 16 L {cur_x+12} 22 L {cur_x+6} 28 L {cur_x} 22 Z" fill="#64748B" stroke="#0F172A" stroke-width="1" />')
    svg.append(f'<text x="{cur_x+18}" y="27" font-size="14px" fill="#475569">纳米晶</text>')
    cur_x += 75
    svg.append(f'<circle cx="{cur_x+6}" cy="22" r="6" fill="#64748B" stroke="#0F172A" stroke-width="1" />')
    svg.append(f'<text x="{cur_x+18}" y="27" font-size="14px" fill="#475569">非晶态</text>')
    svg.append('</g>')

    panels = [
        {"title": "分面 A · 闭路磁通密度 Bs (T) 体系", "sub": "宏观实测总磁通 · 带材合格与相容样本集 (N=28)", "idx": 0},
        {"title": "分面 B · 开路/标称磁化 Ms (T) 体系", "sub": "本征饱和磁化 · 块体棒材与探索样品集 (N=35)", "idx": 1}
    ]

    for p in panels:
        p_idx = p["idx"]
        left = pad_side if p_idx == 0 else pad_side + panel_w + gap

        # Panel card background
        svg.append(f'<rect x="{left}" y="{pad_top}" width="{panel_w}" height="{panel_h}" fill="#F8FAFC" rx="8" stroke="#E2E8F0" stroke-width="1.5" />')

        # Header (Now with plenty of room below legend)
        svg.append(f'<text x="{left + 20}" y="{pad_top - 32}" class="panel-title">{p["title"]}</text>')
        svg.append(f'<text x="{left + 20}" y="{pad_top - 10}" class="panel-subtitle">{p["sub"]}</text>')

        # Y-Grid lines and ticks
        y_ticks = [0.5, 1.0, 2.0, 5.0, 10.0, 20.0, 50.0, 100.0]
        for yt in y_ticks:
            _, py = to_coords(p_idx, 1.5, yt)
            svg.append(f'<line x1="{left}" y1="{py}" x2="{left + panel_w}" y2="{py}" class="grid-line" />')
            svg.append(f'<text x="{left - 12}" y="{py + 5}" class="tick-text" text-anchor="end">{yt}</text>')

        # X-Grid lines and ticks
        x_ticks = [1.2, 1.4, 1.6, 1.8, 2.0]
        for xt in x_ticks:
            px, _ = to_coords(p_idx, xt, 1.0)
            svg.append(f'<line x1="{px}" y1="{pad_top}" x2="{px}" y2="{pad_top + panel_h}" class="grid-line" />')
            svg.append(f'<text x="{px}" y="{pad_top + panel_h + 28}" class="tick-text" text-anchor="middle">{xt:.1f}</text>')

        # Axis Borders
        svg.append(f'<line x1="{left}" y1="{pad_top + panel_h}" x2="{left + panel_w}" y2="{pad_top + panel_h}" class="axis-line" />')
        svg.append(f'<line x1="{left}" y1="{pad_top}" x2="{left}" y2="{pad_top + panel_h}" class="axis-line" />')

        # Axis Titles
        x_label = "饱和磁感应强度 Bs (T)" if p_idx == 0 else "标称饱和磁化强度 Ms (T)"
        svg.append(f'<text x="{left + panel_w/2}" y="{pad_top + panel_h + 60}" class="axis-title">{x_label}</text>')
        if p_idx == 0:
            svg.append(f'<text x="{left - 55}" y="{pad_top + panel_h/2}" class="axis-title" transform="rotate(-90 {left - 55} {pad_top + panel_h/2})">矫顽力 Hc (A/m) [对数坐标]</text>')

    # Separate Points
    bs_points = []
    ms_points = []
    for r in rows:
        sq = r.get('saturation_quantity_original', '')
        if sq.startswith('Bs'):
            bs_points.append(r)
        else:
            ms_points.append(r)

    # Plot Facet A (Bs)
    for r in bs_points:
        sat = float(r['saturation_T'])
        hc = float(r['Hc_Am'])
        px, py = to_coords(0, sat, hc)
        _, color, _ = get_grade_info(r['grade_index'])
        svg.append(render_marker(px, py, r['state'], color, r['evidence_tier'], r=7))

    # Plot Facet B (Ms)
    for r in ms_points:
        sat = float(r['saturation_T'])
        hc = float(r['Hc_Am'])
        px, py = to_coords(1, sat, hc)
        _, color, _ = get_grade_info(r['grade_index'])
        svg.append(render_marker(px, py, r['state'], color, r['evidence_tier'], r=7))

    # Add Prominent Callout Badges with tuned offsets
    def add_badge(panel_idx, sat, hc, text, subtext, color, offset_x=0, offset_y=-40):
        px, py = to_coords(panel_idx, sat, hc)
        bx, by = px + offset_x, py + offset_y
        bw = max(len(text), len(subtext)) * 11 + 24
        bh = 40
        svg.append(f'<line x1="{px}" y1="{py}" x2="{bx + bw/2}" y2="{by + bh/2}" stroke="{color}" stroke-width="1.8" stroke-dasharray="2,2" />')
        svg.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="#FFFFFF" rx="6" stroke="{color}" stroke-width="2" filter="drop-shadow(0px 2px 4px rgba(0,0,0,0.1))" />')
        svg.append(f'<text x="{bx + 12}" y="{by + 17}" fill="{color}" class="badge-text">{text}</text>')
        svg.append(f'<text x="{bx + 12}" y="{by + 33}" fill="#64748B" font-size="12px" font-weight="normal">{subtext}</text>')

    # Facet A Badges
    add_badge(0, 1.25, 0.5, "1K107-D (FINEMET)", "1.25 T | 0.5 A/m · 超低矫顽", "#005BAC", offset_x=-30, offset_y=-50)
    add_badge(0, 1.56, 2.0, "1K101-D (2605SA1)", "1.56 T | 2.0 A/m · 工业基准", "#0D9488", offset_x=-30, offset_y=-50)
    add_badge(0, 1.85, 6.1, "1K109-D (NANOMET)", "1.85 T | 6.1 A/m · 高磁感", "#D97706", offset_x=-140, offset_y=-48)
    add_badge(0, 1.70, 5.8, "1K112-D (Fe90Zr7B3)", "1.70 T | 5.8 A/m · 纳米晶", "#7C3AED", offset_x=-150, offset_y=15)
    add_badge(0, 1.61, 10.0, "1K108 (Fe-Co基)", "1.61 T | 10.0 A/m · 高温探索", "#DC2626", offset_x=15, offset_y=-40)

    # Facet B Badges (Tuned positions so no cutoff!)
    add_badge(1, 1.78, 1.6, "PCT300 脉冲退火", "1.78 T | 1.6 A/m · 超细10nm", "#D97706", offset_x=-70, offset_y=28)
    add_badge(1, 1.44, 1.2, "1K114-K (Fe-P-C)", "1.44 T | 1.2 A/m · 块体相容", "#2563EB", offset_x=-150, offset_y=-45)
    add_badge(1, 1.37, 16.5, "1K106 (Fe80P11C9)", "1.37 T | 16.5 A/m · 探索棒材", "#475569", offset_x=15, offset_y=-35)
    add_badge(1, 1.92, 2.2, "1K104 (FeCo85)", "1.92 T | 2.2 A/m · 极高饱和", "#B45309", offset_x=-160, offset_y=-45)

    svg.append('</svg>')

    out_svg = os.path.join(FIG_DIR, "fig_p3_master_facet.svg")
    out_png = os.path.join(FIG_DIR, "fig_p3_master_facet.png")
    with open(out_svg, 'w', encoding='utf-8') as f:
        f.write("\n".join(svg))
    print(f"Generated: {out_svg}")
    svg_to_png(out_svg, out_png, dpi=200)

# =========================================================================
# 2. GENERATE P7 PERMEABILITY CHART (μi vs μe)
# =========================================================================
def generate_p7_chart():
    W, H = 1400, 840
    svg = []
    svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
    svg.append('<defs>')
    svg.append('<style>')
    svg.append("text { font-family: 'Microsoft YaHei', 'PingFang SC', Arial, sans-serif; }")
    svg.append('.title { font-size: 24px; font-weight: bold; fill: #0352A4; }')
    svg.append('.subtitle { font-size: 16px; fill: #64748B; }')
    svg.append('.bar-val { font-size: 19px; font-weight: bold; fill: #1E293B; }')
    svg.append('.bar-label { font-size: 17px; font-weight: bold; fill: #334155; }')
    svg.append('.bar-sub { font-size: 14px; fill: #64748B; }')
    svg.append('</style>')
    svg.append('</defs>')

    svg.append(f'<rect width="{W}" height="{H}" fill="#FFFFFF" rx="12" />')

    pad = 60
    p_w = (W - 3 * pad) / 2
    p_h = 670
    top = 110

    svg.append('<text x="60" y="50" class="title">磁导率多子集定量对比：1 kHz 交流有效磁导率 μe 与初始磁导率 μi</text>')
    svg.append('<text x="60" y="80" class="subtitle">严格界定测试激励与频段 · 拒绝跨子集混淆 · 来源：Kubota 2011, Li 2019, Shi 2026</text>')

    # 1. Left Panel: 1 kHz μe
    left_1 = pad
    svg.append(f'<rect x="{left_1}" y="{top}" width="{p_w}" height="{p_h}" fill="#F8FAFC" rx="8" stroke="#E2E8F0" stroke-width="1.5" />')
    svg.append(f'<text x="{left_1 + 20}" y="{top + 38}" font-size="20px" font-weight="bold" fill="#0352A4">子集 A · 1 kHz 交流有效磁导率 μe (Hm = 0.4 A/m)</text>')
    svg.append(f'<text x="{left_1 + 20}" y="{top + 64}" font-size="14px" fill="#64748B">工程交变工况阻抗响应 · 闭路环样实测</text>')

    mu_e_data = [
        {"name": "1K112-D", "comp": "Fe90Zr7B3 纳米晶", "val": 29000, "col": "#7C3AED"},
        {"name": "1K109-D", "comp": "Fe85Si2B8P4Cu1 纳米晶", "val": 27000, "col": "#D97706"},
        {"name": "1K101-D", "comp": "Fe78Si9B13 非晶带材", "val": 10600, "col": "#0D9488"},
        {"name": "1K114-K", "comp": "Fe76P5(SiBC)19 块体棒材", "val": 17000, "col": "#2563EB"},
        {"name": "电工硅钢", "comp": "无取向 3%Si 硅钢片", "val": 720, "col": "#64748B"}
    ]

    max_val_e = 32000
    b_y = top + 100
    row_h = 100
    for item in mu_e_data:
        bw = (item["val"] / max_val_e) * (p_w - 240)
        svg.append(f'<text x="{left_1 + 20}" y="{b_y + 22}" class="bar-label">{item["name"]}</text>')
        svg.append(f'<text x="{left_1 + 20}" y="{b_y + 44}" class="bar-sub">{item["comp"]}</text>')
        svg.append(f'<rect x="{left_1 + 210}" y="{b_y + 6}" width="{bw}" height="32" fill="{item["col"]}" rx="4" />')
        svg.append(f'<text x="{left_1 + 220 + bw}" y="{b_y + 28}" class="bar-val">{item["val"]:,}</text>')
        b_y += row_h

    # 2. Right Panel: μi & Audit Highlight
    left_2 = pad * 2 + p_w
    svg.append(f'<rect x="{left_2}" y="{top}" width="{p_w}" height="{p_h}" fill="#F8FAFC" rx="8" stroke="#E2E8F0" stroke-width="1.5" />')
    svg.append(f'<text x="{left_2 + 20}" y="{top + 38}" font-size="20px" font-weight="bold" fill="#005BAC">子集 B · 初始磁导率 μi 与定义冲突审计</text>')
    svg.append(f'<text x="{left_2 + 20}" y="{top + 64}" font-size="14px" fill="#64748B">极限弱场畴壁位移自由度 · Shi 2026 Table 1</text>')

    mu_i_data = [
        {"name": "1K107-D", "comp": "Fe73.5Si13.5B9Nb3Cu1 (FINEMET)", "val": 50000, "col": "#005BAC"},
        {"name": "1K107改型", "comp": "Fe75.5Co0.5Mo0.5Cu1Nb1.5Si13B8", "val": 36000, "col": "#0284C7"},
        {"name": "1K109-D", "comp": "Fe85B8Si3.5P3.5 纳米晶", "val": 9100, "col": "#D97706"},
        {"name": "1K108", "comp": "Fe44Co44Zr7B4Cu1 纳米晶", "val": 1800, "col": "#DC2626"}
    ]

    max_val_i = 55000
    b_y = top + 100
    row_h_i = 85
    for item in mu_i_data:
        bw = (item["val"] / max_val_i) * (p_w - 240)
        svg.append(f'<text x="{left_2 + 20}" y="{b_y + 20}" class="bar-label">{item["name"]}</text>')
        svg.append(f'<text x="{left_2 + 20}" y="{b_y + 40}" class="bar-sub">{item["comp"]}</text>')
        svg.append(f'<rect x="{left_2 + 210}" y="{b_y + 4}" width="{bw}" height="32" fill="{item["col"]}" rx="4" />')
        svg.append(f'<text x="{left_2 + 220 + bw}" y="{b_y + 26}" class="bar-val">{item["val"]:,}</text>')
        b_y += row_h_i

    # Bottom Audit Box in Right Panel
    aud_y = top + 470
    svg.append(f'<rect x="{left_2 + 16}" y="{aud_y}" width="{p_w - 32}" height="175" fill="#FEF2F2" rx="8" stroke="#FCA5A5" stroke-width="1.5" />')
    svg.append(f'<text x="{left_2 + 32}" y="{aud_y + 32}" font-size="18px" font-weight="bold" fill="#B91C1C">【独立审计剔除点说明】数值 10,830 之争</text>')
    svg.append(f'<text x="{left_2 + 32}" y="{aud_y + 64}" font-size="15px" fill="#7F1D1D">· 样品配方：Fe84B8.5Si4.1P3.25C0.15 (非晶前驱体)</text>')
    svg.append(f'<text x="{left_2 + 32}" y="{aud_y + 92}" font-size="15px" fill="#7F1D1D">· 综述 R26 Table 1 标注为：初始磁导率 μi (未标频率)</text>')
    svg.append(f'<text x="{left_2 + 32}" y="{aud_y + 120}" font-size="15px" fill="#7F1D1D">· 综述 R19 Table 9 标注为：1 kHz 交流有效磁导率 μe</text>')
    svg.append(f'<text x="{left_2 + 32}" y="{aud_y + 150}" font-size="15px" font-weight="bold" fill="#991B1B">➔ 结论：存在综述二级转录冲突，坚决扣留剔除，绝不作为双点画图！</text>')

    svg.append('</svg>')

    out_svg = os.path.join(FIG_DIR, "fig_p7_permeability.svg")
    out_png = os.path.join(FIG_DIR, "fig_p7_permeability.png")
    with open(out_svg, 'w', encoding='utf-8') as f:
        f.write("\n".join(svg))
    print(f"Generated: {out_svg}")
    svg_to_png(out_svg, out_png, dpi=200)

# =========================================================================
# 3. GENERATE P8 50Hz LOSS CHART (Kubota 2011 50Hz 1.5T & 1.7T)
# =========================================================================
def generate_p8_chart():
    W, H = 1400, 840
    svg = []
    svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
    svg.append('<defs>')
    svg.append('<style>')
    svg.append("text { font-family: 'Microsoft YaHei', 'PingFang SC', Arial, sans-serif; }")
    svg.append('.title { font-size: 24px; font-weight: bold; fill: #0352A4; }')
    svg.append('.subtitle { font-size: 16px; fill: #64748B; }')
    svg.append('.bar-val { font-size: 20px; font-weight: bold; fill: #1E293B; }')
    svg.append('.bar-label { font-size: 18px; font-weight: bold; fill: #334155; }')
    svg.append('.bar-sub { font-size: 14px; fill: #64748B; }')
    svg.append('</style>')
    svg.append('</defs>')

    svg.append(f'<rect width="{W}" height="{H}" fill="#FFFFFF" rx="12" />')

    svg.append('<text x="60" y="50" class="title">50 Hz 工业工频同工况铁损定量对比 (Kubota 2011 受控实测)</text>')
    svg.append('<text x="60" y="80" class="subtitle">单片试样 · 正弦交流励磁 · 严格对齐 1.5 T 与 1.7 T · 核实 1K109 单一真实成分</text>')

    pad = 60
    p_w = (W - 3 * pad) / 2
    p_h = 580
    top = 110

    # Left Panel: 1.5 T
    left_1 = pad
    svg.append(f'<rect x="{left_1}" y="{top}" width="{p_w}" height="{p_h}" fill="#F8FAFC" rx="8" stroke="#E2E8F0" stroke-width="1.5" />')
    svg.append(f'<text x="{left_1 + 20}" y="{top + 38}" font-size="22px" font-weight="bold" fill="#0352A4">基准条件一 · 50 Hz / 1.5 T 铁损 (W/kg)</text>')
    svg.append(f'<text x="{left_1 + 20}" y="{top + 64}" font-size="15px" fill="#64748B">配电变压器标准工作磁密 · 单片对比</text>')

    loss_15 = [
        {"name": "1K109-D (NANOMET)", "comp": "Fe85Si2B8P4Cu1 纳米晶", "val": 0.25, "col": "#D97706"},
        {"name": "1K112-D 纳米晶", "comp": "Fe90Zr7B3 纳米晶", "val": 0.24, "col": "#7C3AED"},
        {"name": "1K101-D (2605SA1)", "comp": "Fe78Si9B13 非晶带材", "val": 0.68, "col": "#0D9488"},
        {"name": "无取向硅钢 (0.35mm)", "comp": "Fe-Si 3 mass% 晶态对照", "val": 2.02, "col": "#64748B"}
    ]

    max_v1 = 2.2
    b_y = top + 105
    row_h = 105
    for item in loss_15:
        bw = (item["val"] / max_v1) * (p_w - 270)
        svg.append(f'<text x="{left_1 + 20}" y="{b_y + 22}" class="bar-label">{item["name"]}</text>')
        svg.append(f'<text x="{left_1 + 20}" y="{b_y + 46}" class="bar-sub">{item["comp"]}</text>')
        svg.append(f'<rect x="{left_1 + 230}" y="{b_y + 6}" width="{bw}" height="36" fill="{item["col"]}" rx="4" />')
        svg.append(f'<text x="{left_1 + 242 + bw}" y="{b_y + 32}" class="bar-val">{item["val"]:.2f} W/kg</text>')
        b_y += row_h

    # Right Panel: 1.7 T
    left_2 = pad * 2 + p_w
    svg.append(f'<rect x="{left_2}" y="{top}" width="{p_w}" height="{p_h}" fill="#F8FAFC" rx="8" stroke="#E2E8F0" stroke-width="1.5" />')
    svg.append(f'<text x="{left_2 + 20}" y="{top + 38}" font-size="22px" font-weight="bold" fill="#005BAC">基准条件二 · 50 Hz / 1.7 T 铁损 (W/kg)</text>')
    svg.append(f'<text x="{left_2 + 20}" y="{top + 64}" font-size="15px" fill="#64748B">极限高磁感强励磁 · 传统非晶深度饱和不可达</text>')

    loss_17 = [
        {"name": "1K109-D (NANOMET)", "comp": "Fe85Si2B8P4Cu1 纳米晶", "val": 0.38, "col": "#D97706"},
        {"name": "1K112-D 纳米晶", "comp": "Fe90Zr7B3 纳米晶", "val": 0.41, "col": "#7C3AED"},
        {"name": "取向硅钢 (0.27mm)", "comp": "Fe-Si 3 mass% 磁畴细化", "val": 0.84, "col": "#334155"},
        {"name": "无取向硅钢 (0.35mm)", "comp": "Fe-Si 3 mass% 普通硅钢", "val": 3.48, "col": "#64748B"}
    ]

    max_v2 = 3.8
    b_y = top + 105
    for item in loss_17:
        bw = (item["val"] / max_v2) * (p_w - 270)
        svg.append(f'<text x="{left_2 + 20}" y="{b_y + 22}" class="bar-label">{item["name"]}</text>')
        svg.append(f'<text x="{left_2 + 20}" y="{b_y + 46}" class="bar-sub">{item["comp"]}</text>')
        svg.append(f'<rect x="{left_2 + 230}" y="{b_y + 6}" width="{bw}" height="36" fill="{item["col"]}" rx="4" />')
        svg.append(f'<text x="{left_2 + 242 + bw}" y="{b_y + 32}" class="bar-val">{item["val"]:.2f} W/kg</text>')
        b_y += row_h

    # Footnote
    fn_y = top + 605
    svg.append(f'<rect x="{left_1}" y="{fn_y}" width="{W - 2*pad}" height="85" fill="#F1F5F9" rx="8" stroke="#CBD5E1" stroke-width="1.2" />')
    svg.append(f'<text x="{left_1 + 24}" y="{fn_y + 30}" font-size="16px" font-weight="bold" fill="#1E293B">【关键实验审计与饱和约束说明】</text>')
    svg.append(f'<text x="{left_1 + 24}" y="{fn_y + 58}" font-size="15px" fill="#475569">1. 1K101-D (2605SA1) 饱和磁感仅 1.56 T，在 1.7 T 发生深度饱和，原文献未测 1.7 T 损耗；</text>')
    svg.append(f'<text x="{left_1 + 670}" y="{fn_y + 58}" font-size="15px" fill="#475569">2. 1K109-D 仅对应 Fe85Si2B8P4Cu1 单一真实配方（原表 row2 印刷错误已剔除）。</text>')

    svg.append('</svg>')

    out_svg = os.path.join(FIG_DIR, "fig_p8_loss.svg")
    out_png = os.path.join(FIG_DIR, "fig_p8_loss.png")
    with open(out_svg, 'w', encoding='utf-8') as f:
        f.write("\n".join(svg))
    print(f"Generated: {out_svg}")
    svg_to_png(out_svg, out_png, dpi=200)

if __name__ == "__main__":
    generate_p3_chart()
    generate_p7_chart()
    generate_p8_chart()
