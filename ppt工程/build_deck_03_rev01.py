import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

sys.stdout.reconfigure(encoding='utf-8')

COLOR_HEADING_BLUE = RGBColor(3, 82, 164)      # #0352A4
COLOR_NAV_BLUE     = RGBColor(19, 82, 149)     # #135295
COLOR_COVER_BLUE   = RGBColor(20, 83, 150)     # #145396
COLOR_DARK_TEXT    = RGBColor(30, 41, 59)      # #1E293B
COLOR_MUTED_TEXT   = RGBColor(100, 116, 139)   # #64748B
COLOR_LIGHT_BG     = RGBColor(248, 250, 252)   # #F8FAFC
COLOR_BORDER       = RGBColor(203, 213, 225)   # #CBD5E1
COLOR_BORDER_BLUE  = RGBColor(147, 197, 253)   # #93C5FD
COLOR_ALERT_RED    = RGBColor(185, 28, 28)     # #B91C1C
COLOR_WHITE        = RGBColor(255, 255, 255)   # #FFFFFF

FONT_ZH = "Microsoft YaHei"
FONT_EN = "Arial"

ASSET_LOGO   = "output/ppt-default-style/assets/buaa_logo.png"
REV_DIR      = "output/周一汇报_反重力派单/03_各牌号定量性能与数据可比性/revision_01"
FIG_P3       = os.path.join(REV_DIR, "figures/fig_p3_master_facet.png")
FIG_P4       = "input/fe-soft-magnetic-composition-research/01-codex-research/figures/06-pulse-treatment.png"
FIG_P7       = os.path.join(REV_DIR, "figures/fig_p7_permeability.png")
FIG_P8       = os.path.join(REV_DIR, "figures/fig_p8_loss.png")
OUT_PPTX     = os.path.join(REV_DIR, "MON-PPT-03_各牌号定量性能与数据可比性.pptx")

os.makedirs(REV_DIR, exist_ok=True)

prs = Presentation()
prs.slide_width = Inches(13.333333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

def add_header(slide, title, category="周一科研例会 · 专题三：各牌号定量性能与数据可比性", takeaway=None):
    cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.28), Inches(9.5), Inches(0.3))
    tf_cat = cat_box.text_frame
    tf_cat.word_wrap = True
    tf_cat.margin_left = tf_cat.margin_top = tf_cat.margin_right = tf_cat.margin_bottom = 0
    p_cat = tf_cat.paragraphs[0]
    p_cat.text = category
    p_cat.font.name = FONT_ZH
    p_cat.font.size = Pt(13)
    p_cat.font.bold = True
    p_cat.font.color.rgb = COLOR_NAV_BLUE

    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.55), Inches(9.8), Inches(0.55))
    tf = title_box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = FONT_ZH
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = COLOR_HEADING_BLUE

    if os.path.exists(ASSET_LOGO):
        slide.shapes.add_picture(ASSET_LOGO, Inches(10.75), Inches(0.30), Inches(1.95), Inches(0.44))

    if takeaway:
        tk_shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.15), Inches(11.73), Inches(0.38))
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
        p_tk.font.size = Pt(14)
        p_tk.font.bold = True
        p_tk.font.color.rgb = COLOR_NAV_BLUE

def add_card(slide, left, top, width, height, bg_color=COLOR_LIGHT_BG, border_color=COLOR_BORDER, shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    card = slide.shapes.add_shape(shape, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = bg_color
    if border_color:
        card.line.color.rgb = border_color
        card.line.width = Pt(1.2)
    else:
        card.line.fill.background()
    return card

def add_notes(slide, notes_text):
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.text = notes_text

# =============================================================
# Slide 1: Cover
# =============================================================
s1 = prs.slides.add_slide(blank_layout)

bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333333), Inches(7.5))
bg1.fill.solid()
bg1.fill.fore_color.rgb = COLOR_WHITE
bg1.line.fill.background()

top_line = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333333), Inches(0.10))
top_line.fill.solid()
top_line.fill.fore_color.rgb = COLOR_COVER_BLUE
top_line.line.fill.background()

if os.path.exists(ASSET_LOGO):
    s1.shapes.add_picture(ASSET_LOGO, Inches(10.5), Inches(0.55), Inches(2.2), Inches(0.50))

cov_box = s1.shapes.add_textbox(Inches(1.2), Inches(1.8), Inches(10.8), Inches(2.4))
tf1 = cov_box.text_frame
tf1.word_wrap = True
tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0

p1_1 = tf1.paragraphs[0]
p1_1.text = "周一科研例会 · 专题汇报"
p1_1.font.name = FONT_ZH
p1_1.font.size = Pt(16)
p1_1.font.bold = True
p1_1.font.color.rgb = COLOR_NAV_BLUE
p1_1.space_after = Pt(12)

p1_2 = tf1.add_paragraph()
p1_2.text = "牌号代表样品的条件化磁性能比较"
p1_2.font.name = FONT_ZH
p1_2.font.size = Pt(36)
p1_2.font.bold = True
p1_2.font.color.rgb = COLOR_HEADING_BLUE
p1_2.space_after = Pt(16)

p1_3 = tf1.add_paragraph()
p1_3.text = "铁基非晶与纳米晶软磁材料定量性能对照、测试口径与应用适配"
p1_3.font.name = FONT_ZH
p1_3.font.size = Pt(22)
p1_3.font.color.rgb = COLOR_DARK_TEXT

bot_card = add_card(s1, Inches(1.2), Inches(4.5), Inches(10.8), Inches(2.2), bg_color=COLOR_LIGHT_BG, border_color=COLOR_BORDER_BLUE)
tf_bot = bot_card.text_frame
tf_bot.word_wrap = True
tf_bot.margin_left = Inches(0.4)
tf_bot.margin_top = Inches(0.3)
tf_bot.margin_right = Inches(0.4)

p_b1 = tf_bot.paragraphs[0]
p_b1.text = "汇报单位：北京航空航天大学 材料科学与工程学院 · 软磁课题组"
p_b1.font.name = FONT_ZH
p_b1.font.size = Pt(20)
p_b1.font.bold = True
p_b1.font.color.rgb = COLOR_DARK_TEXT
p_b1.space_after = Pt(12)

p_b2 = tf_bot.add_paragraph()
p_b2.text = "核心原则：用同图比较解释材料实际差别，严禁脱离工况搞无条件排行榜"
p_b2.font.name = FONT_ZH
p_b2.font.size = Pt(20)
p_b2.font.bold = True
p_b2.font.color.rgb = COLOR_NAV_BLUE
p_b2.space_after = Pt(10)

p_b3 = tf_bot.add_paragraph()
p_b3.text = "学术规范：拒绝拼接跨周期最优值 · 厘清 Bs / Js / Ms · 透明披露数据盲区"
p_b3.font.name = FONT_ZH
p_b3.font.size = Pt(18)
p_b3.font.color.rgb = COLOR_MUTED_TEXT

add_notes(s1, "【Slide 1 讲稿要点】开门见山提出本专题核心思路：软磁材料是典型工况敏感型材料，脱离频率、磁场与相态的横向对比存在巨大误导。本汇报立足真实测试数据，坚决不做伪综合排行榜。")

# =============================================================
# Slide 2: 14 Grades & 3-Tier Evidence (Refined width & text)
# =============================================================
s2 = prs.slides.add_slide(blank_layout)
add_header(s2, "14 牌号覆盖与三级证据链", takeaway="严格区分直接采购、范围相容与相关探索，拒绝“拿成分猜牌号”")

c1 = add_card(s2, Inches(0.8), Inches(1.7), Inches(3.72), Inches(4.3))
tf = c1.text_frame
tf.word_wrap = True
tf.margin_left = Inches(0.2)
tf.margin_top = Inches(0.22)
tf.margin_right = Inches(0.2)

p = tf.paragraphs[0]
p.text = "Level 1 直接采购"
p.font.name = FONT_ZH
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = COLOR_HEADING_BLUE
p.space_after = Pt(12)

bullets_c1 = [
    "采购安泰 1K101 商业带材 (Fe78Si9B13)",
    "采购 1K107 纳米晶前驱体",
    "见刘车凯论文 [D1]，成分牌号闭环",
    "最高证据等级：真实商业供货"
]
for b in bullets_c1:
    p = tf.add_paragraph()
    p.text = "• " + b
    p.font.name = FONT_ZH
    p.font.size = Pt(20)
    p.font.color.rgb = COLOR_DARK_TEXT
    p.space_after = Pt(12)

c2 = add_card(s2, Inches(4.80), Inches(1.7), Inches(3.72), Inches(4.3))
tf = c2.text_frame
tf.word_wrap = True
tf.margin_left = Inches(0.2)
tf.margin_top = Inches(0.22)
tf.margin_right = Inches(0.2)

p = tf.paragraphs[0]
p.text = "Level 2 范围相容"
p.font.name = FONT_ZH
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = COLOR_NAV_BLUE
p.space_after = Pt(12)

bullets_c2 = [
    "2605SC、NANOMET、1K110",
    "1K112-D、1K113-D 带材",
    "成分形态吻合国标，实测性能",
    "作者未认证牌号，属学术样本"
]
for b in bullets_c2:
    p = tf.add_paragraph()
    p.text = "• " + b
    p.font.name = FONT_ZH
    p.font.size = Pt(20)
    p.font.color.rgb = COLOR_DARK_TEXT
    p.space_after = Pt(12)

c3 = add_card(s2, Inches(8.80), Inches(1.7), Inches(3.73), Inches(4.3))
tf = c3.text_frame
tf.word_wrap = True
tf.margin_left = Inches(0.2)
tf.margin_top = Inches(0.22)
tf.margin_right = Inches(0.2)

p = tf.paragraphs[0]
p.text = "Level 3 相关探索"
p.font.name = FONT_ZH
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = COLOR_MUTED_TEXT
p.space_after = Pt(12)

bullets_c3 = [
    "2605CO、HITPERM 高Co体系",
    "Fe-Cr 耐蚀、Fe-Hf 块体非晶",
    "极端工况探索；含棒材形态",
    "【数据缺口】1K106 缺电磁数据，1K111 原始文献缺失"
]
for idx, b in enumerate(bullets_c3):
    p = tf.add_paragraph()
    p.text = "• " + b
    p.font.name = FONT_ZH
    p.font.size = Pt(20)
    if idx == 3:
        p.font.bold = True
        p.font.color.rgb = COLOR_ALERT_RED
    else:
        p.font.color.rgb = COLOR_DARK_TEXT
    p.space_after = Pt(12)

bot2 = add_card(s2, Inches(0.8), Inches(6.15), Inches(11.73), Inches(0.9), bg_color=COLOR_LIGHT_BG, border_color=COLOR_BORDER_BLUE)
tf2 = bot2.text_frame
tf2.word_wrap = True
tf2.margin_left = Inches(0.25)
tf2.margin_top = Inches(0.12)
p = tf2.paragraphs[0]
p.text = "【分级准则】 合金牌号 ≠ 样品相态 ≠ 产品合格认证。只有采购带材满足 Level 1；学术论文未认证牌号者均按相容范围处理。"
p.font.name = FONT_ZH
p.font.size = Pt(20)
p.font.bold = True
p.font.color.rgb = COLOR_NAV_BLUE

add_notes(s2, "【Slide 2 讲稿要点】详细阐明 14 牌号的全景三级证据链。特别点出刘车凯博士论文 [D1] 采购安泰 1K101 与 1K107 属于 Level 1 直接证据；如实交代 1K106-D 缺乏公开电磁性能、1K111-D 原始文献缺失两大缺口。")

# =============================================================
# Slide 3: Master Facet Bs-Hc Chart (Wider card 3.65", tight text)
# =============================================================
s3 = prs.slides.add_slide(blank_layout)
add_header(s3, "饱和磁化强度-矫顽力四象限全景图", takeaway="63个代表性样品同图对比；保留 Bs 与 Ms(T) 分面原名")

if os.path.exists(FIG_P3):
    s3.shapes.add_picture(FIG_P3, Inches(0.8), Inches(1.65), Inches(7.8), Inches(5.35))

card_s3 = add_card(s3, Inches(8.85), Inches(1.65), Inches(3.68), Inches(5.35))
tf3 = card_s3.text_frame
tf3.word_wrap = True
tf3.margin_left = Inches(0.25)
tf3.margin_top = Inches(0.22)
tf3.margin_right = Inches(0.2)

p = tf3.paragraphs[0]
p.text = "四象限梯级权衡"
p.font.name = FONT_ZH
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = COLOR_HEADING_BLUE
p.space_after = Pt(14)

s3_bullets = [
    ("• 1K107 纳米晶：Bs 1.25 T, Hc 降至 0.5 A/m", COLOR_NAV_BLUE, True),
    ("• 1K101 工业非晶：Bs 1.56 T, Hc 2~4 A/m", COLOR_DARK_TEXT, False),
    ("• 1K109 NANOMET：Bs 1.85 T, Hc 2~8 A/m", COLOR_DARK_TEXT, False),
    ("• 1K108 / 高Co：Bs 1.95 T, Hc 10~50 A/m", COLOR_ALERT_RED, False),
    ("• 【结论】高磁感与低矫顽力互斥，无全能牌号。", COLOR_NAV_BLUE, True)
]
for text, col, is_bold in s3_bullets:
    p = tf3.add_paragraph()
    p.text = text
    p.font.name = FONT_ZH
    p.font.size = Pt(20)
    p.font.bold = is_bold
    p.font.color.rgb = col
    p.space_after = Pt(14)

add_notes(s3, "【Slide 3 讲稿要点】重画的核心大图采用分面设计，左分面展示闭路磁通密度 Bs (带材实测，N=28)，右分面展示开路/标称磁化 Ms(T) (块体与探索样品，N=35)。每个点均可查来源与牌号，清晰揭示四大物理梯队的不可逾越性。")

# =============================================================
# Slide 4: Phase State & Heat Treatment Evolution (P022)
# =============================================================
s4 = prs.slides.add_slide(blank_layout)
add_header(s4, "相同成分下不同相态与热处理的性能演变", takeaway="以 P022（Zhang 2025）为例说明工艺决胜微观结构，严禁拼接最优值")

if os.path.exists(FIG_P4):
    s4.shapes.add_picture(FIG_P4, Inches(0.8), Inches(1.65), Inches(6.4), Inches(5.35))

card_s4 = add_card(s4, Inches(7.45), Inches(1.65), Inches(5.08), Inches(5.35))
tf4 = card_s4.text_frame
tf4.word_wrap = True
tf4.margin_left = Inches(0.25)
tf4.margin_top = Inches(0.22)
tf4.margin_right = Inches(0.25)

p = tf4.paragraphs[0]
p.text = "工艺决胜相态 (Fe83.3Si4B8P4Cu0.7)"
p.font.name = FONT_ZH
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = COLOR_HEADING_BLUE
p.space_after = Pt(12)

bullets_s4 = [
    "快淬原态 (As-Q)：完全非晶，应力集中，Hc = 14.7 A/m",
    "常规退火 (NA)：内应力释放，晶化不均，Hc = 5.3 A/m",
    "磁场退火 (FA)：感生各向异性，Bs 提升至 1.74 T",
    "脉冲退火 300c：超细 10nm 晶，Bs 1.78 T，Hc 降至 1.6 A/m",
    "【严禁拼接】400c 状态 Bs 达 1.83 T 但 Hc 反弹至 2.4 A/m，绝不拼凑所谓“1.83T/1.6A/m”虚假神级样品！"
]
for idx, b in enumerate(bullets_s4):
    p = tf4.add_paragraph()
    p.text = "• " + b
    p.font.name = FONT_ZH
    p.font.size = Pt(20)
    if idx == 4:
        p.font.bold = True
        p.font.color.rgb = COLOR_ALERT_RED
    else:
        p.font.color.rgb = COLOR_DARK_TEXT
    p.space_after = Pt(12)

add_notes(s4, "【Slide 4 讲稿要点】同成分下退火演变生动展示了热处理对微观组织的重塑作用。重点强调 PCT 300 cycles 与 400 cycles 的物理指标差异，抨击部分综述和宣传中将 400c 的高 Bs 与 300c 的低 Hc 拼接为虚假神级样品的错误做法。")

# =============================================================
# Slide 5: Saturation Quantities & Density Traps (3 Clean Bullets)
# =============================================================
s5 = prs.slides.add_slide(blank_layout)
add_header(s5, "饱和物理量定义、测量方法与换算陷阱", takeaway="严格界定 Bs、Js 与 Ms 物理内涵，杜绝套用纯铁密度换算")

c1_s5 = add_card(s5, Inches(0.8), Inches(1.7), Inches(5.72), Inches(5.3))
tf5_1 = c1_s5.text_frame
tf5_1.word_wrap = True
tf5_1.margin_left = Inches(0.25)
tf5_1.margin_top = Inches(0.22)
tf5_1.margin_right = Inches(0.25)

p = tf5_1.paragraphs[0]
p.text = "三大饱和参量定义与测试口径"
p.font.name = FONT_ZH
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = COLOR_HEADING_BLUE
p.space_after = Pt(14)

bullets_s5_1 = [
    "Bs（饱和磁感应强度，T）：闭路宏观总磁通 B = J + μ0H，包含外场驱动贡献",
    "Js（磁极化强度，T）：材料自发磁化对磁通本征贡献，国标 GB/T 19345.1 验收基准量 Jm",
    "Ms / σs（比饱和磁化，emu/g）：开路微型试样 VSM 强场实测本征物理量",
    "【测试口径】 闭路环样工频测试不可与开路 VSM 强磁场直接无条件混用"
]
for idx, b in enumerate(bullets_s5_1):
    p = tf5_1.add_paragraph()
    p.text = "• " + b
    p.font.name = FONT_ZH
    p.font.size = Pt(20)
    p.font.color.rgb = COLOR_DARK_TEXT if idx < 3 else COLOR_NAV_BLUE
    if idx == 3:
        p.font.bold = True
    p.space_after = Pt(14)

c2_s5 = add_card(s5, Inches(6.8), Inches(1.7), Inches(5.72), Inches(5.3))
tf5_2 = c2_s5.text_frame
tf5_2.word_wrap = True
tf5_2.margin_left = Inches(0.25)
tf5_2.margin_top = Inches(0.22)
tf5_2.margin_right = Inches(0.25)

p = tf5_2.paragraphs[0]
p.text = "两大工程换算陷阱与防坑规范"
p.font.name = FONT_ZH
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = COLOR_ALERT_RED
p.space_after = Pt(14)

bullets_s5_2 = [
    "陷阱一（虚假密度）：非晶实测密度约 7.2 g/cm³；若套用纯铁 7.87 g/cm³ 换算，导出 Bs 虚高 7%~10%！",
    "陷阱二（开闭路混淆）：开路 VSM 施加 1~2 T 强场测极化极限，不可套用于工频 800 A/m 闭路",
    "【换算与自测规范】由 emu/g 换算 T 必须测真实骨架密度（课题组粉末统一用比重瓶测定）；闭路测试严格注明 Hm"
]
for idx, b in enumerate(bullets_s5_2):
    p = tf5_2.add_paragraph()
    p.text = "• " + b
    p.font.name = FONT_ZH
    p.font.size = Pt(20)
    if idx == 0:
        p.font.bold = True
        p.font.color.rgb = COLOR_ALERT_RED
    elif idx == 2:
        p.font.bold = True
        p.font.color.rgb = COLOR_NAV_BLUE
    else:
        p.font.color.rgb = COLOR_DARK_TEXT
    p.space_after = Pt(16)

add_notes(s5, "【Slide 5 讲稿要点】正本清源阐明电磁学三大参量：Bs 属于闭路宏观总磁通，Js 是本征磁极化（国标 GB/T 19345.1 验收基准量 Jm），Ms/σs 属于开路微观磁矩。重点警告纯铁密度换算陷阱，实测非晶密度在 7.18~7.35 g/cm³，套用 7.87 会导致 Bs 虚高 7%~10%。")

# =============================================================
# Slide 6: Coercivity Mechanisms & Log Scale
# =============================================================
s6 = prs.slides.add_slide(blank_layout)
add_header(s6, "矫顽力物理机理、跨数量级分布与对数坐标必要性", takeaway="畴壁钉扎阻力在不同微观构型下跨越两个数量级，对数坐标展示物理真实")

c1_s6 = add_card(s6, Inches(0.8), Inches(1.7), Inches(5.72), Inches(4.3))
tf6_1 = c1_s6.text_frame
tf6_1.word_wrap = True
tf6_1.margin_left = Inches(0.25)
tf6_1.margin_top = Inches(0.22)
tf6_1.margin_right = Inches(0.25)

p = tf6_1.paragraphs[0]
p.text = "非晶合金 · 磁弹性与内应力控制"
p.font.name = FONT_ZH
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = COLOR_HEADING_BLUE
p.space_after = Pt(14)

bullets_s6_1 = [
    "长程无磁晶各向异性，畴壁钉扎取决于微观急冷残余应力 σi",
    "理论关系：Hc ≈ 3λsσi / 2μ0Ms，受磁致伸缩系数 λs 主导",
    "铁硅硼非晶（1K101）λs 约 +27 ppm，退火后 Hc 稳定在 2~4 A/m",
    "零磁致伸缩体系（λs → 0）可大幅压低矫顽力"
]
for b in bullets_s6_1:
    p = tf6_1.add_paragraph()
    p.text = "• " + b
    p.font.name = FONT_ZH
    p.font.size = Pt(20)
    p.font.color.rgb = COLOR_DARK_TEXT
    p.space_after = Pt(12)

c2_s6 = add_card(s6, Inches(6.8), Inches(1.7), Inches(5.72), Inches(4.3))
tf6_2 = c2_s6.text_frame
tf6_2.word_wrap = True
tf6_2.margin_left = Inches(0.25)
tf6_2.margin_top = Inches(0.22)
tf6_2.margin_right = Inches(0.25)

p = tf6_2.paragraphs[0]
p.text = "纳米晶合金 · Herzer 无规各向异性"
p.font.name = FONT_ZH
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = COLOR_NAV_BLUE
p.space_after = Pt(14)

bullets_s6_2 = [
    "晶粒尺寸 D < Lex（约 35 nm），强交换耦合抵消局部各向异性",
    "各向异性满足六次方规律：⟨K⟩ ∝ D⁶，Hc 随晶粒尺寸剧烈变化",
    "两相补偿：纳米晶负磁致伸缩与非晶正磁致伸缩抵消，达成 Hc < 0.5 A/m",
    "退火超调导致晶粒粗化至 25 nm 时，Hc 暴增至 50~100 A/m"
]
for idx, b in enumerate(bullets_s6_2):
    p = tf6_2.add_paragraph()
    p.text = "• " + b
    p.font.name = FONT_ZH
    p.font.size = Pt(20)
    p.font.color.rgb = COLOR_DARK_TEXT if idx < 3 else COLOR_ALERT_RED
    p.space_after = Pt(12)

bot6 = add_card(s6, Inches(0.8), Inches(6.15), Inches(11.73), Inches(0.9), bg_color=COLOR_LIGHT_BG, border_color=COLOR_BORDER_BLUE)
tf6_b = bot6.text_frame
tf6_b.word_wrap = True
tf6_b.margin_left = Inches(0.25)
tf6_b.margin_top = Inches(0.12)
p = tf6_b.paragraphs[0]
p.text = "【对数坐标必要性】 Hc 跨越 0.5 至 100 A/m（两个数量级）。线性坐标会压缩抹平 1K107（0.5 A/m）与 1K101（2 A/m）的 4 倍关键物理差异！"
p.font.name = FONT_ZH
p.font.size = Pt(20)
p.font.bold = True
p.font.color.rgb = COLOR_NAV_BLUE

add_notes(s6, "【Slide 6 讲稿要点】阐释两种截然不同的物理本征机制：非晶态的磁弹性应力控制与纳米晶的 Herzer D^6 定律。解释为什么纳米晶能实现接近于零的饱和磁致伸缩（两相补偿效应），说明采用对数坐标的根本物理原因。")

# =============================================================
# Slide 7: Permeability Subsets & Audit (Wider card 4.83")
# =============================================================
s7 = prs.slides.add_slide(blank_layout)
add_header(s7, "磁导率的多子集分类与定义冲突审计", takeaway="严格区分 μi 与 1 kHz μe；审计扣留二级文献转录冲突数据")

if os.path.exists(FIG_P7):
    s7.shapes.add_picture(FIG_P7, Inches(0.8), Inches(1.65), Inches(6.6), Inches(5.35))

card_s7 = add_card(s7, Inches(7.70), Inches(1.65), Inches(4.83), Inches(5.35))
tf7 = card_s7.text_frame
tf7.word_wrap = True
tf7.margin_left = Inches(0.25)
tf7.margin_top = Inches(0.22)
tf7.margin_right = Inches(0.25)

p = tf7.paragraphs[0]
p.text = "工况子集界定与审计"
p.font.name = FONT_ZH
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = COLOR_HEADING_BLUE
p.space_after = Pt(14)

bullets_s7 = [
    "初始磁导率 μi：微弱场切线斜率，1K107 标杆高达 50,000",
    "交流有效磁导率 μe：1 kHz 阻抗响应，1K112 为 29,000，1K109 为 27,000",
    "电工硅钢对照：1 kHz 下仅 720，非晶纳米晶高出 15~40 倍",
    "【审计扣留】R26 标为 μi 而 R19 标为 μe 的 10,830 冲突点，坚决剔除出图！"
]
for idx, b in enumerate(bullets_s7):
    p = tf7.add_paragraph()
    p.text = "• " + b
    p.font.name = FONT_ZH
    p.font.size = Pt(20)
    if idx == 3:
        p.font.bold = True
        p.font.color.rgb = COLOR_ALERT_RED
    else:
        p.font.color.rgb = COLOR_DARK_TEXT
    p.space_after = Pt(14)

add_notes(s7, "【Slide 7 讲稿要点】重绘的磁导率图表放大到投影可读尺寸，左子集展示 1 kHz 交流有效磁导率 μe，右子集展示初始磁导率 μi。重点汇报独立审计工作：成功识别并剔除了 R26 与 R19 对同配方数值 10,830 的定义冲突点。")

# =============================================================
# Slide 8: 50Hz Loss Common Conditions (Wider card 4.83")
# =============================================================
s8 = prs.slides.add_slide(blank_layout)
add_header(s8, "损耗的严格同工况比较与跨形态混淆警示", takeaway="50 Hz 单片正弦波严格同批实测；带材工频损耗与磁粉芯高频损耗严禁混淆")

if os.path.exists(FIG_P8):
    s8.shapes.add_picture(FIG_P8, Inches(0.8), Inches(1.65), Inches(6.6), Inches(5.35))

card_s8 = add_card(s8, Inches(7.70), Inches(1.65), Inches(4.83), Inches(5.35))
tf8 = card_s8.text_frame
tf8.word_wrap = True
tf8.margin_left = Inches(0.25)
tf8.margin_top = Inches(0.22)
tf8.margin_right = Inches(0.25)

p = tf8.paragraphs[0]
p.text = "严格同工况基准与防混淆"
p.font.name = FONT_ZH
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = COLOR_HEADING_BLUE
p.space_after = Pt(14)

bullets_s8 = [
    "同工况同批实测：Kubota 2011 单片 50 Hz 正弦交流受控实测",
    "1K109 成分核实：仅对应 Fe85Si2B8P4Cu1；原表印刷错误行已剔除",
    "饱和极限约束：1K101 饱和磁感 1.56 T，1.7 T 发生深度饱和未测",
    "【严禁跨界换算】带材工频损耗 (W/kg) 与磁粉芯高频损耗 (kW/m³) 严禁换算！"
]
for idx, b in enumerate(bullets_s8):
    p = tf8.add_paragraph()
    p.text = "• " + b
    p.font.name = FONT_ZH
    p.font.size = Pt(20)
    if idx == 3:
        p.font.bold = True
        p.font.color.rgb = COLOR_ALERT_RED
    else:
        p.font.color.rgb = COLOR_DARK_TEXT
    p.space_after = Pt(14)

add_notes(s8, "【Slide 8 讲稿要点】核对并澄清 1K109 在损耗图中的具体成分仅为 Fe85Si2B8P4Cu1 单一真实配方，原表第二行印刷错误行已审计剔除。1.5 T 下新型纳米晶仅 0.24~0.25 W/kg，远低于取向硅钢；严格设立带材与磁粉芯的量纲隔离防火墙。")

# =============================================================
# Slide 9: Orthogonal Selection Matrix & Research Linkage
# =============================================================
s9 = prs.slides.add_slide(blank_layout)
add_header(s9, "正交选材矩阵与本课题组研究衔接", takeaway="坚决拒绝伪加权综合打分；以 1K101 与 1K107 支撑脉冲放电粉末雾化实验")

c1_s9 = add_card(s9, Inches(0.8), Inches(1.7), Inches(5.72), Inches(5.3))
tf9_1 = c1_s9.text_frame
tf9_1.word_wrap = True
tf9_1.margin_left = Inches(0.25)
tf9_1.margin_top = Inches(0.22)
tf9_1.margin_right = Inches(0.25)

p = tf9_1.paragraphs[0]
p.text = "真实工况驱动的正交选材决策"
p.font.name = FONT_ZH
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = COLOR_HEADING_BLUE
p.space_after = Pt(14)

bullets_s9_1 = [
    "拒绝伪综合评分：软磁材料无通用万能最优，加权打分属伪科学",
    "工频大容量配电：优先选用 1K101 非晶（低成本、低空载损耗）",
    "特种高磁感节能：选用 1K109 / 1K112 纳米晶前沿路线",
    "高频滤波与弱场屏蔽：选用 1K107 纳米晶（超高导磁、超低矫顽力）",
    "兆赫级高频微型化：必须转向绝缘包覆金属磁粉芯（SMC）"
]
for idx, b in enumerate(bullets_s9_1):
    p = tf9_1.add_paragraph()
    p.text = "• " + b
    p.font.name = FONT_ZH
    p.font.size = Pt(20)
    p.font.color.rgb = COLOR_ALERT_RED if idx == 0 else COLOR_DARK_TEXT
    if idx == 0:
        p.font.bold = True
    p.space_after = Pt(12)

c2_s9 = add_card(s9, Inches(6.8), Inches(1.7), Inches(5.72), Inches(5.3))
tf9_2 = c2_s9.text_frame
tf9_2.word_wrap = True
tf9_2.margin_left = Inches(0.25)
tf9_2.margin_top = Inches(0.22)
tf9_2.margin_right = Inches(0.25)

p = tf9_2.paragraphs[0]
p.text = "紧密衔接北航课题组在研方向"
p.font.name = FONT_ZH
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = COLOR_NAV_BLUE
p.space_after = Pt(14)

bullets_s9_2 = [
    "母合金基准选型：采购安泰 1K101 商业带材，标定脉冲放电丝爆能量效率与气化规律（[D1] 刘车凯博士论文）",
    "微合金化析晶调控：引入 1K107 前驱体（含 Nb/Cu），研究超快激冷下的原位纳米相成核抑制机理",
    "【价值闭环】 从宏观带材本征物性，直接指导微观粉末非晶化与微晶化制备工艺优化"
]
for idx, b in enumerate(bullets_s9_2):
    p = tf9_2.add_paragraph()
    p.text = "• " + b
    p.font.name = FONT_ZH
    p.font.size = Pt(20)
    p.font.color.rgb = COLOR_NAV_BLUE if idx == 2 else COLOR_DARK_TEXT
    if idx == 2:
        p.font.bold = True
    p.space_after = Pt(14)

add_notes(s9, "【Slide 9 讲稿要点】构建正交决策体系，坚决拒绝伪综合打分。右侧深度绑定课题组刘车凯博士学位论文 [D1]，阐述 1K101 基准与 1K107 微合金化对脉冲放电丝爆雾化制粉的关键支撑。")

# =============================================================
# Slide 10: Data Gaps & Next Steps
# =============================================================
s10 = prs.slides.add_slide(blank_layout)
add_header(s10, "真实数据缺口与后续实验验证计划", takeaway="直面科研未解盲区，以 GB/T 19346.1 规范与三步闭环推进实验")

c1_s10 = add_card(s10, Inches(0.8), Inches(1.7), Inches(5.72), Inches(5.3))
tf10_1 = c1_s10.text_frame
tf10_1.word_wrap = True
tf10_1.margin_left = Inches(0.25)
tf10_1.margin_top = Inches(0.22)
tf10_1.margin_right = Inches(0.25)

p = tf10_1.paragraphs[0]
p.text = "确证的四大数据缺口"
p.font.name = FONT_ZH
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = COLOR_HEADING_BLUE
p.space_after = Pt(14)

bullets_s10_1 = [
    "1K106-D 磁性能缺失：国标仅有成分，公开发表文献缺失电磁数据",
    "1K111-D 原始文献缺失：二级综述提及，未能唯一定位一级学术论文",
    "高频交流损耗稀缺：跨牌号高频同工况数据库极度分散",
    "原态粉末本征磁性未知：脉冲放电制备微米粉末磁化性能亟待自测"
]
for idx, b in enumerate(bullets_s10_1):
    p = tf10_1.add_paragraph()
    p.text = "• " + b
    p.font.name = FONT_ZH
    p.font.size = Pt(20)
    p.font.color.rgb = COLOR_ALERT_RED if idx == 3 else COLOR_DARK_TEXT
    p.space_after = Pt(14)

c2_s10 = add_card(s10, Inches(6.8), Inches(1.7), Inches(5.72), Inches(5.3))
tf10_2 = c2_s10.text_frame
tf10_2.word_wrap = True
tf10_2.margin_left = Inches(0.25)
tf10_2.margin_top = Inches(0.22)
tf10_2.margin_right = Inches(0.25)

p = tf10_2.paragraphs[0]
p.text = "课题组三步闭环实验计划"
p.font.name = FONT_ZH
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = COLOR_NAV_BLUE
p.space_after = Pt(14)

bullets_s10_2 = [
    "Step 1 规范测试 SOP：严格执行 GB/T 19346.1 闭路环样测试；粉末比重瓶精确测真实骨架密度",
    "Step 2 热学窗口标定：开展 DSC 与原位 XRD，标定 Tg, Tx1, Tx2 结晶温区",
    "Step 3 交流损耗分离：实测复数磁导率谱，精确分离磁滞、经典涡流与反常附加损耗"
]
for idx, b in enumerate(bullets_s10_2):
    p = tf10_2.add_paragraph()
    p.text = "• " + b
    p.font.name = FONT_ZH
    p.font.size = Pt(20)
    p.font.color.rgb = COLOR_NAV_BLUE if idx == 2 else COLOR_DARK_TEXT
    if idx == 2:
        p.font.bold = True
    p.space_after = Pt(14)

add_notes(s10, "【Slide 10 讲稿要点】诚实总结四大真实数据盲区，并制定严密的闭环三步走计划，体现北航实事求是的严谨科研作风。")

prs.save(OUT_PPTX)
print(f"Successfully generated revised PPTX deck: {OUT_PPTX}")
