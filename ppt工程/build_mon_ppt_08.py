import os
import sys

# Ensure ppt-master site-packages are loaded
site_pkg = os.path.abspath("ppt-master/.venv/Lib/site-packages")
if site_pkg not in sys.path:
    sys.path.insert(0, site_pkg)

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Shared Assets
    buaa_logo_path = os.path.abspath("output/ppt-default-style/assets/buaa_logo.png")
    chart_img_path = os.path.abspath("output/周一汇报_反重力派单/08_周一最终10页精简主汇报/性能对比总图.png")
    schematic_img_path = os.path.abspath("output/周一汇报_反重力派单/08_周一最终10页精简主汇报/装置现状与机械辅助方案大图.png")

    # Common Color Palette
    C_BLUE = RGBColor(20, 83, 150)       # #145396
    C_NAVY = RGBColor(3, 82, 164)        # #0352A4
    C_DARK = RGBColor(30, 41, 59)        # #1E293B
    C_MUTED = RGBColor(100, 116, 139)    # #64748B
    C_CARD_BG = RGBColor(248, 250, 252)  # #F8FAFC
    C_CARD_BORDER = RGBColor(218, 226, 237) # #DAE2ED
    C_ALERT = RGBColor(192, 0, 0)        # #C00000
    C_ALERT_BG = RGBColor(254, 242, 242) # #FEF2F2
    C_TAG_BG = RGBColor(235, 243, 250)   # #EBF3FA
    C_WHITE = RGBColor(255, 255, 255)

    def add_header(slide, tracker_text, title_text):
        # BUAA Logo top right
        if os.path.exists(buaa_logo_path):
            slide.shapes.add_picture(buaa_logo_path, Inches(11.2), Inches(0.35), width=Inches(1.75))
        
        # Tracker category pill / text
        tb_track = slide.shapes.add_textbox(Inches(0.8), Inches(0.32), Inches(9.5), Inches(0.3))
        tf_track = tb_track.text_frame
        tf_track.word_wrap = True
        tf_track.margin_left = tf_track.margin_top = tf_track.margin_right = tf_track.margin_bottom = 0
        p_track = tf_track.paragraphs[0]
        p_track.text = tracker_text
        p_track.font.name = "Microsoft YaHei"
        p_track.font.size = Pt(12)
        p_track.font.bold = True
        p_track.font.color.rgb = C_BLUE

        # Slide Main Title
        tb_title = slide.shapes.add_textbox(Inches(0.8), Inches(0.65), Inches(10.2), Inches(0.55))
        tf_title = tb_title.text_frame
        tf_title.word_wrap = True
        tf_title.margin_left = tf_title.margin_top = tf_title.margin_right = tf_title.margin_bottom = 0
        p_title = tf_title.paragraphs[0]
        p_title.text = title_text
        p_title.font.name = "Microsoft YaHei"
        p_title.font.size = Pt(28)
        p_title.font.bold = True
        p_title.font.color.rgb = C_DARK

    def add_card(slide, left, top, width, height, bg_color=C_CARD_BG, border_color=C_CARD_BORDER, radius=0.03):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1.2)
        try:
            card.adjustments[0] = radius
        except Exception:
            pass
        return card

    # =========================================================================
    # SLIDE 1: 封面 (Cover)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    if os.path.exists(buaa_logo_path):
        s1.shapes.add_picture(buaa_logo_path, Inches(10.8), Inches(0.4), width=Inches(2.1))

    # Top Department Kicker
    tb_kicker = s1.shapes.add_textbox(Inches(1.0), Inches(1.1), Inches(10.0), Inches(0.4))
    tf_k = tb_kicker.text_frame
    p_k = tf_k.paragraphs[0]
    p_k.text = "北京航空航天大学 · 材料科学与工程学院 · 软磁材料与放电制粉课题组"
    p_k.font.name = "Microsoft YaHei"
    p_k.font.size = Pt(14)
    p_k.font.bold = True
    p_k.font.color.rgb = C_BLUE

    # Main Title
    tb_maintitle = s1.shapes.add_textbox(Inches(1.0), Inches(1.55), Inches(11.3), Inches(1.2))
    tf_m = tb_maintitle.text_frame
    tf_m.word_wrap = True
    p_m1 = tf_m.paragraphs[0]
    p_m1.text = "铁基软磁合金国标牌号、粉末表征与装置优化"
    p_m1.font.name = "Microsoft YaHei"
    p_m1.font.size = Pt(32)
    p_m1.font.bold = True
    p_m1.font.color.rgb = C_DARK

    # Subtitle
    tb_sub = s1.shapes.add_textbox(Inches(1.0), Inches(2.75), Inches(11.3), Inches(0.5))
    tf_s = tb_sub.text_frame
    p_s = tf_s.paragraphs[0]
    p_s.text = "周一主汇报：国标谱系与实测选材 · 水下脉冲制粉与八维表征 · 机械辅助进给方案与待测参数"
    p_s.font.name = "Microsoft YaHei"
    p_s.font.size = Pt(17)
    p_s.font.color.rgb = C_MUTED

    # Three Core Sections Navigation Cards
    nav_w = Inches(3.64)
    nav_h = Inches(2.6)
    nav_top = Inches(3.55)

    # Nav 1
    add_card(s1, Inches(1.0), nav_top, nav_w, nav_h, bg_color=C_TAG_BG, border_color=C_BLUE)
    tb_n1 = s1.shapes.add_textbox(Inches(1.15), nav_top + Inches(0.15), nav_w - Inches(0.3), nav_h - Inches(0.3))
    tf_n1 = tb_n1.text_frame
    tf_n1.word_wrap = True
    p = tf_n1.paragraphs[0]
    p.text = "第一部分：牌号与选材 (P02-05)"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    lines_n1 = [
        "● GB/T 15019 铁基 14 牌号谱系",
        "● 1K101~106 与 1K107~114 索引",
        "● 各牌号代表样品 Bs-Hc 定量总图",
        "● 求实留白：1K106 与 1K111 缺口",
        "● 定量差别、选材梯队与博士论文"
    ]
    for ln in lines_n1:
        p = tf_n1.add_paragraph()
        p.text = ln
        p.font.name = "Microsoft YaHei"
        p.font.size = Pt(12)
        p.font.color.rgb = C_DARK
        p.space_before = Pt(4)

    # Nav 2
    add_card(s1, Inches(4.84), nav_top, nav_w, nav_h, bg_color=C_CARD_BG, border_color=C_CARD_BORDER)
    tb_n2 = s1.shapes.add_textbox(Inches(4.99), nav_top + Inches(0.15), nav_w - Inches(0.3), nav_h - Inches(0.3))
    tf_n2 = tb_n2.text_frame
    tf_n2.word_wrap = True
    p = tf_n2.paragraphs[0]
    p.text = "第二部分：制粉与表征 (P06-07)"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_NAVY
    lines_n2 = [
        "● 用户流程图主导制粉全流程路线",
        "● 脉冲放电微爆炸电蚀与激冷机理",
        "● 核心界限：前驱体非晶 ≠ 终产物全非晶",
        "● 乙醇脱水防氧化干燥与筛分规范",
        "● 手段—输出—科学问题八维矩阵"
    ]
    for ln in lines_n2:
        p = tf_n2.add_paragraph()
        p.text = ln
        p.font.name = "Microsoft YaHei"
        p.font.size = Pt(12)
        p.font.color.rgb = C_DARK
        p.space_before = Pt(4)

    # Nav 3
    add_card(s1, Inches(8.68), nav_top, nav_w, nav_h, bg_color=C_CARD_BG, border_color=C_CARD_BORDER)
    tb_n3 = s1.shapes.add_textbox(Inches(8.83), nav_top + Inches(0.15), nav_w - Inches(0.3), nav_h - Inches(0.3))
    tf_n3 = tb_n3.text_frame
    tf_n3.word_wrap = True
    p = tf_n3.paragraphs[0]
    p.text = "第三部分：装置与验证 (P08-10)"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_NAVY
    lines_n3 = [
        "● 现有滚轮装置痛点与 70V 峰值",
        "● 外置丝杆滑台与 POM 绝缘设想",
        "● 强制安全红线：耐压 >500V 绝缘隔离",
        "● 改进验证计划与待测参数清单",
        "● 真实研判、证据缺口与下一步三步走"
    ]
    for ln in lines_n3:
        p = tf_n3.add_paragraph()
        p.text = ln
        p.font.name = "Microsoft YaHei"
        p.font.size = Pt(12)
        p.font.color.rgb = C_DARK
        p.space_before = Pt(4)

    # Footer Metadata
    tb_foot = s1.shapes.add_textbox(Inches(1.0), Inches(6.5), Inches(11.3), Inches(0.4))
    tf_f = tb_foot.text_frame
    p_f = tf_f.paragraphs[0]
    p_f.text = "汇报人：软磁材料与放电制粉课题组   |   汇报时间：2026年11月02日   |   地点：北航新主楼会议室"
    p_f.font.name = "Microsoft YaHei"
    p_f.font.size = Pt(12)
    p_f.font.color.rgb = C_MUTED

    # =========================================================================
    # SLIDE 2: 1K101—106 成分要求与文献支持紧凑索引
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "01 牌号体系 | 第一部分：国标牌号体系与实测性能选材", "1K101—106 常规铁基非晶成分规范与文献实测支持索引")

    card_w = Inches(3.75)
    card_h = Inches(2.65)
    lefts = [Inches(0.8), Inches(4.78), Inches(8.76)]
    tops = [Inches(1.4), Inches(4.3)]

    c1_data = [
        ("1K101 · Fe-Si-B 工业基准非晶", "Fe 78-80, Si 7-10, B 10-14 (at.%) | 带材/粉末",
         "● 文献样品：Fe78Si9B13 (Metglas 2605SA1 / 安泰薄带)\n● 实测数据：Bs = 1.54-1.56 T, Hc = 2.0-2.6 A/m, ρ = 1.30 μΩ·m\n● 证据定位：刘车凯论文[D1] p53明确标为1K101 (Level A)\n● 选材定位：供货最成熟、成本最低，放电制粉标准基准材料", C_BLUE, C_CARD_BG, C_CARD_BORDER),
        
        ("1K102 · Fe-Si-B-C 高饱和非晶", "Fe 80-83, Si 3-5, B 12-15, C 0.1-2.5 (at.%) | 带材/粉末",
         "● 文献样品：Fe81B13.5Si3.5C2 (Metglas 2605SC)\n● 实测数据：饱和量 1.60 T, Hc = 2.4 A/m, Tc = 370 ℃, ΔB = 3.1 T\n● 证据定位：Smith[P3] Table 9; Hasegawa[R1] p6 (Level B)\n● 选材定位：微量加碳降熔点、改善流动性，配电变压器主力", C_BLUE, C_CARD_BG, C_CARD_BORDER),
        
        ("1K103 · Fe-Si-B-Cr 耐蚀低损耗", "Fe 76-80, Si 4-9, B 12-17, Cr 0.5-2 (at.%) | 带材",
         "● 文献样品：2605S3A / Fe78.5Si9.5B11Cr1 (Xu[P1] Table 1)\n● 实测数据：2605S3A Bs = 1.41 T; P1实测 Cr 1% Is = 1.56 T, Hc = 2.33 A/m\n● 证据定位：Metglas产品页[M2]; Xu[P1] p38 (Level B/D)\n● 选材定位：非磁性Cr改善耐蚀但稀释饱和磁感，典型工程权衡", C_BLUE, C_CARD_BG, C_CARD_BORDER),

        ("1K104 · Fe-Co-Si-B 高温高饱和", "Fe 65-70, Co 15-20, Si 1-3, B 12-15 (at.%) | 带材",
         "● 文献样品：Fe68Co17B14Si1 (Metglas 2605CO)\n● 实测数据：Bs = 1.80-1.92 T, Hc = 2.2-3.2 A/m, Tc = 415 ℃, ΔB = 3.5 T\n● 证据定位：Inoue[R19] Table 9; Smith[P3] Table 9 (Level B)\n● 选材定位：高居里温度高脉冲响应，但昂贵战略元素Co成本高", C_BLUE, C_CARD_BG, C_CARD_BORDER),

        ("1K105 · Fe-Si-B-M 难熔元素低损耗", "Fe 71-77, Si+B 18-25, M (Nb等) 1-10 (at.%) | 带材",
         "● 文献样品：Fe74.25B14.85Si9.9Nb1 (铜模铸态大块非晶棒材)\n● 实测数据：Bs = 1.49-1.50 T, Hc = 3.5-3.7 A/m, Tg = 812-815 K\n● 证据定位：Shen[P2] Table 1, p4 (Level C，成分相容/形态为棒材)\n● 选材定位：难熔过渡族Nb显著推迟结晶起始，带材损耗需补齐", C_BLUE, C_CARD_BG, C_CARD_BORDER),

        ("1K106 · Fe-P-C-M 【求实留白警示】", "Fe 75-82, P 15-18, C 2-5, M 0-5 (at.%) | 带材",
         "● 文献样品：Fe80P15C5 (深共晶体系) / Fe80P13C7 (超范围对照)\n● 实测数据：软磁数据暂缺（求实留白）！仅取得 Tx ~ 703 K\n● 证据定位：Nagase[P6] p5; 调研报告第八章 (Level D 留白)\n● 求实警示：具低共晶熔点，但缺乏权威同成分软磁点，坚决不编造！", C_ALERT, C_ALERT_BG, C_ALERT)
    ]

    for idx, (t, sub, body, tc, bg, bc) in enumerate(c1_data):
        r = idx // 3
        c = idx % 3
        add_card(s2, lefts[c], tops[r], card_w, card_h, bg_color=bg, border_color=bc)
        tb = s2.shapes.add_textbox(lefts[c] + Inches(0.12), tops[r] + Inches(0.1), card_w - Inches(0.24), card_h - Inches(0.2))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        
        p0 = tf.paragraphs[0]
        p0.text = t
        p0.font.name = "Microsoft YaHei"
        p0.font.size = Pt(14)
        p0.font.bold = True
        p0.font.color.rgb = tc

        p_sub = tf.add_paragraph()
        p_sub.text = sub
        p_sub.font.name = "Microsoft YaHei"
        p_sub.font.size = Pt(10.5)
        p_sub.font.bold = True
        p_sub.font.color.rgb = C_MUTED
        p_sub.space_before = Pt(2)

        for b_line in body.split("\n"):
            p_b = tf.add_paragraph()
            p_b.text = b_line
            p_b.font.name = "Microsoft YaHei"
            p_b.font.size = Pt(11)
            p_b.font.color.rgb = C_DARK if tc != C_ALERT else C_ALERT
            p_b.space_before = Pt(3)

    tb_fn = s2.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.5), Inches(0.3))
    tf_fn = tb_fn.text_frame
    p_fn = tf_fn.paragraphs[0]
    p_fn.text = "注：依据 GB/T 15019-2017 表1核对；严格区分标准名义成分范围与论文实测样品；1K106 缺乏同成分权威软磁实测点，坚决留白。"
    p_fn.font.name = "Microsoft YaHei"
    p_fn.font.size = Pt(10)
    p_fn.font.color.rgb = C_MUTED

    # =========================================================================
    # SLIDE 3: 1K107—114 成分要求与文献支持（相态与形态边界）
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "01 牌号体系 | 第一部分：国标牌号体系与实测性能选材", "1K107—114 纳米晶与块体非晶成分规范与相态/形态边界")

    c2_data = [
        ("1K107 · FINEMET 纳米晶高磁导", "Fe 50-75, Si+B 20-25, Cu 0.5-2, M 1-5 (at.%) | 带材/粉末",
         "● 代表材料：Fe73.5Si13.5B9Cu1Nb3 (540-560 ℃ 退火析晶)\n● 实测数据：退火态 Bs = 1.25 T, Hc = 0.5-1.0 A/m, μi > 50000\n● 证据定位：刘车凯[D1] p53明确标为1K107前驱薄带 (Level A)\n● 相态边界：超低损耗源于退火纳米晶，放电淬态微球未退火仅为普通非晶！", C_BLUE, C_CARD_BG, C_CARD_BORDER),

        ("1K108 · HITPERM 高温双相纳米晶", "Fe+Co 75-90, M (Zr等) 8-15, Si+B 5-15 (at.%) | 带材",
         "● 代表材料：Fe44Co44Zr7B4Cu1 (析出 α'-FeCo 纳米晶)\n● 实测数据：退火态 Bs = 1.61-2.0 T, Hc = 10-15 A/m, Tc > 650 ℃\n● 证据定位：Hasegawa[R1] p14; Shi[R26] Table 1 (Level D 同体系参考)\n● 物理边界：居里温度极高专攻航空，但高钴高锆对氧敏感，易水解增氧", C_BLUE, C_CARD_BG, C_CARD_BORDER),

        ("1K109 · NANOMET 高铁高饱和纳米晶", "Fe 80-87, Si 2-10, B 0-20, P 0-20, Cu 0-5, C 0-5 (at.%) | 带材",
         "● 代表材料：Fe83.3Si4B8P4Cu0.7 / Fe84.3Si4B8P3Cu0.7\n● 实测数据：快速退火态 Bs = 1.88-1.94 T, Hc = 5-10 A/m, μe = 25000\n● 证据定位：Makino[R4] Table 10 p51; Kubota[P005] Table 1 (Level B)\n● 相态边界：1.94 T 仅属特殊退火纳米晶态，非晶原态 Bs 仅约 1.61-1.67 T", C_BLUE, C_CARD_BG, C_CARD_BORDER),

        ("1K110 & 1K112 · 低硅/无硅高磁导纳米晶", "1K110: Fe-Zr-Nb-B-Cu; 1K112: Fe-Zr-B-(Cu) NANOPERM | 带材",
         "● 代表材料：1K110 Fe86Zr3.5Nb3.5B6Cu1; 1K112 Fe90Zr7B3\n● 实测数据：1K110 Bs = 1.54 T, 工频铁损 0.07 W/kg; 1K112 Bs = 1.63-1.70 T\n● 证据定位：Makino[R2] Table 5 p9; Kubota[P005] Table 1 (Level B)\n● 物理边界：依靠强交换耦合抑制磁各向异性，但活泼 Zr 对退火气氛极敏感", C_BLUE, C_CARD_BG, C_CARD_BORDER),

        ("1K111 · Fe-Nb-Hf-B-Cu 【求实留白警示】", "Fe 82-86, Nb 3-5, Hf 3-5, B 6-10, Cu 0.5-1.5 (at.%) | 带材",
         "● 现状说明：行业全组元同成分直接文献极罕见，暂无权威实测点\n● 实测数据：软磁数据全面空缺（求实留白，Level D）\n● 证据声明：相邻 Fe89Hf7B4 属 1K112 体系，坚决不代填冒充！\n● 科学原则：宁留证据空白，绝不拼凑最优值，保持数据透明可信", C_ALERT, C_ALERT_BG, C_ALERT),

        ("1K113 & 1K114 · 块体金属玻璃 (BMG)", "1K113: Fe-Si-B-Nb; 1K114: Fe-P-C-B-Si-(Co,Mo) | 块体(K)",
         "● 代表材料：1K113 Fe75.95B12.25Si9.8Nb2 棒材; 1K114 Fe79P10C4B4Si3 棒材\n● 实测数据：1K113 Bs = 1.51 T, ΔTx = 65 K; 1K114 Bs = 1.53 T, Hc = 3.2 A/m\n● 证据定位：Shen[P2] Table 1; Inoue[R19] Table 9 (Level B)\n● 形态边界：国标形态为块体(K)；宽过冷液相区为探索高球化非晶粉提供潜力", C_BLUE, C_CARD_BG, C_CARD_BORDER)
    ]

    for idx, (t, sub, body, tc, bg, bc) in enumerate(c2_data):
        r = idx // 3
        c = idx % 3
        add_card(s3, lefts[c], tops[r], card_w, card_h, bg_color=bg, border_color=bc)
        tb = s3.shapes.add_textbox(lefts[c] + Inches(0.12), tops[r] + Inches(0.1), card_w - Inches(0.24), card_h - Inches(0.2))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        
        p0 = tf.paragraphs[0]
        p0.text = t
        p0.font.name = "Microsoft YaHei"
        p0.font.size = Pt(14)
        p0.font.bold = True
        p0.font.color.rgb = tc

        p_sub = tf.add_paragraph()
        p_sub.text = sub
        p_sub.font.name = "Microsoft YaHei"
        p_sub.font.size = Pt(10.5)
        p_sub.font.bold = True
        p_sub.font.color.rgb = C_MUTED
        p_sub.space_before = Pt(2)

        for b_line in body.split("\n"):
            p_b = tf.add_paragraph()
            p_b.text = b_line
            p_b.font.name = "Microsoft YaHei"
            p_b.font.size = Pt(11)
            p_b.font.color.rgb = C_DARK if tc != C_ALERT else C_ALERT
            p_b.space_before = Pt(3)

    tb_fn3 = s3.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.5), Inches(0.3))
    tf_fn3 = tb_fn3.text_frame
    p_fn3 = tf_fn3.paragraphs[0]
    p_fn3.text = "注：依据 GB/T 15019-2017 表1核对；严格界定非晶前驱体与析晶退火纳米晶物理相态；1K111 坚决保留数据空缺。"
    p_fn3.font.name = "Microsoft YaHei"
    p_fn3.font.size = Pt(10)
    p_fn3.font.color.rgb = C_MUTED

    # =========================================================================
    # SLIDE 4: 各牌号代表样品性能定量总图 (Full Chart Page)
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "01 定量图谱 | 第一部分：国标牌号体系与实测性能选材", "14个国标牌号代表样品定量性能总图（Bs 与 Hc 拓扑分布）")

    chart_w = Inches(9.2)
    chart_h = Inches(5.6)
    if os.path.exists(chart_img_path):
        s4.shapes.add_picture(chart_img_path, Inches(0.8), Inches(1.35), width=chart_w)

    side_w = Inches(2.35)
    side_left = Inches(10.18)
    add_card(s4, side_left, Inches(1.35), side_w, chart_h, bg_color=C_CARD_BG, border_color=C_CARD_BORDER)

    tb_s4 = s4.shapes.add_textbox(side_left + Inches(0.12), Inches(1.45), side_w - Inches(0.24), chart_h - Inches(0.2))
    tf_s4 = tb_s4.text_frame
    tf_s4.word_wrap = True
    tf_s4.margin_left = tf_s4.margin_top = tf_s4.margin_right = tf_s4.margin_bottom = 0

    p = tf_s4.paragraphs[0]
    p.text = "读图指南与证据声明"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = C_BLUE

    s4_notes = [
        ("【双面板布局】", "上部为饱和量 Bs (T)，下部为矫顽力 Hc (A/m) 对数坐标，横轴统一定位 14 个牌号。"),
        ("【反比权衡】", "越追求超高 Bs (如 1K109 达 1.88-1.94 T)，Hc 往往放宽至 5-10 A/m；超低 Hc (1K107) 则 Bs 降至 1.25 T。"),
        ("【求实留白】", "1K106 与 1K111 缺乏权威同成分直接实测点，坚决不填值、不插值，如实留白。"),
        ("【图符分类】", "● 蓝圆：非晶薄带\n◆ 红菱：退火纳米晶\n■ 绿方：块体 BMG\n◇/○ 空心：机制参考")
    ]
    for tag, desc in s4_notes:
        p_t = tf_s4.add_paragraph()
        p_t.text = tag
        p_t.font.name = "Microsoft YaHei"
        p_t.font.size = Pt(11)
        p_t.font.bold = True
        p_t.font.color.rgb = C_BLUE if tag != "【求实留白】" else C_ALERT
        p_t.space_before = Pt(5)

        p_d = tf_s4.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Microsoft YaHei"
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = C_DARK
        p_d.space_before = Pt(1)

    tb_fn4 = s4.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.5), Inches(0.3))
    tf_fn4 = tb_fn4.text_frame
    p_fn4 = tf_fn4.paragraphs[0]
    p_fn4.text = "数据来源：Kubota[P005], Smith[P3], Xu[P1], Inoue[R19], Shen[P2], Yoshizawa[R1], Makino[R2,R4]；详见配套数据表。"
    p_fn4.font.name = "Microsoft YaHei"
    p_fn4.font.size = Pt(10)
    p_fn4.font.color.rgb = C_MUTED

    # =========================================================================
    # SLIDE 5: 定量差别与选材解释（衔接1K101与论文材料）
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "01 选材解释 | 第一部分：国标牌号体系与实测性能选材", "定量性能差异机理、选材三大黄金梯队与博士论文材料承接")

    col_w = Inches(3.75)
    col_h = Inches(5.55)
    c_top = Inches(1.4)

    # Column 1
    add_card(s5, Inches(0.8), c_top, col_w, col_h, bg_color=C_CARD_BG, border_color=C_CARD_BORDER)
    tb_c1 = s5.shapes.add_textbox(Inches(0.95), c_top + Inches(0.15), col_w - Inches(0.3), col_h - Inches(0.3))
    tf_c1 = tb_c1.text_frame
    tf_c1.word_wrap = True
    p = tf_c1.paragraphs[0]
    p.text = "本征物理反比权衡机理"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_BLUE

    c1_items = [
        ("【高磁通极值 · 1K109】", "NANOMET 依靠高达 83-85 at.% 的铁含量将 Bs 推至 1.88-1.94 T，但磁晶各向异性增大致 Hc 上升至 5-10 A/m，且非晶淬态成形窗口极窄。"),
        ("【极软磁极值 · 1K107】", "FINEMET 经固态析晶退火使晶粒小于磁交换长度，Hc 骤降至 0.5-1.0 A/m，但 Cu/Nb 稀释相使 Bs 压制在 1.25 T 左右。"),
        ("【工业均衡点 · 1K101】", "经典 Fe78Si9B13 兼顾 Bs ≥ 1.56 T 与 Hc ≤ 4.0 A/m，是综合性能与经济性的最佳工程均衡点。")
    ]
    for tag, desc in c1_items:
        p_t = tf_c1.add_paragraph()
        p_t.text = tag
        p_t.font.name = "Microsoft YaHei"
        p_t.font.size = Pt(12)
        p_t.font.bold = True
        p_t.font.color.rgb = C_BLUE
        p_t.space_before = Pt(8)

        p_d = tf_c1.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Microsoft YaHei"
        p_d.font.size = Pt(11)
        p_d.font.color.rgb = C_DARK
        p_d.space_before = Pt(2)

    # Column 2
    add_card(s5, Inches(4.78), c_top, col_w, col_h, bg_color=C_TAG_BG, border_color=C_BLUE)
    tb_c2 = s5.shapes.add_textbox(Inches(4.93), c_top + Inches(0.15), col_w - Inches(0.3), col_h - Inches(0.3))
    tf_c2 = tb_c2.text_frame
    tf_c2.word_wrap = True
    p = tf_c2.paragraphs[0]
    p.text = "放电制粉选材三大黄金梯队"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_BLUE

    c2_items = [
        ("【第一梯队 · 基准首选】1K101", "工业薄带供货最充分、批次均一性好、成本最低。作为水下脉冲放电电蚀动力学与微爆炸急冷的基础标定材料。"),
        ("【第二梯队 · 高磁通微粉】1K102 / 109", "微量加碳或高铁合金化，Bs 达 1.60-1.94 T。旨在提高压制软磁复合磁芯 (SMC) 的抗直流偏置与饱和功率承载上限。"),
        ("【第三梯队 · 高球化率探索】1K113 / 114", "大块金属玻璃 (BMG) 具有宽过冷液相区 (ΔTx = 40-65 K)，水冷激冷下强抑析晶，是突破微球真圆度与 100% 全非晶相的潜力体系。")
    ]
    for tag, desc in c2_items:
        p_t = tf_c2.add_paragraph()
        p_t.text = tag
        p_t.font.name = "Microsoft YaHei"
        p_t.font.size = Pt(12)
        p_t.font.bold = True
        p_t.font.color.rgb = C_NAVY
        p_t.space_before = Pt(8)

        p_d = tf_c2.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Microsoft YaHei"
        p_d.font.size = Pt(11)
        p_d.font.color.rgb = C_DARK
        p_d.space_before = Pt(2)

    # Column 3
    add_card(s5, Inches(8.76), c_top, col_w, col_h, bg_color=C_CARD_BG, border_color=C_CARD_BORDER)
    tb_c3 = s5.shapes.add_textbox(Inches(8.91), c_top + Inches(0.15), col_w - Inches(0.3), col_h - Inches(0.3))
    tf_c3 = tb_c3.text_frame
    tf_c3.word_wrap = True
    p = tf_c3.paragraphs[0]
    p.text = "博士论文承接与求实声明"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_BLUE

    c3_items = [
        ("【原材料严格核查】", "刘车凯博士论文第 2 章明确采用安泰科技 1K101 薄带 (Fe78Si9B13，厚度 ~25 μm，印刷页 35) 及 1K107 前驱薄带。"),
        ("【薄带实测性能基准】", "母合金薄带实测 Bs = 1.54-1.56 T, Hc = 2.0-2.6 A/m；电蚀制得微粉饱和磁化强度 Ms ≈ 135-148 emu/g。"),
        ("【严守不夸大底线】", "明确区分论文薄带原材料实测值、放电原态微球实测值与后续磁粉芯实测值，不跨样品拼接最优值，不虚构未达指标。")
    ]
    for tag, desc in c3_items:
        p_t = tf_c3.add_paragraph()
        p_t.text = tag
        p_t.font.name = "Microsoft YaHei"
        p_t.font.size = Pt(12)
        p_t.font.bold = True
        p_t.font.color.rgb = C_BLUE
        p_t.space_before = Pt(8)

        p_d = tf_c3.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Microsoft YaHei"
        p_d.font.size = Pt(11)
        p_d.font.color.rgb = C_DARK
        p_d.space_before = Pt(2)

    tb_fn5 = s5.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.5), Inches(0.3))
    tf_fn5 = tb_fn5.text_frame
    p_fn5 = tf_fn5.paragraphs[0]
    p_fn5.text = "出处：刘车凯博士学位论文《脉冲放电法制备Fe基非晶合金粉末及性能研究》(北京航空航天大学, 2023) 第2章与第4章。"
    p_fn5.font.name = "Microsoft YaHei"
    p_fn5.font.size = Pt(10)
    p_fn5.font.color.rgb = C_MUTED

    # =========================================================================
    # SLIDE 6: 用户流程图主导的制粉/后处理流程
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "02 制粉全流程 | 第二部分：全流程脉冲放电制粉与核心表征评价", "条带脉冲放电电蚀制粉与后处理全流程工艺路线")

    step_w = Inches(2.26)
    step_h = Inches(1.8)
    step_top = Inches(1.4)
    step_gap = Inches(0.12)

    steps_data = [
        ("步骤① 带材装载", "0.02-0.03 mm 铁基非晶薄带 (1K101等) 精密装夹进给，连接脉冲电源正极 (阳极)"),
        ("步骤② 介质浸没", "对电极采用旋转高纯石墨盘 (负极/阴极)，完全浸入去离子水介质 (电导率 <2 μS/cm)"),
        ("步骤③ 脉冲电蚀", "施加高频微秒级脉冲电压 (实测峰值 70V)，极间微小间隙介质击穿产生瞬态等离子体微爆炸"),
        ("步骤④ 熔滴急冷", "金属微区瞬态熔融气化并空化喷溅，熔滴在表面张力下自发球化，冷水中超急冷 (>10^5 K/s) 固化"),
        ("步骤⑤ 分离纯化", "槽底粉泥经强磁吸初步吸附收集；进入无水乙醇三级超声置换清洗脱水，55 ℃ 真空烘干与筛分")
    ]

    for idx, (st, sd) in enumerate(steps_data):
        sx = Inches(0.8) + idx * (step_w + step_gap)
        add_card(s6, sx, step_top, step_w, step_h, bg_color=C_CARD_BG, border_color=C_BLUE if idx==0 else C_CARD_BORDER)
        tb = s6.shapes.add_textbox(sx + Inches(0.08), step_top + Inches(0.08), step_w - Inches(0.16), step_h - Inches(0.16))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = st
        p.font.name = "Microsoft YaHei"
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = C_BLUE

        p_d = tf.add_paragraph()
        p_d.text = sd
        p_d.font.name = "Microsoft YaHei"
        p_d.font.size = Pt(10.5)
        p_d.font.color.rgb = C_DARK
        p_d.space_before = Pt(3)

    bcard_w = Inches(5.75)
    bcard_h = Inches(3.6)
    bcard_top = Inches(3.35)

    # Left Bottom Card
    add_card(s6, Inches(0.8), bcard_top, bcard_w, bcard_h, bg_color=C_CARD_BG, border_color=C_CARD_BORDER)
    tb_b1 = s6.shapes.add_textbox(Inches(0.95), bcard_top + Inches(0.15), bcard_w - Inches(0.3), bcard_h - Inches(0.3))
    tf_b1 = tb_b1.text_frame
    tf_b1.word_wrap = True
    p = tf_b1.paragraphs[0]
    p.text = "脉冲放电电蚀微爆炸与原位激冷机理"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = C_BLUE

    mech_items = [
        ("【微区放电极性构型】", "阳极连接铁基非晶薄带，阴极连接连续旋转的高纯石墨盘，置于高绝缘去离子水介质中。"),
        ("【微爆炸电蚀动力学】", "微秒级高频脉冲在微小极间隙击穿介质形成局部等离子体通道，瞬态核心温度达数千开尔文，电蚀区金属剧烈熔融并产生局部空化微爆炸。"),
        ("【表面张力球化效应】", "从带材端部剥离喷溅出的微米级液态熔滴，在液体反冲包围下凭借极高的表面张力自发收缩为高真圆度微球。"),
        ("【超快速原位深冷固化】", "熔滴逃逸出等离子体高温区的数微秒内，被周围冷水以高达 10^5~10^6 K/s 的冷却速度快速冷淬，阻止原子长程有序排列，冻结非晶微观结构。")
    ]
    for tag, desc in mech_items:
        p_t = tf_b1.add_paragraph()
        p_t.text = tag
        p_t.font.name = "Microsoft YaHei"
        p_t.font.size = Pt(11.5)
        p_t.font.bold = True
        p_t.font.color.rgb = C_BLUE
        p_t.space_before = Pt(5)

        p_d = tf_b1.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Microsoft YaHei"
        p_d.font.size = Pt(10.5)
        p_d.font.color.rgb = C_DARK
        p_d.space_before = Pt(1)

    # Right Bottom Card
    add_card(s6, Inches(6.76), bcard_top, bcard_w, bcard_h, bg_color=C_CARD_BG, border_color=C_CARD_BORDER)
    tb_b2 = s6.shapes.add_textbox(Inches(6.91), bcard_top + Inches(0.15), bcard_w - Inches(0.3), bcard_h - Inches(0.3))
    tf_b2 = tb_b2.text_frame
    tf_b2.word_wrap = True
    p = tf_b2.paragraphs[0]
    p.text = "核心工艺控制与不可混淆的科学界限"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = C_ALERT

    bound_items = [
        ("【关键电学参数边界】", "电源标称峰值电压 70V (实测峰值)；脉宽 ton (10-50 μs)，必须维持低占空比运行以抑制槽内介质整体热积累。"),
        ("【防生锈后处理规范】", "收集湿粉立刻用无水乙醇超声清洗 3 遍，剥离水膜阻止原电池自催化氧化；经 55 ℃ 真空干燥，严格控氧增量。"),
        ("【核心科学警示（不可混淆）】", "【前驱体非晶态 ≠ 终产物全非晶】！"),
        ("【相变失效机理辨析】", "即使前驱体采用 100% 优质非晶薄带，放电微爆炸瞬态重熔若因熔滴粗大散热不足或水温上升，冷却速率一旦低于临界冷速，微球极易析晶生成 α-Fe 树枝晶或硬磁相。因此微粉相结构必须经仪器独立检测！")
    ]
    for tag, desc in bound_items:
        p_t = tf_b2.add_paragraph()
        p_t.text = tag
        p_t.font.name = "Microsoft YaHei"
        p_t.font.size = Pt(11.5)
        p_t.font.bold = True
        p_t.font.color.rgb = C_ALERT if "警示" in tag or "相变" in tag else C_BLUE
        p_t.space_before = Pt(5)

        p_d = tf_b2.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Microsoft YaHei"
        p_d.font.size = Pt(10.5)
        p_d.font.color.rgb = C_ALERT if "前驱体" in desc else C_DARK
        p_d.space_before = Pt(1)

    tb_fn6 = s6.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.5), Inches(0.3))
    tf_fn6 = tb_fn6.text_frame
    p_fn6 = tf_fn6.paragraphs[0]
    p_fn6.text = "流程依据：工作区流程图《Fe基非晶合金条带制粉及性能检测.png》及刘车凯博士学位论文第2章工艺参数。"
    p_fn6.font.name = "Microsoft YaHei"
    p_fn6.font.size = Pt(10)
    p_fn6.font.color.rgb = C_MUTED

    # =========================================================================
    # SLIDE 7: 核心表征：手段—输出—研究问题 (2x4 Grid Matrix)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "02 表征评价矩阵 | 第二部分：全流程脉冲放电制粉与核心表征评价", "放电非晶微球八大核心表征手段与科学问题映射矩阵")

    m_w = Inches(2.78)
    m_h = Inches(2.65)
    m_lefts = [Inches(0.8), Inches(3.78), Inches(6.76), Inches(9.74)]
    m_tops = [Inches(1.4), Inches(4.3)]

    matrix_items = [
        ("01 SEM 扫描电子显微镜", "微观形貌与球化质量",
         "● 核心输出指标：表面微观形貌、真圆球形度、伴生卫星球与空心壳分布\n● 回答的科学问题：评估熔滴在水介质中的表面张力自发球化动力学与二次碰撞黏结行为"),

        ("02 EDS X射线能谱仪", "元素分布与杂质筛查",
         "● 核心输出指标：微区主量元素 (Fe/Si/B) 空间均匀性与杂质元素分布\n● 回答的科学问题：探明石墨阴极在高温放电下是否向微球渗碳，筛查介质高温氧化杂质"),

        ("03 激光粒度分析 (PSD)", "粒度分布与碎化规律",
         "● 核心输出指标：D10, D50, D90 粒径累积分布曲线与跨度系数 (Span)\n● 回答的科学问题：揭示单脉冲放电能量与极间距对电蚀液滴剥离尺寸的物理缩放规律"),

        ("04 XRD X射线衍射仪", "物相结构与非晶筛查",
         "● 核心输出指标：2θ 广角弥散馒头峰 vs 尖锐布拉格晶格衍射峰\n● 回答的科学问题：定性筛查微球非晶相保留程度，快速确认是否存在 α-Fe 或晶体析出"),

        ("05 DSC 差示扫描量热", "热稳定性与非晶体积分数",
         "● 核心输出指标：玻璃化转变 Tg、起始晶化 Tx 与晶化放热焓 ΔHx\n● 回答的科学问题：测定过冷液相区 ΔTx，通过放热焓定量测算微粉非晶相真实体积分数"),

        ("06 ONH 氧氮氢分析仪", "介质氧化增氧绝对定量",
         "● 核心输出指标：微球全氧、氮杂质元素绝对定量含量 (ppm / wt%)\n● 回答的科学问题：定量评估去离子水介质在微爆炸瞬态高温热解对微球造成的表面氧化增氧"),

        ("07 四探针电阻率测试", "紧实粉体宏观导电特性",
         "● 核心输出指标：紧实压制粉体/颗粒芯体电阻率 ρ (μΩ·m)\n● 回答的科学问题：检验微球原位氧化钝化层的电绝缘包覆效果，指导高频涡流损耗抑制"),

        ("08 VSM 振动样品磁强计", "宏观软磁品质综合闭环",
         "● 核心输出指标：室温全磁滞回线、饱和磁感 Ms (Bs) 与矫顽力 Hc\n● 回答的科学问题：综合评定最终微粉宏观软磁品质，定量评估氧化增氧与残余析晶的磁劣化")
    ]

    for idx, (t, sub, desc) in enumerate(matrix_items):
        r = idx // 4
        c = idx % 4
        add_card(s7, m_lefts[c], m_tops[r], m_w, m_h, bg_color=C_CARD_BG, border_color=C_CARD_BORDER)
        tb = s7.shapes.add_textbox(m_lefts[c] + Inches(0.08), m_tops[r] + Inches(0.08), m_w - Inches(0.16), m_h - Inches(0.16))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        
        p0 = tf.paragraphs[0]
        p0.text = t
        p0.font.name = "Microsoft YaHei"
        p0.font.size = Pt(13.5)
        p0.font.bold = True
        p0.font.color.rgb = C_BLUE

        p_sub = tf.add_paragraph()
        p_sub.text = sub
        p_sub.font.name = "Microsoft YaHei"
        p_sub.font.size = Pt(10.5)
        p_sub.font.bold = True
        p_sub.font.color.rgb = C_MUTED
        p_sub.space_before = Pt(2)

        for b_line in desc.split("\n"):
            p_b = tf.add_paragraph()
            p_b.text = b_line
            p_b.font.name = "Microsoft YaHei"
            p_b.font.size = Pt(10)
            p_b.font.color.rgb = C_DARK
            p_b.space_before = Pt(3)

    tb_fn7 = s7.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.5), Inches(0.3))
    tf_fn7 = tb_fn7.text_frame
    p_fn7 = tf_fn7.paragraphs[0]
    p_fn7.text = "第二部分严格限定为 P06 (制粉全流程路线) 与 P07 (八大核心表征矩阵) 两页，全面映射用户流程图八项检测指标。"
    p_fn7.font.name = "Microsoft YaHei"
    p_fn7.font.size = Pt(10)
    p_fn7.font.color.rgb = C_MUTED

    # =========================================================================
    # SLIDE 8: 现有装置与机械辅助方案大图 (Large Schematic Diagram Page)
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "03 装置现状与设想 | 第三部分：装置现状、低复杂度机械辅助设想与验证计划", "现有滚轮放电装置痛点与低复杂度机械辅助进给方案大图")

    sch_w = Inches(11.733)
    sch_h = Inches(5.6)
    if os.path.exists(schematic_img_path):
        s8.shapes.add_picture(schematic_img_path, Inches(0.8), Inches(1.35), width=sch_w)

    tb_fn8 = s8.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.5), Inches(0.3))
    tf_fn8 = tb_fn8.text_frame
    p_fn8 = tf_fn8.paragraphs[0]
    p_fn8.text = "设备背景：电源标称峰值电压 70V (只标峰值)；滚轮材料、尺寸、实际电流脉宽及转速未确认，禁止臆测代填；机械方案标设想，严禁虚构成果。"
    p_fn8.font.name = "Microsoft YaHei"
    p_fn8.font.size = Pt(10)
    p_fn8.font.color.rgb = C_MUTED

    # =========================================================================
    # SLIDE 9: 改进验证计划与待测参数（严禁虚构成果）
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "03 验证计划 | 第三部分：装置现状、低复杂度机械辅助设想与验证计划", "机械辅助方案验证计划、待测工艺参数与客观评价指标")

    v_w = Inches(3.75)
    v_h = Inches(5.55)
    v_top = Inches(1.4)

    # Col 1
    add_card(s9, Inches(0.8), v_top, v_w, v_h, bg_color=C_CARD_BG, border_color=C_CARD_BORDER)
    tb_v1 = s9.shapes.add_textbox(Inches(0.95), v_top + Inches(0.15), v_w - Inches(0.3), v_h - Inches(0.3))
    tf_v1 = tb_v1.text_frame
    tf_v1.word_wrap = True
    p = tf_v1.paragraphs[0]
    p.text = "实施前待测关键参数清单"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_BLUE

    v1_items = [
        ("【真实放电波形测定】", "高压差分探头实测真实脉冲波形，测定 70V 峰值下的实际脉宽 (ton) 与占空比。"),
        ("【实际放电电流与能量】", "罗氏线圈抓取脉冲峰值电流，实测积分单脉冲能量 (E = ∫u·i dt)，不可只凭 70V 推算。"),
        ("【极间火花间隙微动】", "测定维持稳定火花放电所需的真实极间微米级间隙，标定石墨滚轮真实线速度。"),
        ("【进给速度匹配窗口】", "测定薄带在不同频率下的单位时间电蚀损耗长度，匹配最佳手动丝杆进给转速。"),
        ("【介质温度与绝缘耐压】", "测定水槽温升速率及 POM/PTFE 部件耐压是否严格大于 500V。")
    ]
    for tag, desc in v1_items:
        p_t = tf_v1.add_paragraph()
        p_t.text = tag
        p_t.font.name = "Microsoft YaHei"
        p_t.font.size = Pt(11.5)
        p_t.font.bold = True
        p_t.font.color.rgb = C_BLUE
        p_t.space_before = Pt(6)

        p_d = tf_v1.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Microsoft YaHei"
        p_d.font.size = Pt(10.5)
        p_d.font.color.rgb = C_DARK
        p_d.space_before = Pt(1)

    # Col 2
    add_card(s9, Inches(4.78), v_top, v_w, v_h, bg_color=C_TAG_BG, border_color=C_BLUE)
    tb_v2 = s9.shapes.add_textbox(Inches(4.93), v_top + Inches(0.15), v_w - Inches(0.3), v_h - Inches(0.3))
    tf_v2 = tb_v2.text_frame
    tf_v2.word_wrap = True
    p = tf_v2.paragraphs[0]
    p.text = "严密基准对照实验设计"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_BLUE

    v2_items = [
        ("【严格控制变量原则】", "固定放电电参数 (70V 峰值, 设定脉宽)、介质环境 (常温去离子水)、原材料选用同批次 1K101 薄带 (厚度~25 μm，每批严格投料 20.0 g)。"),
        ("【对照分组设置】", "● 基准组：现有铜滚轮线接触 + 实验员佩戴绝缘手套手动推进补送；\n● 改进组：外置精密丝杆滑台 + POM 绝缘夹具机械辅助推进。"),
        ("【三平行批次保证 (N=3)】", "两组各自独立开展 3 个完整平行批次实验，消除偶然干扰，确保统计可重复性。"),
        ("【严谨求实纪律】", "坚决不预先编造“效率提升30%”等虚假数据，一切成效以实测数据为唯一判据！")
    ]
    for tag, desc in v2_items:
        p_t = tf_v2.add_paragraph()
        p_t.text = tag
        p_t.font.name = "Microsoft YaHei"
        p_t.font.size = Pt(11.5)
        p_t.font.bold = True
        p_t.font.color.rgb = C_ALERT if "求实" in tag else C_NAVY
        p_t.space_before = Pt(6)

        p_d = tf_v2.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Microsoft YaHei"
        p_d.font.size = Pt(10.5)
        p_d.font.color.rgb = C_ALERT if "求实" in tag else C_DARK
        p_d.space_before = Pt(1)

    # Col 3
    add_card(s9, Inches(8.76), v_top, v_w, v_h, bg_color=C_CARD_BG, border_color=C_CARD_BORDER)
    tb_v3 = s9.shapes.add_textbox(Inches(8.91), v_top + Inches(0.15), v_w - Inches(0.3), v_h - Inches(0.3))
    tf_v3 = tb_v3.text_frame
    tf_v3.word_wrap = True
    p = tf_v3.paragraphs[0]
    p.text = "三维度客观评价指标体系"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_BLUE

    v3_items = [
        ("【评价维度 1 · 放电电学稳定性】", "高频示波器统计有效放电火花脉冲占比 (%)、短路熄弧频次、异常持续拉弧时间比例。"),
        ("【评价维度 2 · 产出效率与回收率】", "秒表称重记录单位时间有效出粉速率 (g/min)，精密天平测算微粉总质量回收率 (%) 与带材残损率。"),
        ("【评价维度 3 · 微球物理品质】", "激光粒度仪测定粒径跨度 Span，SEM 统计真圆球形度与卫星球数量，XRD 检验非晶相保留率，VSM 检验软磁品质。"),
        ("【方案性质声明】", "方案处于设想与准备验证阶段，绝不可写成已完成优化，所有指标标设想。")
    ]
    for tag, desc in v3_items:
        p_t = tf_v3.add_paragraph()
        p_t.text = tag
        p_t.font.name = "Microsoft YaHei"
        p_t.font.size = Pt(11.5)
        p_t.font.bold = True
        p_t.font.color.rgb = C_BLUE
        p_t.space_before = Pt(6)

        p_d = tf_v3.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Microsoft YaHei"
        p_d.font.size = Pt(10.5)
        p_d.font.color.rgb = C_DARK
        p_d.space_before = Pt(1)

    tb_fn9 = s9.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.5), Inches(0.3))
    tf_fn9 = tb_fn9.text_frame
    p_fn9 = tf_fn9.paragraphs[0]
    p_fn9.text = "原则要求：不能写成已完成优化；所有改进成效以示波器波形与仪器表征实测为准；禁止预设任何虚假增益指标。"
    p_fn9.font.name = "Microsoft YaHei"
    p_fn9.font.size = Pt(10)
    p_fn9.font.color.rgb = C_MUTED

    # =========================================================================
    # SLIDE 10: 实际得到的判断、证据缺口和下一步
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "03 研判与规划 | 第三部分：装置现状、低复杂度机械辅助设想与验证计划", "核心科学研判、客观证据缺口与周一后落地三步走规划")

    b_w = Inches(3.75)
    b_h = Inches(5.55)
    b_top = Inches(1.4)

    # Block 1
    add_card(s10, Inches(0.8), b_top, b_w, b_h, bg_color=C_CARD_BG, border_color=C_CARD_BORDER)
    tb_j1 = s10.shapes.add_textbox(Inches(0.95), b_top + Inches(0.15), b_w - Inches(0.3), b_h - Inches(0.3))
    tf_j1 = tb_j1.text_frame
    tf_j1.word_wrap = True
    p = tf_j1.paragraphs[0]
    p.text = "实际得到的核心研判"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_BLUE

    j1_items = [
        ("【选材研判 · 1K101 为基准首选】", "1K101 供货最成熟、成本最低、相态稳定，是放电制粉唯一基准物；1K107/109 优异软磁性均属退火纳米晶态，淬态微粉不具备退火态性能；1K113/114 具备强玻璃形成能力，是探索高球化非晶微球潜力前驱体。"),
        ("【相态边界 · 前驱非晶 ≠ 终产非晶】", "微爆炸瞬态熔融后，熔滴必须具备足够大的局部冷速以抑制析晶与氧化增氧；非晶相与球化度必须通过仪器独立检测判定。"),
        ("【装置改进 · 低复杂度可行性】", "现有装置痛点在于人工手颤致间隙失稳，外置丝杆滑台可平稳微进给，但必须实施严格电气隔离，成效须经实机检验。")
    ]
    for tag, desc in j1_items:
        p_t = tf_j1.add_paragraph()
        p_t.text = tag
        p_t.font.name = "Microsoft YaHei"
        p_t.font.size = Pt(11.5)
        p_t.font.bold = True
        p_t.font.color.rgb = C_BLUE
        p_t.space_before = Pt(8)

        p_d = tf_j1.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Microsoft YaHei"
        p_d.font.size = Pt(10.5)
        p_d.font.color.rgb = C_DARK
        p_d.space_before = Pt(2)

    # Block 2
    add_card(s10, Inches(4.78), b_top, b_w, b_h, bg_color=C_ALERT_BG, border_color=C_ALERT)
    tb_j2 = s10.shapes.add_textbox(Inches(4.93), b_top + Inches(0.15), b_w - Inches(0.3), b_h - Inches(0.3))
    tf_j2 = tb_j2.text_frame
    tf_j2.word_wrap = True
    p = tf_j2.paragraphs[0]
    p.text = "客观证据缺口声明 (求实留白)"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_ALERT

    j2_items = [
        ("【缺口一 · 牌号实测数据留白】", "1K106 (Fe-P-C 体系) 与 1K111 (Fe-Nb-Hf-B-Cu 体系) 缺乏权威同成分软磁实测点，目前坚决予以留白，绝不拼凑最优值。"),
        ("【缺口二 · 装置微秒级动态电参数】", "现有 70V 峰值放电系统的真实 U-I 脉冲波形、单脉冲放电能量、极间微米间隙及滚轮线速度尚未经示波器现场标定，禁止从论文臆测代填。"),
        ("【缺口三 · 水热原位微量氧化影响】", "水介质高温热解对微球表面原位钝化层的生成厚度及对高频电阻率与损耗的双向影响机制，尚缺乏系统实验测定。")
    ]
    for tag, desc in j2_items:
        p_t = tf_j2.add_paragraph()
        p_t.text = tag
        p_t.font.name = "Microsoft YaHei"
        p_t.font.size = Pt(11.5)
        p_t.font.bold = True
        p_t.font.color.rgb = C_ALERT
        p_t.space_before = Pt(8)

        p_d = tf_j2.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Microsoft YaHei"
        p_d.font.size = Pt(10.5)
        p_d.font.color.rgb = C_DARK
        p_d.space_before = Pt(2)

    # Block 3
    add_card(s10, Inches(8.76), b_top, b_w, b_h, bg_color=C_CARD_BG, border_color=C_CARD_BORDER)
    tb_j3 = s10.shapes.add_textbox(Inches(8.91), b_top + Inches(0.15), b_w - Inches(0.3), b_h - Inches(0.3))
    tf_j3 = tb_j3.text_frame
    tf_j3.word_wrap = True
    p = tf_j3.paragraphs[0]
    p.text = "周一后落地三步走规划"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_BLUE

    j3_items = [
        ("【阶段一 · 装置加工与绝缘 (第1-2周)】", "采购小型精密手动丝杆滑台，加工 POM 绝缘滑块与 PTFE 近端导槽，完成耐压 >500V 绝缘安全检验，无干涉集成至现有水槽。"),
        ("【阶段二 · 示波器接入与试制 (第2-3周)】", "接入高压差分探头与罗氏线圈，实时采集真实放电 U-I 脉冲波形，开展人工 vs 机械辅助 1K101 平行放电测试，记录真实产粉率。"),
        ("【阶段三 · 全套表征与窗口固化 (第3-4周)】", "送检微球 SEM、XRD、DSC、PSD 及 VSM，完成物理化学与磁学性能全指标闭环评价，固化最佳进给速度与脉冲能量匹配工艺。")
    ]
    for tag, desc in j3_items:
        p_t = tf_j3.add_paragraph()
        p_t.text = tag
        p_t.font.name = "Microsoft YaHei"
        p_t.font.size = Pt(11.5)
        p_t.font.bold = True
        p_t.font.color.rgb = C_NAVY
        p_t.space_before = Pt(8)

        p_d = tf_j3.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Microsoft YaHei"
        p_d.font.size = Pt(10.5)
        p_d.font.color.rgb = C_DARK
        p_d.space_before = Pt(2)

    tb_fn10 = s10.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.5), Inches(0.3))
    tf_fn10 = tb_fn10.text_frame
    p_fn10 = tf_fn10.paragraphs[0]
    p_fn10.text = "就近引用核验证据，诚实陈述不足，拒绝空泛展望；汇报后立即启动第一阶段精密手动滑台与绝缘件装配。"
    p_fn10.font.name = "Microsoft YaHei"
    p_fn10.font.size = Pt(10)
    p_fn10.font.color.rgb = C_MUTED

    # =========================================================================
    # SLIDE 11: 附录 (GB/T 15019—2017 14种铁基牌号完整登记表)
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    # Use concise title to guarantee 1 single line and no overlap with table!
    add_header(s11, "附录：标准与证据全景 | GB/T 15019—2017 铁基快淬软磁合金14种牌号完整登记与证据等级表", "附录：GB/T 15019—2017 铁基14个国标牌号全要素对照表")

    rows = 15
    cols = 7
    tbl_left = Inches(0.8)
    tbl_top = Inches(1.42)
    tbl_w = Inches(11.733)
    tbl_h = Inches(5.5)

    table_shape = s11.shapes.add_table(rows, cols, tbl_left, tbl_top, tbl_w, tbl_h)
    tbl = table_shape.table

    tbl.columns[0].width = Inches(1.1)  # 牌号
    tbl.columns[1].width = Inches(2.2)  # 国标成分范围 (at.%)
    tbl.columns[2].width = Inches(0.8)  # 形态
    tbl.columns[3].width = Inches(2.3)  # 文献代表样品及状态
    tbl.columns[4].width = Inches(0.9)  # 证据等级
    tbl.columns[5].width = Inches(2.4)  # 核验软磁性能 / 留白声明
    tbl.columns[6].width = Inches(2.033) # 核心出处定位

    headers = ["牌号", "国标成分范围 (at.%)", "形态", "文献代表样品及相态", "等级", "核验软磁性能 / 留白声明", "代表文献出处"]
    for c_idx, h_text in enumerate(headers):
        cell = tbl.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_BLUE
        tf = cell.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = Inches(0.04)
        p = tf.paragraphs[0]
        p.text = h_text
        p.font.name = "Microsoft YaHei"
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = C_WHITE
        p.alignment = PP_ALIGN.CENTER

    table_rows_data = [
        ("1K101", "Fe: 78-80; Si: 7-10; B: 10-14", "D, F", "Fe78Si9B13 (薄带, 退火非晶)", "Level A", "Bs=1.54-1.56 T, Hc=2.0-2.6 A/m, ρ=1.30 μΩ·m", "刘车凯[D1] p53; Kubota[P005]"),
        ("1K102", "Fe: 80-83; Si: 3-5; B: 12-15; C: 0.1-2.5", "D, F", "Fe81B13.5Si3.5C2 (薄带, 退火非晶)", "Level B", "饱和量=1.60 T, Hc=2.4 A/m, Tc=370 ℃", "Smith[P3] Table 9; Metglas"),
        ("1K103", "Fe: 76-80; Si: 4-9; B: 12-17; Cr: 0.5-2", "D", "2605S3A / Fe78.5Si9.5B11Cr1 (薄带)", "Level B/D", "2605S3A: Bs=1.41 T; P1实测 Cr1% Is=1.56 T", "Metglas手册[M2]; Xu[P1]"),
        ("1K104", "Fe: 65-70; Co: 15-20; Si: 1-3; B: 12-15", "D", "Fe68Co17B14Si1 (条带, 磁场退火)", "Level B", "Bs=1.80-1.92 T, Hc=2.2-3.2 A/m, Tc=415 ℃", "Inoue[R19] Table 9; Smith[P3]"),
        ("1K105", "Fe: 71-77; Si+B: 18-25; M: 1-10", "D", "Fe74.25B14.85Si9.9Nb1 (Φ0.5mm 棒材)", "Level C", "Bs=1.49-1.50 T, Hc=3.5-3.7 A/m, Tg=812 K", "Shen[P2] Table 1; Makino[R2]"),
        ("1K106", "Fe: 75-82; P: 15-18; C: 2-5; M: 0-5", "D", "Fe80P15C5 (深共晶三元条带)", "Level D", "软磁数据暂缺 (求实留白)！Tx~703 K", "Nagase[P6] p5; 调研报告第八章"),
        ("1K107", "Fe: 50-75; Ni+Co: 0-30; Si+B: 20-25; Cu,M", "D, F", "Fe73.5Si13.5B9Cu1Nb3 (退火纳米晶)", "Level A", "退火态: Bs=1.25 T, Hc=0.5-1.0 A/m, μi>50000", "刘车凯[D1] p53; Yoshizawa[R1]"),
        ("1K108", "Fe+Co: 75-90; M: 8-15; Si+B: 5-15", "D", "Fe44Co44Zr7B4Cu1 (退火纳米晶)", "Level D", "Bs=1.61-2.0 T, Hc=10-15 A/m, Tc>650 ℃", "Hasegawa[R1] p14; Shi[R26]"),
        ("1K109", "Fe: 80-87; Si: 2-10; B/P/Cu/C 微合金", "D", "Fe83.3Si4B8P4Cu0.7 (快速退火纳米晶)", "Level B", "Bs=1.88-1.94 T, Hc=5-10 A/m, μe=25000", "Makino[R4] Table 10; Kubota[P005]"),
        ("1K110", "Fe: 82-86; Nb: 3-5; Zr: 3-5; B: 6-10; Cu", "D", "Fe86Zr3.5Nb3.5B6Cu1 (退火纳米晶)", "Level B", "Bs=1.54 T, Hc=1.8 A/m, P1.4/50=0.07 W/kg", "Makino[R2] Table 5 p9; Hasegawa[R1]"),
        ("1K111", "Fe: 82-86; Nb: 3-5; Hf: 3-5; B: 6-10; Cu", "D", "全组元同成分文献缺乏 (相邻Fe89Hf7B4)", "Level D", "软磁数据全面空缺 (求实留白，不代填)", "GB/T 15019-2017 Table 1"),
        ("1K112", "Fe: 80-90; Zr+Hf: 5-9; B: 2-13; Cu: 0-2", "D", "Fe90Zr7B3 / Fe88Zr7B4Cu1 (退火态)", "Level B", "Bs=1.52-1.70 T, Hc=2.4-5.8 A/m, μe=48000", "Kubota[P005]; Suzuki[P7]"),
        ("1K113", "Fe: 74-76; Si: 4-20; B: 8-14; Nb: 1-6", "K(块体)", "Fe75.95B12.25Si9.8Nb2 (Φ0.5mm 棒材)", "Level B", "铸态大块非晶: Bs=1.51 T, Hc=3.7 A/m, ΔTx=65 K", "Shen et al.[P2] Table 1, p4"),
        ("1K114", "Fe: 60-82; Co: 0-20; Si/B/P/C/Mo 多组元", "K(块体)", "Fe79P10C4B4Si3 (Φ1.0-2.5mm 棒材)", "Level B", "铸态大块非晶: Bs=1.53 T, Hc=3.2 A/m, ΔTx=55 K", "Inoue & Suryanarayana[R19] Table 9")
    ]

    for r_idx, r_data in enumerate(table_rows_data):
        row_num = r_idx + 1
        bg = C_ALERT_BG if r_data[0] in ["1K106", "1K111"] else (RGBColor(245, 248, 252) if r_idx % 2 == 1 else C_WHITE)
        for c_idx, val in enumerate(r_data):
            cell = tbl.cell(row_num, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            tf = cell.text_frame
            tf.word_wrap = True
            tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = Inches(0.03)
            p = tf.paragraphs[0]
            p.text = val
            p.font.name = "Microsoft YaHei"
            p.font.size = Pt(9.5)
            p.font.color.rgb = C_ALERT if r_data[0] in ["1K106", "1K111"] and c_idx in [0, 4, 5] else C_DARK
            if c_idx in [0, 2, 4]:
                p.alignment = PP_ALIGN.CENTER
                p.font.bold = True

    tb_fn11 = s11.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.5), Inches(0.3))
    tf_fn11 = tb_fn11.text_frame
    p_fn11 = tf_fn11.paragraphs[0]
    p_fn11.text = "附录声明：完整登记 GB/T 15019-2017 表1中 14 种铁基快淬软磁合金；1K106 与 1K111 严格保留求实留白；供评审专家答辩备查。"
    p_fn11.font.name = "Microsoft YaHei"
    p_fn11.font.size = Pt(10)
    p_fn11.font.color.rgb = C_MUTED

    # Save PPTX
    out_dir = os.path.abspath("output/周一汇报_反重力派单/08_周一最终10页精简主汇报")
    os.makedirs(out_dir, exist_ok=True)
    out_pptx = os.path.join(out_dir, "MON-PPT-08_周一最终10页精简主汇报.pptx")
    prs.save(out_pptx)
    print("PPTX updated successfully:", out_pptx)
    return out_pptx

if __name__ == "__main__":
    create_deck()
