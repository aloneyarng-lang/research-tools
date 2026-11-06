# -*- coding: utf-8 -*-
"""
Build Fully Editable PPTX Decks for Candidate Batch F (24 Slides):
- F1_powder_evidence_deck.pptx (12 slides)
- F2_core_loss_evidence_deck.pptx (12 slides)
- Batch_F_all_evidence_charts.pptx (24 slides)

Strictly adheres to user instructions:
- Widescreen 16:9 (13.333 x 7.5 inches)
- Microsoft YaHei / Arial
- Title: 28-30 pt bold
- Body text & Tables: >= 20 pt (Pt(20) to Pt(22))
- Key labels: >= 18 pt (Pt(18) to Pt(19))
- Top-Right BUAA logo on every slide
- In-memory mock PIL prevents ctypes/DLL errors without modifying venv
"""

import sys
import types
import os

# Pure in-memory mock PIL to bypass broken Windows ctypes/DLLs in python-pptx
m = types.ModuleType('PIL')
m_img = types.ModuleType('PIL.Image')
m_font = types.ModuleType('PIL.ImageFont')

class MockImage:
    format = 'PNG'
    size = (800, 200)
    info = {'dpi': (96, 96)}

m_img.open = lambda stream: MockImage()
m.Image = m_img
m.ImageFont = m_font
sys.modules['PIL'] = m
sys.modules['PIL.Image'] = m_img
sys.modules['PIL.ImageFont'] = m_font

import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# Brand Colors (reference-research-blue)
COLOR_BG = RGBColor(255, 255, 255)
COLOR_PRIMARY = RGBColor(15, 76, 129)       # #0F4C81
COLOR_ACCENT_BLUE = RGBColor(2, 132, 199)   # #0284C7
COLOR_ALERT = RGBColor(220, 38, 38)         # #DC2626
COLOR_TEXT_DARK = RGBColor(15, 23, 42)      # #0F172A
COLOR_TEXT_BODY = RGBColor(30, 41, 59)      # #1E293B
COLOR_MUTED = RGBColor(100, 116, 139)       # #64748B
COLOR_CARD_BG = RGBColor(248, 250, 252)     # #F8FAFC
COLOR_CARD_BORDER = RGBColor(203, 213, 225) # #CBD5E1

LOGO_PATH = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\output\ppt-default-style\assets\buaa_logo.png"

def setup_slide_header_and_footer(slide, category_tag, title_text, slide_no, total_slides):
    # Top accent bar
    top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.08))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = COLOR_PRIMARY
    top_bar.line.fill.background()

    # Category tag
    tag_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.28), Inches(9.5), Inches(0.35))
    tf_tag = tag_box.text_frame
    tf_tag.word_wrap = True
    p_tag = tf_tag.paragraphs[0]
    p_tag.text = category_tag
    p_tag.font.name = "Microsoft YaHei"
    p_tag.font.size = Pt(15)
    p_tag.font.bold = True
    p_tag.font.color.rgb = COLOR_ACCENT_BLUE

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.62), Inches(9.8), Inches(0.6))
    tf_title = title_box.text_frame
    tf_title.word_wrap = True
    p_title = tf_title.paragraphs[0]
    p_title.text = title_text
    p_title.font.name = "Microsoft YaHei"
    p_title.font.size = Pt(28)
    p_title.font.bold = True
    p_title.font.color.rgb = COLOR_PRIMARY

    # BUAA Logo Top Right
    if os.path.exists(LOGO_PATH):
        slide.shapes.add_picture(LOGO_PATH, Inches(10.8), Inches(0.25), Inches(2.0), Inches(0.5))

    # Footer
    footer_box = slide.shapes.add_textbox(Inches(0.6), Inches(6.95), Inches(12.133), Inches(0.4))
    tf_foot = footer_box.text_frame
    p_foot = tf_foot.paragraphs[0]
    p_foot.text = f"北京航空航天大学 ｜ 本科毕设材料选型独立候选池批次F ｜ 证据核验基准 [F001–F015]          Slide {slide_no} / {total_slides}"
    p_foot.font.name = "Microsoft YaHei"
    p_foot.font.size = Pt(14)
    p_foot.font.color.rgb = COLOR_MUTED

def add_card(slide, left, top, width, height, header_text, body_paragraphs, is_alert=False, is_success=False):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.fill.solid()
    card.fill.fore_color.rgb = RGBColor(254, 242, 242) if is_alert else (RGBColor(240, 253, 244) if is_success else COLOR_CARD_BG)
    card.line.color.rgb = COLOR_ALERT if is_alert else (RGBColor(134, 239, 172) if is_success else COLOR_CARD_BORDER)
    card.line.width = Pt(1.5)

    tb = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + 0.15), Inches(width - 0.4), Inches(height - 0.3))
    tf = tb.text_frame
    tf.word_wrap = True

    if header_text:
        p_hdr = tf.paragraphs[0]
        p_hdr.text = header_text
        p_hdr.font.name = "Microsoft YaHei"
        p_hdr.font.size = Pt(21)
        p_hdr.font.bold = True
        p_hdr.font.color.rgb = COLOR_ALERT if is_alert else (RGBColor(21, 128, 61) if is_success else COLOR_PRIMARY)
        p_hdr.space_after = Pt(8)

    for idx, (label, text, bold_prefix) in enumerate(body_paragraphs):
        p = tf.add_paragraph() if (header_text or idx > 0) else tf.paragraphs[0]
        p.space_after = Pt(6)

        if label:
            run_lbl = p.add_run()
            run_lbl.text = label + " "
            run_lbl.font.name = "Microsoft YaHei"
            run_lbl.font.size = Pt(20)
            run_lbl.font.bold = True
            run_lbl.font.color.rgb = COLOR_PRIMARY if not is_alert else COLOR_ALERT

        if bold_prefix:
            run_bp = p.add_run()
            run_bp.text = bold_prefix + " "
            run_bp.font.name = "Microsoft YaHei"
            run_bp.font.size = Pt(20)
            run_bp.font.bold = True
            run_bp.font.color.rgb = COLOR_TEXT_DARK

        run_txt = p.add_run()
        run_txt.text = text
        run_txt.font.name = "Microsoft YaHei"
        run_txt.font.size = Pt(20)
        run_txt.font.color.rgb = COLOR_TEXT_BODY

def add_table_shape(slide, left, top, width, height, headers, rows):
    rows_cnt = len(rows) + 1
    cols_cnt = len(headers)
    table_shape = slide.shapes.add_table(rows_cnt, cols_cnt, Inches(left), Inches(top), Inches(width), Inches(height))
    table = table_shape.table

    for c_idx, h_text in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = COLOR_PRIMARY
        cell.text_frame.word_wrap = True
        p = cell.text_frame.paragraphs[0]
        p.text = h_text
        p.alignment = PP_ALIGN.CENTER
        p.font.name = "Microsoft YaHei"
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)

    for r_idx, row in enumerate(rows):
        bg = RGBColor(248, 250, 252) if r_idx % 2 == 0 else RGBColor(255, 255, 255)
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.text_frame.word_wrap = True
            p = cell.text_frame.paragraphs[0]
            p.text = str(val)
            p.alignment = PP_ALIGN.CENTER
            p.font.name = "Microsoft YaHei"
            p.font.size = Pt(20)
            p.font.color.rgb = COLOR_PRIMARY if c_idx == 0 else COLOR_TEXT_BODY

# ==========================================
# Slide Content Definitions
# ==========================================

def build_presentation(slides_meta, output_path):
    prs = pptx.Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]
    total_slides = len(slides_meta)

    for idx, meta in enumerate(slides_meta):
        slide = prs.slides.add_slide(blank_layout)
        setup_slide_header_and_footer(slide, meta["tag"], meta["title"], idx + 1, total_slides)

        if meta["type"] == "cover":
            # Cover Subtitle & Hero card
            tb = slide.shapes.add_textbox(Inches(0.8), Inches(1.3), Inches(11.7), Inches(0.7))
            p_sub = tb.text_frame.paragraphs[0]
            p_sub.text = meta["subtitle"]
            p_sub.font.name = "Microsoft YaHei"
            p_sub.font.size = Pt(22)
            p_sub.font.color.rgb = COLOR_MUTED

            add_card(slide, 0.8, 2.1, 11.733, 2.8, "核心执行基线与核验原则（结论先行）", meta["cards"])

            # 3 bottom badges
            for b_idx, (b_title, b_val) in enumerate(meta["badges"]):
                bx = 0.8 + b_idx * 4.0
                add_card(slide, bx, 5.15, 3.733, 1.45, b_title, [("", b_val, "")])

        elif meta["type"] == "two_col":
            add_card(slide, 0.6, 1.35, 5.9, 5.35, meta["left_hdr"], meta["left_paras"], is_alert=meta.get("left_alert", False), is_success=meta.get("left_success", False))
            add_card(slide, 6.8, 1.35, 5.9, 5.35, meta["right_hdr"], meta["right_paras"], is_alert=meta.get("right_alert", False), is_success=meta.get("right_success", False))

        elif meta["type"] == "table_and_bottom":
            add_table_shape(slide, 0.6, 1.35, 12.133, 3.8, meta["headers"], meta["rows"])
            add_card(slide, 0.6, 5.35, 12.133, 1.45, meta["bottom_hdr"], meta["bottom_paras"], is_alert=meta.get("bottom_alert", False))

        elif meta["type"] == "process_steps":
            for s_idx, step in enumerate(meta["steps"]):
                sx = 0.6 + s_idx * 4.15
                add_card(slide, sx, 1.35, 3.85, 3.8, step["hdr"], step["paras"])
            add_card(slide, 0.6, 5.35, 12.133, 1.45, meta["bottom_hdr"], meta["bottom_paras"])

        elif meta["type"] == "comparison_cols":
            for c_idx, col in enumerate(meta["cols"]):
                cx = 0.6 + c_idx * 3.05
                add_card(slide, cx, 1.35, 2.95, 5.35, col["hdr"], col["paras"], is_alert=col.get("alert", False), is_success=col.get("success", False))

    prs.save(output_path)
    print(f"Editable PPTX created: {output_path} ({total_slides} slides)")

# ==========================================
# Decks Data Assembly
# ==========================================

def get_deck_f1_meta():
    return [
        {
            "type": "cover",
            "tag": "【批次F 独立候选稿 1】同工艺制粉证据与核验数据图表",
            "title": "铁基非晶条带同工艺放电制粉：能量与组织演变证据集",
            "subtitle": "面向本科毕设选型的直接实验参数、粒径标度律与全非晶微观保留分析",
            "cards": [
                ("1. 直接制粉证据确立：", "商业 Fe78Si9B13 与 Fe73.5Si13.5B9Cu1Nb3 薄带水介质放电，成功制备高球形微粉。", ""),
                ("2. 能量-粒度确定性关联：", "单脉冲 1.08–2.52 mJ 调控 D50 (3.9–5.9 μm)，拟合律 Dmax = 1297.14 · E^0.72 (R=0.997)。", ""),
                ("3. 严禁虚构与重复算据：", "同组 D50/D99/球形度不拆为独立证据；2.52 mJ 放电 FeSiBCuNb 确证为非晶态前驱体。", "")
            ],
            "badges": [
                ("原料规格与介质体系", "50 mm × 30 μm 条带 ｜ 去离子水"),
                ("粉末相态与球形度", "XRD 弥散馒头峰 ｜ 球形度 > 99.3%"),
                ("原位绝缘纳米层", "约 40 nm 富氧层 ｜ 电阻率 > 2100 Ω·cm")
            ]
        },
        {
            "type": "two_col",
            "tag": "制粉装置与进料几何 ｜ DIRECT APPARATUS SETUP",
            "title": "条带正极水介质放电制粉装置原理与回路参数 (Liu2024 S1)",
            "left_hdr": "放电制粉硬件架构与送料机制 [F001, F002]",
            "left_paras": [
                ("● 阳极电极（正极）：", "商业快淬非晶薄带（宽 50 mm、厚 30 μm，Fe78Si9B13 / Fe73.5Si13.5B9Cu1Nb3）。", ""),
                ("● 阴极电极（负极）：", "旋转石墨圆柱（Graphite Cylinder），转速稳定，提供连续动态接触点。", ""),
                ("● 放电介质与电源：", "高阻去离子水介质，额定功率 300 W，放电间隙维持电压约 20 V，脉宽 6 μs。", ""),
                ("● 连续送料系统：", "卷盘步进送料向负极推进，实现稳定高效电弧侵蚀与微滴喷射制粉。", "")
            ],
            "right_hdr": "参数定义与本科毕设严正边界核验",
            "right_alert": True,
            "right_paras": [
                ("1. 严禁混淆放电电压与电源电压：", "文献中 20 V 为间隙放电维持电压；用户实验台 70 V 为电源峰值，二者不可等同套用！", ""),
                ("2. 放电单脉冲能量的科学定义：", "1.08–2.52 mJ 单脉冲能量源自瞬态波形的时间积分：E = ∫ u(t) · i(t) dt，非静态乘积。", ""),
                ("3. 本科毕设装置落地建议：", "配置示波器电流探头与差分电压检测回路；初期以低能量作为起步工况进行安全调试。", "")
            ]
        },
        {
            "type": "table_and_bottom",
            "tag": "放电工况与粒度量化 ｜ ENERGY VS PARTICLE SIZE",
            "title": "Liu2024 放电单脉冲能量 (1.08–2.52 mJ) 与粒径分布参数表",
            "headers": ["样品序号", "放电能量 E", "间隙电压/电流", "脉宽时间", "中位径 D50", "名义最大径 D99", "颗粒球形度"],
            "rows": [
                ["Sample 1", "1.08 mJ", "20 V ｜ 9 A", "6 μs", "3.9 μm", "12.5 μm", "99.3 ± 0.27 %"],
                ["Sample 2", "1.56 mJ", "20 V ｜ 13 A", "6 μs", "4.5 μm", "14.3 μm", "99.5 ± 0.24 %"],
                ["Sample 3", "1.98 mJ", "20 V ｜ 16.5 A", "6 μs", "5.0 μm", "15.8 μm", "99.4 ± 0.27 %"],
                ["Sample 4", "2.52 mJ", "20 V ｜ 21 A", "6 μs", "5.9 μm", "17.7 μm", "99.7 ± 0.19 %"]
            ],
            "bottom_hdr": "事实核验与红线界定 [F002, F003]：",
            "bottom_paras": [
                ("1. 严禁同数据重复计算独立证据：", "D50、D99 与球形度属于同一次放电粒度筛查，严禁拆分成三项独立成功佐证。", ""),
                ("2. D99 定义：", "D99 为累计体积分数 99% 的名义最大粒径（Nominal Max Size），不是物理绝对上限颗粒。", "")
            ]
        },
        {
            "type": "two_col",
            "tag": "粒度标度律与能量拟合 ｜ SCALING LAW",
            "title": "放电能量调控粒度标度律图表：Dmax = 1297.14 · E^0.72",
            "left_hdr": "单脉冲能量与粒径幂律拟合数据大图",
            "left_paras": [
                ("● 拟合方程：", "Dmax = 1297.14 · E^0.72  (相关系数 R = 0.997)", ""),
                ("● 1.08 mJ 对应：", "D50 = 3.9 μm ｜ D99 = 12.5 μm", ""),
                ("● 1.56 mJ 对应：", "D50 = 4.5 μm ｜ D99 = 14.3 μm", ""),
                ("● 1.98 mJ 对应：", "D50 = 5.0 μm ｜ D99 = 15.8 μm", ""),
                ("● 2.52 mJ 对应：", "D50 = 5.9 μm ｜ D99 = 17.7 μm", "")
            ],
            "right_hdr": "标度律机理与本科调控指导",
            "right_paras": [
                ("1. 能量对熔滴尺度的调控机制：", "单脉冲电流决定放电通道等离子体爆轰能量，较低能量促使熔池产生毛细波超细液滴。", ""),
                ("2. 本科实验工况优选：", "若目标为低损耗磁粉芯微细粉（<5 μm），必须工作在 1.08–1.56 mJ 低能档位。", ""),
                ("3. 严禁跨介质套用：", "该拟合常数仅适用水介质薄带放电，严禁外推到煤油或块体电极实验。", "")
            ]
        },
        {
            "type": "comparison_cols",
            "tag": "粉体形貌与球形度分析 ｜ SPHERICITY COMPARISON",
            "title": "放电粉末高球形度 (>99.3%) 证据与传统制粉方法横向对比",
            "cols": [
                {
                    "hdr": "传统水雾化法",
                    "alert": True,
                    "paras": [
                        ("● 形貌：", "严重不规则多角状", ""),
                        ("● 球形度：", "通常 < 75%", ""),
                        ("● 缺陷：", "尖角刺破绝缘层导致涡流短路，流动性差。", "")
                    ]
                },
                {
                    "hdr": "传统气雾化法",
                    "paras": [
                        ("● 形貌：", "球形度 85–92%", ""),
                        ("● 粒径：", "D50 > 25 μm", ""),
                        ("● 缺陷：", "伴生卫星粉粘连，细粉收得率低，高频涡流损耗大。", "")
                    ]
                },
                {
                    "hdr": "高能球磨法",
                    "paras": [
                        ("● 形貌：", "片状/扁平化", ""),
                        ("● 缺陷：", "温升诱发非晶提前晶化，引入磨损杂质污染，恶化磁性能。", "")
                    ]
                },
                {
                    "hdr": "薄带放电法 (本路线)",
                    "success": True,
                    "paras": [
                        ("● 形貌：", "超高真球度 (>99.3%)", ""),
                        ("● 粒径：", "D50 3.9–5.9 μm", ""),
                        ("● 优势：", "无尖角，原位 40 nm 富氧绝缘层，堆积压实性极佳。", "")
                    ]
                }
            ]
        },
        {
            "type": "two_col",
            "tag": "电蚀流体动力学机制 ｜ EROSION DYNAMICS",
            "title": "薄带电极与块体电极放电熔池剥离动力学对比 (Liu2024 Fig 4)",
            "left_hdr": "块体电极 (Bulk Electrode) 的几何热力学陷阱",
            "left_alert": True,
            "left_paras": [
                ("1. 空间三维约束：", "放电点被周围大体积固态金属包围，等离子体压力受侧向束缚。", ""),
                ("2. 熔体回吸与粗大重铸层：", "高达 60–80% 熔化合金无法脱离凹坑，回吸再凝固形成晶态重铸层。", ""),
                ("3. 产粉恶化：", "有效蚀除剥离率低，产粉混杂脱落晶体碎屑，破坏非晶纯度。", "")
            ],
            "right_hdr": "薄带电极 (Ribbon Electrode) 的自由剥离与非晶保持",
            "right_success": True,
            "right_paras": [
                ("1. 无侧向约束自由脱离：", "30 μm 薄带截面使熔蚀坑贯穿边缘，熔融金属以半月形自由喷入水中。", ""),
                ("2. 几乎无重铸层污染：", "金属去除效率接近 100%，消除重复受热晶化与杂质回流。", ""),
                ("3. 超快淬火 (>10^6 K/s)：", "微细液滴与室温水直接接触实现微秒级冷凝，100% 锁死母带非晶组织。", "")
            ]
        },
        {
            "type": "two_col",
            "tag": "物相结构演化核验 ｜ XRD PHASE STABILITY",
            "title": "2.52 mJ 强放电下 FeSiB 与 FeSiBCuNb 粉末 XRD 非晶保留证据",
            "left_hdr": "三类材料母带与放电粉末 XRD 对照 (Liu2024 Fig 5a)",
            "left_paras": [
                ("● Fe78Si9B13 (1K101 商业带)：", "条带与 2.52 mJ 放电粉末均呈典型 2θ ≈ 40°–50° 弥散宽包，无晶体峰。", ""),
                ("● Fe73.5Si13.5B9Cu1Nb3 (1K107 前驱体)：", "条带与放电粉末同样完整保留非晶弥散馒头峰，证实未发生晶化。", ""),
                ("● Fe94.2Si5.8 晶态对照组：", "条带与粉末均呈现尖锐的 α-Fe(Si) (110) 晶体布拉格锐峰。", "")
            ],
            "right_hdr": "事实核验严正红线：FeSiBCuNb 放电粉末是非晶态，绝非纳米晶！ [F005]",
            "right_alert": True,
            "right_paras": [
                ("1. 严禁改写物相状态：", "2.52 mJ 制备的 FeSiBCuNb 粉末未经纳米晶化退火，XRD 确认为非晶前驱体！", ""),
                ("2. 水介质强放电淬火容限：", "即使在最大放电能量 2.52 mJ 下，微熔滴淬火速率仍足以抑制定向形核结晶。", ""),
                ("3. 毕设安全线：", "Fe-Si-B 体系具备充裕的非晶形成力，为本科工艺探索提供充足容错空间。", "")
            ]
        },
        {
            "type": "two_col",
            "tag": "微观组织与界面相态 ｜ TEM & SAED VERIFICATION",
            "title": "典型单颗粒微观组织与选区电子衍射 (TEM/SAED) 截面分析",
            "left_hdr": "典型 ~9–10 μm 颗粒截面 HRTEM 观察 [F004]",
            "left_paras": [
                ("● 区域 A (颗粒心部)：", "高分辨透射电镜下无任何晶格条纹，呈现迷宫状原子堆排，无相分离。", ""),
                ("● 区域 B (颗粒表面)：", "原位纳米表层截面同样未见晶体析出，水氧化反应表层保持完全非晶态。", ""),
                ("● 微观均匀性结论：", "从表面至心部微观组织高度连续，消除了界面异质钉扎点。", "")
            ],
            "right_hdr": "选区电子衍射 (SAED) 环图与边界核定",
            "right_alert": True,
            "right_paras": [
                ("● SAED 衍射环特征：", "区域 A 与 B 均表现为宽阔漫散的弥散非晶晕环，无离散斑点或锐环。", ""),
                ("● 边界核验红线 1：", "单颗粒定点证据（正文约 9 μm、图注约 10 μm），不可外推为所有粉末！", ""),
                ("● 边界核验红线 2：", "本科毕设以宏观整体 XRD 谱为唯一必做验收依据，TEM 仅作为深层机理辅助。", "")
            ]
        },
        {
            "type": "two_col",
            "tag": "原位纳米绝缘表层 ｜ AES DEPTH PROFILING",
            "title": "水介质原位生成约 40 nm 富氧绝缘纳米层 AES 深度剖析证据",
            "left_hdr": "俄歇电子能谱 (AES) 深度剖析关键实测数据 [F004]",
            "left_paras": [
                ("● 离子束溅射测试基准：", "氩离子束溅射速率 20.5 nm/min (Si 标样校准)，测试约 9–10 μm 微球。", ""),
                ("● 深度元素浓度分布：", "0–40 nm 深度内氧 (O) 剧烈富集；超过 40 nm 陡降至基线，Fe/Si/B 保持化学计量比。", ""),
                ("● 绝缘层实测厚度：", "测定富氧表层厚度约为 40 nm，与截面元素面扫描能谱吻合。", "")
            ],
            "right_hdr": "原位自限制合成机理与证据红线",
            "right_alert": True,
            "right_paras": [
                ("1. 原位自限制动力学：", "等离子体瞬间 4000–8000 K 导致界面水分子分解，活性氧生成致密钝化纳米层。", ""),
                ("2. 严禁将 40 nm 当做全样均值：", "40 nm 是典型单颗粒测点，严禁将其表述为所有粉末的恒定绝对层厚！", ""),
                ("3. 轻元素检测边界：", "普通 SEM/EDS 难以准确定量 B/O 轻元素，不可用简易 EDS 否定富氧层存在。", "")
            ]
        },
        {
            "type": "two_col",
            "tag": "原位绝缘电学特性 ｜ ELECTRICAL INSULATION",
            "title": "CAFM 绝缘特性与粉体体积电阻率超 3 个数量级跃升实测证据",
            "left_hdr": "导电原子力显微镜 (CAFM) 局部 I-V 特性 [Fig 3e]",
            "left_paras": [
                ("● 测试方法：", "将放电粉末与商用粉末分散于 Cu 导电金属基体中逐点扫描表面电导。", ""),
                ("● 放电非晶粉 (FeSiB-S)：", "探针电流几乎为零（形貌图完全呈黑色高阻绝缘区），绝缘致密。", ""),
                ("● 商用筛分粉 (FeSiB-C)：", "探针电流迅速饱和（亮黄色高导电区），无绝缘阻隔能力。", "")
            ],
            "right_hdr": "30 MPa 加压下粉体宏观电阻率飞跃对比 [Fig 3f]",
            "right_success": True,
            "right_paras": [
                ("● 放电微细非晶粉 (FeSiB-S)：", "体积电阻率达 2132.8 Ω · cm (30 MPa 成型压力下)。", ""),
                ("● 商用无包覆非晶粉 (FeSiB-C)：", "电阻率仅 0.3 Ω · cm (同压力 30 MPa 下)。", ""),
                ("● 跨越超 3 个数量级：", "电阻率跃升超 7000 倍，省去外加化学涂层工序，为压制高频低损粉芯提供物理保证。", "")
            ]
        },
        {
            "type": "two_col",
            "tag": "磁学本征特性保真度 ｜ MAGNETIZATION INVARIANCE",
            "title": "条带母材与放电粉末室温饱和磁化强度 (Ms) 恒定性证据",
            "left_hdr": "±20 kOe 磁滞回线母材与粉体完全重合 [F005]",
            "left_paras": [
                ("● 测量仪器与范围：", "振动样品磁强计 (VSM)，室温 ±20 kOe 强磁场闭环测量。", ""),
                ("● Fe78Si9B13 条带 vs 粉末：", "M-H 磁滞回线几乎完全重合，矫顽力极低，磁响应高度重现。", ""),
                ("● Fe73.5Si13.5B9Cu1Nb3 条带 vs 粉末：", "M-H 曲线同样保持完全重叠，母材本征磁性得到完整保全。", ""),
                ("● 严谨陈述原则：", "原文未标明 Ms 具体阿拉伯数字，报告坚决不肉眼估读，仅陈述恒定事实。", "")
            ],
            "right_hdr": "微区成分保真机制与偏析抑制",
            "right_paras": [
                ("1. 传统合金熔炼痛点：", "高温长时间熔融易造成轻元素 (B, P) 挥发烧损，大坩埚缓慢冷却易引发宏观成分偏析。", ""),
                ("2. 微秒级放电高保真：", "单脉冲 6 μs 局域熔化瞬间完成，主元素无法发生长程扩散或选择性气化。", ""),
                ("3. 本科毕设价值：", "直接采购商业薄带即可确保成分高可靠，省去复杂配料与熔炼验证环节。", "")
            ]
        },
        {
            "type": "two_col",
            "tag": "批次F1 综合核验 ｜ EVIDENCE SYNTHESIS",
            "title": "制粉环节全证据闭环链路与本科实验复现边界红线",
            "left_hdr": "批次F1 全证据链闭环逻辑 (Verified Evidence Pipeline)",
            "left_success": True,
            "left_paras": [
                ("1. 工艺输入与调控：", "单脉冲能量 1.08–2.52 mJ 精确调控中位径 D50 从 3.9 至 5.9 μm。", ""),
                ("2. 形貌与相态保留：", "球形度 > 99.3%，2.52 mJ 强放电下母带与粉末 100% 保持纯非晶态。", ""),
                ("3. 表面原位绝缘：", "去离子水生成 40 nm 富氧纳米层，粉末体积电阻率跃升至 2132.8 Ω·cm。", ""),
                ("4. 磁本征高保真：", "母带与粉末 Ms 恒定重合，未出现合金成分烧损与宏观偏析。", "")
            ],
            "right_hdr": "本科毕设实验复现严正边界红线（严防伪实证）",
            "right_alert": True,
            "right_paras": [
                ("1. 严禁混淆放电条件：", "文献 20 V 间隙弧压绝不等同用户 70 V 电源峰值，能量需实测积分！", ""),
                ("2. 严禁同数据重复计算：", "D50/D99 与球形度属于同一次放电粒度筛查，严禁拆分成两项独立成功佐证。", ""),
                ("3. 严禁单颗粒外推：", "40 nm 绝缘层为典型单颗粒局部证据，本科以 XRD 与宏观激光粒度为准。", ""),
                ("4. 本科首选路线：", "首选商用 Fe78Si9B13（1K101）条带，优先探索小能量（1.0–1.5 mJ）放电闭环。", "")
            ]
        }
    ]

def get_deck_f2_meta():
    return [
        {
            "type": "cover",
            "tag": "【批次F 独立候选稿 2】同工艺粉芯损耗与体系边界核验集",
            "title": "同工艺非晶磁粉芯高频损耗对比与外部体系边界核验",
            "subtitle": "100 kHz/50 mT 实测基准、未纳米晶化前驱体辨析与煤油/高Fe边界审定",
            "cards": [
                ("1. 同工艺粉芯直接实测：", "100 kHz/50 mT 下 FeSiB-SS 为 59.1 mW/cm³，FeSiBCuNb-SS 为 70.1 mW/cm³。", ""),
                ("2. 前驱体与纳米晶严格辨析：", "文献中 FeSiBCuNb 磁粉芯为纯非晶态，未纳米晶化，不可代表 FINEMET 极限性能。", ""),
                ("3. 体系不可通约红线：", "煤油介质与铸体放电不套用水介质；带材工频损耗不可与高频粉芯跨量纲排序。", "")
            ],
            "badges": [
                ("粉芯成型标准参数", "1 wt% 树脂 ｜ 800 MPa ｜ 400℃ 退火"),
                ("同条件体积损耗对比", "FeSiB 59.1 vs FeSiBCuNb 70.1 mW/cm³"),
                ("高频磁导率保持率", "稳定至 110 MHz (非 110 MHz 低损耗)")
            ]
        },
        {
            "type": "process_steps",
            "tag": "磁粉芯工艺标准化 ｜ SMC FABRICATION FLOW",
            "title": "同工艺非晶软磁粉芯 (SMC) 标准制备全流程与固化参数 [F006]",
            "steps": [
                {
                    "hdr": "Step 1：超声树脂分散",
                    "paras": [
                        ("● 配比：", "99 wt.% 磁粉 + 1 wt.% 热固性酚醛树脂", ""),
                        ("● 分散：", "丙酮超声彻底包覆，无润滑剂，确保界面洁净。", "")
                    ]
                },
                {
                    "hdr": "Step 2：800 MPa 冷压",
                    "paras": [
                        ("● 压力：", "常温双向冷压 800 MPa 恒定成型", ""),
                        ("● 尺寸：", "外径 9.7 mm, 内径 4.8 mm, 高 5.0 mm 环形试样", "")
                    ]
                },
                {
                    "hdr": "Step 3：双阶氮气退火",
                    "paras": [
                        ("● 气氛：", "高纯 N2 保护气氛", ""),
                        ("● 阶梯：", "423 K (150℃) / 1h 固化 + 673 K (400℃) / 1h 去应力", ""),
                        ("● 警示：", "400℃ 远未达晶化温区，保持纯非晶！", "")
                    ]
                }
            ],
            "bottom_hdr": "工艺绑定说明与本科毕设边界：",
            "bottom_paras": [
                ("1. 损耗强绑定：", "1 wt% 树脂、800 MPa 与 400℃ 退火参数与所有损耗数据绑定，脱离工艺对比无意义。", ""),
                ("2. 本科阶段定位：", "该全套工艺为文献验证工况，若本科无 800 MPa 模具，以制粉与非晶相态为核心验收成果。", "")
            ]
        },
        {
            "type": "comparison_cols",
            "tag": "同工况高频损耗对比 ｜ CORE LOSS DIRECT BENCHMARK",
            "title": "100 kHz / 50 mT 下同工艺磁粉芯体积损耗 (Pcv) 直接对照大图",
            "cols": [
                {
                    "hdr": "FeSiB-SS 微细非晶粉芯",
                    "success": True,
                    "paras": [
                        ("实测损耗：", "59.1 mW/cm³ (59.1 kW/m³)", ""),
                        ("● 原料配方：", "Fe78Si9B13 商业条带水放电", ""),
                        ("● 物相密度：", "纯非晶态 ｜ 5.61 g/cm³", ""),
                        ("● 损耗评价：", "同工艺三体系中损耗最低！", "")
                    ]
                },
                {
                    "hdr": "FeSiBCuNb-SS 非晶前驱体粉芯",
                    "paras": [
                        ("实测损耗：", "70.1 mW/cm³ (70.1 kW/m³)", ""),
                        ("● 原料配方：", "Fe73.5Si13.5B9Cu1Nb3 条带水放电", ""),
                        ("● 物相密度：", "非晶前驱体 ｜ 5.58 g/cm³", ""),
                        ("● 损耗评价：", "非晶态下损耗高于 FeSiB-SS", "")
                    ]
                },
                {
                    "hdr": "FeSiB-LS 大粒径粉芯",
                    "paras": [
                        ("实测损耗：", "84.5 mW/cm³", ""),
                        ("● 粒径影响：", "粒径偏粗使涡流损耗 Pe 增大", ""),
                        ("● 物相密度：", "纯非晶态 ｜ 5.52 g/cm³", "")
                    ]
                },
                {
                    "hdr": "FeSi-SS 晶态硅钢对照组",
                    "alert": True,
                    "paras": [
                        ("实测损耗：", "122.6 mW/cm³ (122.6 kW/m³)", ""),
                        ("● 原料配方：", "Fe94.2Si5.8 晶态条带放电", ""),
                        ("● 物相密度：", "晶态结构 ｜ 5.53 g/cm³", ""),
                        ("● 损耗评价：", "损耗高达非晶粉芯的 2 倍以上！", "")
                    ]
                }
            ]
        },
        {
            "type": "two_col",
            "tag": "物理损耗分离机制 ｜ LOSS SEPARATION PHYSICS",
            "title": "非晶磁粉芯损耗分离物理机制：磁滞损耗 (Ph) 与涡流损耗 (Pe) 协同抑制",
            "left_hdr": "1. 磁滞损耗 (Ph) 的结构抑制途径",
            "left_paras": [
                ("● 高球形度消除应力集中：", "放电球形粉 (>99.3%) 消除接触尖角的塑性变形与残余应力。", ""),
                ("● 优化颗粒级配提升致密度：", "FeSiB-SS 堆积压实密度达 5.61 g/cm³，粉芯内部气孔与退磁场显著减少。", ""),
                ("● 磁畴壁位移阻力骤降：", "磁畴反转受到的结构钉扎最小，矫顽力低，使准静态磁滞回线面积大幅收窄。", "")
            ],
            "right_hdr": "2. 涡流损耗 (Pe) 的微观绝缘切断途径",
            "right_paras": [
                ("● 超细粒径 d 的平方级缩减：", "根据 Pe ∝ d²，D50 压低至 3.9 μm 使微球单颗粒内部涡流回路缩小 40 倍！", ""),
                ("● 原位富氧层增大电阻率 ρ：", "表面约 40 nm 富氧纳米层 (2132.8 Ω·cm) 彻底截断颗粒间宏观大涡流。", ""),
                ("● 双重电绝缘协同防护：", "原位无机氧化层 + 1 wt% 树脂实现内外复合绝缘，抑制百 kHz 损耗指数暴增。", "")
            ]
        },
        {
            "type": "two_col",
            "tag": "高频频响与磁导率谱 ｜ PERMEABILITY SPECTRUM",
            "title": "磁导率频谱特性与 110 MHz 频响保持实测及严正纠偏说明",
            "left_hdr": "归一化磁导率频谱实测表现 (Fig 5d)",
            "left_paras": [
                ("● 1 kHz 初始有效磁导率：", "FeSiB-SS 为 28.2 ｜ FeSiBCuNb-SS 为 28.5 ｜ 晶态 FeSi-SS 为 20.4", ""),
                ("● 100 kHz 至 110 MHz 恒定性：", "实测归一化相对磁导率 μ/μ0 随频率升高呈现极平缓水平线，未发生共振跌落。", ""),
                ("● 分布式气隙效应：", "高球形微粉与均匀树脂包覆形成理想分布式气隙，显著拓宽工作频带极限。", "")
            ],
            "right_hdr": "严正学术纠偏：110 MHz 保持 ≠ 110 MHz 低损耗！",
            "right_alert": True,
            "right_paras": [
                ("1. 严禁偷换概念夸大性能：", "原文 110 MHz 测试是归一化磁导率频响测试，绝不是开展了 110 MHz 下的低损耗测试！", ""),
                ("2. 高频损耗物理极限：", "在 110 MHz 下涡流与残余损耗极大，仅用于微型电感滤波，不能等同电源工况。", ""),
                ("3. 严禁与致密带材直接比大小：", "28.2 属于含树脂/气孔粉芯，不可与致密带材数万磁导率直接作同条件排名！", "")
            ]
        },
        {
            "type": "two_col",
            "tag": "偏置特性与压坯密度 ｜ DC BIAS & COMPACTED DENSITY",
            "title": "非晶磁粉芯直流偏置叠加特性与压坯密度实测核验 [Fig 5c, 5e]",
            "left_hdr": "微细高球形粉末的高压密实化行为 [Fig 5c]",
            "left_paras": [
                ("● 实测压坯密度数据：", "FeSiB-SS 为 5.61 g/cm³ ｜ FeSiBCuNb-SS 为 5.58 g/cm³ ｜ 晶态为 5.53 g/cm³", ""),
                ("● 球形颗粒滑动排布优势：", "高球形度粉末在 800 MPa 下摩擦自锁阻力小，最大化填充模腔微孔隙。", ""),
                ("● 磁性能联动收益：", "致密度提升增大了有效饱和磁通，消除了微观气孔杂散退磁场。", "")
            ],
            "right_hdr": "直流偏置磁场下磁导率保持特性 [Fig 5e]",
            "right_success": True,
            "right_paras": [
                ("● 100 kHz 抗偏流能力实测：", "直流外加磁场增至 100 Oe 以上，FeSiB-SS 磁导率保持平缓，抗饱和能力极强。", ""),
                ("● 粗粉与商用粉对比：", "粗粒径粉末与商用粉末随偏置磁场增大发生剧烈跌落，抗饱和性能较弱。", ""),
                ("● 工程应用价值：", "高度适用于开关电源 PFC 扼流圈等承载大直流偏流的功率电感应用场合。", "")
            ]
        },
        {
            "type": "two_col",
            "tag": "物相边界严正辨析 ｜ PRECURSOR VS NANOCRYSTAL",
            "title": "严正辨析：未纳米晶化非晶前驱体粉芯 vs 致密退火态 FINEMET",
            "left_hdr": "Liu2024 实测的 FeSiBCuNb-SS [F005, F008]",
            "left_paras": [
                ("● 热处理状态：", "退火温度仅 673 K (400 ℃)，远低于第一晶化温度 Tx1 (510–540 ℃)。", ""),
                ("● 真实微观结构：", "XRD 确认为纯非晶弥散馒头峰，未析出任何 α-Fe(Si) 纳米晶，为非晶前驱体！", ""),
                ("● 损耗 70.1 mW/cm³ 物理含义：", "非晶态下添加 Cu/Nb 增大了原子尺寸错配微观内应力，损耗略高于基础 FeSiB。", "")
            ],
            "right_hdr": "Yoshizawa 1990 经典 FINEMET 纳米晶机制 [S3, F011]",
            "right_alert": True,
            "right_paras": [
                ("● 纳米晶优势源自精密相变：", "必须在 540–560 ℃ 恒温退火，Cu 促进密集形核、Nb 富集晶界阻碍晶粒长大析出 10 nm 细晶。", ""),
                ("● 严禁以 70.1 贬低 FINEMET：", "两者物相态完全不同，不可用未纳米晶化前驱体数据否定经典 FINEMET 优势！", ""),
                ("● 本科毕设警示：", "若无精密控温高温退火炉，盲目采购 1K107 无法发挥其预期的纳米晶低损耗特性。", "")
            ]
        },
        {
            "type": "two_col",
            "tag": "文献实验不可通约性 ｜ INCOMMENSURABILITY CHECK",
            "title": "介质与原料不可通约性：煤油+铸态FePCBSi vs 水+非晶薄带",
            "left_hdr": "Liu2024 JMST 形成机制论文 (S2) [F009, F010]",
            "left_alert": True,
            "left_paras": [
                ("● 电极原料：", "铜模铸造 Fe85P9C2B2Si2 粗大晶态板/棒电极（非非晶薄带）。", ""),
                ("● 放电介质：", "煤油介质 (Kerosene)，发生高温热解渗 C、渗 H 反应。", ""),
                ("● 放电工况与粒径：", "40–115 A 强电流档位，D50 为 8.2–19.9 μm。", ""),
                ("● PDF 抽取出错警告：", "该文文本层将 μm/μs 错抽为 mm/ms，禁止盲目引用歧义脉宽与煤油经验式！", "")
            ],
            "right_hdr": "Liu2024 JMPT 条带水放电制粉论文 (S1) [F001–F005]",
            "right_paras": [
                ("● 电极原料：", "50 mm 宽、30 μm 厚商业 Fe78Si9B13 快速凝固非晶薄带。", ""),
                ("● 放电介质：", "高阻去离子水，热解发生自限制微氧化生成 40 nm 富氧纳米层。", ""),
                ("● 放电工况与粒径：", "20 V、1.08–2.52 mJ，超细中位径 D50 为 3.9–5.9 μm。", ""),
                ("● 事实审查红线：", "两篇论文原料、介质与反应机理截然不同，严禁跨论文杂交拼接参数！", "")
            ]
        },
        {
            "type": "two_col",
            "tag": "高Fe体系实测与边界 ｜ HIGH-FE ALLOY BENCHMARK",
            "title": "高Fe路线外部基准核验：Kubota2011 真实参数与DSC温差辨析",
            "left_hdr": "Kubota2011 纳米晶带材核验事实 [F012]",
            "left_paras": [
                ("● 试样物理状态：", "退火态纳米晶快淬薄带 (Ribbon)，非磁粉芯！", ""),
                ("● 核心实测数据：", "Bs = 1.85 T, Hc = 6.1 A/m (465℃/600s), 工频损耗 0.25 W/kg (50 Hz, 1.5 T)。", ""),
                ("● 弃用疑点配方：", "表内另一 Fe83.3Si4B8P3Cu0.7 合计仅 99 at.%，属原文印刷瑕疵，本报告坚决弃用。", "")
            ],
            "right_hdr": "DSC 晶化峰差 ≠ 安全退火窗口！ [F013]",
            "right_alert": True,
            "right_paras": [
                ("1. 热力学概念纠偏：", "高Fe配方两次 DSC 峰间隔 > 130 ℃，但获得 Hc < 10 A/m 的软磁温区仅为 445–465 ℃ (窗口仅 20 ℃)！", ""),
                ("2. 跨量纲严正禁令：", "严禁将带材工频 0.25 W/kg 与高频粉芯 mW/cm³ 放在同表混排对比，二者完全不可比！", ""),
                ("3. 状态不可迁移：", "带材的高 Bs 不代表其水放电制粉后必然具备同等性能，目前该数据完全缺失。", "")
            ]
        },
        {
            "type": "two_col",
            "tag": "快速退火与装备依赖 ｜ FAST ANNEALING EQUIPMENT",
            "title": "高Fe退火窗口反例：Li2021 12s 超快加热与专用装备依赖度",
            "left_hdr": "高Fe未必“窗口狭窄”的有益反例 [F014]",
            "left_paras": [
                ("● 无贵元素配方：", "Fe85.5B10Si2P2C0.5 (不含 Cu 和 Nb)，DSC 温差 ΔTx 达 143 ℃。", ""),
                ("● 宽温区实测：", "在 470–520 ℃ 较宽温区保持 Hc ≈ 12 A/m, Bs = 1.87 T，晶粒约 21 nm。", ""),
                ("● 破除绝对化断言：", "证实合理微合金化设计可打破高Fe退火窗口极窄的固有认知。", "")
            ],
            "right_hdr": "装备强约束与本科不可行性核定 [F015]",
            "right_alert": True,
            "right_paras": [
                ("1. 专用秒级快热装备依赖：", "该性能完全依赖自制传导接触式快退火炉（加热时间严格 12 秒）！", ""),
                ("2. 普通退火必然失败：", "采用实验室普通管式炉慢速退火，晶粒粗化至 >50 nm，磁性急剧恶化！", ""),
                ("3. 无制粉实测：", "缺乏水中放电制粉验证，本科周期内强行引入将面临极高实验失败风险。", "")
            ]
        },
        {
            "type": "table_and_bottom",
            "tag": "独立证据审查红线 ｜ INDEPENDENT EVIDENCE AUDIT",
            "title": "跨工况/跨量纲不可比性核查与独立证据严禁重复计算红线表",
            "headers": ["规则编号", "原始直接实测事实", "衍生特征或换算属性", "绝对禁止的推论红线 (Audit Redlines)"],
            "rows": [
                ["R01", "能量对应 D50=3.9 μm", "D99=12.5 μm 与球形度 99.3%", "严禁将 D99/球形度拆为第二项独立成功佐证"],
                ["R02", "损耗 Pcv=59.1 mW/cm³", "单位等价值 59.1 kW/m³", "严禁将单位等价换算宣称为额外复现测点"],
                ["R03", "FeSiBCuNb 保持 XRD 宽包", "400℃ 退火粉芯 (70.1 mW/cm³)", "严禁将该非晶前驱体粉芯篡称为 FINEMET"],
                ["R04", "单颗粒 AES 富氧层 40 nm", "CAFM 局部高阻断态", "严禁将单颗粒典型层厚外推为全样恒定均值"],
                ["R05", "带材工频铁损 0.25 W/kg", "50 Hz, 1.5 T 工频薄带", "严禁与高频粉芯 mW/cm³ 无换算跨工况混排"]
            ],
            "bottom_hdr": "学术诚信第一原则总结：",
            "bottom_paras": [
                ("宁缺毋滥：", "资料不足时如实陈述工艺边界与设备依赖，绝不通过重复核算、拼造分数或跨量纲排序迎合形式完备性。", "")
            ]
        },
        {
            "type": "two_col",
            "tag": "选型决策与毕设建议 ｜ STRATEGIC RECOMMENDATIONS",
            "title": "选型论证全景证据链决策支撑与本科实验最小验证闭环",
            "left_hdr": "成分体系选型综合推荐结论",
            "left_success": True,
            "left_paras": [
                ("【第一优先级 · 首选基准】Fe78Si9B13：", "具有唯一完整条带水放电制粉与粉芯实测直接证据，100 kHz/50 mT 损耗最低 (59.1 mW/cm³)。", ""),
                ("【第二优先级 · 条件对照】Fe73.5Si13.5B9Cu1Nb3：", "作为非晶前驱体平行对照，验证未退火态表现；仅在具备真空纳米晶化炉时尝试退火。", ""),
                ("【暂缓优先级 · 风险路线】高Fe体系：", "缺乏水中放电直接证据，且极度依赖秒级快退火专用装备，本科阶段暂缓试错。", "")
            ],
            "right_hdr": "本科毕设最小实验矩阵与表征闭环建议",
            "right_paras": [
                ("1. 单变量控制：", "固定商用 Fe78Si9B13（1K101）与水介质，探索单脉冲放电能量对微球粒径的影响。", ""),
                ("2. 核心表征闭环：", "激光粒度分析 (D50/D90) + SEM 显微球化度 + XRD 衍射非晶保真度，构成坚实质证闭环。", ""),
                ("3. 分阶段停止：", "若高压成型模具未到位，以“高球形微粉制备工艺规律”收束，绝不强行编造测试指标。", "")
            ]
        }
    ]

def main():
    base_dir = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\output\20261101_bachelor-alloy-selection\drafts\F-evidence-charts"
    f1_dir = os.path.join(base_dir, "F1-powder-evidence")
    f2_dir = os.path.join(base_dir, "F2-core-loss-evidence")
    proj_dir = r"C:\Users\alone\OneDrive\Desktop\tools\projects\bachelor_F_ppt169_20261101\exports"
    os.makedirs(proj_dir, exist_ok=True)

    deck_f1 = get_deck_f1_meta()
    deck_f2 = get_deck_f2_meta()
    deck_all = deck_f1 + deck_f2

    # 1. Output F1 PPTX
    f1_pptx = os.path.join(base_dir, "F1_powder_evidence_deck.pptx")
    build_presentation(deck_f1, f1_pptx)
    build_presentation(deck_f1, os.path.join(f1_dir, "F1_powder_evidence_deck.pptx"))

    # 2. Output F2 PPTX
    f2_pptx = os.path.join(base_dir, "F2_core_loss_evidence_deck.pptx")
    build_presentation(deck_f2, f2_pptx)
    build_presentation(deck_f2, os.path.join(f2_dir, "F2_core_loss_evidence_deck.pptx"))

    # 3. Output All PPTX
    all_pptx = os.path.join(base_dir, "Batch_F_all_evidence_charts.pptx")
    build_presentation(deck_all, all_pptx)
    build_presentation(deck_all, os.path.join(proj_dir, "Batch_F_all_evidence_charts.pptx"))

    print("\nAll PPTX deliveries built successfully!")

if __name__ == "__main__":
    main()
