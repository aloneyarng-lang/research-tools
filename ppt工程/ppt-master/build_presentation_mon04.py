# -*- coding: utf-8 -*-
"""
Generate MON-PPT-04_博士论文材料选择与制粉路线.pptx
Adhering strictly to output/ppt-default-style/底层风格约束.md and default-ppt-style.json
"""
import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6] # blank layout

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
        # Logo in top right
        if os.path.exists(logo_path):
            slide.shapes.add_picture(logo_path, Inches(11.0), Inches(0.38), width=Inches(1.6))
        
        # Title box
        tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(9.8), Inches(0.9))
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
            p2.font.size = Pt(13)
            p2.font.color.rgb = c_slate
            p2.space_before = Pt(4)

    def add_footer(slide, citation_text):
        tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.733), Inches(0.35))
        tf = tx_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = f"【文献追溯与证据定位】 {citation_text}"
        p.font.name = "Microsoft YaHei"
        p.font.size = Pt(10.5)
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
        s1.shapes.add_picture(logo_path, Inches(10.6), Inches(0.6), width=Inches(2.0))
    
    # Title decoration bar
    bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.0), Inches(1.8), Inches(0.12), Inches(2.2))
    bar.fill.solid()
    bar.fill.fore_color.rgb = c_blue
    bar.line.fill.background()

    # Title text
    t_box = s1.shapes.add_textbox(Inches(1.3), Inches(1.75), Inches(11.0), Inches(2.4))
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
    p_sub.text = "刘车凯博士学位论文实测证据核验、工艺边界厘定与本课题接续方案"
    p_sub.font.name = "Microsoft YaHei"
    p_sub.font.size = Pt(18)
    p_sub.font.color.rgb = c_slate
    p_sub.space_before = Pt(12)

    p_badge = tf1.add_paragraph()
    p_badge.text = "周一汇报专递 · 任务ID: MON-PPT-04 | 独立专题研讨"
    p_badge.font.name = "Microsoft YaHei"
    p_badge.font.size = Pt(13)
    p_badge.font.bold = True
    p_badge.font.color.rgb = c_accent_blue
    p_badge.space_before = Pt(8)

    # Info card on cover
    add_card(s1, Inches(1.0), Inches(4.5), Inches(11.333), Inches(2.2))
    info_box = s1.shapes.add_textbox(Inches(1.3), Inches(4.7), Inches(10.733), Inches(1.8))
    itf = info_box.text_frame
    itf.word_wrap = True
    itf.margin_left = itf.margin_top = itf.margin_right = itf.margin_bottom = 0

    ip1 = itf.paragraphs[0]
    ip1.text = "【汇报主题与研究承接定位】"
    ip1.font.name = "Microsoft YaHei"
    ip1.font.size = Pt(14)
    ip1.font.bold = True
    ip1.font.color.rgb = c_navy

    ip2 = itf.add_paragraph()
    ip2.text = "• 核心依据：北京航空航天大学 博士学位论文《脉冲放电法制备Fe基非晶合金及性能研究》（作者：刘车凯，2024年）。\n• 汇报原则：恪守学术诚信与数据真实，重要数字核对原文图表号与页码；区分论文实测成果与本课题承接边界，不把论文成果写成本人结果。\n• 汇报重点：第2章材料设备核验、第3章机理模型配方（Fe85P9C2B2Si2）、第4章连续带材工业化路线（1K101与25 μm全厚熔化条件）、两章参数严禁混用界限、粉末本征与磁粉芯实测性能分离、本课题可沿用与必重测清单。"
    ip2.font.name = "Microsoft YaHei"
    ip2.font.size = Pt(12.5)
    ip2.font.color.rgb = c_text_dark
    ip2.space_before = Pt(6)

    # ==========================================
    # SLIDE 2: 原材料清单与设备条件核验（第2.1节逐项核实）
    # ==========================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "材料清单与实验设备核验（论文第2.1节实测追溯）",
               "区分工业商业薄带与自制母合金原料，明确放电介质、化学试剂与关键表征仪器规格")
    add_footer(s2, "刘车凯博士论文第二章第2.1节《实验原料和设备》、表2《本文试验使用的主要设备》（PDF第53–54页，印刷页第35–36页）")

    # Left Card: 原材料与试剂
    add_card(s2, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3))
    l_box = s2.shapes.add_textbox(Inches(1.0), Inches(1.65), Inches(5.3), Inches(5.0))
    ltf = l_box.text_frame
    ltf.word_wrap = True
    ltf.margin_left = ltf.margin_top = ltf.margin_right = ltf.margin_bottom = 0

    p = ltf.paragraphs[0]
    p.text = "一、原料、商业薄带与工作介质清单"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = ltf.add_paragraph()
    p.text = "1. 脉冲放电制粉商业金属薄带（非自行熔炼）：\n   • 1K101 非晶薄带：安泰科技生产，标称成分 Fe78Si9B13，厚度 20–30 μm（实验实测 25 μm）。\n   • 1K107 非晶薄带：安泰科技生产，标称成分 Fe73.5Si13.5B9Cu1Nb3（纳米晶前驱体）。\n   • 硅钢薄带：百裕金属提供，晶态 Fe95.2Si4.8 薄带。\n2. 自制母合金熔炼原料（高频感应熔炼与单辊旋淬）：\n   • 高纯单质：Fe（99.5 wt.%）、C（99.9 wt.%）、Si（99.8 wt.%）；\n   • 预合金：Fe-B 预合金（17.73 wt.% B）、Fe-P 预合金（21.51 wt.% P）；\n   • 保护气氛：高纯氩气（99.9 wt.%）。\n3. 工作介质与化学试剂（生产厂商与纯度）：\n   • 去离子水：北京丰裕环保（第4章水介质制粉唯一选用）；\n   • 无水煤油：河北泰鼎恒业，99.7 wt.%（第3章机理放电介质）；\n   • 无水乙醇：北京世纪科技，99.7 wt.%（冷却对比介质/清洗）；\n   • 酚醛树脂：河南铂润，牌号 BR2130（第5章磁粉芯粘结剂）。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(12.5)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(6)

    # Right Card: 实验设备表
    add_card(s2, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    r_box = s2.shapes.add_textbox(Inches(7.0), Inches(1.65), Inches(5.3), Inches(5.0))
    rtf = r_box.text_frame
    rtf.word_wrap = True
    rtf.margin_left = rtf.margin_top = rtf.margin_right = rtf.margin_bottom = 0

    p = rtf.paragraphs[0]
    p.text = "二、关键制备与测试设备规格（表2）"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = rtf.add_paragraph()
    p.text = "1. 熔炼与制样设备：\n   • 真空电弧熔炼炉：NEW-ADR-05（日本日新技研）\n   • 高频感应熔炼炉：NEW-M04C（日本日新技研）\n   • 快速凝固设备：NEW-A05（日本日新技研，单辊熔体旋淬制带）\n   • 管式热处理炉：TSK 1400（北京西尼特，氩气保护退火）\n2. 微观物相与表面表征设备：\n   • X 射线衍射仪：D/max-2500（日本理学，Cu-Kα，λ=0.15406 nm）\n   • 场发射扫描电镜：JSM 7500（日本电子 JEOL）配 EDS\n   • 俄歇电子能谱仪：PHI-700（ULVAC-PHI，离子溅射测富氧层）\n   • 差示扫描量热仪：DSC 404C（德国耐驰 NETZSCH，测 Tx/Tp）\n3. 磁电性能测试设备：\n   • 振动样品磁强计：VSM7407（美国 Lakeshore，测量饱和磁化强度 Ms）\n   • 直流 B-H 回线测量仪：MATS-2010D（湖南联众，环形样矫顽力 Hc）\n   • 粉末电阻测量仪：GDW-250（北京精电，四探针加压测电阻率）"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(12.5)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(6)

    # ==========================================
    # SLIDE 3: 第三章模型配方与选材依据（Fe85P9C2B2Si2）
    # ==========================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "第三章模型配方设计与选材依据（Fe85P9C2B2Si2原文核验）",
               "基于高饱和磁化强度与非晶形成能力平衡设计，专用于放电电蚀坑破碎与元素渗入机理建模")
    add_footer(s3, "刘车凯博士论文第三章第3.2节、图25、图26、表3、图31（PDF第62–68页，印刷页第44–50页）")

    # Left Panel: 设计逻辑与热学实测
    add_card(s3, Inches(0.8), Inches(1.5), Inches(6.0), Inches(5.3))
    l_box = s3.shapes.add_textbox(Inches(1.0), Inches(1.65), Inches(5.6), Inches(5.0))
    ltf = l_box.text_frame
    ltf.word_wrap = True
    ltf.margin_left = ltf.margin_top = ltf.margin_right = ltf.margin_bottom = 0

    p = ltf.paragraphs[0]
    p.text = "一、组分设计逻辑与非晶形成能力筛选"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = ltf.add_paragraph()
    p.text = "• 选材目标：作为放电破碎和电蚀机理的模型电极，需兼顾高饱和磁化强度与高非晶形成能力（GFA）。高 Fe 含量（>80 at.%）是获取高 Ms 的必要条件，但会降低非晶形成能力。\n• 组元选择：依据 Greer 多元混乱理论与元素混合焓差异，选取 Fe-P-C-B-Si 五元系，Fe 含量设定在 79–87 at.%。\n• 单辊旋淬薄带 XRD 实测筛选（图26）：\n  - 测试成分：Fe94-xPxC2B2Si2 (x=7-15)、Fe94-yByP2C2Si2、Fe94-zCzP2B2Si2；\n  - 当 Fe 达到 87% 时（Fe87P7C2B2Si2、Fe87B7P2C2Si2）以及 Fe85C9P2B2Si2 出现尖锐晶化衍射峰；其余组分为完全非晶态馒头峰。\n• 优选模型配方：Fe85P9C2B2Si2（文中亦写作 Fe85P9B2C2Si2），兼具高铁含量与完全非晶态。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(12)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(5)

    # Right Panel: 性能实测与边界说明
    add_card(s3, Inches(7.1), Inches(1.5), Inches(5.4), Inches(5.3))
    r_box = s3.shapes.add_textbox(Inches(7.3), Inches(1.65), Inches(5.0), Inches(5.0))
    rtf = r_box.text_frame
    rtf.word_wrap = True
    rtf.margin_left = rtf.margin_top = rtf.margin_right = rtf.margin_bottom = 0

    p = rtf.paragraphs[0]
    p.text = "二、Fe85P9C2B2Si2 实测热学与软磁性能"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = rtf.add_paragraph()
    p.text = "1. DSC 热学参数实测（表3，升温速率 20 K/min）：\n   • 居里温度 Tc = 571 K (298°C)\n   • 第一初晶温度 Tx1 = 678 K (405°C)，第一晶化峰 Tp1 = 693 K\n   • 第二初晶温度 Tx2 = 767 K (494°C)，第二晶化峰 Tp2 = 776 K\n2. 淬态薄带软磁性能实测（图31）：\n   • 饱和磁化强度 Ms = 1.64 T（高达 1.64 T，符合高 Fe 预期）\n   • 弛豫退火后矫顽力 Hc = 2.4 A/m（在 Tx - 40 K = 638 K 处退火达到最低矫顽力）。\n3. 关键边界核验（不得混同）：\n   • 【纯机理模型】：Fe85P9C2B2Si2 为实验室电弧熔炼+单辊旋淬电极，仅用于第3章煤油中的电蚀坑与渗碳破碎模型实验；\n   • 【非工业原料】：该配方未用于第4章连续带材系统，亦未用于第5章磁粉芯；工业连续带材制粉选用的是安泰商业 1K101。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(12)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(5)

    # ==========================================
    # SLIDE 4: 第四章连续带材路线（1K101与厚度条件）
    # ==========================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "第四章连续带材制粉路线突破（1K101与25 μm厚度条件）",
               "突破块体电极重熔层剪切回流瓶颈，利用一维厚度全熔化实现材料去除率跃升至93.6%")
    add_footer(s4, "刘车凯博士论文第四章第4.1–4.2节、图51、图53、图63（PDF第89–100页，印刷页第71–82页）")

    # Left text
    add_card(s4, Inches(0.8), Inches(1.5), Inches(7.2), Inches(5.3))
    l_box = s4.shapes.add_textbox(Inches(1.0), Inches(1.65), Inches(6.8), Inches(5.0))
    ltf = l_box.text_frame
    ltf.word_wrap = True
    ltf.margin_left = ltf.margin_top = ltf.margin_right = ltf.margin_bottom = 0

    p = ltf.paragraphs[0]
    p.text = "一、从块状电极转向连续带材的物理必然性"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = ltf.add_paragraph()
    p.text = "• 块体电极致命缺陷（图51）：放电时仅熔池中央熔融物脱落为粉末，边缘熔液受剪切回流重新凝固在凹坑边缘形成环形重熔层，熔融材料去除率仅 7%–25%（实测 23.8%），能耗极高且极易短路搭桥。\n• 带材厚度（25 μm）的几何约束突破：\n  - 单脉冲等离子体通道半径 Rmax ≈ 40–50 μm，远大于带材厚度（标定 25 μm，旋淬厚度 20–30 μm）；\n  - 金属沿带材厚度方向全截面瞬间完全熔化，从物理上消除了重熔层流动的边界支撑，熔滴全部飞溅入液体形成粉末！\n• 实测产率与去除率跃升证据（图63，图54）：\n  - 材料去除率从块体 23.8% 跃升至薄带 93.6%（提高约 3 倍）；\n  - 单位时间产率提高近 4 倍；\n  - 细粉产率（<20 μm）达 63.7 g/(kW·h)，相比旋转电极（16 g/kWh）提高 298.1%，比振动电极（50 g/kWh）提高 27.4%。\n• 原料定位：直接选用安泰成熟工业化 1K101 (Fe78Si9B13) 商业薄带。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(12)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(5)

    # Right Figure: Fig 63
    fig63_path = os.path.join(fig_dir, "fig63_volume_compare_p100_x505.jpeg")
    add_card(s4, Inches(8.3), Inches(1.5), Inches(4.2), Inches(5.3))
    if os.path.exists(fig63_path):
        s4.shapes.add_picture(fig63_path, Inches(8.5), Inches(1.7), width=Inches(3.8))
        f_cap = s4.shapes.add_textbox(Inches(8.5), Inches(4.9), Inches(3.8), Inches(1.7))
        fctf = f_cap.text_frame
        fctf.word_wrap = True
        fctf.margin_left = fctf.margin_top = fctf.margin_right = fctf.margin_bottom = 0
        cp = fctf.paragraphs[0]
        cp.text = "【论文图63 原文截取】\n带状与块状电极熔化/去除/重熔体积对比。\n• 块状去除率：23.8%（76.2%成重熔层）\n• 带材去除率：93.6%（全厚熔化去重熔）"
        cp.font.name = "Microsoft YaHei"
        cp.font.size = Pt(11)
        cp.font.color.rgb = c_slate

    # ==========================================
    # SLIDE 5: 两章路线对照（不得混用电极、介质和参数）
    # ==========================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "两章放电制粉路线严格对照（电极、介质与参数边界）",
               "第三章机理探索与第四章连续制粉路线不可混同，两章实验条件与物理效应截然不同")
    add_footer(s5, "刘车凯博士论文第三章（PDF第59–85页）与第四章（PDF第86–117页）全要素对照梳理")

    # Table comparing Chapter 3 and Chapter 4
    rows = 9
    cols = 4
    table_shape = s5.shapes.add_table(rows, cols, Inches(0.8), Inches(1.5), Inches(11.733), Inches(5.2))
    table = table_shape.table
    table.columns[0].width = Inches(1.8)
    table.columns[1].width = Inches(3.2)
    table.columns[2].width = Inches(3.4)
    table.columns[3].width = Inches(3.333)

    headers = ["对比维度", "第三章：机理探索路线", "第四章：连续带材高效路线", "事实边界与混用危害"]
    data = [
        ["研究目的", "揭示放电电蚀坑形貌与元素渗入模型", "解决块体低效高耗，实现微细粉连续制造", "目的不同，不可将机理参数当工艺规范"],
        ["试验材料", "自制模型合金 Fe85P9C2B2Si2", "安泰科技商业 1K101 (Fe78Si9B13)", "成分与供应链完全不同，严禁混称国标"],
        ["电极形态", "块体 / 棒状 / 预制电极（存在重熔层）", "连续供应薄带（厚度 25 μm，一维全熔化）", "厚度条件是决定去除率跃升的关键物理边界"],
        ["对电极配置", "同种模型合金间隙放电", "伺服旋转石墨电极（熔点 >3500°C 气化）", "石墨旋转避免电极焊合短路，不可省略"],
        ["工作介质", "无水煤油（碳氢化合物烃类介质）", "去离子水（环保高纯水介质）", "煤油渗碳析出碳化物；水解原位渗氧钝化"],
        ["脉冲参数", "U=20 V, t=40 μs, I=40–115 A (E≈32–92 mJ)", "直流脉冲 300 W, 单脉冲 E=1.08–2.52 mJ", "能量差一个数量级！不可套用 20V 电压"],
        ["表面效应", "严重渗碳（富 C 层厚 0.4–2.2 μm, Ms 下降）", "原位富氧（纳米绝缘层 ~60 nm, 电阻升7000倍）", "介质决定粉体表面电阻与磁粉芯包覆难度"],
        ["后续接续", "仅进行机理分析，未压制磁粉芯", "第5章磁粉芯制备与性能评测的唯一粉末源", "本课题工程接续起点必须是第四章路线"]
    ]

    for c_idx, h in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = c_navy
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Microsoft YaHei"
        p.font.size = Pt(12)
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
            p.font.size = Pt(10.5)
            if c_idx == 0:
                p.font.bold = True
                p.font.color.rgb = c_navy
            elif c_idx == 3:
                p.font.color.rgb = c_accent_red
            else:
                p.font.color.rgb = c_text_dark

    # ==========================================
    # SLIDE 6: 连续带材放电制粉装置与工艺流程示意（准确引用论文图）
    # ==========================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "连续带材脉冲放电制粉装置与流程架构（图52与流程图溯源）",
               "旋转石墨阴极、带材连续送进阳极与水介质循环收集一体化装置架构")
    add_footer(s6, "刘车凯博士论文第四章第4.2节、图52（PDF第90页，印刷页第72页）；资料根目录《Fe基非晶合金条带制粉及性能检测.png》")

    # Left: Fig 52
    fig52_path = os.path.join(fig_dir, "fig52_apparatus_p90_x458.jpeg")
    add_card(s6, Inches(0.8), Inches(1.5), Inches(5.0), Inches(5.3))
    if os.path.exists(fig52_path):
        s6.shapes.add_picture(fig52_path, Inches(1.0), Inches(1.65), width=Inches(4.6))
        f_cap = s6.shapes.add_textbox(Inches(1.0), Inches(5.55), Inches(4.6), Inches(1.1))
        fctf = f_cap.text_frame
        fctf.word_wrap = True
        fctf.margin_left = fctf.margin_top = fctf.margin_right = fctf.margin_bottom = 0
        cp = fctf.paragraphs[0]
        cp.text = "【论文图52 装置示意图】\n连续 Fe 基非晶合金带材为脉冲放电电极制粉装置：\n① 旋转石墨阴极 ② 连续带材阳极 ③ 去离子水 ④ 底部永磁铁"
        cp.font.name = "Microsoft YaHei"
        cp.font.size = Pt(11)
        cp.font.color.rgb = c_slate

    # Right: System Breakdown & Flowchart
    add_card(s6, Inches(6.1), Inches(1.5), Inches(6.4), Inches(5.3))
    r_box = s6.shapes.add_textbox(Inches(6.3), Inches(1.65), Inches(6.0), Inches(5.0))
    rtf = r_box.text_frame
    rtf.word_wrap = True
    rtf.margin_left = rtf.margin_top = rtf.margin_right = rtf.margin_bottom = 0

    p = rtf.paragraphs[0]
    p.text = "一、四大核心功能模块设计原理（论文原文）"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = rtf.add_paragraph()
    p.text = "1. 恒速带材送进机构（正极 / 阳极）：\n   • 进给机构以受控恒速将连续薄带（厚度 25 μm）送入放电区，保证放电消耗后间隙持续动态恒定。\n2. 伺服旋转石墨电极（负极 / 阴极）：\n   • 石墨耐温超过 3500°C，高温直接升华为气态，彻底防止电极与熔化金属粘连短路；旋转切断间隙维持放电稳定。\n3. 去离子水浸没循环槽（工作介质）：\n   • 去离子水提供击穿通道、激冷介质与氧源；避免煤油有毒挥发与渗碳缺陷，实现原位纳米富氧绝缘。\n4. 容器底部永磁铁阵列（粉末收集）：\n   • 底部强磁铁阵列在微粒形成瞬间快速磁吸沉淀，杜绝微细粉在间隙内二次重熔与团聚。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(11.5)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(4)

    p2 = rtf.add_paragraph()
    p2.text = "二、全流程工艺衔接（对照根目录工艺流程图）"
    p2.font.name = "Microsoft YaHei"
    p2.font.size = Pt(14)
    p2.font.bold = True
    p2.font.color.rgb = c_navy
    p2.space_before = Pt(8)

    p2 = rtf.add_paragraph()
    p2.text = "• 原料输入：安泰 1K101 商业带材（25 μm）检验合格；\n• 放电制粉：连续送带 + 旋转石墨 + 去离子水脉冲放电（300 W）；\n• 收集干燥：永磁体沉降吸附 $\\rightarrow$ 无水乙醇清洗脱水 $\\rightarrow$ 真空低温烘干；\n• 筛分包覆：分级过筛（SS/MS/LS） $\\rightarrow$ 1.5 wt% 酚醛树脂均匀包覆；\n• 压制成型：800 MPa 冷压模压 $\\rightarrow$ 433 K 固化 1 h $\\rightarrow$ 670 K 氩气退火 1 h；\n• 性能评估：环形磁粉芯测试有效磁导率 μe、磁芯损耗 Pcv、直流偏置。"
    p2.font.name = "Microsoft YaHei"
    p2.font.size = Pt(11.5)
    p2.font.color.rgb = c_text_dark
    p2.space_before = Pt(4)

    # ==========================================
    # SLIDE 7: 工艺变量与粒径证据（实际单脉冲能量）
    # ==========================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "工艺变量与粉末粒径定量定标证据（单脉冲能量准则）",
               "单脉冲能量 E 决定放电通道能量密度与熔融微滴尺度，不能仅凭名义电压调控粒径")
    add_footer(s7, "刘车凯博士论文第四章第4.4.1节、第4.4.3节、式(4.8)、图65、图67、图79（PDF第100–111页，印刷页第82–93页）")

    # Left: Fig 67
    fig67_path = os.path.join(fig_dir, "fig67_dmax_energy_p103_x520.jpeg")
    add_card(s7, Inches(0.8), Inches(1.5), Inches(4.8), Inches(5.3))
    if os.path.exists(fig67_path):
        s7.shapes.add_picture(fig67_path, Inches(1.0), Inches(1.65), width=Inches(4.4))
        f_cap = s7.shapes.add_textbox(Inches(1.0), Inches(4.7), Inches(4.4), Inches(1.9))
        fctf = f_cap.text_frame
        fctf.word_wrap = True
        fctf.margin_left = fctf.margin_top = fctf.margin_right = fctf.margin_bottom = 0
        cp = fctf.paragraphs[0]
        cp.text = "【论文图67 最大粒径随单脉冲能量变化曲线】\n幂函数精准拟合（相关系数 R² = 0.997）：\n    Dmax = 1297.14 · E^0.72\n证实调整单脉冲放电能量可定量定标粉末最大尺寸。"
        cp.font.name = "Microsoft YaHei"
        cp.font.size = Pt(11)
        cp.font.color.rgb = c_slate

    # Right: Quantitative Table & Physical Analysis
    add_card(s7, Inches(5.9), Inches(1.5), Inches(6.6), Inches(5.3))
    r_box = s7.shapes.add_textbox(Inches(6.1), Inches(1.65), Inches(6.2), Inches(5.0))
    rtf = r_box.text_frame
    rtf.word_wrap = True
    rtf.margin_left = rtf.margin_top = rtf.margin_right = rtf.margin_bottom = 0

    p = rtf.paragraphs[0]
    p.text = "一、单脉冲能量调控粒度实测证据（图65，图67）"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = rtf.add_paragraph()
    p.text = "• 物理本质：能量受放电电流、维持电压与脉宽共同积分 E = ∫u·i dt 决定。放电能量增加导致通道能量密度升高、局部瞬时温度更高，脱落熔滴变大，粒径右移。\n• 四组单脉冲能量实测数据（去离子水，25 μm 薄带，300 W 电源）：\n  ① E = 1.08 × 10⁻³ J (1.08 mJ)：D50 = 3.9 μm，Dmax = 12.5 μm，Ms = 167 emu/g\n  ② E = 1.56 × 10⁻³ J (1.56 mJ)：D50 = 4.5 μm，Dmax = 14.3 μm，Ms = 169 emu/g\n  ③ E = 1.98 × 10⁻³ J (1.98 mJ)：D50 = 5.0 μm，Dmax = 15.8 μm，Ms = 169 emu/g\n  ④ E = 2.52 × 10⁻³ J (2.52 mJ)：D50 = 5.9 μm，Dmax = 17.7 μm，Ms = 170 emu/g"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(11.5)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(4)

    p2 = rtf.add_paragraph()
    p2.text = "二、球形度与水介质激冷非晶临界尺寸（图66，图79）"
    p2.font.name = "Microsoft YaHei"
    p2.font.size = Pt(14)
    p2.font.bold = True
    p2.font.color.rgb = c_navy
    p2.space_before = Pt(8)

    p2 = rtf.add_paragraph()
    p2.text = "• 超高球形度定量：按 4πS/L² 图像统计，各能量粉末球形度均 > 95%（图66），表面光滑无卫星粉，保证压制时绝缘层受压均匀、不被刺破。\n• 冷却速率拟合（图79）：去离子水中熔滴冷速方程为 Vcool = 2.26×10⁸·d⁻² + 5.02×10³·d⁻¹·⁵。以非晶形成临界冷速 10⁶ K/s 为界，去离子水中形成完全非晶粉末的粒径上限为 15.4 μm（煤油为 28.7 μm，乙醇为 21.5 μm）。"
    p2.font.name = "Microsoft YaHei"
    p2.font.size = Pt(11.5)
    p2.font.color.rgb = c_text_dark
    p2.space_before = Pt(4)

    # ==========================================
    # SLIDE 8: 结构、表面状态及磁性能证据（样品状态精确追溯）
    # ==========================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "结构相态、表面纳米绝缘层与粉末磁电性能证据",
               "原位微区表征揭示 60 nm 富氧绝缘层形成机制，证实粉末电阻率高达商业粉末 7000 倍")
    add_footer(s8, "刘车凯博士论文第四章第4.4.2节、图64、图71、图72、图73、图74（PDF第105–108页，印刷页第87–90页）")

    # Left: Fig 71 & Fig 73
    fig71_path = os.path.join(fig_dir, "fig71_aes_depth_p107_x545.jpeg")
    fig73_path = os.path.join(fig_dir, "fig73_resistivity_pressure_p108_x550.jpeg")
    add_card(s8, Inches(0.8), Inches(1.5), Inches(5.0), Inches(5.3))
    if os.path.exists(fig71_path) and os.path.exists(fig73_path):
        s8.shapes.add_picture(fig71_path, Inches(1.0), Inches(1.65), width=Inches(2.2))
        s8.shapes.add_picture(fig73_path, Inches(3.3), Inches(1.65), width=Inches(2.3))
        f_cap = s8.shapes.add_textbox(Inches(1.0), Inches(4.3), Inches(4.6), Inches(2.3))
        fctf = f_cap.text_frame
        fctf.word_wrap = True
        fctf.margin_left = fctf.margin_top = fctf.margin_right = fctf.margin_bottom = 0
        cp = fctf.paragraphs[0]
        cp.text = "【论文图71 与图73 实测数据截取】\n• 左图（图71）：AES 俄歇能谱深度剖面测定，氧元素在粉末表层富集，富氧绝缘层实测厚度约 60 nm。\n• 右图（图73）：加压粉末电阻率实测曲线。在 30 MPa 下本文 FeSiB-S 为 2132.8 Ω·cm，商业水雾化 FeSiB-C 仅 0.3 Ω·cm。"
        cp.font.name = "Microsoft YaHei"
        cp.font.size = Pt(11)
        cp.font.color.rgb = c_slate

    # Right: Four Key Evidence Points
    add_card(s8, Inches(6.1), Inches(1.5), Inches(6.4), Inches(5.3))
    r_box = s8.shapes.add_textbox(Inches(6.3), Inches(1.65), Inches(6.0), Inches(5.0))
    rtf = r_box.text_frame
    rtf.word_wrap = True
    rtf.margin_left = rtf.margin_top = rtf.margin_right = rtf.margin_bottom = 0

    p = rtf.paragraphs[0]
    p.text = "一、四大核心物性证据实测定位（样品状态）"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = rtf.add_paragraph()
    p.text = "1. 非晶相态确认（图64，图72）：\n   • XRD 衍射谱（图64）：四种放电能量下制备的 FeSiB 粉末均呈平滑宽化漫衍射峰，无结晶尖峰；\n   • HRTEM 与 SAED（图72）：单个粉末颗粒截面原子呈长程无序，选区电子衍射为典型非晶晕环，确认基体为单一非晶相。\n2. 原位富氧绝缘纳米层（图70，图71）：\n   • 形成机理：等离子体瞬态高温（4000–8000 K）使飞溅液滴界面的 H2O 热分解，氧元素迅速渗入熔滴表层；\n   • 深度剖面（图71）：离子束溅射速率 20.5 nm/min，测得纳米富氧层厚度约 60 nm。\n3. 粉末加压电阻率达商业粉末 7000 倍（图73，图74）：\n   • 30 MPa 下，带材放电粉末 FeSiB-S 电阻率为 2132.8 Ω·cm；\n   • 商业水雾化粉末 FeSiB-C 仅 0.3 Ω·cm，放电粉电阻率提升近 7000 倍！\n   • 同法制备的 FeSiBCuNb-S 为 1940.6 Ω·cm，晶态 FeSi-S 为 875.5 Ω·cm。\n4. 饱和磁化强度保持率高：\n   • 粉末 Ms 实测 167–170 emu/g，与安泰 1K101 原始薄带基本一致，证明纳米富氧层未造成磁性相的重度氧化稀释。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(11.5)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(4)

    # ==========================================
    # SLIDE 9: 粉末与磁粉芯实测结果分离（明晰测试条件与归属）
    # ==========================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "粉末本征与磁粉芯实测结果分离（条件明晰与借鉴边界）",
               "严禁将复合磁粉芯（含粘结剂与去应力退火）测试值混同为纯非晶粉末的本征参数")
    add_footer(s9, "刘车凯博士论文第五章第5.2–5.6节、表7、表8、图90、图91、图93、图95、图110（PDF第118–139页）")

    # Table comparing powder vs core
    rows = 7
    cols = 4
    table_shape = s9.shapes.add_table(rows, cols, Inches(0.8), Inches(1.5), Inches(11.733), Inches(4.0))
    table = table_shape.table
    table.columns[0].width = Inches(2.0)
    table.columns[1].width = Inches(3.0)
    table.columns[2].width = Inches(3.4)
    table.columns[3].width = Inches(3.333)

    h9 = ["特性维度", "纯粉末态实测（第4章）", "复合磁粉芯实测（第5章，FeSiB-SS）", "关键工艺条件与借鉴影响"]
    d9 = [
        ["物理形态与制样", "自由球形松散粉体（D50=3.9–5.9 μm）", "环形复合压制件（800 MPa 冷压）", "添加 1.5 wt% 酚醛树脂 (BR2130)，433 K 固化"],
        ["热处理状态", "水介质激冷原态（无退火）", "氩气保护 670 K (397°C) 退火 1 h 随炉冷", "670 K 为最优退火点（高于应力释放，低于793K晶化）"],
        ["有效磁导率 μe", "不适用（本征材料特性，受磁阻影响）", "小粒径 SS (6.5 μm) 实测 μe = 28.2", "微细粉气隙多，μe (28.2) 略低于大粒径 LS (30.8)"],
        ["高频稳定性 (110MHz)", "视单颗粒微观涡流共振", "110 MHz 下导磁率保持率高达 92.8%", "小颗粒推迟自然共振频率，抑制颗粒内微涡流"],
        ["总损耗 Pcv (50mT,100k)", "不适用（无交流闭环磁化损耗）", "实测仅 59.6 mW/cm³ (涡流 Pe=22.6)", "相比大粒径 LS (261.3 mW/cm³) 降低 77.2%"],
        ["直流偏置 (100 Oe)", "不适用", "导磁率保持率高达 91.1%", "微细粉高分散微气隙产生强退磁场，抗饱和优异"]
    ]

    for c_idx, h in enumerate(h9):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = c_navy
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Microsoft YaHei"
        p.font.size = Pt(11.5)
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
            p.font.size = Pt(10)
            if c_idx == 0:
                p.font.bold = True
                p.font.color.rgb = c_navy
            else:
                p.font.color.rgb = c_text_dark

    # Bottom Takeaway Card
    add_card(s9, Inches(0.8), Inches(5.65), Inches(11.733), Inches(1.3))
    b_box = s9.shapes.add_textbox(Inches(1.0), Inches(5.75), Inches(11.333), Inches(1.1))
    btf = b_box.text_frame
    btf.word_wrap = True
    btf.margin_left = btf.margin_top = btf.margin_right = btf.margin_bottom = 0

    p = btf.paragraphs[0]
    p.text = "【论文实测改性借鉴：FeSi 混合复合策略与文献横向对比（表7、表8）】"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = c_accent_blue

    p = btf.add_paragraph()
    p.text = "• 掺杂改性实测（表7）：在小粒径 FeSiB 粉中复合添加 20%–80% 晶态 FeSi 粉，磁粉芯 Ms 从 170 升至 201 emu/g，100 Oe 直流偏置保持率提升至 96.4%，损耗从 59.6 增至 117.2 mW/cm³，提供可定制性能权衡空间。\n• 文献对比（表8）：相比传统水雾化/带材破碎结合磷酸钝化粉芯（Pcv 普遍在 200–500 mW/cm³），带材放电粉具有显著的超低损耗优势。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(11)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(3)

    # ==========================================
    # SLIDE 10: 本课题可沿用什么、必须重新验证什么
    # ==========================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "本课题成果接续与独立再验证边界（学术规范底线）",
               "承接成熟机理与路线设计，立足本课题自研装备独立重测，严禁侵权或伪称本人成果")
    add_footer(s10, "本汇报严格基于刘车凯博士论文（北航，2024）实测数据；本课题处于方案承接与装备自研阶段，尚未产出独立实验数据")

    # Left: 可沿用内容
    add_card(s10, Inches(0.8), Inches(1.5), Inches(5.7), Inches(4.0))
    l_box = s10.shapes.add_textbox(Inches(1.0), Inches(1.65), Inches(5.3), Inches(3.7))
    ltf = l_box.text_frame
    ltf.word_wrap = True
    ltf.margin_left = ltf.margin_top = ltf.margin_right = ltf.margin_bottom = 0

    p = ltf.paragraphs[0]
    p.text = "一、本课题可直接沿用的核心成果（理论与路线基石）"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(13.5)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = ltf.add_paragraph()
    p.text = "1. 薄带电极全厚度熔化去重熔层原理：\n   • 确认选用 ~25 μm 薄带作为放电阳极，消除重熔层剪切回流，确保材料去除率维持在 90% 以上高位。\n2. 旋转石墨阴极 + 去离子水工艺组合：\n   • 沿用旋转石墨对电极方案（防熔焊粘连）与去离子水放电介质（安全、廉价、原位富氧绝缘）。\n3. 粒径与单脉冲能量定标准则：\n   • 沿用 Dmax = 1297.14 · E^0.72 的能量调控模型，以单脉冲能量 E 为核心设计自研脉冲电源参数。\n4. 原位纳米氧化绝缘层设计思想：\n   • 利用水热反应原位生成 ~60 nm 高阻富氧层，简化湿法化学钝化流程。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(11)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(4)

    # Right: 必须重测内容
    add_card(s10, Inches(6.8), Inches(1.5), Inches(5.7), Inches(4.0))
    r_box = s10.shapes.add_textbox(Inches(7.0), Inches(1.65), Inches(5.3), Inches(3.7))
    rtf = r_box.text_frame
    rtf.word_wrap = True
    rtf.margin_left = rtf.margin_top = rtf.margin_right = rtf.margin_bottom = 0

    p = rtf.paragraphs[0]
    p.text = "二、本课题必须独立重新实测验证的内容（工程再现）"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(13.5)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = rtf.add_paragraph()
    p.text = "1. 连续送料机构张力与间隙动态稳定性：\n   • 自研送料滚轮机械抖动、薄带跑偏张力控制及与放电间隙自适应调整，必须在本课题新台架上重新调试。\n2. 移动带材电极集电刷动态接触阻抗：\n   • 薄带高速移动下的滑动集电接触发热、电火花烧蚀与压紧导电机构设计需实测验证。\n3. 循环去离子水电导率劣化与净化过滤：\n   • 连续放电产生微细溶质使水质电导率上升，击穿电压发生漂移，必须测试水质净化循环周期。\n4. 微细粉末脱水防锈与低温干燥窗口：\n   • 超细粉比表面积极大，脱水干燥过程易发生二次严重生锈，必须重新摸索防锈洗涤脱水规范。\n5. 自研脉冲电源回路参数与实测波形定标：\n   • 本课题自研电源的放电上升沿、分布电感与能量标定。"
    p.font.name = "Microsoft YaHei"
    p.font.size = Pt(11)
    p.font.color.rgb = c_text_dark
    p.space_before = Pt(4)

    # Bottom Academic Integrity Box
    add_card(s10, Inches(0.8), Inches(5.65), Inches(11.733), Inches(1.3), fill_color=RGBColor(254, 242, 242), border_color=RGBColor(254, 202, 202))
    a_box = s10.shapes.add_textbox(Inches(1.0), Inches(5.75), Inches(11.333), Inches(1.1))
    atf = a_box.text_frame
    atf.word_wrap = True
    atf.margin_left = atf.margin_top = atf.margin_right = atf.margin_bottom = 0

    ap = atf.paragraphs[0]
    ap.text = "【学术诚信与成果归属严正声明】"
    ap.font.name = "Microsoft YaHei"
    ap.font.size = Pt(12)
    ap.font.bold = True
    ap.font.color.rgb = c_accent_red

    ap2 = atf.add_paragraph()
    ap2.text = "• 归属声明：本汇报呈现的所有实验配方、放电参数、XRD/SEM/AES 显微数据及磁粉芯综合性能，全部属于北京航空航天大学刘车凯博士学位论文（2024）的实测研究成果，已按章节与图表号严格注明出处。\n• 课题界限：本课题目前处于文献梳理、技术路线承接与自研连续放电台架方案设计阶段，尚未产出独立实验数据；在后续研究与成果汇报中，坚决绝不将博士论文成果包装或冒称为本人的实验结果。"
    ap2.font.name = "Microsoft YaHei"
    ap2.font.size = Pt(11)
    ap2.font.color.rgb = c_text_dark
    ap2.space_before = Pt(3)

    # Save presentation
    out_pptx = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\output\周一汇报_反重力派单\04_博士论文材料选择与制粉路线\MON-PPT-04_博士论文材料选择与制粉路线.pptx"
    prs.save(out_pptx)
    print(f"Presentation saved successfully to: {out_pptx}")

if __name__ == "__main__":
    build_presentation()
