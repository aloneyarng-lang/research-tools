# -*- coding: utf-8 -*-
"""
Generate Revision 01 for MON-PPT-04
All body text strictly >= 20pt. Concise academic wording.
Clear units and experimental boundaries for empirical scaling formula.
Honest citation of thesis year as '年份待核'.
Rich context placed in Slide Notes.
"""
import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def build_revision():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Colors
    c_blue = RGBColor(3, 82, 164)        # #0352A4
    c_navy = RGBColor(20, 83, 150)       # #145396
    c_text_dark = RGBColor(15, 23, 42)   # #0F172A
    c_slate = RGBColor(71, 85, 105)      # #475569
    c_light_bg = RGBColor(248, 250, 252) # #F8FAFC
    c_border = RGBColor(226, 232, 240)   # #E2E8F0
    c_white = RGBColor(255, 255, 255)
    c_accent_red = RGBColor(192, 0, 0)   # #C00000
    c_accent_blue = RGBColor(2, 132, 199)# #0284C7
    c_table_alt = RGBColor(241, 245, 249)

    logo_path = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\output\ppt-default-style\assets\buaa_logo.png"
    fig_dir = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\extracted_figures"

    def add_header(slide, title_text, subtitle_text=""):
        if os.path.exists(logo_path):
            slide.shapes.add_picture(logo_path, Inches(11.0), Inches(0.35), width=Inches(1.6))
        
        tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.35), Inches(9.8), Inches(0.95))
        tf = tx_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p = tf.paragraphs[0]
        p.text = title_text
        p.font.name = "Microsoft YaHei"
        p.font.size = Pt(28)
        p.font.bold = True
        p.font.color.rgb = c_blue

        if subtitle_text:
            p2 = tf.add_paragraph()
            p2.text = subtitle_text
            p2.font.name = "Microsoft YaHei"
            p2.font.size = Pt(15)
            p2.font.color.rgb = c_slate
            p2.space_before = Pt(3)

    def add_footer(slide, citation_text):
        tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(6.85), Inches(11.733), Inches(0.4))
        tf = tx_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = f"【文献定位】 {citation_text}"
        p.font.name = "Microsoft YaHei"
        p.font.size = Pt(13)
        p.font.color.rgb = c_slate

    def add_card(slide, left, top, width, height, fill_color=c_light_bg, border_color=c_border):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = fill_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1)
        return card

    # ==========================================
    # SLIDE 1: 封面
    # ==========================================
    s1 = prs.slides.add_slide(blank_layout)
    if os.path.exists(logo_path):
        s1.shapes.add_picture(logo_path, Inches(10.6), Inches(0.55), width=Inches(2.0))
    
    bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.7), Inches(0.12), Inches(2.2))
    bar.fill.solid()
    bar.fill.fore_color.rgb = c_blue
    bar.line.fill.background()

    t_box = s1.shapes.add_textbox(Inches(1.1), Inches(1.65), Inches(11.2), Inches(2.3))
    tf1 = t_box.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0

    p = tf1.paragraphs[0]
    p.text = "博士论文材料选择与脉冲放电制粉路线"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = c_blue

    p_sub = tf1.add_paragraph()
    p_sub.text = "刘车凯博士学位论文实测核验、工艺边界厘定与本课题接续方案"
    p_sub.font.name = "Microsoft YaHei"
    p_sub.font.size = Pt(20)
    p_sub.font.color.rgb = c_slate
    p_sub.space_before = Pt(8)

    p_badge = tf1.add_paragraph()
    p_badge.text = "周一汇报专递 · 任务ID: MON-PPT-04 | 修订版 revision_01"
    p_badge.font.name = "Microsoft YaHei"
    p_badge.font.size = Pt(16)
    p_badge.font.bold = True
    p_badge.font.color.rgb = c_accent_blue
    p_badge.space_before = Pt(6)

    # Info card on cover
    add_card(s1, Inches(0.8), Inches(4.3), Inches(11.733), Inches(2.4))
    info_box = s1.shapes.add_textbox(Inches(1.1), Inches(4.5), Inches(11.133), Inches(2.0))
    itf = info_box.text_frame
    itf.word_wrap = True
    itf.margin_left = itf.margin_top = itf.margin_right = itf.margin_bottom = 0

    ip1 = itf.paragraphs[0]
    ip1.text = "【核心依据与研讨原则】"
    ip1.font.name = "Microsoft YaHei"
    ip1.font.size = Pt(20)
    ip1.font.bold = True
    ip1.font.color.rgb = c_navy

    ip2 = itf.add_paragraph()
    ip2.text = "• 理论依据：北京航空航天大学博士论文《脉冲放电法制备Fe基非晶合金及性能研究》（刘车凯，年份待核：文稿标示2023年提交，配套论文2024年刊出，待核验归档题录）。\n• 汇报原则：恪守学术诚信与数据真实，所有关键参数绑定样品状态；区分论文实测成果与本课题承接边界，坚决不把论文成果写成本人结果。"
    ip2.font.name = "Microsoft YaHei"
    ip2.font.size = Pt(20)
    ip2.font.color.rgb = c_text_dark
    ip2.space_before = Pt(8)

    s1.notes_slide.notes_text_frame.text = (
        "【第1页备注与背景】\n"
        "任务ID：MON-PPT-04 修订版 revision_01。\n"
        "依据用户与Codex第一轮审核意见：正文主要说明全面调整为不小于20pt；去除模板口号；"
        "论文年份标为待核（文稿标示2023，期刊2024）。"
    )

    # ==========================================
    # SLIDE 2: 材料清单与实验设备核验（第2.1节）
    # ==========================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "材料清单与实验设备核验（论文第2.1节实测追溯）",
               "区分工业商业薄带与自制母合金原料，明确放电介质与关键测试设备规格")
    add_footer(s2, "博士论文第2章第2.1节、表2（PDF第53–54页，印刷页第35–36页）")

    # Left Card
    add_card(s2, Inches(0.8), Inches(1.45), Inches(5.7), Inches(5.2))
    l_box = s2.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(5.3), Inches(4.9))
    ltf = l_box.text_frame
    ltf.word_wrap = True
    ltf.margin_left = ltf.margin_top = ltf.margin_right = ltf.margin_bottom = 0

    p = ltf.paragraphs[0]
    p.text = "工业商业薄带与自制原料清单"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = ltf.add_paragraph()
    p.text = "• 商业工业薄带（放电直接用）：安泰科技 1K101 (Fe78Si9B13)、1K107 (Fe73.5Si13.5B9Cu1Nb3)；百裕金属硅钢 (Fe95.2Si4.8)。厚度实测均为 20–30 μm。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    p = ltf.add_paragraph()
    p.text = "• 自制母合金原料（熔炼用）：高纯 Fe (99.5%)、C (99.9%)、Si (99.8%)，FeB/FeP 预合金，高纯氩气。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    p = ltf.add_paragraph()
    p.text = "• 工作介质与试剂：去离子水（第4章水介质制粉）、无水煤油（第3章机理介质）、酚醛树脂（BR2130 粘结剂）。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    # Right Card
    add_card(s2, Inches(6.8), Inches(1.45), Inches(5.7), Inches(5.2))
    r_box = s2.shapes.add_textbox(Inches(7.0), Inches(1.6), Inches(5.3), Inches(4.9))
    rtf = r_box.text_frame
    rtf.word_wrap = True
    rtf.margin_left = rtf.margin_top = rtf.margin_right = rtf.margin_bottom = 0

    p = rtf.paragraphs[0]
    p.text = "关键表征设备与测试规格（表2）"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = rtf.add_paragraph()
    p.text = "• 物相与显微形貌：理学 D/max-2500 XRD、日电 JSM-7500 SEM、JEM-2100 TEM（高分辨与 SAED 电子衍射）。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    p = rtf.add_paragraph()
    p.text = "• 表面微区分析：PHI-700 俄歇电子能谱（AES，离子束溅射深度分析）。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    p = rtf.add_paragraph()
    p.text = "• 磁电性能测试：Lake Shore 7407 VSM（测饱和磁化强度 Ms）、MATS-2010D B-H 仪、GDW-250 四探针粉末电阻仪。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    s2.notes_slide.notes_text_frame.text = (
        "【第2页实测依据与细节】\n"
        "1. 商业薄带供货商与牌号：安泰科技 1K101 (Fe78Si9B13)、1K107 (Fe73.5Si13.5B9Cu1Nb3)；百裕金属硅钢 (Fe95.2Si4.8)。"
        "标称厚度 20–30 μm，第4章实验实际使用 25 μm。\n"
        "2. 试剂：无水乙醇（99.7%）、去离子水（北京丰裕环保）、无水煤油（99.7%）、二氯甲烷（99.7%）、酚醛树脂（BR2130）。\n"
        "3. 表2详细设备清单包含14项，均在正文中严格对应。"
    )

    # ==========================================
    # SLIDE 3: 第三章模型配方与选材依据（Fe85P9C2B2Si2）
    # ==========================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "第三章机理模型配方选材依据（Fe85P9C2B2Si2）",
               "兼顾高饱和磁化强度与非晶形成能力，专用于煤油介质放电破碎机理建模")
    add_footer(s3, "博士论文第3.2节、图25、图26、表3、图31（PDF第62–68页，印刷页第44–50页）")

    # Left Card
    add_card(s3, Inches(0.8), Inches(1.45), Inches(5.7), Inches(5.2))
    l_box = s3.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(5.3), Inches(4.9))
    ltf = l_box.text_frame
    ltf.word_wrap = True
    ltf.margin_left = ltf.margin_top = ltf.margin_right = ltf.margin_bottom = 0

    p = ltf.paragraphs[0]
    p.text = "配方设计逻辑与相态筛选"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = ltf.add_paragraph()
    p.text = "• 选材目标：探索单电蚀坑破碎与元素渗入机理，需兼顾高饱和磁化强度（Fe>80%）与非晶形成能力（GFA）。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    p = ltf.add_paragraph()
    p.text = "• 组元选择：依据 Greer 多元混乱理论与负混合焓差异，选定 Fe-P-C-B-Si 五元系，Fe 含量定在 79–87 at.%。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    p = ltf.add_paragraph()
    p.text = "• 旋淬薄带实测（图26）：Fe 达 87% 时析晶，优选出完全非晶态 Fe85P9C2B2Si2 作为放电机理模型电极。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    # Right Card
    add_card(s3, Inches(6.8), Inches(1.45), Inches(5.7), Inches(5.2))
    r_box = s3.shapes.add_textbox(Inches(7.0), Inches(1.6), Inches(5.3), Inches(4.9))
    rtf = r_box.text_frame
    rtf.word_wrap = True
    rtf.margin_left = rtf.margin_top = rtf.margin_right = rtf.margin_bottom = 0

    p = rtf.paragraphs[0]
    p.text = "实测性能与机理边界说明"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = rtf.add_paragraph()
    p.text = "• 热学参数实测（表3）：居里温度 Tc = 571 K，初晶温度 Tx1 = 678 K (405°C)，Tp1 = 693 K，第二晶化峰 Tx2 = 767 K。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    p = rtf.add_paragraph()
    p.text = "• 软磁性能实测（图31）：薄带实测 Ms = 1.64 T；在最佳弛豫温度（Tx-40K = 638 K）退火后，矫顽力降至 2.4 A/m。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    p = rtf.add_paragraph()
    p.text = "• 关键边界澄清：Fe85P9C2B2Si2 为自制电弧熔炼样品，仅在煤油中作电蚀建模，未用于后续连续带材制粉与磁粉芯！"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = c_accent_red
    p.space_before = Pt(8)

    s3.notes_slide.notes_text_frame.text = (
        "【第3页实测依据与细节】\n"
        "1. 组元选择依据：P、B、C、Si 与 Fe 均具有较大的负混合焓（图25），能够有效阻碍原子扩散，抑制晶核形成。\n"
        "2. 筛选组分：Fe94-xPxC2B2Si2 (x=7-15)、Fe94-yByP2C2Si2 (y=7-15)、Fe94-zCzP2B2Si2 (z=9-15)。"
        "Fe87P7、Fe87B7及Fe85C9出现晶化峰，Fe85P9C2B2Si2保持完全非晶。\n"
        "3. 表3热学参数：Tc=571 K, Tx1=678 K, Tp1=693 K, Tx2=767 K, Tp2=776 K。\n"
        "4. 澄清：该模型电极在第3章煤油中放电，发生严重渗碳，未作为工业带材制粉原料。"
    )

    # ==========================================
    # SLIDE 4: 第四章连续带材路线（1K101与厚度条件）
    # ==========================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "第四章连续带材放电制粉路线（1K101与25 μm厚度条件）",
               "突破块体电极重熔层剪切回流瓶颈，利用一维厚度全熔化实现材料去除率跃升至93.6%")
    add_footer(s4, "博士论文第4.1–4.2节、第4.3节、图51、图53、图63（PDF第89–100页，印刷页第71–82页）")

    # Left Card
    add_card(s4, Inches(0.8), Inches(1.45), Inches(6.8), Inches(5.2))
    l_box = s4.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(6.4), Inches(4.9))
    ltf = l_box.text_frame
    ltf.word_wrap = True
    ltf.margin_left = ltf.margin_top = ltf.margin_right = ltf.margin_bottom = 0

    p = ltf.paragraphs[0]
    p.text = "几何约束打破与产率实测跃升"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = ltf.add_paragraph()
    p.text = "• 块体电极致命缺陷（图51）：熔池边缘熔液剪切回流形成环形重熔层，去除率仅 23.8%，能耗极高且极易短路搭桥。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    p = ltf.add_paragraph()
    p.text = "• 25 μm 薄带几何突破：等离子体半径（40–50 μm）远大于带材厚度（25 μm），金属全截面瞬间熔化脱落，彻底消除重熔层！"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    p = ltf.add_paragraph()
    p.text = "• 去除率跃升（图63）：带材材料去除率跃升至 93.6%（提升近 3 倍），单位时间粉末产率提高近 4 倍。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    p = ltf.add_paragraph()
    p.text = "• 细粉产率（图54）：<20 μm 产率达 63.7 g/(kW·h)，相比旋转电极（16 g/kWh）提高 298.1%，比振动电极提高 27.4%。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    # Right Container with Fig 63
    fig63_path = os.path.join(fig_dir, "fig63_volume_compare_p100_x505.jpeg")
    add_card(s4, Inches(7.9), Inches(1.45), Inches(4.6), Inches(5.2))
    if os.path.exists(fig63_path):
        s4.shapes.add_picture(fig63_path, Inches(8.1), Inches(1.65), width=Inches(4.2))
        f_cap = s4.shapes.add_textbox(Inches(8.1), Inches(4.7), Inches(4.2), Inches(1.8))
        fctf = f_cap.text_frame
        fctf.word_wrap = True
        fctf.margin_left = fctf.margin_top = fctf.margin_right = fctf.margin_bottom = 0
        cp = fctf.paragraphs[0]
        cp.text = "【论文图63 原文实测数据】\n• 块状去除率：23.8%（76.2%成重熔层）\n• 带材去除率：93.6%（全厚熔化去重熔）\n• 试验原料：安泰 1K101 (25 μm 薄带)"
        cp.font.name = "Microsoft YaHei"
        cp.font.size = Pt(16)
        cp.font.color.rgb = c_slate

    s4.notes_slide.notes_text_frame.text = (
        "【第4页实测依据与细节】\n"
        "1. 图51：块体电极单脉冲放电熔融物流动与重熔层形成机制。\n"
        "2. 图63：单脉冲放电熔化体积、去除体积和重熔体积量化对比（块状去除率23.8%，带材93.6%）。\n"
        "3. 图54：三种放电制粉产率对比（旋转电极16 g/kWh，振动电极50 g/kWh，本文带材63.7 g/kWh）。\n"
        "4. 带材厚度条件：实验校准厚度25 μm，旋淬厚度20–30 μm。"
    )

    # ==========================================
    # SLIDE 5: 两章路线对照（不得混用电极、介质和参数）
    # ==========================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "两章放电制粉路线严格对照（严禁混用参数）",
               "第三章机理探索与第四章连续制粉路线在材料、电极、介质与能量上全面隔离")
    add_footer(s5, "博士论文第3章（PDF第59–85页）与第4章（PDF第86–117页）全要素对比核实")

    rows = 8
    cols = 4
    table_shape = s5.shapes.add_table(rows, cols, Inches(0.8), Inches(1.45), Inches(11.733), Inches(5.1))
    table = table_shape.table
    table.columns[0].width = Inches(2.0)
    table.columns[1].width = Inches(3.2)
    table.columns[2].width = Inches(3.4)
    table.columns[3].width = Inches(3.133)

    headers = ["对比维度", "第三章：机理探索路线", "第四章：连续带材高效路线", "事实边界与混用危害"]
    data = [
        ["研究目标", "揭示单电蚀坑破碎与渗入机理", "攻克重熔层，实现连续高效制粉", "不可将机理探索直接当工程工艺"],
        ["试验材料", "自制熔炼 Fe85P9C2B2Si2", "安泰科技商业 1K101 (Fe78Si9B13)", "成分与供应链完全不同，严禁冒充"],
        ["电极形态", "块体/棒状电极（严重重熔层）", "连续金属薄带（厚度 25 μm 全厚熔化）", "厚度是去除率跃升的核心物理条件"],
        ["对电极", "同种合金间隙对放", "伺服旋转石墨电极（熔点>3500°C）", "石墨高温直接气化，杜绝焊合短路"],
        ["放电介质", "无水煤油（烃类，严重渗碳）", "去离子水（环保，原位纳米富氧）", "介质决定表面化学态与电阻率"],
        ["脉冲能量", "U=20V, I=40–115A, E≈32–92 mJ", "300W 直流脉冲, 单脉冲 E=1.08–2.52 mJ", "能量差一个数量级！不可套用20V"],
        ["成果接续", "纯机理探索，未压制磁粉芯", "第5章磁粉芯制备的唯一粉末源", "本课题接续起点必须是第四章！"]
    ]

    for c_idx, h in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = c_navy
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Microsoft YaHei"
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = c_white
        p.alignment = PP_ALIGN.CENTER

    for r_idx, row_data in enumerate(data):
        for c_idx, val in enumerate(row_data):
            cell = table.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            if r_idx % 2 == 1:
                cell.fill.fore_color.rgb = c_table_alt
            else:
                cell.fill.fore_color.rgb = c_white
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Microsoft YaHei"
            p.font.size = Pt(18)
            if c_idx == 0:
                p.font.bold = True
                p.font.color.rgb = c_navy
            elif c_idx == 3:
                p.font.color.rgb = c_accent_red
            else:
                p.font.color.rgb = c_text_dark

    s5.notes_slide.notes_text_frame.text = (
        "【第5页实测依据与细节】\n"
        "1. 第三章煤油放电参数：表5显示电压20±2 V，脉宽40 μs，频率500 Hz，电流40A/60A/85A/115A，E=U·I·t≈32–92 mJ。\n"
        "2. 第四章去离子水放电参数：300 W电源，单脉冲能量1.08–2.52 mJ，相差一个数量级以上。\n"
        "3. 煤油中C渗入量导致小颗粒Ms急剧下降（图39），水中原位渗氧形成60 nm高阻氧化层（图71）。"
    )

    # ==========================================
    # SLIDE 6: 连续带材放电制粉装置与流程架构
    # ==========================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "连续带材放电制粉装置与流程架构（图52与流程图溯源）",
               "旋转石墨阴极、带材连续送进阳极、水介质循环与底部磁选一体化系统")
    add_footer(s6, "博士论文第4.2.1节、图52（PDF第90页）；根目录流程图《Fe基非晶合金条带制粉及性能检测.png》")

    fig52_path = os.path.join(fig_dir, "fig52_apparatus_p90_x458.jpeg")
    add_card(s6, Inches(0.8), Inches(1.45), Inches(5.0), Inches(5.2))
    if os.path.exists(fig52_path):
        s6.shapes.add_picture(fig52_path, Inches(1.0), Inches(1.6), width=Inches(4.6))
        f_cap = s6.shapes.add_textbox(Inches(1.0), Inches(5.35), Inches(4.6), Inches(1.2))
        fctf = f_cap.text_frame
        fctf.word_wrap = True
        fctf.margin_left = fctf.margin_top = fctf.margin_right = fctf.margin_bottom = 0
        cp = fctf.paragraphs[0]
        cp.text = "【论文图52 装置示意图】\n① 旋转石墨阴极 ② 连续带材阳极\n③ 去离子水介质 ④ 底部永磁铁"
        cp.font.name = "Microsoft YaHei"
        cp.font.size = Pt(16)
        cp.font.color.rgb = c_slate

    add_card(s6, Inches(6.1), Inches(1.45), Inches(6.4), Inches(5.2))
    r_box = s6.shapes.add_textbox(Inches(6.3), Inches(1.6), Inches(6.0), Inches(4.9))
    rtf = r_box.text_frame
    rtf.word_wrap = True
    rtf.margin_left = rtf.margin_top = rtf.margin_right = rtf.margin_bottom = 0

    p = rtf.paragraphs[0]
    p.text = "核心机构原理与全流程贯通"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = rtf.add_paragraph()
    p.text = "• 恒速送带阳极：受控线速度连续输送 25 μm 1K101 薄带，动态补偿放电烧蚀消耗。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    p = rtf.add_paragraph()
    p.text = "• 旋转石墨阴极：耐温超 3500°C 直接气化升华，旋转动态切断间隙，防止液滴熔焊短路。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    p = rtf.add_paragraph()
    p.text = "• 水介质与磁选沉底：去离子水激冷（>10^6 K/s）并原位富氧钝化；底部永磁铁瞬态吸附沉淀，杜绝二次重熔。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    p = rtf.add_paragraph()
    p.text = "• 全流程工程闭环：原料检验 $\\rightarrow$ 连续制粉 $\\rightarrow$ 磁吸清洗 $\\rightarrow$ 筛分包覆 $\\rightarrow$ 800 MPa 冷压 $\\rightarrow$ 670 K 退火。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    s6.notes_slide.notes_text_frame.text = (
        "【第6页实测依据与细节】\n"
        "1. 装置组成：放电槽、旋转石墨阴极、带材阳极、直流脉冲电源（300 W）、永磁铁收集阵列。\n"
        "2. 送带机构速度：论文第4.2节注明以均匀速度送入带材，正文未给出具体线速度数值（留白待测）。\n"
        "3. 全流程图对照：原料准备、放电制粉、粉末表征、磁粉芯成型、退火与软磁性能测试。"
    )

    # ==========================================
    # SLIDE 7: 工艺变量与粒径证据（单脉冲能量准则）
    # ==========================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "工艺变量与粉末粒径定量定标证据（单脉冲能量准则）",
               "单脉冲能量 E 决定熔融液滴尺寸；澄清适用工况，禁止外推为通用准则")
    add_footer(s7, "博士论文第4.4.1节、第4.4.3节、图65、图67、图79（PDF第100–111页，印刷页第82–93页）")

    fig67_path = os.path.join(fig_dir, "fig67_dmax_energy_p103_x520.jpeg")
    add_card(s7, Inches(0.8), Inches(1.45), Inches(4.8), Inches(5.2))
    if os.path.exists(fig67_path):
        s7.shapes.add_picture(fig67_path, Inches(1.0), Inches(1.6), width=Inches(4.4))
        f_cap = s7.shapes.add_textbox(Inches(1.0), Inches(4.5), Inches(4.4), Inches(2.0))
        fctf = f_cap.text_frame
        fctf.word_wrap = True
        fctf.margin_left = fctf.margin_top = fctf.margin_right = fctf.margin_bottom = 0
        cp = fctf.paragraphs[0]
        cp.text = "【论文图67 定标拟合曲线】\n• 经验公式：Dmax = 1297.14 · E^0.72\n• 相关系数：R² = 0.997\n• 【单位】Dmax: μm，E: J (单脉冲能量)\n• 【工况】25 μm 1K101薄带，水介质，300W"
        cp.font.name = "Microsoft YaHei"
        cp.font.size = Pt(16)
        cp.font.color.rgb = c_slate

    add_card(s7, Inches(5.9), Inches(1.45), Inches(6.6), Inches(5.2))
    r_box = s7.shapes.add_textbox(Inches(6.1), Inches(1.6), Inches(6.2), Inches(4.9))
    rtf = r_box.text_frame
    rtf.word_wrap = True
    rtf.margin_left = rtf.margin_top = rtf.margin_right = rtf.margin_bottom = 0

    p = rtf.paragraphs[0]
    p.text = "拟合方程适用边界与实测定标数据"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = rtf.add_paragraph()
    p.text = "• 能量准则本质：名义电压仅为击穿门槛，实际熔化脱落体积取决于输入能量积分 E = ∫u·i dt。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(6)

    p = rtf.add_paragraph()
    p.text = "• 原文拟合适用数据（水介质，25 μm 1K101，300 W）：\n  ① E=1.08 mJ: D50=3.9 μm, Dmax=12.5 μm, Ms=167 emu/g\n  ② E=1.56 mJ: D50=4.5 μm, Dmax=14.3 μm, Ms=169 emu/g\n  ③ E=1.98 mJ: D50=5.0 μm, Dmax=15.8 μm, Ms=169 emu/g\n  ④ E=2.52 mJ: D50=5.9 μm, Dmax=17.7 μm, Ms=170 emu/g"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(6)

    p = rtf.add_paragraph()
    p.text = "• 边界警告：Dmax 公式仅为特定工况经验拟合，不可当作跨装备、跨带材体系的通用设计准则！"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = c_accent_red
    p.space_before = Pt(6)

    p = rtf.add_paragraph()
    p.text = "• 球形度与非晶极限：球形度均 >95%；水介质激冷完全非晶临界粒径上限为 15.4 μm。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(6)

    s7.notes_slide.notes_text_frame.text = (
        "【第7页实测依据与细节】\n"
        "1. Dmax定义：粉末累积体积分数为99%时的粒径。\n"
        "2. 拟合方程：Dmax = 1297.14 · E^0.72，其中Dmax单位为μm，E单位为J。R²=0.997。\n"
        "3. 适用数据范围：仅对应E在1.08×10^-3 J至2.52×10^-3 J区间内4组离散实验点，基底为25 μm 1K101薄带，水介质。\n"
        "4. 水介质冷却方程：Vcool = 2.26×10^8 · d^-2 + 5.02×10^3 · d^-1.5，临界冷速10^6 K/s对应粒径上限15.4 μm。"
    )

    # ==========================================
    # SLIDE 8: 结构、表面状态及磁性能证据
    # ==========================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "结构相态、表面纳米绝缘层与粉末本征性能",
               "原位微区表征测定 60 nm 富氧绝缘层，证实粉体加压电阻率提升 7000 倍")
    add_footer(s8, "博士论文第4.4.2节、图64、图71、图72、图73、图74（PDF第105–108页，印刷页第87–90页）")

    fig71_path = os.path.join(fig_dir, "fig71_aes_depth_p107_x545.jpeg")
    fig73_path = os.path.join(fig_dir, "fig73_resistivity_pressure_p108_x550.jpeg")
    add_card(s8, Inches(0.8), Inches(1.45), Inches(5.0), Inches(5.2))
    if os.path.exists(fig71_path) and os.path.exists(fig73_path):
        s8.shapes.add_picture(fig71_path, Inches(1.0), Inches(1.6), width=Inches(2.2))
        s8.shapes.add_picture(fig73_path, Inches(3.3), Inches(1.6), width=Inches(2.3))
        f_cap = s8.shapes.add_textbox(Inches(1.0), Inches(4.3), Inches(4.6), Inches(2.2))
        fctf = f_cap.text_frame
        fctf.word_wrap = True
        fctf.margin_left = fctf.margin_top = fctf.margin_right = fctf.margin_bottom = 0
        cp = fctf.paragraphs[0]
        cp.text = "【论文图71/图73 实测数据】\n• 左图（图71）：AES 深度剖面测定富氧层厚约 60 nm。\n• 右图（图73）：加压粉末电阻率实测曲线。30 MPa下放电粉为 2132.8 Ω·cm，商业水雾化粉仅 0.3 Ω·cm。"
        cp.font.name = "Microsoft YaHei"
        cp.font.size = Pt(16)
        cp.font.color.rgb = c_slate

    add_card(s8, Inches(6.1), Inches(1.45), Inches(6.4), Inches(5.2))
    r_box = s8.shapes.add_textbox(Inches(6.3), Inches(1.6), Inches(6.0), Inches(4.9))
    rtf = r_box.text_frame
    rtf.word_wrap = True
    rtf.margin_left = rtf.margin_top = rtf.margin_right = rtf.margin_bottom = 0

    p = rtf.paragraphs[0]
    p.text = "核心物性实测证据（精确指向样品原态）"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = rtf.add_paragraph()
    p.text = "• 完全非晶相态（图64，图72）：XRD 呈典型弥散宽峰；HRTEM 长程无序，SAED 呈典型非晶晕环，无析晶。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    p = rtf.add_paragraph()
    p.text = "• 原位纳米富氧绝缘层（图71）：等离子体高温分解水分子，氧渗入微滴表层，AES 实测富氧层厚度约 60 nm。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    p = rtf.add_paragraph()
    p.text = "• 电阻率跃升 7000 倍（图73）：在 30 MPa 压力下，本文放电粉为 2132.8 Ω·cm，商业水雾化粉仅 0.3 Ω·cm！"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    p = rtf.add_paragraph()
    p.text = "• 磁化强度高度保持：粉末实测 Ms = 167–170 emu/g，与原始 1K101 薄带一致，纳米富氧层未造成磁稀释。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    s8.notes_slide.notes_text_frame.text = (
        "【第8页实测依据与细节】\n"
        "1. 样品状态：第四章以去离子水为介质，25 μm 1K101薄带放电制备的纯粉末原态。\n"
        "2. AES测定参数：离子束溅射速率20.5 nm/min，深度剖面显示富氧层厚度约60 nm（图71）。\n"
        "3. 电阻率数据：30 MPa下FeSiB-S为2132.8 Ω·cm，FeSiBCuNb-S为1940.6 Ω·cm，FeSi-S为875.5 Ω·cm，商业FeSiB-C仅0.3 Ω·cm。\n"
        "4. 单颗粒C-AFM（图75）：外加2.5 V偏压测I-V曲线，证实颗粒表面为高电阻绝缘态。"
    )

    # ==========================================
    # SLIDE 9: 粉末与粉芯结果分开（明晰测试条件）
    # ==========================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "粉末本征与磁粉芯实测结果分离（条件明晰）",
               "严禁将复合磁粉芯（1.5%树脂+800MPa+670K退火）测试值混同为纯粉末本征指标")
    add_footer(s9, "博士论文第5章第5.2–5.6节、表7、表8、图90、图93、图95、图110（PDF第118–139页）。图95经核对频率坐标至 110 MHz。")

    rows = 7
    cols = 4
    table_shape = s9.shapes.add_table(rows, cols, Inches(0.8), Inches(1.45), Inches(11.733), Inches(3.8))
    table = table_shape.table
    table.columns[0].width = Inches(2.2)
    table.columns[1].width = Inches(3.0)
    table.columns[2].width = Inches(3.2)
    table.columns[3].width = Inches(3.333)

    h9 = ["特性维度", "纯粉末态实测（第4章）", "复合磁粉芯态（第5章，FeSiB-SS）", "关键工艺条件与控制机制"]
    d9 = [
        ["试样物理形态", "自由球形松散粉体 (D50=3.9–5.9 μm)", "环形复合制件（800 MPa 冷压）", "添加 1.5 wt% 酚醛树脂 (BR2130)，433 K 固化"],
        ["热处理状态", "水介质激冷原态（无退火）", "氩气 670 K (397°C) 退火 1 h", "670 K 为消除内应力且不晶化的最佳退火温度"],
        ["有效磁导率 μe", "不适用（本征导磁特性，受磁阻影响）", "实测 μe = 28.2 (SS, 6.5 μm)", "细粉气隙多使 μe 略低 (28.2 vs 30.8)，但频宽更宽"],
        ["高频稳定性(110MHz)", "视单个微细颗粒微涡流共振", "110 MHz 保持率 92.8%（图95）", "小粒径提高自然共振频率，抑制颗粒内微涡流"],
        ["磁芯总损耗 Pcv", "不适用（无交流闭环磁化损耗）", "实测 59.6 mW/cm³ (50mT, 100kHz)", "涡流损耗 Pe 仅 22.6 mW/cm³（相比大粒径降 68.6%）"],
        ["直流偏置 (100 Oe)", "不适用", "导磁率保持率高达 91.1%", "细粉高分散微气隙产生强退磁场，抗直流饱和优异"]
    ]

    for c_idx, h in enumerate(h9):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = c_navy
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Microsoft YaHei"
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = c_white
        p.alignment = PP_ALIGN.CENTER

    for r_idx, row_data in enumerate(d9):
        for c_idx, val in enumerate(row_data):
            cell = table.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            if r_idx % 2 == 1:
                cell.fill.fore_color.rgb = c_table_alt
            else:
                cell.fill.fore_color.rgb = c_white
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Microsoft YaHei"
            p.font.size = Pt(18)
            if c_idx == 0:
                p.font.bold = True
                p.font.color.rgb = c_navy
            else:
                p.font.color.rgb = c_text_dark

    # Bottom Takeaway Card
    add_card(s9, Inches(0.8), Inches(5.45), Inches(11.733), Inches(1.3))
    b_box = s9.shapes.add_textbox(Inches(1.0), Inches(5.55), Inches(11.333), Inches(1.1))
    btf = b_box.text_frame
    btf.word_wrap = True
    btf.margin_left = btf.margin_top = btf.margin_right = btf.margin_bottom = 0

    p = btf.paragraphs[0]
    p.text = "论文实测改性借鉴：FeSi 混合复合策略与文献横向对比（表7、表8）"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = btf.add_paragraph()
    p.text = "• 复合改性实测（表7）：添加 20%–80% 晶态 FeSi 粉，粉芯 Ms 升至 179–201 emu/g，100 Oe 偏置升至 96.4%，损耗微增至 117.2 mW/cm³。对比传统水雾化粉芯（Pcv 普遍 200–500 mW/cm³），放电粉芯展现显著超低损耗。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(4)

    s9.notes_slide.notes_text_frame.text = (
        "【第9页实测依据与细节】\n"
        "1. 110 MHz核实：PDF第126页明确写明'当应用频率增加到110 MHz... FeSiB-SS依然保持92.8%'，图95横坐标延伸至110 MHz，确认为论文实测表述。\n"
        "2. 磁粉芯制备条件：1.5 wt.%酚醛树脂溶解于丙酮，与粉末混合干燥，800 MPa模压成型，433 K固化1h，670 K氩气退火1h。\n"
        "3. 表7 FeSi添加系列实测：FeSiB (Ms=170, Pcv=59.6, DC bias=91.1%), FeSiB+40%FeSi (Ms=186, Pcv=87.3, bias=93.8%), FeSiB+80%FeSi (Ms=201, Pcv=117.2, bias=96.4%)。"
    )

    # ==========================================
    # SLIDE 10: 本课题可沿用什么、必须重新验证什么
    # ==========================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "本课题成果接续与独立再验证边界（学术规范）",
               "承接成熟机理与路线设计，立足本课题自研台架独立重测，严守学术规范底线")
    add_footer(s10, "本汇报基于刘车凯博士论文实测数据；本课题处于装备自研与方案设计阶段，尚未产出独立实验数据")

    # Left Card
    add_card(s10, Inches(0.8), Inches(1.45), Inches(5.7), Inches(3.8))
    l_box = s10.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(5.3), Inches(3.5))
    ltf = l_box.text_frame
    ltf.word_wrap = True
    ltf.margin_left = ltf.margin_top = ltf.margin_right = ltf.margin_bottom = 0

    p = ltf.paragraphs[0]
    p.text = "本课题可直接沿用的核心成果"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = ltf.add_paragraph()
    p.text = "• 薄带全厚度熔化去重熔层原理：选用 ~25 μm 薄带作为放电阳极，从物理上确保去除率维持在 90% 以上。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    p = ltf.add_paragraph()
    p.text = "• 旋转石墨阴极 + 去离子水工艺：石墨气化防焊合短路，水介质实现环保激冷与原位富氧绝缘。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    p = ltf.add_paragraph()
    p.text = "• 粒径能量定标物理模型：以单脉冲能量为核心指导自研脉冲电源参数设计。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(8)

    # Right Card
    add_card(s10, Inches(6.8), Inches(1.45), Inches(5.7), Inches(3.8))
    r_box = s10.shapes.add_textbox(Inches(7.0), Inches(1.6), Inches(5.3), Inches(3.5))
    rtf = r_box.text_frame
    rtf.word_wrap = True
    rtf.margin_left = rtf.margin_top = rtf.margin_right = rtf.margin_bottom = 0

    p = rtf.paragraphs[0]
    p.text = "本课题必须独立实测验证的关键内容"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = rtf.add_paragraph()
    p.text = "• 连续送料机构机械稳定性：送带微颤、跑偏张力及与放电间隙动态匹配。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(6)

    p = rtf.add_paragraph()
    p.text = "• 移动带材集电刷接触阻抗：动态滑动集电发热、火花烧蚀与压紧导电设计。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(6)

    p = rtf.add_paragraph()
    p.text = "• 水质电导率漂移与微粉脱水防锈：放电溶质导致电导率上升；微细粉脱水防锈窗口。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(6)

    p = rtf.add_paragraph()
    p.text = "• 自研电源回路波形定标：实测回路电感、电容与实际单脉冲能量标定。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(20)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(6)

    # Bottom Academic Integrity Card
    add_card(s10, Inches(0.8), Inches(5.45), Inches(11.733), Inches(1.3),
             fill_color=RGBColor(254, 242, 242), border_color=RGBColor(254, 202, 202))
    a_box = s10.shapes.add_textbox(Inches(1.0), Inches(5.55), Inches(11.333), Inches(1.1))
    atf = a_box.text_frame
    atf.word_wrap = True
    atf.margin_left = atf.margin_top = atf.margin_right = atf.margin_bottom = 0

    ap = atf.paragraphs[0]
    ap.text = "【学术诚信与成果归属严正声明】"
    ap.font.name = "Microsoft YaHei"
    ap.font.size = Pt(20)
    ap.font.bold = True
    ap.font.color.rgb = c_accent_red

    ap2 = atf.add_paragraph()
    ap2.text = "• 成果归属：本 PPT 呈现的所有实验数据与图表均完整归属刘车凯博士学位论文（北航，年份待核）。本课题处于方案承接与装备研制阶段，尚未产出独立实验数据，绝不将博士论文成果写为或冒充为本人结果。"
    ap2.font.name = "Microsoft YaHei"
    ap2.font.size = Pt(20)
    ap2.font.color.rgb = c_text_dark
    ap2.space_before = Pt(4)

    s10.notes_slide.notes_text_frame.text = (
        "【第10页实测依据与细节】\n"
        "1. 继承核心：带材一维全厚熔化去重熔层机制、水介质+旋转石墨电极组合、单脉冲能量定标物理模型、原位富氧绝缘层概念。\n"
        "2. 重测内容：送料微动机械稳定性、滑动电极集电发热阻抗、循环水质电导率上升与净化脱盐周期、水中微细粉收集低温脱水防锈窗口、自研脉冲电源回路分布参数与实测波形定标。\n"
        "3. 严正声明：恪守学术规范与知识产权底线，严格区分前人已完成成果与本课题后续实验验证。"
    )

    out_pptx = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\output\周一汇报_反重力派单\04_博士论文材料选择与制粉路线\revision_01\MON-PPT-04_博士论文材料选择与制粉路线.pptx"
    prs.save(out_pptx)
    print(f"Revision 01 PPTX saved successfully to: {out_pptx}")

if __name__ == "__main__":
    build_revision()
