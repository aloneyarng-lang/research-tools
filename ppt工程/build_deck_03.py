import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

sys.stdout.reconfigure(encoding='utf-8')

# -------------------------------------------------------------
# Color Palette & Font Setup
# -------------------------------------------------------------
COLOR_HEADING_BLUE = RGBColor(3, 82, 164)      # #0352A4
COLOR_NAV_BLUE     = RGBColor(19, 82, 149)     # #135295
COLOR_COVER_BLUE   = RGBColor(20, 83, 150)     # #145396
COLOR_DARK_TEXT    = RGBColor(30, 41, 59)      # #1E293B
COLOR_MUTED_TEXT   = RGBColor(100, 116, 139)   # #64748B
COLOR_LIGHT_BG     = RGBColor(248, 250, 252)   # #F8FAFC
COLOR_BORDER       = RGBColor(203, 213, 225)   # #CBD5E1
COLOR_BORDER_BLUE  = RGBColor(147, 197, 253)   # #93C5FD
COLOR_ALERT_RED    = RGBColor(192, 0, 0)       # #C00000
COLOR_ALERT_BG     = RGBColor(254, 242, 242)   # #FEF2F2
COLOR_ALERT_BORDER = RGBColor(252, 165, 165)   # #FCA5A5
COLOR_WHITE        = RGBColor(255, 255, 255)   # #FFFFFF

FONT_ZH = "Microsoft YaHei"
FONT_EN = "Arial"

# Asset Paths
ASSET_LOGO = "output/ppt-default-style/assets/buaa_logo.png"
FIG_02_SC   = "input/fe-soft-magnetic-composition-research/01-codex-research/figures/02-saturation-coercivity.png"
FIG_06_PCT  = "input/fe-soft-magnetic-composition-research/01-codex-research/figures/06-pulse-treatment.png"
FIG_04_MU   = "input/fe-soft-magnetic-composition-research/01-codex-research/figures/04-permeability.png"
FIG_05_LOSS = "input/fe-soft-magnetic-composition-research/01-codex-research/figures/05-loss-common-conditions.png"

# Output Paths
OUT_DIR = "output/周一汇报_反重力派单/03_各牌号定量性能与数据可比性"
OUT_PPTX = os.path.join(OUT_DIR, "MON-PPT-03_各牌号定量性能与数据可比性.pptx")
os.makedirs(OUT_DIR, exist_ok=True)

prs = Presentation()
prs.slide_width = Inches(13.333333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

def add_header(slide, title, category="周一汇报 · 专题三：各牌号定量性能与数据可比性", takeaway=None):
    # Top Category Kicker
    cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.32), Inches(9.5), Inches(0.3))
    tf_cat = cat_box.text_frame
    tf_cat.word_wrap = True
    tf_cat.margin_left = tf_cat.margin_top = tf_cat.margin_right = tf_cat.margin_bottom = 0
    p_cat = tf_cat.paragraphs[0]
    p_cat.text = category
    p_cat.font.name = FONT_ZH
    p_cat.font.size = Pt(13)
    p_cat.font.bold = True
    p_cat.font.color.rgb = COLOR_NAV_BLUE

    # Main Title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.60), Inches(9.8), Inches(0.55))
    tf = title_box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = FONT_ZH
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = COLOR_HEADING_BLUE

    # BUAA Logo
    if os.path.exists(ASSET_LOGO):
        slide.shapes.add_picture(ASSET_LOGO, Inches(10.75), Inches(0.35), Inches(1.95), Inches(0.44))

    # Optional Takeaway bar
    if takeaway:
        tk_shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.20), Inches(11.73), Inches(0.36))
        tk_shape.fill.solid()
        tk_shape.fill.fore_color.rgb = RGBColor(241, 245, 249)
        tk_shape.line.color.rgb = COLOR_BORDER_BLUE
        tk_shape.line.width = Pt(0.75)
        tf_tk = tk_shape.text_frame
        tf_tk.word_wrap = True
        tf_tk.margin_left = Inches(0.15)
        tf_tk.margin_right = Inches(0.15)
        tf_tk.margin_top = Inches(0.04)
        tf_tk.margin_bottom = Inches(0.04)
        p_tk = tf_tk.paragraphs[0]
        p_tk.text = "【核心原则】 " + takeaway
        p_tk.font.name = FONT_ZH
        p_tk.font.size = Pt(13)
        p_tk.font.bold = True
        p_tk.font.color.rgb = COLOR_NAV_BLUE

def add_card(slide, left, top, width, height, bg_color=COLOR_LIGHT_BG, border_color=COLOR_BORDER, shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    card = slide.shapes.add_shape(shape, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = bg_color
    if border_color:
        card.line.color.rgb = border_color
        card.line.width = Pt(1.0)
    else:
        card.line.fill.background()
    return card

# ==============================================================================
# Slide 1: 封面
# ==============================================================================
slide1 = prs.slides.add_slide(blank_layout)

top_bar = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.7), Inches(11.73), Inches(0.08))
top_bar.fill.solid()
top_bar.fill.fore_color.rgb = COLOR_HEADING_BLUE
top_bar.line.fill.background()

if os.path.exists(ASSET_LOGO):
    slide1.shapes.add_picture(ASSET_LOGO, Inches(10.5), Inches(1.0), Inches(2.2), Inches(0.5))

cat_box1 = slide1.shapes.add_textbox(Inches(0.8), Inches(1.15), Inches(9.0), Inches(0.4))
tf_cat1 = cat_box1.text_frame
p_c1 = tf_cat1.paragraphs[0]
p_c1.text = "北京航空航天大学 · 材料科学与工程学院 · 专题汇报"
p_c1.font.name = FONT_ZH
p_c1.font.size = Pt(16)
p_c1.font.bold = True
p_c1.font.color.rgb = COLOR_NAV_BLUE

hero_box = slide1.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.73), Inches(2.2))
tf_hero = hero_box.text_frame
tf_hero.word_wrap = True

p_h1 = tf_hero.paragraphs[0]
p_h1.text = "牌号代表样品的条件化磁性能比较"
p_h1.font.name = FONT_ZH
p_h1.font.size = Pt(36)
p_h1.font.bold = True
p_h1.font.color.rgb = COLOR_HEADING_BLUE
p_h1.space_after = Pt(12)

p_h2 = tf_hero.add_paragraph()
p_h2.text = "铁基非晶与纳米晶软磁合金的定量数据可比性、相态差异与选材边界"
p_h2.font.name = FONT_ZH
p_h2.font.size = Pt(22)
p_h2.font.bold = True
p_h2.font.color.rgb = COLOR_DARK_TEXT
p_h2.space_after = Pt(8)

p_h3 = tf_hero.add_paragraph()
p_h3.text = "核心角度：用同图比较解释材料实际物理差别 · 拒绝脱离工况的无条件排行榜"
p_h3.font.name = FONT_ZH
p_h3.font.size = Pt(16)
p_h3.font.color.rgb = COLOR_ALERT_RED
p_h3.font.bold = True

card_y = Inches(4.3)
card_w = Inches(3.75)
card_h = Inches(2.4)

# Agenda 1
add_card(slide1, Inches(0.8), card_y, card_w, card_h)
tb_c1 = slide1.shapes.add_textbox(Inches(0.95), card_y + Inches(0.15), card_w - Inches(0.3), card_h - Inches(0.3))
tf1 = tb_c1.text_frame
tf1.word_wrap = True
p1_t = tf1.paragraphs[0]
p1_t.text = "一、基准与定义严谨性"
p1_t.font.name = FONT_ZH
p1_t.font.size = Pt(19)
p1_t.font.bold = True
p1_t.font.color.rgb = COLOR_HEADING_BLUE
p1_t.space_after = Pt(8)

p1_b = tf1.add_paragraph()
p1_b.text = "• 14牌号覆盖与三级证据（直接/相容/相关）\n• Bs、Js 与 Ms 物理原名与单位严禁混改\n• 矫顽力 Hc 跨越三量级采用对数坐标"
p1_b.font.name = FONT_ZH
p1_b.font.size = Pt(15.5)
p1_b.font.color.rgb = COLOR_DARK_TEXT

# Agenda 2
add_card(slide1, Inches(4.8), card_y, card_w, card_h)
tb_c2 = slide1.shapes.add_textbox(Inches(4.95), card_y + Inches(0.15), card_w - Inches(0.3), card_h - Inches(0.3))
tf2 = tb_c2.text_frame
tf2.word_wrap = True
p2_t = tf2.paragraphs[0]
p2_t.text = "二、同图定量对比子集"
p2_t.font.name = FONT_ZH
p2_t.font.size = Pt(19)
p2_t.font.bold = True
p2_t.font.color.rgb = COLOR_HEADING_BLUE
p2_t.space_after = Pt(8)

p2_b = tf2.add_paragraph()
p2_b.text = "• 饱和量 vs Hc 全景共同坐标与权衡特征\n• 非晶前驱淬态 vs 纳米晶退火态（不拼最优值）\n• 磁导率（μi/μe/μmax）与损耗（同f同Bm）"
p2_b.font.name = FONT_ZH
p2_b.font.size = Pt(15.5)
p2_b.font.color.rgb = COLOR_DARK_TEXT

# Agenda 3
add_card(slide1, Inches(8.8), card_y, card_w, card_h)
tb_c3 = slide1.shapes.add_textbox(Inches(8.95), card_y + Inches(0.15), card_w - Inches(0.3), card_h - Inches(0.3))
tf3 = tb_c3.text_frame
tf3.word_wrap = True
p3_t = tf3.paragraphs[0]
p3_t.text = "三、选材逻辑与证据缺口"
p3_t.font.name = FONT_ZH
p3_t.font.size = Pt(19)
p3_t.font.bold = True
p3_t.font.color.rgb = COLOR_HEADING_BLUE
p3_t.space_after = Pt(8)

p3_b = tf3.add_paragraph()
p3_b.text = "• 拒绝伪综合评分：面向工程工况正交选型\n• 本课题放电制粉母合金（1K101）选材依据\n• 4大数据缺口声明、核验定位与下一步行动"
p3_b.font.name = FONT_ZH
p3_b.font.size = Pt(15.5)
p3_b.font.color.rgb = COLOR_DARK_TEXT


# ==============================================================================
# Slide 2: 样品与来源：14牌号覆盖、直接/相容/相关对应等级
# ==============================================================================
slide2 = prs.slides.add_slide(blank_layout)
add_header(slide2, "样品与来源：14牌号覆盖与三级证据对应体系", 
           takeaway="GB/T 15019—2017合金分类牌号与文献配方存在三级对应；严禁无直接对应证据冒充国标牌号。")

col_w = Inches(3.75)
col_h = Inches(4.08)
col_y = Inches(1.68)

# Tier 1
add_card(slide2, Inches(0.8), col_y, col_w, col_h, border_color=COLOR_HEADING_BLUE)
tb_t1 = slide2.shapes.add_textbox(Inches(0.95), col_y + Inches(0.12), col_w - Inches(0.3), col_h - Inches(0.24))
tf_t1 = tb_t1.text_frame
tf_t1.word_wrap = True
p = tf_t1.paragraphs[0]
p.text = "Level 1: 直接 / 明确对应"
p.font.name = FONT_ZH
p.font.size = Pt(19)
p.font.bold = True
p.font.color.rgb = COLOR_HEADING_BLUE
p.space_after = Pt(4)

p = tf_t1.add_paragraph()
p.text = "【准则】原文明示国标牌号与实际配方。\n\n" \
         "• 1K101 (Fe-Si-B):\n" \
         "  刘车凯博士论文 [D1] (p35/p53) 明确采购安泰 1K101 薄带，实测成分 Fe78Si9B13。\n\n" \
         "• 1K107 (Fe-Si-B-Cu-Nb):\n" \
         "  [D1] (p35/p53) 明确采购 1K107 前驱薄带，成分 Fe73.5Si13.5B9Cu1Nb3。\n\n" \
         "【结论】本课题放电制粉母物料来源最可靠。"
p.font.name = FONT_ZH
p.font.size = Pt(13.2)
p.font.color.rgb = COLOR_DARK_TEXT

# Tier 2
add_card(slide2, Inches(4.8), col_y, col_w, col_h, border_color=COLOR_BORDER_BLUE)
tb_t2 = slide2.shapes.add_textbox(Inches(4.95), col_y + Inches(0.12), col_w - Inches(0.3), col_h - Inches(0.24))
tf_t2 = tb_t2.text_frame
tf_t2.word_wrap = True
p = tf_t2.paragraphs[0]
p.text = "Level 2: 相容 / 成分对应"
p.font.name = FONT_ZH
p.font.size = Pt(19)
p.font.bold = True
p.font.color.rgb = COLOR_NAV_BLUE
p.space_after = Pt(4)

p = tf_t2.add_paragraph()
p.text = "【准则】配方与形态落入窗口，文献未声明牌号。\n\n" \
         "• 1K102-D: 2605SC (Fe81B13.5Si3.5C2 [P3] 表9)\n" \
         "• 1K109-D: NANOMET Fe83.3Si4B8P4Cu0.7 [R4]\n" \
         "• 1K110-D: Fe86Zr3.5Nb3.5B6Cu1 [R2] 表5\n" \
         "• 1K112-D: Fe88Zr7B4Cu1 / Fe90Zr7B3 [R2, P7]\n" \
         "• 1K113-K: 块体 Fe75.95B12.25Si9.8Nb2 [P2]\n\n" \
         "【结论】具备成分代表性，不代表牌号认证保证。"
p.font.name = FONT_ZH
p.font.size = Pt(13.2)
p.font.color.rgb = COLOR_DARK_TEXT

# Tier 3
add_card(slide2, Inches(8.8), col_y, col_w, col_h, border_color=COLOR_BORDER)
tb_t3 = slide2.shapes.add_textbox(Inches(8.95), col_y + Inches(0.12), col_w - Inches(0.3), col_h - Inches(0.24))
tf_t3 = tb_t3.text_frame
tf_t3.word_wrap = True
p = tf_t3.paragraphs[0]
p.text = "Level 3: 相关 / 体系参考"
p.font.name = FONT_ZH
p.font.size = Pt(19)
p.font.bold = True
p.font.color.rgb = COLOR_MUTED_TEXT
p.space_after = Pt(4)

p = tf_t3.add_paragraph()
p.text = "【准则】机理衍生体系，但成分超标或形态不符。\n\n" \
         "• 1K103 体系参考: Fe79.5-xSi9.5B11Crx [P1]\n" \
         "• 1K104 体系参考: 2605CO [P3] / Fe66Co18B15Si1\n" \
         "• 1K108 体系参考: HITPERM Fe44Co44Zr7B4Cu1\n" \
         "• 1K111 邻近体系: Fe89Hf7B4 [P7] (无Nb/Cu)\n\n" \
         "【警戒红线】仅作机理参考，严禁冒充国标牌号！"
p.font.name = FONT_ZH
p.font.size = Pt(13.2)
p.font.color.rgb = COLOR_DARK_TEXT

# Bottom standard callout card
bot_card_y = Inches(5.88)
bot_card_h = Inches(1.32)
add_card(slide2, Inches(0.8), bot_card_y, Inches(11.73), bot_card_h, bg_color=RGBColor(241, 245, 249))
tb_bot = slide2.shapes.add_textbox(Inches(0.95), bot_card_y + Inches(0.08), Inches(11.43), bot_card_h - Inches(0.16))
tf_bot = tb_bot.text_frame
tf_bot.word_wrap = True
p_b1 = tf_bot.paragraphs[0]
p_b1.text = "【关键概念解耦】标准体系与材料层级必须严格区分："
p_b1.font.name = FONT_ZH
p_b1.font.size = Pt(14.5)
p_b1.font.bold = True
p_b1.font.color.rgb = COLOR_HEADING_BLUE
p_b1.space_after = Pt(2)

p_b2 = tf_bot.add_paragraph()
p_b2.text = "① GB/T 15019—2017 是快淬金属分类牌号（如 1K101-D/F），规定元素范围与形态；\n" \
            "② GB/T 19345.1—2017 是带材产品性能牌号（如 FA25S12-84），按 50Hz 铁损与叠片系数验收，不限定单一化学成分；\n" \
            "③ 牌号规范 ≠ 厂家商品名（2605SA1, FINEMET） ≠ 论文实验配方 ≠ 最终相态（快淬非晶 / 退火纳米晶）。"
p_b2.font.name = FONT_ZH
p_b2.font.size = Pt(12.8)
p_b2.font.color.rgb = COLOR_DARK_TEXT


# ==============================================================================
# Slide 3: 一张核心总图：有可靠数据的不同牌号饱和量与Hc共同坐标/分面
# ==============================================================================
slide3 = prs.slides.add_slide(blank_layout)
add_header(slide3, "核心总图：不同牌号饱和量与矫顽力共同坐标分布",
           takeaway="同坐标分面展示63组核验数据：饱和量与矫顽力呈现明确物理权衡，不存在无条件的综合最优材料。")

img_left = Inches(0.8)
img_top  = Inches(1.68)
img_w    = Inches(7.4)
img_h    = Inches(3.7)
if os.path.exists(FIG_02_SC):
    slide3.shapes.add_picture(FIG_02_SC, img_left, img_top, img_w, img_h)

cap_box = slide3.shapes.add_textbox(img_left, img_top + img_h + Inches(0.06), img_w, Inches(1.6))
tf_cap = cap_box.text_frame
tf_cap.word_wrap = True
p = tf_cap.paragraphs[0]
p.text = "图1 饱和量与矫顽力权衡总图（出处：01-codex-research/figures/02-saturation-coercivity.png）"
p.font.name = FONT_ZH
p.font.size = Pt(12.5)
p.font.bold = True
p.font.color.rgb = COLOR_NAV_BLUE
p.space_after = Pt(2)

p = tf_cap.add_paragraph()
p.text = "【证据与标记说明】\n" \
         "• 符号：实心点 = 原始论文逐行核验（Direct/Original）；空心点 = 权威综述表/正文核验（Review）；\n" \
         "• 形态：圆形 = 薄带试样（Ribbon）；方形 = 铜模铸造块体棒材（Bulk rod）；\n" \
         "• 坐标与分面：左分面为文献报告饱和磁化 Ms (T)，右分面为实验测定饱和磁感应 Bs (T)；横轴为对数 Hc (A/m)。"
p.font.name = FONT_ZH
p.font.size = Pt(11.5)
p.font.color.rgb = COLOR_MUTED_TEXT

# Right: Analysis Card
right_w = Inches(4.15)
right_h = Inches(5.42)
right_left = Inches(8.38)
add_card(slide3, right_left, img_top, right_w, right_h)
tb_r3 = slide3.shapes.add_textbox(right_left + Inches(0.18), img_top + Inches(0.12), right_w - Inches(0.36), right_h - Inches(0.24))
tf_r3 = tb_r3.text_frame
tf_r3.word_wrap = True

p = tf_r3.paragraphs[0]
p.text = "四大牌号梯队的分布特征"
p.font.name = FONT_ZH
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = COLOR_HEADING_BLUE
p.space_after = Pt(6)

p = tf_r3.add_paragraph()
p.text = "1. 高饱和量纳米晶（1K109-D）:\n" \
         "   Bs 达到 1.88 ~ 1.94 T，但 Hc 偏大（5 ~ 10 A/m），依赖极窄的退火析晶窗口。\n\n" \
         "2. 极低矫顽力纳米晶（1K107-D FINEMET）:\n" \
         "   Hc 低至 0.5 A/m，软磁性极优，但 Bs 牺牲至 1.24 ~ 1.25 T。\n\n" \
         "3. 工业常规非晶（1K101, 1K102）:\n" \
         "   Bs 处于 1.56 ~ 1.63 T，Hc 处于 0.9 ~ 2.4 A/m，磁性能与成熟度最均衡。\n\n" \
         "4. 块体金属玻璃（1K113, 1K114）:\n" \
         "   Hc 偏高（2.9 ~ 16.5 A/m），优先优化三维成形尺寸，非极限软磁性。\n\n" \
         "【结论】各牌号面向特定工况，无通用最优。"
p.font.name = FONT_ZH
p.font.size = Pt(12.8)
p.font.color.rgb = COLOR_DARK_TEXT


# ==============================================================================
# Slide 4: 总图中的非晶与纳米晶处理态解释，不拼最优值
# ==============================================================================
slide4 = prs.slides.add_slide(blank_layout)
add_header(slide4, "相态与热处理依赖：非晶淬态 vs 纳米晶退火态",
           takeaway="材料电磁性能强依赖微观相态；必须成对记录状态参数，坚决杜绝“跨状态拼接最优值”。")

img4_w = Inches(6.8)
img4_h = Inches(3.68)
img4_left = Inches(0.8)
img4_top = Inches(1.68)
if os.path.exists(FIG_06_PCT):
    slide4.shapes.add_picture(FIG_06_PCT, img4_left, img4_top, img4_w, img4_h)

cap_box4 = slide4.shapes.add_textbox(img4_left, img4_top + img4_h + Inches(0.06), img4_w, Inches(1.6))
tf_cap4 = cap_box4.text_frame
tf_cap4.word_wrap = True
p = tf_cap4.paragraphs[0]
p.text = "图2 脉冲电流处理下的状态演化（出处：01-codex-research/figures/06-pulse-treatment.png）"
p.font.name = FONT_ZH
p.font.size = Pt(12.5)
p.font.bold = True
p.font.color.rgb = COLOR_NAV_BLUE
p.space_after = Pt(2)

p = tf_cap4.add_paragraph()
p.text = "数据源自 Zhang 2025 [P022] (Fe83.3Si4B8P4Cu0.7，1K109相容路线)。\n" \
         "清晰展示了快淬态（AsQ）、常规退火态（NA）、脉冲电流300周期（PCT300）与400周期（PCT400）的性能离散与相变演化。"
p.font.name = FONT_ZH
p.font.size = Pt(11.5)
p.font.color.rgb = COLOR_MUTED_TEXT

# Right: Analysis Card
r4_w = Inches(4.75)
r4_h = Inches(5.42)
r4_left = Inches(7.78)
add_card(slide4, r4_left, img4_top, r4_w, r4_h)
tb_r4 = slide4.shapes.add_textbox(r4_left + Inches(0.2), img4_top + Inches(0.12), r4_w - Inches(0.4), r4_h - Inches(0.24))
tf_r4 = tb_r4.text_frame
tf_r4.word_wrap = True

p = tf_r4.paragraphs[0]
p.text = "状态解耦与审计准则"
p.font.name = FONT_ZH
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = COLOR_HEADING_BLUE
p.space_after = Pt(6)

p = tf_r4.add_paragraph()
p.text = "1. 前驱体非晶 ≠ 退火纳米晶:\n" \
         "   1K107 前驱薄带是快淬非晶（Bs 1.25 T, Hc ~10 A/m）；经 540℃ 退火析出 10 nm 均匀晶粒后，晶体磁各向异性被交换耦合平均化，才展现 Hc 0.5 A/m。\n" \
         "   绝不能将退火态超低 Hc 倒填为快淬态性能！\n\n" \
         "2. 实测状态互斥性（P022 真实数据）:\n" \
         "   • 快淬态 (AsQ): Hc = 8.3 A/m, Bs = 1.67 T\n" \
         "   • 常规退火态 (NA): Hc = 5.1 A/m, Bs = 1.72 T\n" \
         "   • 脉冲300周期 (PCT300): Hc 最优达 1.6 A/m，此时 Bs 仅 1.78 T；\n" \
         "   • 脉冲400周期 (PCT400): Bs 升至 1.83 T，但晶粒粗化导致 Hc 恶化至 2.4 A/m！\n\n" \
         "【严正红线】成对保留状态记录；绝不能把 PCT300 的 1.6 A/m 与 PCT400 的 1.83 T 拼凑成虚假的“最优试样”！"
p.font.name = FONT_ZH
p.font.size = Pt(13)
p.font.color.rgb = COLOR_DARK_TEXT


# ==============================================================================
# Slide 5: 饱和量的定义：Bs、Js、Ms原名与单位，不能混改
# ==============================================================================
slide5 = prs.slides.add_slide(blank_layout)
add_header(slide5, "饱和磁学参量的定义界限：Bs、Js 与 Ms 严禁混改",
           takeaway="物理定义、测试仪器与行业标准对饱和量规定不同；未经严密密度与场强校准，不得随意混改。")

col5_w = Inches(3.75)
col5_h = Inches(3.55)
col5_y = Inches(1.68)

# Card 1: Bs
add_card(slide5, Inches(0.8), col5_y, col5_w, col5_h)
tb_bs = slide5.shapes.add_textbox(Inches(0.95), col5_y + Inches(0.12), col5_w - Inches(0.3), col5_h - Inches(0.24))
tf_bs = tb_bs.text_frame
tf_bs.word_wrap = True
p = tf_bs.paragraphs[0]
p.text = "Bs: 饱和磁感应强度 (T)"
p.font.name = FONT_ZH
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = COLOR_HEADING_BLUE
p.space_after = Pt(6)

p = tf_bs.add_paragraph()
p.text = "【物理定义】\n" \
         "B = μ0(H + M)，包含外加场贡献的总磁感应强度。\n\n" \
         "【测试条件】\n" \
         "通过闭合磁路磁通计或直流 B-H 回线仪测定。文献测试场常为 800 A/m（工程技术饱和），严格依赖外加测试场强 Hm。"
p.font.name = FONT_ZH
p.font.size = Pt(14)
p.font.color.rgb = COLOR_DARK_TEXT

# Card 2: Js
add_card(slide5, Inches(4.8), col5_y, col5_w, col5_h, border_color=COLOR_BORDER_BLUE)
tb_js = slide5.shapes.add_textbox(Inches(4.95), col5_y + Inches(0.12), col5_w - Inches(0.3), col5_h - Inches(0.24))
tf_js = tb_js.text_frame
tf_js.word_wrap = True
p = tf_js.paragraphs[0]
p.text = "Js: 饱和磁极化强度 (T)"
p.font.name = FONT_ZH
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = COLOR_NAV_BLUE
p.space_after = Pt(6)

p = tf_js.add_paragraph()
p.text = "【物理定义】\n" \
         "J = μ0M = B - μ0H，表征材料内禀自发磁化对磁通的净贡献。\n\n" \
         "【标准强制基准】\n" \
         "GB/T 19345.1 铁基带材验收标准及比总损耗均严格以 Jm = 1.30 T 磁极化强度作为基准，严禁未经说明混称为 B。"
p.font.name = FONT_ZH
p.font.size = Pt(14)
p.font.color.rgb = COLOR_DARK_TEXT

# Card 3: Ms
add_card(slide5, Inches(8.8), col5_y, col5_w, col5_h)
tb_ms = slide5.shapes.add_textbox(Inches(8.95), col5_y + Inches(0.12), col5_w - Inches(0.3), col5_h - Inches(0.24))
tf_ms = tb_ms.text_frame
tf_ms.word_wrap = True
p = tf_ms.paragraphs[0]
p.text = "Ms / σs: 饱和磁化强度"
p.font.name = FONT_ZH
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = COLOR_DARK_TEXT
p.space_after = Pt(6)

p = tf_ms.add_paragraph()
p.text = "【物理定义】\n" \
         "体积磁化 Ms (A/m) 或质量磁化 σs (emu/g)。文献常省略系数简记为 μ0Ms (T)。\n\n" \
         "【测试特点】\n" \
         "由 VSM / SQUID 在 400 ~ 800 kA/m 强磁场下测得，达到高度物理饱和，数值通常略高于弱场下测定的 Bs。"
p.font.name = FONT_ZH
p.font.size = Pt(14)
p.font.color.rgb = COLOR_DARK_TEXT

# Bottom Alert Box
add_card(slide5, Inches(0.8), Inches(5.42), Inches(11.73), Inches(1.68), bg_color=COLOR_ALERT_BG, border_color=COLOR_ALERT_BORDER)
tb_al = slide5.shapes.add_textbox(Inches(0.95), Inches(5.48), Inches(11.43), Inches(1.56))
tf_al = tb_al.text_frame
tf_al.word_wrap = True
p = tf_al.paragraphs[0]
p.text = "【数据核查警示】严禁混改的三大换算红线与实验场强差异："
p.font.name = FONT_ZH
p.font.size = Pt(15)
p.font.bold = True
p.font.color.rgb = COLOR_ALERT_RED
p.space_after = Pt(3)

p = tf_al.add_paragraph()
p.text = "① 密度敏感性：emu/g 与 T 换算必须乘以实测试样密度（Js = 4π×10^(-4) × σs × ρm）。非晶合金密度在 7.2 ~ 7.6 g/cm³ 之间，绝不可套用纯铁 7.87 g/cm³，否则引入 5%~10% 的系统偏差！\n" \
         "② 场强不一致：闭环强场 VSM（400~800 kA/m）测得的饱满磁化与带材单片测试（800 A/m）具有不同饱和充分度，不能强行对齐；\n" \
         "③ 保持原始记录：文献使用 Ms 即记录 Ms、使用 Bs 即记录 Bs，不擅自统一字段，并在图中以独立分面分别呈现。"
p.font.name = FONT_ZH
p.font.size = Pt(13.2)
p.font.color.rgb = COLOR_DARK_TEXT


# ==============================================================================
# Slide 6: Hc对比：处理与测试条件，合理对数坐标
# ==============================================================================
slide6 = prs.slides.add_slide(blank_layout)
add_header(slide6, "矫顽力 Hc 的比较规则：物理机制、状态与对数坐标",
           takeaway="矫顽力跨越 0.5 ~ 100 A/m（超 2 个数量级），采用对数坐标是揭示软磁物理本质的数学必然。")

col6_w = Inches(3.75)
col6_h = Inches(3.88)
col6_y = Inches(1.68)

# Box 1: Why Log
add_card(slide6, Inches(0.8), col6_y, col6_w, col6_h)
tb_l1 = slide6.shapes.add_textbox(Inches(0.95), col6_y + Inches(0.12), col_w - Inches(0.3), col6_h - Inches(0.24))
tf_l1 = tb_l1.text_frame
tf_l1.word_wrap = True
p = tf_l1.paragraphs[0]
p.text = "为什么必须用对数坐标？"
p.font.name = FONT_ZH
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = COLOR_HEADING_BLUE
p.space_after = Pt(6)

p = tf_l1.add_paragraph()
p.text = "• 跨越 3 个数量级：\n" \
         "  FINEMET 纳米晶 0.5 A/m，常规非晶 1 ~ 2.4 A/m，NANOMET 纳米晶 5 ~ 10 A/m，块体非晶 16 ~ 30 A/m。\n\n" \
         "• 线性坐标的严重失真：\n" \
         "  在 0 ~ 30 A/m 线性轴上，0.5 与 2.0 A/m（磁滞损耗差 4 倍）被压成一团，彻底掩盖低 Hc 优劣；\n\n" \
         "• 物理规律匹配：对数轴反映磁化反转阻力倍数，契合软磁磁滞损耗演化。"
p.font.name = FONT_ZH
p.font.size = Pt(13.5)
p.font.color.rgb = COLOR_DARK_TEXT

# Box 2: Amorphous Mechanism
add_card(slide6, Inches(4.8), col6_y, col6_w, col6_h)
tb_l2 = slide6.shapes.add_textbox(Inches(4.95), col6_y + Inches(0.12), col_w - Inches(0.3), col6_h - Inches(0.24))
tf_l2 = tb_l2.text_frame
tf_l2.word_wrap = True
p = tf_l2.paragraphs[0]
p.text = "非晶态 Hc 控制机制"
p.font.name = FONT_ZH
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = COLOR_NAV_BLUE
p.space_after = Pt(6)

p = tf_l2.add_paragraph()
p.text = "• 磁弹各向异性主导：\n" \
         "  非晶合金长程无序，宏观磁晶各向异性接近零（K1 ≈ 0），Hc 主要取决于残余应力与磁致伸缩耦合：\n" \
         "  Hc ∝ (3 λs · σi) / (2 μ0 Ms)\n\n" \
         "• 应力敏感性显著：\n" \
         "  常规非晶 λs 达 20 ~ 30 ppm；快淬态内应力 σi 极大，Hc 常达 8 ~ 15 A/m；经去应力退火后降至 1 ~ 2 A/m。"
p.font.name = FONT_ZH
p.font.size = Pt(13.5)
p.font.color.rgb = COLOR_DARK_TEXT

# Box 3: Nanocrystalline Mechanism
add_card(slide6, Inches(8.8), col6_y, col6_w, col6_h)
tb_l3 = slide6.shapes.add_textbox(Inches(8.95), col6_y + Inches(0.12), col_w - Inches(0.3), col6_h - Inches(0.24))
tf_l3 = tb_l3.text_frame
tf_l3.word_wrap = True
p = tf_l3.paragraphs[0]
p.text = "纳米晶态 Hc 控制机制"
p.font.name = FONT_ZH
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = COLOR_DARK_TEXT
p.space_after = Pt(6)

p = tf_l3.add_paragraph()
p.text = "• Herzer 随机各向异性：\n" \
         "  当晶粒尺寸 D < 交换长度 Lex（约 35 nm）时，磁各向异性被统计平均化：\n" \
         "  <K> ∝ D^6\n\n" \
         "• 晶粒与析出相的剧烈影响：\n" \
         "  D 细化至 10 ~ 12 nm 时，Hc 锐降至 0.5 A/m；若退火过热使晶粒粗化或析出 Fe2B 硬磁相，强磁畴钉扎会使 Hc 暴增数倍至数十 A/m！"
p.font.name = FONT_ZH
p.font.size = Pt(13.5)
p.font.color.rgb = COLOR_DARK_TEXT

# Bottom note on testing conditions
bot6_y = Inches(5.72)
bot6_h = Inches(1.48)
add_card(slide6, Inches(0.8), bot6_y, Inches(11.73), bot6_h, bg_color=RGBColor(241, 245, 249))
tb_bot6 = slide6.shapes.add_textbox(Inches(0.95), bot6_y + Inches(0.1), Inches(11.43), bot6_h - Inches(0.2))
tf_bot6 = tb_bot6.text_frame
tf_bot6.word_wrap = True
p = tf_bot6.paragraphs[0]
p.text = "【测试条件与试样几何影响】"
p.font.name = FONT_ZH
p.font.size = Pt(14.5)
p.font.bold = True
p.font.color.rgb = COLOR_HEADING_BLUE
p.space_after = Pt(4)

p = tf_bot6.add_paragraph()
p.text = "① 磁路闭合度：闭合环样（Toroid）无退磁场，测得 Hc 最准确；单片开路试样或粉末颗粒存在退磁因子 Nd，必须做退磁场修正；\n" \
         "② 励磁波形：准静态直流（DC）测试所得 Hc 反映本征磁滞阻力；交流 50 Hz 测试包含动态涡流与反向畴壁滞后，实测值显著大于直流 Hc。"
p.font.name = FONT_ZH
p.font.size = Pt(13.2)
p.font.color.rgb = COLOR_DARK_TEXT


# ==============================================================================
# Slide 7: 磁导率可比子集：μi/μe/μmax和频率分开
# ==============================================================================
slide7 = prs.slides.add_slide(blank_layout)
add_header(slide7, "磁导率可比子集：μi、μe、μmax 分开看，严禁无频混比",
           takeaway="磁导率极度敏感于测量弱场、激励频率与物理定义；两篇综述同数据定义冲突案例提供了关键审计判据。")

img7_left = Inches(0.8)
img7_top  = Inches(1.68)
img7_w    = Inches(7.4)
img7_h    = Inches(3.7)
if os.path.exists(FIG_04_MU):
    slide7.shapes.add_picture(FIG_04_MU, img7_left, img7_top, img7_w, img7_h)

cap_box7 = slide7.shapes.add_textbox(img7_left, img7_top + img7_h + Inches(0.06), img7_w, Inches(1.6))
tf_cap7 = cap_box7.text_frame
tf_cap7.word_wrap = True
p = tf_cap7.paragraphs[0]
p.text = "图3 高磁感与高磁导率取舍（出处：01-codex-research/figures/04-permeability.png）"
p.font.name = FONT_ZH
p.font.size = Pt(12.5)
p.font.bold = True
p.font.color.rgb = COLOR_NAV_BLUE
p.space_after = Pt(2)

p = tf_cap7.add_paragraph()
p.text = "【分面依据】\n" \
         "• 左分面：Li 2019 [R4] 表9/10，明确为 1 kHz 有效磁导率 μe（测定场强多为 0.4 或 5 A/m）；\n" \
         "• 右分面：Shi 2026 [R1] 表1，明确为初始磁导率 μi，但原文未标测定频率；\n" \
         "• 准则：两类不同定义及无频记录绝不合并作图，范围值保留在主表中。"
p.font.name = FONT_ZH
p.font.size = Pt(11.5)
p.font.color.rgb = COLOR_MUTED_TEXT

# Right: Analysis Card
r7_w = Inches(4.15)
r7_h = Inches(5.42)
r7_left = Inches(8.38)
add_card(slide7, r7_left, img7_top, r7_w, r7_h)
tb_r7 = slide7.shapes.add_textbox(r7_left + Inches(0.18), img7_top + Inches(0.12), r7_w - Inches(0.36), r7_h - Inches(0.24))
tf_r7 = tb_r7.text_frame
tf_r7.word_wrap = True

p = tf_r7.paragraphs[0]
p.text = "磁导率三子集与冲突审计"
p.font.name = FONT_ZH
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = COLOR_HEADING_BLUE
p.space_after = Pt(6)

p = tf_r7.add_paragraph()
p.text = "1. μi (初始磁导率):\n" \
         "   H → 0 极限弱场响应。R26 汇总值未注明频率，仅能作为静态/准静态本征极限参考，严禁与 1 kHz μe 混合排序。\n\n" \
         "2. μe (交流有效磁导率):\n" \
         "   工程最关注参量。强烈受频率抑制：频率增加，涡流反作用场加剧，磁通被排斥出带材中心。厚度（18 vs 25 μm）和电阻率 ρ 决定高频保持率。\n\n" \
         "3. μmax (最大磁导率):\n" \
         "   直流磁化曲线上拐点最大斜率（2605SA1 退火态达 600,000，HB1M 达 1,000,000），与小信号交流响应不可混为一谈。\n\n" \
         "【核心审计案例：R26 与 R19 冲突】\n" \
         "对 Fe84B8.5Si4.1P3.25C0.15：R26 标为 μi = 10,830；而更早的 R19 标为 1 kHz μe = 10,830。\n" \
         "【处理】在查证原始论文前，坚决剔除作图，绝不分裂为两个独立样品！"
p.font.name = FONT_ZH
p.font.size = Pt(12.8)
p.font.color.rgb = COLOR_DARK_TEXT


# ==============================================================================
# Slide 8: 损耗可比子集：相同f和Bm/Jm，条件不足即说明
# ==============================================================================
slide8 = prs.slides.add_slide(blank_layout)
add_header(slide8, "损耗可比子集：同频同感对照，不泛化单一收益",
           takeaway="比总损耗必须锁定在完全相同的频率 f、最大磁感 Bm（或 Jm）、试样厚度与测试几何下对比。")

img8_left = Inches(0.8)
img8_top  = Inches(1.68)
img8_w    = Inches(7.4)
img8_h    = Inches(3.7)
if os.path.exists(FIG_05_LOSS):
    slide8.shapes.add_picture(FIG_05_LOSS, img8_left, img8_top, img8_w, img8_h)

cap_box8 = slide8.shapes.add_textbox(img8_left, img8_top + img8_h + Inches(0.06), img8_w, Inches(1.6))
tf_cap8 = cap_box8.text_frame
tf_cap8.word_wrap = True
p = tf_cap8.paragraphs[0]
p.text = "图4 同条件损耗基准对比（出处：01-codex-research/figures/05-loss-common-conditions.png）"
p.font.name = FONT_ZH
p.font.size = Pt(12.5)
p.font.bold = True
p.font.color.rgb = COLOR_NAV_BLUE
p.space_after = Pt(2)

p = tf_cap8.add_paragraph()
p.text = "【统一测试条件】\n" \
         "数据源自 Kubota 2011 [P005] 表1（PDF p3 / S418）；单片正弦波交流测试，频率严格锁定 50 Hz，峰值磁感分为 1.5 T 与 1.7 T；新合金、商用样品及历史参照在原文中并列。"
p.font.name = FONT_ZH
p.font.size = Pt(11.5)
p.font.color.rgb = COLOR_MUTED_TEXT

# Right: Analysis Card
r8_w = Inches(4.15)
r8_h = Inches(5.42)
r8_left = Inches(8.38)
add_card(slide8, r8_left, img8_top, r8_w, r8_h)
tb_r8 = slide8.shapes.add_textbox(r8_left + Inches(0.18), img8_top + Inches(0.12), r8_w - Inches(0.36), r8_h - Inches(0.24))
tf_r8 = tb_r8.text_frame
tf_r8.word_wrap = True

p = tf_r8.paragraphs[0]
p.text = "同工况损耗梯队与异常审计"
p.font.name = FONT_ZH
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = COLOR_HEADING_BLUE
p.space_after = Pt(6)

p = tf_r8.add_paragraph()
p.text = "1. 完全同工况（50 Hz, 1.5 T）铁损表现:\n" \
         "   • 1K109-D 纳米晶 (Fe85Si2B8P4Cu1, 18~20μm):\n" \
         "     P1.5/50 = 0.25 W/kg (1.7T 时 0.38 W/kg)\n" \
         "   • 1K112-D 纳米晶 (Fe90Zr7B3, 13μm):\n" \
         "     P1.5/50 = 0.24 W/kg (1.7T 时 0.41 W/kg)\n" \
         "   • 1K101-D 工业非晶 (Fe78Si9B13, 20μm):\n" \
         "     P1.5/50 = 0.68 W/kg\n" \
         "   • 取向硅钢对照试样 (0.23 mm):\n" \
         "     P1.7/50 = 0.84 W/kg\n\n" \
         "2. 原始文献反常数据审计说明:\n" \
         "   Kubota 2011 原表印刷取向硅钢 W1.5/50 = 2.02 W/kg，而同试样 W1.7/50 却为 0.84 W/kg，出现物理倒挂。本报告坚决排除 1.5 T 反常数据作图，保留 1.7 T 真实值并注明，不擅自“纠错”！\n\n" \
         "3. 带材 vs 粉芯的单位与工况隔离:\n" \
         "   带材用 W/kg (50 Hz)，粉芯用 kW/m³ (100 kHz)。频率相差上千倍，严禁跨界换算比较。"
p.font.name = FONT_ZH
p.font.size = Pt(12.0)
p.font.color.rgb = COLOR_DARK_TEXT


# ==============================================================================
# Slide 9: 从证据支持的差别到本课题选材；不计算伪综合分数
# ==============================================================================
slide9 = prs.slides.add_slide(blank_layout)
add_header(slide9, "从证据支持的材料差别到本课题材料选型",
           takeaway="严禁脱离服役工况计算加权伪综合得分；按应用场景边界正交选材，并严密支撑博士课题放电制粉母合金选择。")

card9_w = Inches(5.72)
card9_h = Inches(5.42)
card9_y = Inches(1.68)

# Left Card: Application Mapping
add_card(slide9, Inches(0.8), card9_y, card9_w, card9_h)
tb_c9l = slide9.shapes.add_textbox(Inches(1.0), card9_y + Inches(0.15), card9_w - Inches(0.4), card9_h - Inches(0.3))
tf_c9l = tb_c9l.text_frame
tf_c9l.word_wrap = True

p = tf_c9l.paragraphs[0]
p.text = "拒绝伪综合打分 · 四大场景正交选型"
p.font.name = FONT_ZH
p.font.size = Pt(19)
p.font.bold = True
p.font.color.rgb = COLOR_HEADING_BLUE
p.space_after = Pt(6)

p = tf_c9l.add_paragraph()
p.text = "【方法论批判】\n" \
         "饱和量与磁导率在物理上天然互斥，不存在超越工况的“万能冠军”。脱离应用强行赋权计算的“综合得分”毫无工程价值。\n\n" \
         "【四大工业场景的正交物理约束】\n" \
         "1. 工频配电变压器:\n" \
         "   约束：万吨级量产成本、低铁损、防饱和余量。\n" \
         "   选型：1K101 (Fe78Si9B13) 独占主导，成熟度最高。\n\n" \
         "2. 中高频储能电感与磁粉芯:\n" \
         "   约束：高电阻率、绝缘隔绝涡流、高 DC 偏置保持率。\n" \
         "   选型：1K101-F / FeSiBCCr 绝缘包覆磁粉芯。\n\n" \
         "3. 高频精密共模扼流圈 / 互感器:\n" \
         "   约束：超高磁导率、近零磁致伸缩 λs、温度稳定性。\n" \
         "   选型：1K107 (FINEMET 纳米晶)。\n\n" \
         "4. 大功率脉冲磁开关:\n" \
         "   约束：极限磁通摆幅 ΔB = Bs + Br。\n" \
         "   选型：1K102 (Fe-Si-B-C) / 1K104 (Fe-Co-Si-B)。"
p.font.name = FONT_ZH
p.font.size = Pt(13.2)
p.font.color.rgb = COLOR_DARK_TEXT

# Right Card: Thesis Topic Selection
add_card(slide9, Inches(6.8), card9_y, card9_w, card9_h, border_color=COLOR_HEADING_BLUE)
tb_c9r = slide9.shapes.add_textbox(Inches(7.0), card9_y + Inches(0.15), card9_w - Inches(0.4), card9_h - Inches(0.3))
tf_c9r = tb_c9r.text_frame
tf_c9r.word_wrap = True

p = tf_c9r.paragraphs[0]
p.text = "本课题放电制粉母合金选型依据"
p.font.name = FONT_ZH
p.font.size = Pt(19)
p.font.bold = True
p.font.color.rgb = COLOR_NAV_BLUE
p.space_after = Pt(6)

p = tf_c9r.add_paragraph()
p.text = "【博士论文明确物料】\n" \
         "刘车凯学位论文 [D1] 明确选用安泰科技 1K101 非晶薄带作为核心物料，以 1K107 前驱薄带作为对比组。\n\n" \
         "【选型支撑的三大科学证据链】\n" \
         "1. 高铁高磁感与低成本基准：\n" \
         "   1K101 含 Fe 达 78 at.%，Bs 达 1.56 T，无昂贵 Co/Nb，工业薄带厚约 25 μm，是建立水下微爆炸制粉模型最可靠的基准物料；\n\n" \
         "2. 非晶形成能力与雾化相容性：\n" \
         "   Fe-Si-B 三元共晶点附近非晶形成能力强，放电液滴水下激冷速率达 10^6 K/s，能够最大限度保留非晶相；\n\n" \
         "3. 纳米晶合金化对比机制：\n" \
         "   选用 1K107 前驱带作为对比组，旨在探索难熔元素 Nb 及形核剂 Cu 对放电液滴表面张力、球形度与二次晶化行为的调控规律。\n\n" \
         "【目标产物定位】用于制备高性能绝缘复合磁粉芯（SMC）。"
p.font.name = FONT_ZH
p.font.size = Pt(13.2)
p.font.color.rgb = COLOR_DARK_TEXT


# ==============================================================================
# Slide 10: 未解决的数据缺口、核验定位及下一步补充
# ==============================================================================
slide10 = prs.slides.add_slide(blank_layout)
add_header(slide10, "数据缺口、核验定位与下一步补充计划",
           takeaway="恪守数据真实首要原则：客观坦陈当前牌号证据的 4 大缺口，确立后续实验与标准验证路线。")

card10_w1 = Inches(6.8)
card10_w2 = Inches(4.65)
card10_h  = Inches(5.42)
card10_y  = Inches(1.68)

# Left Side: 4 Data Gaps
add_card(slide10, Inches(0.8), card10_y, card10_w1, card10_h, bg_color=COLOR_ALERT_BG, border_color=COLOR_ALERT_BORDER)
tb_g10 = slide10.shapes.add_textbox(Inches(1.0), card10_y + Inches(0.15), card10_w1 - Inches(0.4), card10_h - Inches(0.3))
tf_g10 = tb_g10.text_frame
tf_g10.word_wrap = True

p = tf_g10.paragraphs[0]
p.text = "四大未解决数据缺口与审计边界"
p.font.name = FONT_ZH
p.font.size = Pt(19)
p.font.bold = True
p.font.color.rgb = COLOR_ALERT_RED
p.space_after = Pt(6)

p = tf_g10.add_paragraph()
p.text = "1. 1K106-D (Fe-P-C-(M)) 磁性能空白:\n" \
         "   仅核验到相容成分 Fe80P15C5 的热稳定性数据（Tx ≈ 703 K [P6] 二次引述）；薄带与微粉的完整 Bs、Hc 与高频损耗曲线在公开文献中仍处缺口，如实留白，绝不主观拼接填补。\n\n" \
         "2. 1K111-D (Fe-Nb-Hf-B-Cu) 缺少同成分直接记录:\n" \
         "   国标已规范成分窗口，但文献仅查到无 Nb/Cu 的相邻 Fe89Hf7B4 体系 [P7]，严禁将相近体系作为 1K111 真实指标。\n\n" \
         "3. 磁导率与损耗在大样本下的同工况数据稀缺:\n" \
         "   综述中 μi 缺频、μe 激励场强不统一；工频 50 Hz 下高磁感纳米晶损耗仅见极少数论文（如 Kubota 2011），缺乏行业大样本统计规律。\n\n" \
         "4. 课题组放电淬态微粉内禀磁性需实测闭环:\n" \
         "   前驱体非晶带制粉后，微粉存在表面微氧化、快淬应力与粒径分散，其实际 Bs 与包覆磁粉芯损耗必须依赖实验室实测闭环。"
p.font.name = FONT_ZH
p.font.size = Pt(13.2)
p.font.color.rgb = COLOR_DARK_TEXT

# Right Side: Next Actions
add_card(slide10, Inches(7.88), card10_y, card10_w2, card10_h, border_color=COLOR_HEADING_BLUE)
tb_a10 = slide10.shapes.add_textbox(Inches(8.08), card10_y + Inches(0.15), card10_w2 - Inches(0.4), card10_h - Inches(0.3))
tf_a10 = tb_a10.text_frame
tf_a10.word_wrap = True

p = tf_a10.paragraphs[0]
p.text = "后续核验定位与行动路线"
p.font.name = FONT_ZH
p.font.size = Pt(19)
p.font.bold = True
p.font.color.rgb = COLOR_HEADING_BLUE
p.space_after = Pt(6)

p = tf_a10.add_paragraph()
p.text = "【行动 1: 厂商质量证明书调取】\n" \
         "调取安泰科技 1K101 与 1K107 批次质保书（MTC），核验工业量产批次的实测成分、B800 磁感与 50 Hz 损耗出厂实测数据。\n\n" \
         "【行动 2: 依据新国标开展标准化测试】\n" \
         "严格依据 GB/T 44655—2024（非晶软磁粉末标准）与 GB/T 19346.1，对课题组放电制备的微粉开展 XRD 相态分析、VSM 饱和磁化强度及高频交流磁损耗（50 Hz ~ 100 kHz）标准化实测。\n\n" \
         "【行动 3: 原始早期文献深度追溯】\n" \
         "针对 1K106 与 1K111，通过国家科技文献中心追溯日本东北大学早期文献及专利文本，求取最原始的实测物理数据。\n\n" \
         "【承诺】未核实即标未核实，绝不编造数据！"
p.font.name = FONT_ZH
p.font.size = Pt(13.2)
p.font.color.rgb = COLOR_DARK_TEXT

# -------------------------------------------------------------
# Save Presentation
# -------------------------------------------------------------
prs.save(OUT_PPTX)
print(f"Successfully generated presentation: {OUT_PPTX}")
print(f"Slide count: {len(prs.slides)}")
