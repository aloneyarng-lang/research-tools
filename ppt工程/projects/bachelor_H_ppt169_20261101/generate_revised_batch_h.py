# -*- coding: utf-8 -*-
import os

OUTPUT_DIR = r"C:\Users\alone\OneDrive\Desktop\tools\projects\bachelor_H_ppt169_20261101\svg_output"

def build_svg(kicker, title, pagenum, source_note, content_xml):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" data-pptx-page-role="content" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <rect id="TopAccentBar" data-pptx-role="decoration" x="0" y="0" width="1280" height="8" fill="#0352A4"/>
  
  <!-- Header & Logo -->
  <g id="Header" data-pptx-role="header" data-pptx-bounds="60 20 1160 100">
    <text x="60" y="50" font-size="22" font-weight="bold" fill="#0352A4" letter-spacing="1">{kicker}</text>
    <text x="60" y="94" font-size="40" font-weight="bold" fill="#0F172A">{title}</text>
    <line x1="60" y1="114" x2="1220" y2="114" stroke="#CBD5E1" stroke-width="1.5"/>
    <image href="../images/buaa_logo.png" x="1060" y="24" width="160" height="36" preserveAspectRatio="xMidYMid meet"/>
  </g>

{content_xml}

  <!-- Footer Info & Source Footnote -->
  <g id="Footer" data-pptx-bounds="60 660 1160 40">
    <text x="60" y="685" font-size="20" fill="#64748B">{source_note} · 北航毕设材料选型论证</text>
    <text x="1120" y="685" font-size="20" font-weight="bold" fill="#0352A4">第 {pagenum} 页</text>
  </g>
</svg>"""

slides = {}

# ==========================================
# H1_01: 核心论断与开场收束
# ==========================================
slides["H1_01_conclusion_opening_thesis.svg"] = (
    "候选稿 H1-01 · 选型核心论断与开场收束",
    "推荐Fe-Si-B体系的根本逻辑：单相基线与工艺解耦",
    "1",
    "来源核验：Liu et al., JMPT 333 (2024) 118610; 事实库 F001, F008",
    """  <!-- Top Core Takeaway Box -->
  <g id="TakeawayBox" data-pptx-bounds="60 135 1160 115">
    <rect x="60" y="135" width="1160" height="115" rx="6" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
    <rect x="60" y="135" width="10" height="115" fill="#0352A4"/>
    <text x="90" y="178" font-size="28" font-weight="bold" fill="#C00000">核心研判：<tspan fill="#0F172A">本科毕设条带放电制粉首选 </tspan><tspan fill="#0352A4">Fe78Si9B13 (1K101)</tspan><tspan fill="#0F172A"> 为主线基准。</tspan></text>
    <text x="90" y="222" font-size="28" fill="#334155">首要任务是解耦电极放电物理参量，避免多元合金相变干扰。</text>
  </g>

  <!-- Left Column: Academic Rationale -->
  <g id="LeftCol" data-pptx-bounds="60 275 565 375">
    <rect x="60" y="275" width="565" height="375" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="60" y="275" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="80" y="308" font-size="24" font-weight="bold" fill="#0352A4">学术研究逻辑：为什么不首选多元系？</text>
    
    <text x="84" y="360" font-size="28" font-weight="bold" fill="#0F172A">1. 变量正交解耦需求</text>
    <text x="84" y="400" font-size="28" fill="#334155">放电涉及等离子体与激冷破碎，<tspan x="84" dy="40">固定单一成分方能科学归因规律。</tspan></text>

    <text x="84" y="495" font-size="28" font-weight="bold" fill="#0F172A">2. 避免前驱体伪优势</text>
    <text x="84" y="535" font-size="28" fill="#334155">CuNb未经专用快热退火无纳米晶，<tspan x="84" dy="40">盲目采用增加烧损与氧化风险。</tspan></text>
  </g>

  <!-- Right Column: Evidence & Verification Boundaries -->
  <g id="RightCol" data-pptx-bounds="655 275 565 375">
    <rect x="655" y="275" width="565" height="375" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="655" y="275" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="675" y="308" font-size="24" font-weight="bold" fill="#0352A4">实证支撑与事实核验依据 [F001-F008]</text>

    <text x="680" y="360" font-size="28" font-weight="bold" fill="#0F172A">同工况直接实测证据链 (JMPT 2024)：</text>
    <text x="680" y="400" font-size="28" fill="#334155">• 商业薄带：成熟1K101供料稳定；</text>
    <text x="680" y="440" font-size="28" fill="#334155">• 放电微粉：XRD呈现典型非晶包；</text>
    <text x="680" y="480" font-size="28" fill="#334155">• 能量调控：1.08~2.52 mJ调控D50。</text>

    <text x="680" y="535" font-size="28" font-weight="bold" fill="#0F172A">同流程粉芯损耗客观对比：</text>
    <text x="680" y="575" font-size="28" fill="#334155">FeSiB损耗 <tspan font-weight="bold" fill="#0352A4">59.1</tspan>，<tspan x="680" dy="38">优于CuNb的 </tspan><tspan font-weight="bold">70.1 mW/cm³</tspan>。</text>
  </g>"""
)

# ==========================================
# H1_02: 核心科学问题界定
# ==========================================
slides["H1_02_research_questions_decoupling.svg"] = (
    "候选稿 H1-02 · 核心研究问题界定",
    "脉冲放电制粉科学问题：电极放电物理 vs 合金相变",
    "2",
    "方法论依据：多物理场正交解耦原则 · 事实库 F002-F004",
    """  <!-- Left: Core Questions -->
  <g id="QuestionsCol" data-pptx-bounds="60 135 565 515">
    <rect x="60" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="60" y="135" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="80" y="168" font-size="24" font-weight="bold" fill="#0352A4">课题两大核心科学问题 (聚焦物理本质)</text>

    <text x="84" y="225" font-size="28" font-weight="bold" fill="#0352A4">Q1: 放电单脉冲能量与粒度调控</text>
    <text x="84" y="265" font-size="28" fill="#334155">• 条带端部电弧击穿与等离子体膨胀；</text>
    <text x="84" y="305" font-size="28" fill="#334155">• 单能 E 决定微熔滴初生尺寸；</text>
    <text x="84" y="345" font-size="28" fill="#334155">• 调控输入能量实现 D50 可预测控制。</text>

    <line x1="84" y1="380" x2="600" y2="380" stroke="#CBD5E1" stroke-width="1"/>

    <text x="84" y="425" font-size="28" font-weight="bold" fill="#0352A4">Q2: 水介质急冷与表面原位钝化</text>
    <text x="84" y="465" font-size="28" fill="#334155">• 水介质冷速高达 10⁶~10⁷ K/s；</text>
    <text x="84" y="505" font-size="28" fill="#334155">• 抑制晶核析出，保持非晶弥散相；</text>
    <text x="84" y="545" font-size="28" fill="#334155">• 微滴表面轻度水解形成原位绝缘层。</text>
  </g>

  <!-- Right: Decoupling Strategy -->
  <g id="DecoupleCol" data-pptx-bounds="655 135 565 515">
    <rect x="655" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="655" y="135" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="675" y="168" font-size="24" font-weight="bold" fill="#0352A4">参量解耦策略：为什么必须固定FeSiB？</text>

    <text x="680" y="225" font-size="28" font-weight="bold" fill="#C00000">1. 严禁放电参量与合金成分双重漂移</text>
    <text x="680" y="265" font-size="28" fill="#334155">放电制粉本身包含极多耦合变量：<tspan x="680" dy="40">电压、脉宽、电流、间隙介质流速；</tspan><tspan x="680" dy="40">若再更换合金成分，结果将失去归因。</tspan></text>

    <text x="680" y="395" font-size="28" font-weight="bold" fill="#0F172A">2. 确立清晰可重复的物理基线</text>
    <text x="680" y="435" font-size="28" fill="#334155">固定Fe78Si9B13建立直接映射：<tspan x="680" dy="40" font-weight="bold" fill="#0352A4">单脉冲能量 (mJ) → 平均粒径 D50 (μm)</tspan></text>

    <rect x="680" y="520" width="515" height="95" rx="4" fill="#FEF2F2" stroke="#FCA5A5" stroke-width="1"/>
    <text x="696" y="558" font-size="24" font-weight="bold" fill="#B91C1C">毕设准则：</text>
    <text x="696" y="592" font-size="24" fill="#7F1D1D">先摸清放电物理规律，再谈成分升级！</text>
  </g>"""
)

# ==========================================
# H1_03: 基线选择四大依据
# ==========================================
slides["H1_03_fesib_baseline_four_rationales.svg"] = (
    "候选稿 H1-03 · 基线选择现实依据",
    "首选Fe78Si9B13基线体系的四大现实依据与实验保障",
    "3",
    "规范依据：GB/T 15019-2017 · JMPT 2024 · 事实库 F001-F005",
    """  <!-- 4 Feature Cards Layout: 2x2 Grid -->
  <!-- Card 1 -->
  <g id="Card1" data-pptx-bounds="60 135 565 240">
    <rect x="60" y="135" width="565" height="240" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="60" y="135" width="565" height="46" rx="6" fill="#EBF3FB"/>
    <text x="80" y="167" font-size="24" font-weight="bold" fill="#0352A4">1. 原料供应链成熟，杜绝源头缺陷</text>
    <text x="84" y="218" font-size="28" font-weight="bold" fill="#0F172A">国标标准规范牌号 (1K101)</text>
    <text x="84" y="258" font-size="28" fill="#334155">• 商业薄带厚度约30 μm，公差极小；</text>
    <text x="84" y="298" font-size="28" fill="#334155">• 连续送料顺畅，无自铸棒材缩孔；</text>
    <text x="84" y="338" font-size="24" fill="#64748B">依据：GB/T 15019 标准工业薄带供应</text>
  </g>

  <!-- Card 2 -->
  <g id="Card2" data-pptx-bounds="655 135 565 240">
    <rect x="655" y="135" width="565" height="240" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="655" y="135" width="565" height="46" rx="6" fill="#EBF3FB"/>
    <text x="675" y="167" font-size="24" font-weight="bold" fill="#0352A4">2. 放电制粉完全同工艺直接文献闭环</text>
    <text x="680" y="218" font-size="28" font-weight="bold" fill="#0F172A">水介质放电实测验证 (JMPT 2024)</text>
    <text x="680" y="258" font-size="28" fill="#334155">• 条带正极+旋转石墨负极+纯水；</text>
    <text x="680" y="298" font-size="28" fill="#334155">• 成功制出 3~6 μm 高球形度微球；</text>
    <text x="680" y="338" font-size="24" fill="#64748B">依据：JMPT 333 (2024) 118610 [F001]</text>
  </g>

  <!-- Card 3 -->
  <g id="Card3" data-pptx-bounds="60 410 565 240">
    <rect x="60" y="410" width="565" height="240" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="60" y="410" width="565" height="46" rx="6" fill="#EBF3FB"/>
    <text x="80" y="442" font-size="24" font-weight="bold" fill="#0352A4">3. 热力学高非晶形成能力与稳定性</text>
    <text x="84" y="493" font-size="28" font-weight="bold" fill="#0F172A">深共晶成分抗析晶驱动力充沛</text>
    <text x="84" y="533" font-size="28" fill="#334155">• 液相流动性佳，微滴表面张力均一；</text>
    <text x="84" y="573" font-size="28" fill="#334155">• 水介质冷速下保持非晶弥散相；</text>
    <text x="84" y="613" font-size="24" fill="#64748B">依据：XRD未见尖锐晶化峰 [F005]</text>
  </g>

  <!-- Card 4 -->
  <g id="Card4" data-pptx-bounds="655 410 565 240">
    <rect x="655" y="410" width="565" height="240" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="655" y="410" width="565" height="46" rx="6" fill="#EBF3FB"/>
    <text x="675" y="442" font-size="24" font-weight="bold" fill="#0352A4">4. 校内基础表征链路清晰可验证</text>
    <text x="680" y="493" font-size="28" font-weight="bold" fill="#0F172A">基础测试闭环可直接比对评价</text>
    <text x="680" y="533" font-size="28" fill="#334155">• XRD弥散峰、DSC特征温度Tx完备；</text>
    <text x="680" y="573" font-size="28" fill="#334155">• 室温VSM磁滞回线基线指标明确；</text>
    <text x="680" y="613" font-size="24" fill="#64748B">依据：JMPT 2024 Fig.5 磁滞回线对照</text>
  </g>"""
)

# ==========================================
# H1_04: JMPT实证数据提取
# ==========================================
slides["H1_04_jmpt_discharge_evidence_chain.svg"] = (
    "候选稿 H1-04 · 直接实证数据提取",
    "JMPT 2024 条带放电制粉工艺参数与粒径调控定量规律",
    "4",
    "数据来源：Liu et al., JMPT 333 (2024) 118610 · Table 1 &amp; Fig. 2 · 事实库 F002-F003",
    """  <!-- Left: Structured Data Table -->
  <g id="TableBox" data-pptx-bounds="60 135 565 515">
    <rect x="60" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="60" y="135" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="80" y="168" font-size="24" font-weight="bold" fill="#0352A4">Fe78Si9B13 实测放电电参及粒度 [F003]</text>

    <!-- Table Header -->
    <rect x="75" y="195" width="535" height="46" fill="#0352A4" rx="4"/>
    <text x="90" y="228" font-size="24" font-weight="bold" fill="#FFFFFF">单脉冲能量</text>
    <text x="245" y="228" font-size="24" font-weight="bold" fill="#FFFFFF">放电电参</text>
    <text x="390" y="228" font-size="24" font-weight="bold" fill="#FFFFFF">D50 粒径</text>
    <text x="495" y="228" font-size="24" font-weight="bold" fill="#FFFFFF">D99</text>

    <!-- Row 1 -->
    <text x="90" y="278" font-size="28" font-weight="bold" fill="#0F172A">1.08 mJ</text>
    <text x="245" y="278" font-size="28" fill="#334155">20V, 9A, 6μs</text>
    <text x="390" y="278" font-size="28" font-weight="bold" fill="#0352A4">3.9 μm</text>
    <text x="495" y="278" font-size="28" fill="#64748B">12.5</text>
    <line x1="75" y1="295" x2="610" y2="295" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 2 -->
    <text x="90" y="340" font-size="28" font-weight="bold" fill="#0F172A">1.56 mJ</text>
    <text x="245" y="340" font-size="28" fill="#334155">20V, 13A, 6μs</text>
    <text x="390" y="340" font-size="28" font-weight="bold" fill="#0352A4">4.5 μm</text>
    <text x="495" y="340" font-size="28" fill="#64748B">14.3</text>
    <line x1="75" y1="357" x2="610" y2="357" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 3 -->
    <text x="90" y="402" font-size="28" font-weight="bold" fill="#0F172A">1.98 mJ</text>
    <text x="245" y="402" font-size="28" fill="#334155">20V, 16.5A</text>
    <text x="390" y="402" font-size="28" font-weight="bold" fill="#0352A4">5.0 μm</text>
    <text x="495" y="402" font-size="28" fill="#64748B">15.8</text>
    <line x1="75" y1="419" x2="610" y2="419" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 4 -->
    <text x="90" y="464" font-size="28" font-weight="bold" fill="#0F172A">2.52 mJ</text>
    <text x="245" y="464" font-size="28" fill="#334155">20V, 21A</text>
    <text x="390" y="464" font-size="28" font-weight="bold" fill="#0352A4">5.9 μm</text>
    <text x="495" y="464" font-size="28" fill="#64748B">17.7</text>
    <line x1="75" y1="481" x2="610" y2="481" stroke="#E2E8F0" stroke-width="1"/>

    <text x="84" y="535" font-size="22" fill="#334155">条件：条带正极，旋转石墨负极，水介质连续送料。</text>
    <text x="84" y="570" font-size="22" fill="#334155">能量定义：单脉冲积分 E = ∫u·i dt (电源300W)。</text>
    <text x="84" y="605" font-size="20" fill="#64748B">注：D99为累计体积分数99%名义上限，非绝对最大值。</text>
  </g>

  <!-- Right: Mechanism & Boundary Rules -->
  <g id="RulesBox" data-pptx-bounds="655 135 565 515">
    <rect x="655" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="655" y="135" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="675" y="168" font-size="24" font-weight="bold" fill="#0352A4">物理机制与数据使用边界约束</text>

    <text x="680" y="225" font-size="28" font-weight="bold" fill="#0F172A">1. 能量与粒度呈单调控制关系</text>
    <text x="680" y="265" font-size="28" fill="#334155">脉冲单能自 1.08 增至 2.52 mJ，<tspan x="680" dy="40">中位粒径 D50 自 3.9 增至 5.9 μm，</tspan><tspan x="680" dy="40">证实调节放电参数实现粒度可控。</tspan></text>

    <text x="680" y="395" font-size="28" font-weight="bold" fill="#0F172A">2. 结构保持度：未见结晶峰</text>
    <text x="680" y="435" font-size="28" fill="#334155">2.52 mJ 工况下 XRD 仍呈弥散包，<tspan x="680" dy="40">水介质急冷有效抑制组织晶化。</tspan></text>

    <rect x="680" y="515" width="515" height="110" rx="4" fill="#FEF2F2" stroke="#FCA5A5" stroke-width="1"/>
    <text x="696" y="552" font-size="24" font-weight="bold" fill="#B91C1C">严正边界提示 (防数据误用)：</text>
    <text x="696" y="586" font-size="22" fill="#7F1D1D">① 文献 20V 为放电维持电压，非开路电压；</text>
    <text x="696" y="614" font-size="22" fill="#7F1D1D">② 用户 70V 为电源峰值，需独立标定！</text>
  </g>"""
)

# ==========================================
# H1_05: 损耗对比辨析
# ==========================================
slides["H1_05_core_loss_comparison_scientific_critique.svg"] = (
    "候选稿 H1-05 · 核心数据科学辨析",
    "同流程粉芯损耗对比辨析：非晶实测与纳米晶概念纠偏",
    "5",
    "数据核验：JMPT 333 (2024) 118610 · Fig. 5f · 事实库 F006-F008",
    """  <!-- Top: The Verified Data Display -->
  <g id="DataDisplay" data-pptx-bounds="60 135 1160 125">
    <rect x="60" y="135" width="1160" height="125" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <text x="80" y="168" font-size="24" font-weight="bold" fill="#0352A4">同工艺粉芯实测体积损耗 Pcv 对照 (测试条件：100 kHz, 50 mT · JMPT Fig.5f)</text>

    <!-- 3 Data Blocks -->
    <rect x="80" y="185" width="350" height="60" rx="4" fill="#FFFFFF" stroke="#0352A4" stroke-width="2"/>
    <text x="96" y="222" font-size="24" font-weight="bold" fill="#0352A4">FeSiB-SS (非晶): <tspan font-size="28">59.1</tspan> mW/cm³</text>

    <rect x="465" y="185" width="350" height="60" rx="4" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
    <text x="481" y="222" font-size="24" font-weight="bold" fill="#0F172A">FeSiBCuNb-SS: <tspan font-size="28">70.1</tspan> mW/cm³</text>

    <rect x="850" y="185" width="350" height="60" rx="4" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
    <text x="866" y="222" font-size="24" font-weight="bold" fill="#64748B">FeSi-SS(晶态): 122.6</text>
  </g>

  <!-- Left: What It Proves -->
  <g id="ProveCol" data-pptx-bounds="60 280 565 370">
    <rect x="60" y="280" width="565" height="370" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="60" y="280" width="565" height="46" rx="6" fill="#EBF3FB"/>
    <text x="80" y="312" font-size="24" font-weight="bold" fill="#0352A4">该数据在科学上证实了什么？</text>

    <text x="84" y="365" font-size="28" font-weight="bold" fill="#0F172A">1. 放电非晶微粉具备实用价值</text>
    <text x="84" y="405" font-size="28" fill="#334155">• 100 kHz 下仅 59.1 mW/cm³ 损耗，<tspan x="84" dy="40">比晶态硅钢粉芯损耗降低超 50%；</tspan><tspan x="84" dy="40">• 证实微粉具备高频涡流阻隔效果。</tspan></text>

    <text x="84" y="535" font-size="28" font-weight="bold" fill="#0F172A">2. 未退火态下 Cu/Nb 无优势</text>
    <text x="84" y="575" font-size="28" fill="#334155">• 未析晶退火，CuNb 损耗为 70.1；<tspan x="84" dy="40">• 论证结论：未退火时 CuNb 无收益。</tspan></text>
  </g>

  <!-- Right: What It Does NOT Prove -->
  <g id="NotProveCol" data-pptx-bounds="655 280 565 370">
    <rect x="655" y="280" width="565" height="370" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="655" y="280" width="565" height="46" rx="6" fill="#FEE2E2"/>
    <text x="675" y="312" font-size="24" font-weight="bold" fill="#B91C1C">该数据绝对不能曲解或夸大什么？</text>

    <text x="680" y="365" font-size="28" font-weight="bold" fill="#B91C1C">1. 严禁称 FeSiB 普适超越 FINEMET</text>
    <text x="680" y="405" font-size="28" fill="#334155">• 文中 CuNb-SS 为纯非晶粉末；<tspan x="680" dy="40">• FINEMET 超低损耗依赖析晶退火；</tspan><tspan x="680" dy="40">• 不可用前驱体否定退火纳米晶。</tspan></text>

    <text x="680" y="535" font-size="28" font-weight="bold" fill="#B91C1C">2. 严禁跨物理状态直接排名</text>
    <text x="680" y="575" font-size="28" fill="#334155">• 粉芯含胶有气孔，磁导率约 28；<tspan x="680" dy="40">• 不可与致密带材混排横向排名。</tspan></text>
  </g>"""
)

# ==========================================
# H1_06: 多元微合金化工程风险
# ==========================================
slides["H1_06_multicomponent_risks_for_undergrad.svg"] = (
    "候选稿 H1-06 · 实验工程风险分析",
    "多元微合金化对本科放电制粉实验的工程风险传导机制",
    "6",
    "事实依据：Liu et al., JMST 170 (2024) 33-46 · 事实库 F009-F010",
    """  <!-- 3 Risk Columns -->
  <!-- Col 1 -->
  <g id="Risk1" data-pptx-bounds="60 135 365 515">
    <rect x="60" y="135" width="365" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="60" y="135" width="365" height="46" rx="6" fill="#FEE2E2"/>
    <text x="76" y="167" font-size="22" font-weight="bold" fill="#B91C1C">风险 1：选择性烧损</text>

    <text x="76" y="225" font-size="26" font-weight="bold" fill="#0F172A">元素蒸发导致成分失真</text>
    <text x="76" y="265" font-size="26" fill="#334155">• 等离子体达数千度；</text>
    <text x="76" y="305" font-size="26" fill="#334155">• P/C等低沸点易挥发；</text>
    <text x="76" y="345" font-size="26" fill="#334155">• 微粉成分偏离母带；</text>
    <text x="76" y="385" font-size="26" fill="#334155">• JMST证实轻元素漂移。</text>

    <rect x="76" y="440" width="333" height="175" rx="4" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="90" y="480" font-size="22" font-weight="bold" fill="#C00000">本科后果：</text>
    <text x="90" y="520" font-size="22" fill="#7F1D1D">粉末实际成分未知，<tspan x="90" dy="32">实验丧失科学归因基础。</tspan></text>
  </g>

  <!-- Col 2 -->
  <g id="Risk2" data-pptx-bounds="457 135 365 515">
    <rect x="457" y="135" width="365" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="457" y="135" width="365" height="46" rx="6" fill="#FEE2E2"/>
    <text x="473" y="167" font-size="22" font-weight="bold" fill="#B91C1C">风险 2：轻元素表征壁垒</text>

    <text x="473" y="225" font-size="26" font-weight="bold" fill="#0F172A">校内设备难以精确检出</text>
    <text x="473" y="265" font-size="26" fill="#334155">• EDS对轻元素误差极大；</text>
    <text x="473" y="305" font-size="26" fill="#334155">• JMST明确EDS不可定量；</text>
    <text x="473" y="345" font-size="26" fill="#334155">• 必须借助专用分析仪；</text>
    <text x="473" y="385" font-size="26" fill="#334155">• 本科缺乏相应机时经费。</text>

    <rect x="473" y="440" width="333" height="175" rx="4" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="487" y="480" font-size="22" font-weight="bold" fill="#C00000">本科后果：</text>
    <text x="487" y="520" font-size="22" fill="#7F1D1D">缺乏权威成分凭证，<tspan x="487" dy="32">数据可信度存疑。</tspan></text>
  </g>

  <!-- Col 3 -->
  <g id="Risk3" data-pptx-bounds="855 135 365 515">
    <rect x="855" y="135" width="365" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="855" y="135" width="365" height="46" rx="6" fill="#EBF3FB"/>
    <text x="871" y="167" font-size="22" font-weight="bold" fill="#0352A4">基线优势：Fe-Si-B稳健</text>

    <text x="871" y="225" font-size="26" font-weight="bold" fill="#0F172A">三元共晶超宽工艺窗口</text>
    <text x="871" y="265" font-size="26" fill="#334155">• 仅含三元素，熔沸匹配；</text>
    <text x="871" y="305" font-size="26" fill="#334155">• 无微量添加剂复杂反应；</text>
    <text x="871" y="345" font-size="26" fill="#334155">• 单相非晶抗析晶容限高；</text>
    <text x="871" y="385" font-size="26" fill="#334155">• 实验方案可重复性极好。</text>

    <rect x="871" y="440" width="333" height="175" rx="4" fill="#FFFFFF" stroke="#0352A4" stroke-width="1.5"/>
    <text x="885" y="480" font-size="22" font-weight="bold" fill="#0352A4">研判收束：</text>
    <text x="885" y="520" font-size="22" fill="#0F172A">Fe-Si-B是本科唯一能把控<tspan x="885" dy="32">“制粉-物性”全闭环路线。</tspan></text>
  </g>"""
)

# ==========================================
# H1_07: 升级边界Ⅰ Cu-Nb
# ==========================================
slides["H1_07_upgrade_boundary_cunb_finemet.svg"] = (
    "候选稿 H1-07 · 升级边界与准入判决Ⅰ",
    "适用边界与升级判决Ⅰ：何时可转向 FINEMET (Cu-Nb系)？",
    "7",
    "机制溯源：Yoshizawa 1990 · JMPT 2024 · 事实库 F011",
    """  <!-- Left: 3 Hard Preconditions -->
  <g id="PrecondCol" data-pptx-bounds="60 135 565 515">
    <rect x="60" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="60" y="135" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="80" y="168" font-size="24" font-weight="bold" fill="#0352A4">升级至 Cu-Nb 路线的必备充要前提</text>

    <text x="84" y="225" font-size="28" font-weight="bold" fill="#0352A4">门槛 1：具备超纯气氛精密退火炉</text>
    <text x="84" y="265" font-size="28" fill="#334155">• FINEMET需在 ~550℃ 保温约1小时；</text>
    <text x="84" y="305" font-size="28" fill="#334155">• 微米级微粉比表面极大，<tspan x="84" dy="38">普通管式炉极易氧化烧结结块。</tspan></text>

    <text x="84" y="390" font-size="28" font-weight="bold" fill="#0352A4">门槛 2：聚焦纳米晶析出动力学</text>
    <text x="84" y="430" font-size="28" fill="#334155">• Cu促进形核，Nb钉扎锁定~10nm；</text>
    <text x="84" y="470" font-size="28" fill="#334155">• 必须具备TEM纳米晶观测条件<tspan x="84" dy="38">与DSC两段析晶精确动力学分析。</tspan></text>

    <rect x="84" y="505" width="515" height="115" rx="4" fill="#FEF2F2" stroke="#FCA5A5" stroke-width="1"/>
    <text x="96" y="542" font-size="24" font-weight="bold" fill="#B91C1C">判定准则：</text>
    <text x="96" y="578" font-size="22" fill="#7F1D1D">若无精密退火设备，CuNb放电态无任何优势，<tspan x="96" dy="28">徒增材料成本与Nb烧损未知风险！</tspan></text>
  </g>

  <!-- Right: Decision Paths -->
  <g id="PathCol" data-pptx-bounds="655 135 565 515">
    <rect x="655" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="655" y="135" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="675" y="168" font-size="24" font-weight="bold" fill="#0352A4">本科课题阶段性决策路径</text>

    <rect x="680" y="210" width="515" height="185" rx="4" fill="#FFFFFF" stroke="#0352A4" stroke-width="2"/>
    <text x="696" y="250" font-size="26" font-weight="bold" fill="#0352A4">主线推荐：Fe78Si9B13 独挑大梁</text>
    <text x="696" y="290" font-size="26" fill="#334155">• 专注放电间隙与单脉冲能量调控；</text>
    <text x="696" y="330" font-size="26" fill="#334155">• 实验变量最纯净，按期闭环性最高；</text>
    <text x="696" y="370" font-size="24" font-weight="bold" fill="#059669">✓ 学术严谨，风险可控，首选主线。</text>

    <rect x="680" y="420" width="515" height="185" rx="4" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>
    <text x="696" y="460" font-size="26" font-weight="bold" fill="#64748B">进阶拓展：1K107 作为可选平行对照</text>
    <text x="696" y="500" font-size="26" fill="#334155">• 仅在基线完全跑通后采购少量条带；</text>
    <text x="696" y="540" font-size="26" fill="#334155">• 复现非晶粉末损耗对比<tspan x="696" dy="36">(59.1 vs 70.1 mW/cm³)；</tspan></text>
    <text x="696" y="580" font-size="24" fill="#64748B">✓ 仅作学术佐证，不作为毕设考核刚需。</text>
  </g>"""
)

# ==========================================
# H1_08: 升级边界Ⅱ 高Fe
# ==========================================
slides["H1_08_upgrade_boundary_high_fe_alloys.svg"] = (
    "候选稿 H1-08 · 升级边界与准入判决Ⅱ",
    "适用边界与升级判决Ⅱ：何时可转向高Fe前沿合金体系？",
    "8",
    "文献溯源：Kubota 2011 · Li 2021 · 事实库 F012-F015",
    """  <!-- Left: Conflict -->
  <g id="ConflictCol" data-pptx-bounds="60 135 565 515">
    <rect x="60" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="60" y="135" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="80" y="168" font-size="24" font-weight="bold" fill="#0352A4">理论极限收益 vs 剧烈的物理与工艺矛盾</text>

    <text x="84" y="225" font-size="28" font-weight="bold" fill="#059669">理论诱惑：高饱和磁感 (Bs > 1.85 T)</text>
    <text x="84" y="265" font-size="28" fill="#334155">• Kubota 2011 纳米晶带材达 1.85 T；</text>
    <text x="84" y="305" font-size="28" fill="#334155">• Li 2021 无CuNb合金优化达 1.87 T。</text>

    <text x="84" y="365" font-size="28" font-weight="bold" fill="#C00000">物理冲突 1：非晶形成力断崖下跌</text>
    <text x="84" y="405" font-size="28" fill="#334155">• 高Fe量偏离共晶，微滴极易析晶；</text>
    <text x="84" y="445" font-size="28" fill="#334155">• 放电凝固极难锁死在纯非晶基体。</text>

    <text x="84" y="505" font-size="28" font-weight="bold" fill="#C00000">物理冲突 2：退火窗口极其狭窄</text>
    <text x="84" y="545" font-size="28" fill="#334155">• ΔTx > 130℃ 仅为相变热力学间距；</text>
    <text x="84" y="585" font-size="28" fill="#334155">• 最佳软磁退火温区仅 445~465℃<tspan x="84" dy="38">(仅 20 ℃ 极窄工艺窗口)！</tspan></text>
  </g>

  <!-- Right: Equipment Gate -->
  <g id="EquipCol" data-pptx-bounds="655 135 565 515">
    <rect x="655" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="655" y="135" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="675" y="168" font-size="24" font-weight="bold" fill="#0352A4">装备门槛依赖与本科执行判定</text>

    <rect x="680" y="210" width="515" height="185" rx="4" fill="#FFFFFF" stroke="#DC2626" stroke-width="1.5"/>
    <text x="696" y="250" font-size="26" font-weight="bold" fill="#B91C1C">装备硬门槛：秒级快速热处理装置</text>
    <text x="696" y="290" font-size="26" fill="#334155">• Li 2021 依赖自制接触超快退火装置；</text>
    <text x="696" y="330" font-size="26" fill="#334155">• 退火时间必须严格控制在 12 秒！</text>
    <text x="696" y="370" font-size="26" fill="#334155">• 普通实验室管式炉升温慢，晶粒必粗化。</text>

    <rect x="680" y="420" width="515" height="185" rx="4" fill="#FEF2F2" stroke="#FCA5A5" stroke-width="1"/>
    <text x="696" y="460" font-size="26" font-weight="bold" fill="#B91C1C">毕设结论：列为远期毕业展望</text>
    <text x="696" y="500" font-size="26" fill="#7F1D1D">• 实验室完全不具备秒级快热设备；</text>
    <text x="696" y="540" font-size="26" fill="#7F1D1D">• 且缺乏标准化现货条带供料；</text>
    <text x="696" y="580" font-size="26" fill="#7F1D1D">• 坚决不宜在本科阶段立项高Fe制粉！</text>
  </g>"""
)

# ==========================================
# H1_09: 体系适用边界矩阵
# ==========================================
slides["H1_09_three_alloy_applicability_matrix.svg"] = (
    "候选稿 H1-09 · 体系适用边界矩阵",
    "三大候选体系在条带放电制粉场景下的适用边界综合对比",
    "9",
    "综合评价：GB/T 15019 · JMPT 2024 · Kubota 2011 · Li 2021",
    """  <!-- Comparison Table -->
  <g id="MatrixTable" data-pptx-bounds="60 135 1160 515">
    <rect x="60" y="135" width="1160" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>

    <!-- Table Header -->
    <rect x="60" y="135" width="1160" height="50" fill="#0352A4" rx="6"/>
    <text x="80" y="170" font-size="26" font-weight="bold" fill="#FFFFFF">对比评价维度</text>
    <text x="320" y="170" font-size="26" font-weight="bold" fill="#FFFFFF">Fe-Si-B (基线首选)</text>
    <text x="630" y="170" font-size="26" font-weight="bold" fill="#FFFFFF">Fe-Si-B-Cu-Nb (进阶)</text>
    <text x="940" y="170" font-size="26" font-weight="bold" fill="#FFFFFF">高Fe系 (前沿展望)</text>

    <!-- Row 1: 条带供应 -->
    <text x="80" y="230" font-size="26" font-weight="bold" fill="#0F172A">商业条带供应</text>
    <text x="320" y="230" font-size="26" font-weight="bold" fill="#059669">极充沛 · 现货充足</text>
    <text x="630" y="230" font-size="26" fill="#334155">成熟充足 (含Nb偏贵)</text>
    <text x="940" y="230" font-size="26" fill="#DC2626">无标准化工业现货</text>
    <line x1="60" y1="250" x2="1220" y2="250" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 2: 放电实证 -->
    <text x="80" y="305" font-size="26" font-weight="bold" fill="#0F172A">水放电文献实证</text>
    <text x="320" y="305" font-size="26" font-weight="bold" fill="#059669">直接闭环 (JMPT2024)</text>
    <text x="630" y="305" font-size="26" fill="#334155">直接闭环 (同文对照)</text>
    <text x="940" y="305" font-size="26" fill="#DC2626">无直接水放电证据</text>
    <line x1="60" y1="325" x2="1220" y2="325" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 3: 热处理门槛 -->
    <text x="80" y="380" font-size="26" font-weight="bold" fill="#0F172A">热处理装备门槛</text>
    <text x="320" y="380" font-size="26" font-weight="bold" fill="#059669">极低 (非晶直接用)</text>
    <text x="630" y="380" font-size="26" fill="#334155">较高 (需550℃纯气氛炉)</text>
    <text x="940" y="380" font-size="26" fill="#DC2626">极高 (需12s快热)</text>
    <line x1="60" y1="400" x2="1220" y2="400" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 4: 实测损耗 -->
    <text x="80" y="455" font-size="26" font-weight="bold" fill="#0F172A">粉芯损耗 (100k/50m)</text>
    <text x="320" y="455" font-size="26" font-weight="bold" fill="#0352A4">59.1 mW/cm³ (优)</text>
    <text x="630" y="455" font-size="26" fill="#334155">70.1 mW/cm³ (非晶态)</text>
    <text x="940" y="455" font-size="26" fill="#64748B">缺同工况粉芯数据</text>
    <line x1="60" y1="475" x2="1220" y2="475" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 5: 决策结论 -->
    <text x="80" y="535" font-size="26" font-weight="bold" fill="#0352A4">本科选型结论</text>
    <text x="320" y="535" font-size="26" font-weight="bold" fill="#059669">【唯一优先推荐基线】</text>
    <text x="320" y="570" font-size="22" fill="#334155">变量清晰，闭环确定度高</text>
    <text x="630" y="535" font-size="26" font-weight="bold" fill="#0352A4">【可选平行对照】</text>
    <text x="630" y="570" font-size="22" fill="#334155">基线跑通后单点对照验证</text>
    <text x="940" y="535" font-size="26" font-weight="bold" fill="#DC2626">【暂不立项实施】</text>
    <text x="940" y="570" font-size="22" fill="#334155">缺乏装备，列为前沿展望</text>
  </g>"""
)

# ==========================================
# H1_10: 本科实验闭环方案
# ==========================================
slides["H1_10_recommended_experimental_closed_loop.svg"] = (
    "候选稿 H1-10 · 本科实验闭环方案",
    "推荐方案收束：基于Fe78Si9B13基线的单成分参数解耦闭环",
    "10",
    "技术方案：单变量电弧物理探索 · 四维基础物性闭环",
    """  <!-- 3 Stages Flow -->
  <!-- Stage 1 -->
  <g id="Stage1" data-pptx-bounds="60 135 365 515">
    <rect x="60" y="135" width="365" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="60" y="135" width="365" height="46" rx="6" fill="#EBF3FB"/>
    <text x="76" y="167" font-size="22" font-weight="bold" fill="#0352A4">第一阶段：变量严格解耦</text>

    <text x="76" y="225" font-size="26" font-weight="bold" fill="#0F172A">【固定恒量】：基线原料</text>
    <text x="76" y="265" font-size="26" fill="#334155">• 1K101薄带 (厚 30 μm)；</text>
    <text x="76" y="305" font-size="26" fill="#334155">• 去离子水；石墨负极。</text>

    <line x1="76" y1="335" x2="400" y2="335" stroke="#E2E8F0" stroke-width="1"/>

    <text x="76" y="375" font-size="26" font-weight="bold" fill="#C00000">【单因素调节变量】：</text>
    <text x="76" y="415" font-size="26" fill="#334155">1. 回路储能放电电容；</text>
    <text x="76" y="455" font-size="26" fill="#334155">2. 放电间隙与送料速度；</text>
    <text x="76" y="495" font-size="26" fill="#334155">3. 介质循环冷却流速。</text>

    <rect x="76" y="535" width="333" height="90" rx="4" fill="#FFFFFF" stroke="#0352A4" stroke-width="1.5"/>
    <text x="90" y="572" font-size="22" font-weight="bold" fill="#0352A4">科学目标：</text>
    <text x="90" y="604" font-size="20" fill="#0F172A">专注建立能量-熔滴尺寸物理规律。</text>
  </g>

  <!-- Stage 2 -->
  <g id="Stage2" data-pptx-bounds="457 135 365 515">
    <rect x="457" y="135" width="365" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="457" y="135" width="365" height="46" rx="6" fill="#EBF3FB"/>
    <text x="473" y="167" font-size="22" font-weight="bold" fill="#0352A4">第二阶段：监测与收集</text>

    <text x="473" y="225" font-size="26" font-weight="bold" fill="#0F172A">【原位波形监测】</text>
    <text x="473" y="265" font-size="26" fill="#334155">• 示波器采集单脉冲波形；</text>
    <text x="473" y="305" font-size="26" fill="#334155">• 积分计算单能 E=∫u·i dt；</text>
    <text x="473" y="345" font-size="26" fill="#334155">• 统计电弧击穿有效率。</text>

    <line x1="473" y1="375" x2="800" y2="375" stroke="#E2E8F0" stroke-width="1"/>

    <text x="473" y="415" font-size="26" font-weight="bold" fill="#0F172A">【后处理防氧化】</text>
    <text x="473" y="455" font-size="26" fill="#334155">• 沉降微粉无水乙醇脱水；</text>
    <text x="473" y="495" font-size="26" fill="#334155">• 真空干燥箱低温烘干。</text>

    <rect x="473" y="535" width="333" height="90" rx="4" fill="#FFFFFF" stroke="#0352A4" stroke-width="1.5"/>
    <text x="487" y="572" font-size="22" font-weight="bold" fill="#0352A4">操作规范：</text>
    <text x="487" y="604" font-size="20" fill="#0F172A">杜绝高温氧化，确保测试真实。</text>
  </g>

  <!-- Stage 3 -->
  <g id="Stage3" data-pptx-bounds="855 135 365 515">
    <rect x="855" y="135" width="365" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="855" y="135" width="365" height="46" rx="6" fill="#EBF3FB"/>
    <text x="871" y="167" font-size="22" font-weight="bold" fill="#0352A4">第三阶段：多维表征闭环</text>

    <text x="871" y="225" font-size="26" font-weight="bold" fill="#0F172A">【粉体物性联检】</text>
    <text x="871" y="265" font-size="26" fill="#334155">• 形貌：SEM观测球化率；</text>
    <text x="871" y="305" font-size="26" fill="#334155">• 粒径：激光粒度仪测D50；</text>
    <text x="871" y="345" font-size="26" fill="#334155">• 结构：XRD判定非晶特征；</text>
    <text x="871" y="385" font-size="26" fill="#334155">• 磁性：VSM测试Ms与Hc。</text>

    <line x1="871" y1="415" x2="1200" y2="415" stroke="#E2E8F0" stroke-width="1"/>

    <rect x="871" y="535" width="333" height="90" rx="4" fill="#FFFFFF" stroke="#0352A4" stroke-width="1.5"/>
    <text x="885" y="572" font-size="22" font-weight="bold" fill="#0352A4">毕业论文创新：</text>
    <text x="885" y="604" font-size="20" fill="#0F172A">建立放电能量-粒径完整链条。</text>
  </g>"""
)

# ==========================================
# H1_11: 总结收官与实施里程碑
# ==========================================
slides["H1_11_phased_conclusion_and_milestones.svg"] = (
    "候选稿 H1-11 · 总结收官与阶段规划",
    "选型论证全景总结收官与本科实施里程碑规划",
    "11",
    "实施指导：拟定研究进度计划 · 科学求是原则",
    """  <!-- Top: Core Conclusion Synthesis Card -->
  <g id="TopCard" data-pptx-bounds="60 135 1160 215">
    <rect x="60" y="135" width="1160" height="215" rx="6" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
    <rect x="60" y="135" width="10" height="215" fill="#0352A4"/>
    <text x="90" y="175" font-size="28" font-weight="bold" fill="#0352A4">材料选型终审决断：三大科学与工程基石</text>

    <text x="90" y="220" font-size="26" font-weight="bold" fill="#059669">① 基准材料明确：<tspan font-weight="normal" fill="#0F172A">以商业成熟 </tspan>Fe78Si9B13 (1K101)<tspan font-weight="normal" fill="#0F172A"> 为唯一优先主线，保证工艺解耦。</tspan></text>
    <text x="90" y="265" font-size="26" font-weight="bold" fill="#059669">② 数据真相求实：<tspan font-weight="normal" fill="#0F172A">区分带材与粉芯，恪守JMPT实测59.1 vs 70.1，不跨工况拼接。</tspan></text>
    <text x="90" y="310" font-size="26" font-weight="bold" fill="#059669">③ 升级条件透明：<tspan font-weight="normal" fill="#0F172A">CuNb需纯气氛退火，高Fe需秒级快热，装备不具备前绝不盲目开工。</tspan></text>
  </g>

  <!-- Bottom: 4 Milestone Cards -->
  <g id="Milestones" data-pptx-bounds="60 380 1160 270">
    <text x="60" y="405" font-size="26" font-weight="bold" fill="#0F172A">毕业设计四阶段实施进度规划 (拟定方案)</text>

    <!-- M1 -->
    <rect x="60" y="425" width="275" height="225" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="60" y="425" width="275" height="42" rx="6" fill="#EBF3FB"/>
    <text x="72" y="455" font-size="22" font-weight="bold" fill="#0352A4">M1: 装置与回路调试</text>
    <text x="76" y="500" font-size="24" font-weight="bold" fill="#0F172A">第 1~3 周</text>
    <text x="76" y="540" font-size="22" fill="#334155">• 现有70V电源测试；</text>
    <text x="76" y="575" font-size="22" fill="#334155">• 示波器标定单能；</text>
    <text x="76" y="610" font-size="22" fill="#334155">• 送料机构运动测试。</text>

    <!-- M2 -->
    <rect x="355" y="425" width="275" height="225" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="355" y="425" width="275" height="42" rx="6" fill="#EBF3FB"/>
    <text x="367" y="455" font-size="22" font-weight="bold" fill="#0352A4">M2: FeSiB放电制粉</text>
    <text x="371" y="500" font-size="24" font-weight="bold" fill="#0F172A">第 4~7 周</text>
    <text x="371" y="540" font-size="22" fill="#334155">• 固定1K101薄带放电；</text>
    <text x="371" y="575" font-size="22" fill="#334155">• 调节电压梯度；</text>
    <text x="371" y="610" font-size="22" fill="#334155">• 收集洗涤防氧化。</text>

    <!-- M3 -->
    <rect x="650" y="425" width="275" height="225" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="650" y="425" width="275" height="42" rx="6" fill="#EBF3FB"/>
    <text x="662" y="455" font-size="22" font-weight="bold" fill="#0352A4">M3: 多维物性表征</text>
    <text x="666" y="500" font-size="24" font-weight="bold" fill="#0F172A">第 8~11 周</text>
    <text x="666" y="540" font-size="22" fill="#334155">• SEM微观形貌粒径；</text>
    <text x="666" y="575" font-size="22" fill="#334155">• XRD物相结构分析；</text>
    <text x="666" y="610" font-size="22" fill="#334155">• VSM室温磁性能。</text>

    <!-- M4 -->
    <rect x="945" y="425" width="275" height="225" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="945" y="425" width="275" height="42" rx="6" fill="#EBF3FB"/>
    <text x="957" y="455" font-size="22" font-weight="bold" fill="#0352A4">M4: 机理提炼与成文</text>
    <text x="961" y="500" font-size="24" font-weight="bold" fill="#0F172A">第 12~14 周</text>
    <text x="961" y="540" font-size="22" fill="#334155">• 建立物理控制模型；</text>
    <text x="961" y="575" font-size="22" fill="#334155">• 撰写毕业论文；</text>
    <text x="961" y="610" font-size="22" fill="#334155">• 准备答辩材料。</text>
  </g>"""
)

# ==========================================
# H2_01: 选型判决总览
# ==========================================
slides["H2_01_selection_decision_overview.svg"] = (
    "候选稿 H2-01 · 选型判决总览",
    "铁基条带放电制粉体系选型判决总览与依据溯源",
    "12",
    "权威依据：GB/T 15019 · JMPT 2024 · Kubota 2011 · Li 2021",
    """  <!-- Left: Executive Decision Card -->
  <g id="VerdictCol" data-pptx-bounds="60 135 565 515">
    <rect x="60" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
    <rect x="60" y="135" width="565" height="48" rx="6" fill="#0352A4"/>
    <text x="80" y="168" font-size="24" font-weight="bold" fill="#FFFFFF">毕设材料选型裁决结论 (Decision Verdict)</text>

    <!-- Item 1 -->
    <rect x="80" y="205" width="525" height="110" rx="4" fill="#FFFFFF" stroke="#0352A4" stroke-width="1.5"/>
    <text x="96" y="240" font-size="26" font-weight="bold" fill="#0352A4">推荐材料：Fe78Si9B13 (商用1K101)</text>
    <text x="96" y="275" font-size="24" fill="#059669">【唯一优先主线】<tspan fill="#334155">解耦放电参量，打通闭环</tspan></text>

    <!-- Item 2 -->
    <rect x="80" y="330" width="525" height="110" rx="4" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>
    <text x="96" y="365" font-size="26" font-weight="bold" fill="#334155">进阶材料：Fe73.5Si13.5B9Cu1Nb3</text>
    <text x="96" y="400" font-size="24" fill="#0352A4">【可选对照】<tspan fill="#334155">1K107 非晶前驱体损耗比对</tspan></text>

    <!-- Item 3 -->
    <rect x="80" y="455" width="525" height="110" rx="4" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>
    <text x="96" y="490" font-size="26" font-weight="bold" fill="#64748B">前沿材料：高Fe系 (如FeSiBPCu)</text>
    <text x="96" y="525" font-size="24" fill="#DC2626">【暂不立项】<tspan fill="#334155">缺乏秒级快热装备，列为展望</tspan></text>

    <text x="84" y="605" font-size="22" font-weight="bold" fill="#0352A4">准则：确保本科有限时间内产出真实数据。</text>
  </g>

  <!-- Right: Provenance Tracking -->
  <g id="TraceCol" data-pptx-bounds="655 135 565 515">
    <rect x="655" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="655" y="135" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="675" y="168" font-size="24" font-weight="bold" fill="#0352A4">权威实证溯源与科学论证基石</text>

    <text x="680" y="225" font-size="28" font-weight="bold" fill="#0F172A">1. GB/T 15019-2017 国家标准</text>
    <text x="680" y="265" font-size="26" fill="#334155">• 明确 1K101 成分与厚度公差；</text>
    <text x="680" y="300" font-size="26" fill="#334155">• 标准薄带 ~30 μm，电极平稳。</text>

    <text x="680" y="360" font-size="28" font-weight="bold" fill="#0F172A">2. Liu et al., JMPT 2024 [S1]</text>
    <text x="680" y="400" font-size="26" fill="#334155">• 薄带正极+旋转石墨负极+纯水；</text>
    <text x="680" y="435" font-size="26" fill="#334155">• 实测 D50 3.9~5.9 μm，未见晶化峰；</text>
    <text x="680" y="470" font-size="26" fill="#334155">• 粉芯损耗实测 59.1 vs 70.1 mW/cm³。</text>

    <text x="680" y="530" font-size="28" font-weight="bold" fill="#0F172A">3. Yoshizawa &amp; Kubota &amp; Li [S3-S5]</text>
    <text x="680" y="570" font-size="26" fill="#334155">• 纳米晶依赖退火，高Fe需秒级快热；</text>
    <text x="680" y="605" font-size="26" fill="#334155">• 事实库 F001-F015 逐条对齐核验。</text>
  </g>"""
)

# ==========================================
# H2_02: 微观放电物理机理解构
# ==========================================
slides["H2_02_spark_erosion_physics_breakdown.svg"] = (
    "候选稿 H2-02 · 微观物理机制解构",
    "条带电火花放电微观过程解构与合金相容性分析",
    "13",
    "物理模型：JMPT 333 (2024) 118610 · 事实库 F002-F004",
    """  <!-- 3 Physical Stages Cards -->
  <!-- Stage 1 -->
  <g id="Phys1" data-pptx-bounds="60 135 365 515">
    <rect x="60" y="135" width="365" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="60" y="135" width="365" height="46" rx="6" fill="#EBF3FB"/>
    <text x="76" y="167" font-size="22" font-weight="bold" fill="#0352A4">阶段一：介质击穿熔化</text>

    <text x="76" y="225" font-size="26" font-weight="bold" fill="#0F172A">等离子体通道瞬态建立</text>
    <text x="76" y="265" font-size="26" fill="#334155">• 纯水达到击穿场强；</text>
    <text x="76" y="305" font-size="26" fill="#334155">• 等离子体温达数千度；</text>
    <text x="76" y="345" font-size="26" fill="#334155">• 薄带端部熔化成微熔池。</text>

    <rect x="76" y="395" width="333" height="225" rx="4" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="90" y="435" font-size="22" font-weight="bold" fill="#C00000">成分相容要求：</text>
    <text x="90" y="475" font-size="22" fill="#334155">• 严禁含高蒸气压P/C；</text>
    <text x="90" y="515" font-size="22" fill="#334155">• 各元素熔沸点匹配；</text>
    <text x="90" y="555" font-size="22" fill="#0352A4">• Fe-Si-B蒸发量极低，<tspan x="90" dy="30">成分稳定性最佳。</tspan></text>
  </g>

  <!-- Stage 2 -->
  <g id="Phys2" data-pptx-bounds="457 135 365 515">
    <rect x="457" y="135" width="365" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="457" y="135" width="365" height="46" rx="6" fill="#EBF3FB"/>
    <text x="473" y="167" font-size="22" font-weight="bold" fill="#0352A4">阶段二：压力膨胀球化</text>

    <text x="473" y="225" font-size="26" font-weight="bold" fill="#0F172A">流体动力学剪切喷射</text>
    <text x="473" y="265" font-size="26" fill="#334155">• 通道气泡剧烈脉动；</text>
    <text x="473" y="305" font-size="26" fill="#334155">• 剪切剥离微米级飞沫；</text>
    <text x="473" y="345" font-size="26" fill="#334155">• 张力驱动液滴收缩成球。</text>

    <rect x="473" y="395" width="333" height="225" rx="4" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="487" y="435" font-size="22" font-weight="bold" fill="#C00000">流变性物理要求：</text>
    <text x="487" y="475" font-size="22" fill="#334155">• 深共晶液相流动性好；</text>
    <text x="487" y="515" font-size="22" fill="#334155">• 表面张力均匀；</text>
    <text x="487" y="555" font-size="22" fill="#0352A4">• Fe78Si9B13近共晶，<tspan x="487" dy="30">球化驱动力充足。</tspan></text>
  </g>

  <!-- Stage 3 -->
  <g id="Phys3" data-pptx-bounds="855 135 365 515">
    <rect x="855" y="135" width="365" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="855" y="135" width="365" height="46" rx="6" fill="#EBF3FB"/>
    <text x="871" y="167" font-size="22" font-weight="bold" fill="#0352A4">阶段三：超急冷与氧化</text>

    <text x="871" y="225" font-size="26" font-weight="bold" fill="#0F172A">10⁶ K/s 激冷锁死非晶</text>
    <text x="871" y="265" font-size="26" fill="#334155">• 水介质微熔滴瞬态淬冷；</text>
    <text x="871" y="305" font-size="26" fill="#334155">• 避开结晶动力学鼻尖；</text>
    <text x="871" y="345" font-size="26" fill="#334155">• 表面微反应生成富氧层。</text>

    <rect x="871" y="395" width="333" height="225" rx="4" fill="#FFFFFF" stroke="#0352A4" stroke-width="1.5"/>
    <text x="885" y="435" font-size="22" font-weight="bold" fill="#0352A4">非晶相容定论：</text>
    <text x="885" y="475" font-size="22" fill="#334155">• FeSiB高非晶形成力；</text>
    <text x="885" y="515" font-size="22" fill="#334155">• 高Fe形成力弱易析晶；</text>
    <text x="885" y="555" font-size="22" fill="#059669">• FeSiB是淬冷下保证<tspan x="885" dy="30">全非晶特征稳健体系。</tspan></text>
  </g>"""
)

# ==========================================
# H2_03: 商用薄带 vs 自铸电极
# ==========================================
slides["H2_03_commercial_ribbon_vs_cast_ingots.svg"] = (
    "候选稿 H2-03 · 原料工程落地性",
    "商用连续非晶薄带 vs 实验室自铸电极：工程落地鸿沟",
    "14",
    "工程考量：带材平稳供料 vs 铸棒脆裂偏析缺陷",
    """  <!-- Left: Commercial Ribbon -->
  <g id="RibbonCol" data-pptx-bounds="60 135 565 515">
    <rect x="60" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
    <rect x="60" y="135" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="80" y="168" font-size="24" font-weight="bold" fill="#0352A4">推荐方案：商用 1K101 连续非晶薄带</text>

    <text x="84" y="225" font-size="28" font-weight="bold" fill="#059669">1. 几何尺寸精准，放电稳定</text>
    <text x="84" y="265" font-size="28" fill="#334155">• 标准卷材厚 ~30 μm，公差±2 μm；</text>
    <text x="84" y="305" font-size="28" fill="#334155">• 截面极小，端面电流密度高度集中；</text>
    <text x="84" y="345" font-size="28" fill="#334155">• 送料机构平稳，间隙动态跟踪精准。</text>

    <text x="84" y="415" font-size="28" font-weight="bold" fill="#059669">2. 柔韧性佳，支持长时间制粉</text>
    <text x="84" y="455" font-size="28" fill="#334155">• 急冷带材韧性好，耐弯折不脆断；</text>
    <text x="84" y="495" font-size="28" fill="#334155">• 单次实验粉末产出可达数十克；</text>
    <text x="84" y="535" font-size="28" fill="#334155">• 工业成熟生产，无宏观偏析缺陷。</text>

    <rect x="84" y="575" width="515" height="55" rx="4" fill="#EBF3FB"/>
    <text x="96" y="612" font-size="24" font-weight="bold" fill="#0352A4">评级：【最高工程可行度】省去繁杂前处理。</text>
  </g>

  <!-- Right: Cast Ingots -->
  <g id="IngotCol" data-pptx-bounds="655 135 565 515">
    <rect x="655" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="655" y="135" width="565" height="48" rx="6" fill="#FEE2E2"/>
    <text x="675" y="168" font-size="24" font-weight="bold" fill="#B91C1C">对照反思：实验室自配母合金熔炼铸锭</text>

    <text x="680" y="225" font-size="28" font-weight="bold" fill="#B91C1C">1. 铸造块体与电极加工缺陷大</text>
    <text x="680" y="265" font-size="28" fill="#334155">• 需电弧炉自熔炼，P/B挥发损失大；</text>
    <text x="680" y="305" font-size="28" fill="#334155">• 铸棒存在内部缩孔、气孔与偏析；</text>
    <text x="680" y="345" font-size="28" fill="#334155">• 线切割耗时，截面大电弧易游走。</text>

    <text x="680" y="415" font-size="28" font-weight="bold" fill="#B91C1C">2. 机械脆性大，易崩裂脱落渣块</text>
    <text x="680" y="455" font-size="28" fill="#334155">• 热冲击下易产生应力微裂纹；</text>
    <text x="680" y="495" font-size="28" fill="#334155">• 放电伴随不规则脆性大碎块脱落；</text>
    <text x="680" y="535" font-size="28" fill="#334155">• 严重污染微细粉末，增加筛分难度。</text>

    <rect x="680" y="575" width="515" height="55" rx="4" fill="#FEF2F2"/>
    <text x="696" y="612" font-size="24" font-weight="bold" fill="#B91C1C">评级：【高工程风险】可能因崩落无法制粉。</text>
  </g>"""
)

# ==========================================
# H2_04: 粒径调控物理规律
# ==========================================
slides["H2_04_energy_vs_particle_size_curves.svg"] = (
    "候选稿 H2-04 · 粒径调控物理规律",
    "单脉冲放电能量与非晶微球粒度分布的定量调控机制",
    "15",
    "实测依据：Liu et al., JMPT 333 (2024) 118610 · Table 1 &amp; Fig. 2 [F003]",
    """  <!-- Left: Visual Bar / Chart -->
  <g id="BarChart" data-pptx-bounds="60 135 565 515">
    <rect x="60" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="60" y="135" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="80" y="168" font-size="24" font-weight="bold" fill="#0352A4">单脉冲能量 vs D50 粒径关系 [F003]</text>

    <!-- Item 1 -->
    <text x="84" y="235" font-size="26" font-weight="bold" fill="#0352A4">1.08 mJ</text>
    <rect x="185" y="210" width="160" height="34" rx="4" fill="#0352A4"/>
    <text x="355" y="235" font-size="26" font-weight="bold" fill="#0352A4">D50 = 3.9 μm</text>

    <!-- Item 2 -->
    <text x="84" y="305" font-size="26" font-weight="bold" fill="#0352A4">1.56 mJ</text>
    <rect x="185" y="280" width="185" height="34" rx="4" fill="#0352A4"/>
    <text x="380" y="305" font-size="26" font-weight="bold" fill="#0352A4">D50 = 4.5 μm</text>

    <!-- Item 3 -->
    <text x="84" y="375" font-size="26" font-weight="bold" fill="#0352A4">1.98 mJ</text>
    <rect x="185" y="350" width="205" height="34" rx="4" fill="#0352A4"/>
    <text x="400" y="375" font-size="26" font-weight="bold" fill="#0352A4">D50 = 5.0 μm</text>

    <!-- Item 4 -->
    <text x="84" y="445" font-size="26" font-weight="bold" fill="#0352A4">2.52 mJ</text>
    <rect x="185" y="420" width="242" height="34" rx="4" fill="#0352A4"/>
    <text x="438" y="445" font-size="26" font-weight="bold" fill="#0352A4">D50 = 5.9 μm</text>

    <line x1="84" y1="480" x2="600" y2="480" stroke="#CBD5E1" stroke-width="1"/>
    <text x="84" y="525" font-size="22" fill="#334155">注：D99 上限为 12.5, 14.3, 15.8, 17.7 μm。</text>
    <text x="84" y="565" font-size="22" fill="#334155">XRD 显示在全部四档能量下均呈非晶弥散相。</text>
    <text x="84" y="605" font-size="20" fill="#64748B">数据来源：JMPT 333 (2024) 118610 (PDF pp2-5)</text>
  </g>

  <!-- Right: Physical Rules -->
  <g id="RulesCol" data-pptx-bounds="655 135 565 515">
    <rect x="655" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="655" y="135" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="675" y="168" font-size="24" font-weight="bold" fill="#0352A4">实验设计指导与调控物理准则</text>

    <text x="680" y="225" font-size="28" font-weight="bold" fill="#0F172A">1. 单调可控性验证</text>
    <text x="680" y="265" font-size="28" fill="#334155">• 脉冲能量与 D50 呈现确定性正相关；</text>
    <text x="680" y="305" font-size="28" fill="#334155">• 证实通过电参数调控粒度切实可行；</text>
    <text x="680" y="345" font-size="28" fill="#334155">• 避免化学还原法微米级粒度难控缺陷。</text>

    <text x="680" y="415" font-size="28" font-weight="bold" fill="#0F172A">2. 推荐本科探索区间</text>
    <text x="680" y="455" font-size="28" fill="#334155">• 推荐 1.0~1.8 mJ 微能量放电；</text>
    <text x="680" y="495" font-size="28" fill="#334155">• 获得 D50&lt;5 μm 的细球粉提高填充度；</text>
    <text x="680" y="535" font-size="28" fill="#334155">• 细小熔滴冷速极高，非晶特征最稳定。</text>

    <rect x="680" y="565" width="515" height="65" rx="4" fill="#EBF3FB"/>
    <text x="696" y="605" font-size="22" font-weight="bold" fill="#0352A4">操作：用户 70V 电源需配小电容降至毫焦耳级。</text>
  </g>"""
)

# ==========================================
# H2_05: 表面富氧层微观证据
# ==========================================
slides["H2_05_surface_oxide_layer_evidence.svg"] = (
    "候选稿 H2-05 · 界面微观证据核验",
    "水中放电微粉原位表面富氧层：真实证据与功能边界",
    "16",
    "实测依据：Liu et al., JMPT 333 (2024) 118610 · Fig. 3b-d [F004]",
    """  <!-- Left: Evidence -->
  <g id="AesCol" data-pptx-bounds="60 135 565 515">
    <rect x="60" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="60" y="135" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="80" y="168" font-size="24" font-weight="bold" fill="#0352A4">微观实测证据：AES与TEM剖析 [F004]</text>

    <rect x="80" y="205" width="525" height="120" rx="4" fill="#FFFFFF" stroke="#0352A4" stroke-width="1.5"/>
    <text x="96" y="245" font-size="26" font-weight="bold" fill="#0352A4">典型颗粒测试：约 9~10 μm 非晶微球</text>
    <text x="96" y="285" font-size="26" fill="#334155">• AES 俄歇能谱沿深度连续剥层；</text>
    <text x="96" y="315" font-size="26" fill="#0352A4">• 实测微球表面富氧层<tspan font-weight="bold">约 40 nm</tspan>。</text>

    <text x="84" y="375" font-size="28" font-weight="bold" fill="#0F172A">微观结构定性：表层与心部均呈非晶</text>
    <text x="84" y="415" font-size="28" fill="#334155">• 高分辨TEM与选区电子衍射(SAED)：</text>
    <text x="84" y="455" font-size="28" fill="#334155">• 表面 ~40 nm 富氧层未见晶格条纹；</text>
    <text x="84" y="495" font-size="28" fill="#334155">• 呈现非晶环，属于原位轻度钝化膜。</text>

    <rect x="84" y="535" width="515" height="95" rx="4" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>
    <text x="96" y="572" font-size="22" font-weight="bold" fill="#059669">软磁增益：</text>
    <text x="96" y="605" font-size="22" fill="#0F172A">提供界面高电阻，阻断颗粒间接触涡流损耗。</text>
  </g>

  <!-- Right: Rigorous Boundaries -->
  <g id="BoundCol" data-pptx-bounds="655 135 565 515">
    <rect x="655" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="655" y="135" width="565" height="48" rx="6" fill="#FEE2E2"/>
    <text x="675" y="168" font-size="24" font-weight="bold" fill="#B91C1C">严正学术边界：防范概念泛化</text>

    <text x="680" y="225" font-size="28" font-weight="bold" fill="#B91C1C">边界 1：不可泛化为全局平均厚度</text>
    <text x="680" y="265" font-size="28" fill="#334155">• 40 nm 仅为典型 9~10 μm 颗粒数据；</text>
    <text x="680" y="305" font-size="28" fill="#334155">• 未证明全粒径均具有恒定 40 nm 层厚。</text>

    <text x="680" y="375" font-size="28" font-weight="bold" fill="#B91C1C">边界 2：未见晶体峰 ≠ 无氧化层</text>
    <text x="680" y="415" font-size="28" fill="#334155">• XRD对晶相检出限约2%；</text>
    <text x="680" y="455" font-size="28" fill="#334155">• 绝不能由此推导放电微粉完全无氧化。</text>

    <text x="680" y="525" font-size="28" font-weight="bold" fill="#B91C1C">边界 3：原位层不能替代黏结树脂</text>
    <text x="680" y="565" font-size="28" fill="#334155">• 制备粉芯仍加入了 1 wt.% 酚醛树脂；</text>
    <text x="680" y="605" font-size="28" fill="#334155">• 原位层提供高阻，树脂提供力学黏结。</text>
  </g>"""
)

# ==========================================
# H2_06: 相态归属严格纠偏
# ==========================================
slides["H2_06_precursor_vs_nanocrystal_distinction.svg"] = (
    "候选稿 H2-06 · 相态归属学术纠偏",
    "相态归属严格纠偏：非晶前驱体粉末 vs 纳米晶软磁合金",
    "17",
    "学术规范：Herzer 随机磁各向异性理论 · Yoshizawa 1990 · JMPT 2024",
    """  <!-- Left: Mechanism -->
  <g id="NanoMechCol" data-pptx-bounds="60 135 565 515">
    <rect x="60" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="60" y="135" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="80" y="168" font-size="24" font-weight="bold" fill="#0352A4">Yoshizawa 1990 经典 FINEMET 机制 [S3]</text>

    <text x="84" y="225" font-size="28" font-weight="bold" fill="#0F172A">纳米晶必须经历两阶段精密控制：</text>
    <text x="84" y="265" font-size="28" fill="#334155">• <tspan font-weight="bold" fill="#0352A4">阶段 1：先制成非晶薄带</tspan>(固溶体)；</text>
    <text x="84" y="305" font-size="28" fill="#334155">• <tspan font-weight="bold" fill="#0352A4">阶段 2：约550℃精确等温退火</tspan>；</text>
    <text x="84" y="345" font-size="28" fill="#334155">• Cu促进形核，Nb钉扎锁定~10nm。</text>

    <line x1="84" y1="380" x2="600" y2="380" stroke="#CBD5E1" stroke-width="1"/>

    <text x="84" y="425" font-size="28" font-weight="bold" fill="#059669">软磁优异性的微观物理根源：</text>
    <text x="84" y="465" font-size="28" fill="#334155">• 依据 Herzer 随机磁各向异性理论：</text>
    <text x="84" y="505" font-size="28" fill="#334155">• 晶粒 D(~10nm) 远小于交换长度 Lex；</text>
    <text x="84" y="545" font-size="28" fill="#334155">• 磁各向异性宏观抵消，方获超低损耗。</text>

    <text x="84" y="615" font-size="24" font-weight="bold" fill="#0352A4">结论：性能是“热处理出来的”，非合金名自带！</text>
  </g>

  <!-- Right: Correction -->
  <g id="CorrectCol" data-pptx-bounds="655 135 565 515">
    <rect x="655" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="655" y="135" width="565" height="48" rx="6" fill="#FEE2E2"/>
    <text x="675" y="168" font-size="24" font-weight="bold" fill="#B91C1C">对放电制粉实际状态的纠偏辨正</text>

    <rect x="680" y="205" width="515" height="135" rx="4" fill="#FFFFFF" stroke="#DC2626" stroke-width="1.5"/>
    <text x="696" y="245" font-size="26" font-weight="bold" fill="#DC2626">学术错误：称放电态CuNb为纳米晶粉末</text>
    <text x="696" y="285" font-size="26" fill="#334155">• JMPT 2024 证实其XRD仅见非晶弥散包；</text>
    <text x="696" y="320" font-size="26" fill="#334155">• 放电微球内根本未析出 10 nm 晶粒！</text>

    <text x="680" y="380" font-size="28" font-weight="bold" fill="#B91C1C">状态真相：未经退火只是非晶前驱体</text>
    <text x="680" y="420" font-size="28" fill="#334155">• 未经 550℃ 退火的 CuNb 只是非晶；</text>
    <text x="680" y="460" font-size="28" fill="#334155">• 因 Nb 产生畸变，粉芯损耗反而更高；</text>
    <text x="680" y="500" font-size="28" fill="#334155">• 实测损耗比 FeSiB 高出 18.6%<tspan x="680" dy="38">(70.1 vs 59.1 mW/cm³)。</tspan></text>

    <rect x="680" y="535" width="515" height="95" rx="4" fill="#FEF2F2" stroke="#FCA5A5" stroke-width="1"/>
    <text x="696" y="572" font-size="24" font-weight="bold" fill="#B91C1C">规范：未退火微粉严禁称“纳米晶”，</text>
    <text x="696" y="605" font-size="22" fill="#7F1D1D">必须统一称为“非晶前驱体粉末”！</text>
  </g>"""
)

# ==========================================
# H2_07: 退火窗口辨析
# ==========================================
slides["H2_07_annealing_window_vs_dsc_peaks.svg"] = (
    "候选稿 H2-07 · 热力学退火窗口辨析",
    "晶化动力学辨析：DSC峰温差 ΔTx 与最佳磁性退火窗口",
    "18",
    "实测依据：Kubota et al., J Alloys Compd 509S (2011) S416-S419 · 事实库 F013",
    """  <!-- Left: DSC Data -->
  <g id="DscCol" data-pptx-bounds="60 135 565 515">
    <rect x="60" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="60" y="135" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="80" y="168" font-size="24" font-weight="bold" fill="#0352A4">热学测量表象：DSC 示差曲线双峰间距 [F013]</text>

    <text x="84" y="225" font-size="28" font-weight="bold" fill="#0F172A">Kubota 实测(Fe85Si2B8P4Cu1)：</text>
    <text x="84" y="265" font-size="28" fill="#334155">• 第一析晶峰 Tx1(α-Fe)：约 420 ℃；</text>
    <text x="84" y="305" font-size="28" fill="#334155">• 第二析晶峰 Tx2(化合物)：约 550 ℃；</text>
    <text x="84" y="345" font-size="28" fill="#0352A4">• 两次晶化温差：<tspan x="84" dy="38" font-weight="bold">ΔTx = Tx2 - Tx1 > 130 ℃</tspan></text>

    <line x1="84" y1="395" x2="600" y2="395" stroke="#CBD5E1" stroke-width="1"/>

    <rect x="84" y="405" width="515" height="120" rx="4" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>
    <text x="96" y="445" font-size="24" font-weight="bold" fill="#B91C1C">普遍流传的文献认知陷阱：</text>
    <text x="96" y="480" font-size="22" fill="#334155">“ΔTx 高达 130℃ 以上，工艺宽裕极易操作。”</text>
    <text x="96" y="510" font-size="22" font-weight="bold" fill="#B91C1C">事实判定：这是对物理机制的严重误读！</text>

    <text x="84" y="565" font-size="24" fill="#0F172A">ΔTx 仅表示相变热学温差，非安全退火窗口！</text>
    <text x="84" y="605" font-size="24" fill="#64748B">不能与过冷液相区 (Tg至Tx) 混为一谈。</text>
  </g>

  <!-- Right: Real Window -->
  <g id="RealCol" data-pptx-bounds="655 135 565 515">
    <rect x="655" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="655" y="135" width="565" height="48" rx="6" fill="#FEE2E2"/>
    <text x="675" y="168" font-size="24" font-weight="bold" fill="#B91C1C">磁性能真相：最佳退火温区实际极为狭窄</text>

    <text x="680" y="225" font-size="28" font-weight="bold" fill="#0F172A">退火实测曲线 (Kubota 2011 Fig. 3)：</text>
    <text x="680" y="265" font-size="28" fill="#334155">• &lt; 440 ℃：形核不充分，内应力未消；</text>
    <text x="680" y="305" font-size="28" fill="#059669">• <tspan font-weight="bold">445 ~ 465 ℃ (仅 20 ℃ 窄温区)：</tspan></text>
    <text x="705" y="340" font-size="26" font-weight="bold" fill="#059669">获得 Hc &lt; 10 A/m 软磁峰值；</text>
    <text x="680" y="380" font-size="28" fill="#DC2626">• &gt; 470 ℃：晶粒粗化，矫顽力飙升！</text>

    <line x1="680" y1="415" x2="1200" y2="415" stroke="#CBD5E1" stroke-width="1"/>

    <rect x="680" y="445" width="515" height="185" rx="4" fill="#FEF2F2" stroke="#FCA5A5" stroke-width="1"/>
    <text x="696" y="485" font-size="24" font-weight="bold" fill="#B91C1C">对本科毕设的警示：</text>
    <text x="696" y="525" font-size="24" fill="#7F1D1D">① 真实退火控温窗口仅有区区 20 ℃；</text>
    <text x="696" y="565" font-size="24" fill="#7F1D1D">② 普通管式炉温场波动极易造成晶粒粗化；</text>
    <text x="696" y="605" font-size="24" fill="#7F1D1D">③ 毕设坚决避免使用高Fe体系做初始探索！</text>
  </g>"""
)

# ==========================================
# H2_08: 高Fe秒级快热依赖
# ==========================================
slides["H2_08_high_fe_rapid_annealing_dependence.svg"] = (
    "候选稿 H2-08 · 特种装备依赖反思",
    "无Cu/Nb高Fe体系工艺依赖：秒级接触快热与装备壁垒",
    "19",
    "文献溯源：Li et al., Materials Today 42 (2021) 49-56 · 事实库 F014-F015",
    """  <!-- Left: Case Study -->
  <g id="CaseCol" data-pptx-bounds="60 135 565 515">
    <rect x="60" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="60" y="135" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="80" y="168" font-size="24" font-weight="bold" fill="#0352A4">Li 2021 Materials Today 反例实证核验 [S5]</text>

    <text x="84" y="225" font-size="28" font-weight="bold" fill="#0F172A">成分设计：Fe85.5B10Si2P2C0.5</text>
    <text x="84" y="265" font-size="28" fill="#334155">• ΔTx 达 143 ℃，优化后 Bs 达 1.87 T；</text>
    <text x="84" y="305" font-size="28" fill="#334155">• 摆脱昂贵 Cu/Nb 添加剂，具学术新意。</text>

    <line x1="84" y1="335" x2="600" y2="335" stroke="#CBD5E1" stroke-width="1"/>

    <rect x="84" y="360" width="515" height="150" rx="4" fill="#FFFFFF" stroke="#0352A4" stroke-width="1.5"/>
    <text x="96" y="400" font-size="24" font-weight="bold" fill="#0352A4">达成前提：自制接触式秒级超快退火</text>
    <text x="96" y="440" font-size="24" fill="#334155">• 铜块接触传热实现高升温速率；</text>
    <text x="96" y="475" font-size="24" fill="#C00000">• 时间必须极其精确控制在 <tspan font-weight="bold">12 秒！</tspan></text>
    <text x="96" y="500" font-size="22" fill="#64748B">• 获得 ~21 nm 细晶；普通慢退火软磁恶化。</text>

    <text x="84" y="555" font-size="24" fill="#0F172A">结论：制造性仅针对其自制薄带装置；</text>
    <text x="84" y="590" font-size="22" fill="#64748B">未取得同成分水中放电制粉后同工况直接证据。</text>
  </g>

  <!-- Right: Lab Reality -->
  <g id="RealityCol" data-pptx-bounds="655 135 565 515">
    <rect x="655" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="655" y="135" width="565" height="48" rx="6" fill="#FEE2E2"/>
    <text x="675" y="168" font-size="24" font-weight="bold" fill="#B91C1C">本科毕设现实断层：常规装备无法跨越</text>

    <text x="680" y="225" font-size="28" font-weight="bold" fill="#B91C1C">1. 实验室退火炉升温速率断层</text>
    <text x="680" y="265" font-size="28" fill="#334155">• 管式炉升温速率仅 10~20 ℃/min；</text>
    <text x="680" y="305" font-size="28" fill="#334155">• 慢速升温过程晶粒必然恶性粗化；</text>
    <text x="680" y="345" font-size="28" fill="#334155">• 无法实现 12 秒恒温即停快速控制。</text>

    <text x="680" y="415" font-size="28" font-weight="bold" fill="#B91C1C">2. 微细粉末无法“接触传导”快退火</text>
    <text x="680" y="455" font-size="28" fill="#334155">• 微米级微球导热阻力大；</text>
    <text x="680" y="495" font-size="28" fill="#334155">• 夹压接触退火极易导致粉末冷焊烧结；</text>
    <text x="680" y="535" font-size="28" fill="#334155">• 无法将带材快热工艺简单套用于粉体。</text>

    <rect x="680" y="575" width="515" height="55" rx="4" fill="#FEF2F2"/>
    <text x="696" y="612" font-size="22" font-weight="bold" fill="#B91C1C">选型裁决：本科阶段若无装备，该路线不可行。</text>
  </g>"""
)

# ==========================================
# H2_09: 升级演化时间轴
# ==========================================
slides["H2_09_upgrade_roadmap_timeline.svg"] = (
    "候选稿 H2-09 · 升级演进时间轴",
    "软磁合金体系升级演化时间轴：从本科毕设到硕博深造",
    "20",
    "技术演进：从单变量物理基础到极端装备前沿攻关",
    """  <!-- 3 Stages Timeline -->
  <!-- Phase 1 -->
  <g id="Ph1" data-pptx-bounds="60 135 365 515">
    <rect x="60" y="135" width="365" height="515" rx="6" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
    <rect x="60" y="135" width="365" height="46" rx="6" fill="#0352A4"/>
    <text x="76" y="167" font-size="22" font-weight="bold" fill="#FFFFFF">第一阶段：本科毕设 (当前基线)</text>

    <text x="76" y="225" font-size="24" font-weight="bold" fill="#059669">核心目标：放电物理机制解耦</text>
    <text x="76" y="265" font-size="22" fill="#334155">• 基准：Fe78Si9B13 (1K101)；</text>
    <text x="76" y="300" font-size="22" fill="#334155">• 物理：脉冲能量与微滴破碎；</text>
    <text x="76" y="335" font-size="22" fill="#334155">• 表征：SEM球化率、XRD物相；</text>
    <text x="76" y="370" font-size="22" fill="#334155">• 装置：70V电源与常温水槽。</text>

    <rect x="76" y="440" width="333" height="185" rx="4" fill="#FFFFFF" stroke="#0352A4" stroke-width="1.5"/>
    <text x="90" y="480" font-size="22" font-weight="bold" fill="#0352A4">产出预期：</text>
    <text x="90" y="520" font-size="22" fill="#0F172A">① 建立能量-粒径方程；<tspan x="90" dy="32">② 探明原位绝缘层机制；</tspan><tspan x="90" dy="32">③ 完成严谨毕业论文。</tspan></text>
  </g>

  <!-- Phase 2 -->
  <g id="Ph2" data-pptx-bounds="457 135 365 515">
    <rect x="457" y="135" width="365" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="457" y="135" width="365" height="46" rx="6" fill="#EBF3FB"/>
    <text x="473" y="167" font-size="22" font-weight="bold" fill="#0352A4">第二阶段：硕士阶段 (进阶升级)</text>

    <text x="473" y="225" font-size="24" font-weight="bold" fill="#0F172A">核心目标：纳米晶化组织调控</text>
    <text x="473" y="265" font-size="22" fill="#334155">• 升级：1K107 非晶前驱体；</text>
    <text x="473" y="300" font-size="22" fill="#334155">• 装备：可控气氛微型退火炉；</text>
    <text x="473" y="335" font-size="22" fill="#334155">• 表征：TEM观察 ~10nm 晶粒；</text>
    <text x="473" y="370" font-size="22" fill="#334155">• 攻关：微粉550℃防烧结钝化。</text>

    <rect x="473" y="440" width="333" height="185" rx="4" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>
    <text x="487" y="480" font-size="22" font-weight="bold" fill="#0352A4">产出预期：</text>
    <text x="487" y="520" font-size="22" fill="#334155">① 研制低损耗纳米晶粉芯；<tspan x="487" dy="32">② 探明Nb钉扎动力学；</tspan><tspan x="487" dy="32">③ 发表高水平学术论文。</tspan></text>
  </g>

  <!-- Phase 3 -->
  <g id="Ph3" data-pptx-bounds="855 135 365 515">
    <rect x="855" y="135" width="365" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="855" y="135" width="365" height="46" rx="6" fill="#EBF3FB"/>
    <text x="871" y="167" font-size="22" font-weight="bold" fill="#0352A4">第三阶段：前沿极限 (博士专项)</text>

    <text x="871" y="225" font-size="24" font-weight="bold" fill="#0F172A">核心目标：前沿快热装备</text>
    <text x="871" y="265" font-size="22" fill="#334155">• 前沿：高Fe (Bs > 1.85 T)；</text>
    <text x="871" y="300" font-size="22" fill="#334155">• 装备：自制秒级接触快热炉；</text>
    <text x="871" y="335" font-size="22" fill="#334155">• 表征：兆赫兹频段涡流损耗；</text>
    <text x="871" y="370" font-size="22" fill="#334155">• 产业：对标第三代半导体。</text>

    <rect x="871" y="440" width="333" height="185" rx="4" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>
    <text x="885" y="480" font-size="22" font-weight="bold" fill="#0352A4">重大意义：</text>
    <text x="885" y="520" font-size="22" fill="#334155">突破高Fe快热产业化瓶颈，<tspan x="885" dy="32">摆脱稀有金属Nb依赖。</tspan></text>
  </g>"""
)

# ==========================================
# H2_10: 多维指标全息矩阵
# ==========================================
slides["H2_10_multi_dimensional_comparison_matrix.svg"] = (
    "候选稿 H2-10 · 指标与约束全息矩阵",
    "三种候选体系在水放电制粉场景下的指标与约束全息矩阵",
    "21",
    "数据核对：JMPT 333 (2024) · Kubota 2011 · Li 2021 · 事实库 F001-F015",
    """  <!-- Comparison Matrix -->
  <g id="MatrixTable2" data-pptx-bounds="60 135 1160 515">
    <rect x="60" y="135" width="1160" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>

    <!-- Header -->
    <rect x="60" y="135" width="1160" height="50" fill="#0352A4" rx="6"/>
    <text x="80" y="170" font-size="26" font-weight="bold" fill="#FFFFFF">关键技术与工程指标</text>
    <text x="360" y="170" font-size="26" font-weight="bold" fill="#FFFFFF">Fe78Si9B13 (基线)</text>
    <text x="660" y="170" font-size="26" font-weight="bold" fill="#FFFFFF">FeSiBCuNb (进阶)</text>
    <text x="960" y="170" font-size="26" font-weight="bold" fill="#FFFFFF">高Fe系 (前沿)</text>

    <!-- Row 1: Bs -->
    <text x="80" y="230" font-size="26" font-weight="bold" fill="#0F172A">饱和磁感 Bs</text>
    <text x="360" y="230" font-size="26" font-weight="bold" fill="#0352A4">Bs ~ 1.56 T</text>
    <text x="660" y="230" font-size="26" fill="#334155">Bs ~ 1.24 T</text>
    <text x="960" y="230" font-size="26" font-weight="bold" fill="#059669">Bs ~ 1.85 ~ 1.87 T</text>
    <line x1="60" y1="250" x2="1220" y2="250" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 2: 放电相态 -->
    <text x="80" y="305" font-size="26" font-weight="bold" fill="#0F172A">放电微粉实测相态</text>
    <text x="360" y="305" font-size="26" font-weight="bold" fill="#059669">呈现典型非晶弥散包</text>
    <text x="660" y="305" font-size="26" fill="#0352A4">纯非晶前驱体包</text>
    <text x="960" y="305" font-size="26" fill="#DC2626">无直接水放电证据</text>
    <line x1="60" y1="325" x2="1220" y2="325" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 3: 粉芯损耗 -->
    <text x="80" y="380" font-size="26" font-weight="bold" fill="#0F172A">同工艺粉芯损耗</text>
    <text x="360" y="380" font-size="26" font-weight="bold" fill="#059669">59.1 mW/cm³ (优)</text>
    <text x="660" y="380" font-size="26" fill="#334155">70.1 mW/cm³ (略高)</text>
    <text x="960" y="380" font-size="26" fill="#64748B">暂缺同工况粉芯数据</text>
    <line x1="60" y1="400" x2="1220" y2="400" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 4: 热处理门槛 -->
    <text x="80" y="455" font-size="26" font-weight="bold" fill="#0F172A">热处理工艺门槛</text>
    <text x="360" y="455" font-size="26" font-weight="bold" fill="#059669">极低 (无需晶化退火)</text>
    <text x="660" y="455" font-size="26" fill="#334155">较高 (需550℃纯气氛)</text>
    <text x="960" y="455" font-size="26" fill="#DC2626">极高 (需12s快热)</text>
    <line x1="60" y1="475" x2="1220" y2="475" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 5: 选型裁决 -->
    <text x="80" y="535" font-size="26" font-weight="bold" fill="#0352A4">本科选型裁决</text>
    <text x="360" y="535" font-size="26" font-weight="bold" fill="#059669">【唯一优先推荐主线】</text>
    <text x="360" y="570" font-size="22" fill="#334155">方案可行度最高，闭环好</text>
    <text x="660" y="535" font-size="26" font-weight="bold" fill="#0352A4">【可选平行对照】</text>
    <text x="660" y="570" font-size="22" fill="#334155">非晶前驱体对比样验证</text>
    <text x="960" y="535" font-size="26" font-weight="bold" fill="#DC2626">【暂不立项实施】</text>
    <text x="960" y="570" font-size="22" fill="#334155">无快热设备，列为展望</text>
  </g>"""
)

# ==========================================
# H2_11: 毕设实验矩阵实施细则
# ==========================================
slides["H2_11_undergrad_experimental_matrix_details.svg"] = (
    "候选稿 H2-11 · 本科实验矩阵细则",
    "拟定本科放电制粉实验矩阵设计与参数标定方案",
    "22",
    "设计依据：70V脉冲电源参数标定规范 · 事实库 F002",
    """  <!-- Left: Proposed Table -->
  <g id="MatrixPlan" data-pptx-bounds="60 135 565 515">
    <rect x="60" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="60" y="135" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="80" y="168" font-size="24" font-weight="bold" fill="#0352A4">单因素梯度测试矩阵 (标为：拟定方案)</text>

    <!-- Table Header -->
    <rect x="75" y="195" width="535" height="46" fill="#0352A4" rx="4"/>
    <text x="90" y="228" font-size="24" font-weight="bold" fill="#FFFFFF">试验组别</text>
    <text x="235" y="228" font-size="24" font-weight="bold" fill="#FFFFFF">母带材质</text>
    <text x="380" y="228" font-size="24" font-weight="bold" fill="#FFFFFF">电源参数</text>
    <text x="495" y="228" font-size="24" font-weight="bold" fill="#FFFFFF">预估单能</text>

    <!-- Row 1 -->
    <text x="90" y="278" font-size="28" font-weight="bold" fill="#0F172A">组别 T-1</text>
    <text x="235" y="278" font-size="28" fill="#334155">1K101</text>
    <text x="380" y="278" font-size="28" fill="#334155">40V, 2.2μF</text>
    <text x="495" y="278" font-size="28" font-weight="bold" fill="#0352A4">~1.1 mJ</text>
    <line x1="75" y1="295" x2="610" y2="295" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 2 -->
    <text x="90" y="340" font-size="28" font-weight="bold" fill="#0F172A">组别 T-2</text>
    <text x="235" y="340" font-size="28" fill="#334155">1K101</text>
    <text x="380" y="340" font-size="28" fill="#334155">50V, 2.2μF</text>
    <text x="495" y="340" font-size="28" font-weight="bold" fill="#0352A4">~1.6 mJ</text>
    <line x1="75" y1="357" x2="610" y2="357" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 3 -->
    <text x="90" y="402" font-size="28" font-weight="bold" fill="#0F172A">组别 T-3</text>
    <text x="235" y="402" font-size="28" fill="#334155">1K101</text>
    <text x="380" y="402" font-size="28" fill="#334155">60V, 2.2μF</text>
    <text x="495" y="402" font-size="28" font-weight="bold" fill="#0352A4">~2.1 mJ</text>
    <line x1="75" y1="419" x2="610" y2="419" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 4 -->
    <text x="90" y="464" font-size="28" font-weight="bold" fill="#0F172A">组别 T-4</text>
    <text x="235" y="464" font-size="28" fill="#334155">1K101</text>
    <text x="380" y="464" font-size="28" fill="#334155">70V, 2.2μF</text>
    <text x="495" y="464" font-size="28" font-weight="bold" fill="#0352A4">~2.7 mJ</text>
    <line x1="75" y1="481" x2="610" y2="481" stroke="#E2E8F0" stroke-width="1"/>

    <text x="84" y="535" font-size="22" fill="#334155">注：以上单能为电容储能理论估算；</text>
    <text x="84" y="570" font-size="22" fill="#C00000">实际单脉冲输入必须由示波器波形积分标定！</text>
    <text x="84" y="605" font-size="20" fill="#64748B">条带规格：固定为 1K101 商业带 (宽50mm，厚30μm)。</text>
  </g>

  <!-- Right: Control Protocols -->
  <g id="ControlCol" data-pptx-bounds="655 135 565 515">
    <rect x="655" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="655" y="135" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="675" y="168" font-size="24" font-weight="bold" fill="#0352A4">关键实验控制规范与防失真对策</text>

    <text x="680" y="225" font-size="28" font-weight="bold" fill="#0F172A">1. 放电波形高保真采集</text>
    <text x="680" y="265" font-size="28" fill="#334155">• 差分电压探头直接并联在电极根部；</text>
    <text x="680" y="305" font-size="28" fill="#334155">• 高频电流互感器监测回路真实电流；</text>
    <text x="680" y="345" font-size="28" fill="#334155">• 杜绝将电源旋钮面板值当放电量。</text>

    <text x="680" y="415" font-size="28" font-weight="bold" fill="#0F172A">2. 微粉收集防氧化规程</text>
    <text x="680" y="455" font-size="28" fill="#334155">• 收集微粉立即无水乙醇脱水 3 次；</text>
    <text x="680" y="495" font-size="28" fill="#334155">• 50 ℃ 真空干燥箱烘干 4 小时密封；</text>
    <text x="680" y="535" font-size="28" fill="#334155">• 严禁常压高温烘烤防止氧化锈蚀。</text>

    <rect x="680" y="565" width="515" height="65" rx="4" fill="#EBF3FB"/>
    <text x="696" y="605" font-size="22" font-weight="bold" fill="#0352A4">安全终止：若出现持续拉弧或大块碎渣立即停机！</text>
  </g>"""
)

# ==========================================
# H2_12: 毕设选型终审结语与防陷阱
# ==========================================
slides["H2_12_thesis_conclusion_and_trap_prevention.svg"] = (
    "候选稿 H2-12 · 研判收官与学术防陷阱",
    "毕设选型终审结语：学术规范恪守与防陷阱清单",
    "23",
    "学术准则：恪守数据真相 · 严守答辩底线",
    """  <!-- Left: Traps to Avoid -->
  <g id="TrapCol" data-pptx-bounds="60 135 565 515">
    <rect x="60" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="60" y="135" width="565" height="48" rx="6" fill="#FEE2E2"/>
    <text x="80" y="168" font-size="24" font-weight="bold" fill="#B91C1C">毕设学术诚信：防陷阱清单 (六大红线)</text>

    <text x="84" y="220" font-size="22" fill="#7F1D1D"><tspan font-weight="bold">① 严禁跨文献拼接：</tspan>不拼凑A文磁感与B文损耗；</text>
    <text x="84" y="258" font-size="22" fill="#7F1D1D"><tspan font-weight="bold">② 严禁混淆物理形态：</tspan>致密带材指标不等同粉芯；</text>
    <text x="84" y="296" font-size="22" fill="#7F1D1D"><tspan font-weight="bold">③ 严禁相态李代桃僵：</tspan>未退火CuNb不能叫纳米晶；</text>
    <text x="84" y="334" font-size="22" fill="#7F1D1D"><tspan font-weight="bold">④ 严禁误判退火窗口：</tspan>双峰温差 ΔTx 不等于退火区；</text>
    <text x="84" y="372" font-size="22" fill="#7F1D1D"><tspan font-weight="bold">⑤ 严禁直接套用电压：</tspan>70V电源峰值非放电电压；</text>
    <text x="84" y="410" font-size="22" fill="#7F1D1D"><tspan font-weight="bold">⑥ 严禁虚报实验就绪：</tspan>未测配方标“拟定方案”。</text>

    <rect x="84" y="465" width="515" height="165" rx="4" fill="#FFFFFF" stroke="#DC2626" stroke-width="1.5"/>
    <text x="96" y="500" font-size="22" font-weight="bold" fill="#B91C1C">首要原则重申 (底层风格约束)：</text>
    <text x="96" y="535" font-size="22" fill="#0F172A">“数据真实、来源透明，优先于美观与完整。”</text>
    <text x="96" y="570" font-size="20" fill="#334155">• 定量数据均核验到文献具体图表与事实库；</text>
    <text x="96" y="605" font-size="20" fill="#334155">• 诚实标明未知与局限，绝不虚构数据。</text>
  </g>

  <!-- Right: Victory Strategy -->
  <g id="VictoryCol" data-pptx-bounds="655 135 565 515">
    <rect x="655" y="135" width="565" height="515" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="655" y="135" width="565" height="48" rx="6" fill="#EBF3FB"/>
    <text x="675" y="168" font-size="24" font-weight="bold" fill="#0352A4">毕业论文决胜策略与学术主张</text>

    <rect x="680" y="210" width="515" height="120" rx="4" fill="#FFFFFF" stroke="#0352A4" stroke-width="1.5"/>
    <text x="696" y="248" font-size="24" font-weight="bold" fill="#0352A4">主张 1：立足 Fe78Si9B13 构筑确定支点</text>
    <text x="696" y="285" font-size="24" fill="#334155">• 集中探索放电能量与微球形成机制；</text>
    <text x="696" y="315" font-size="24" fill="#334155">• 用成熟材料做出深厚物理规律。</text>

    <rect x="680" y="345" width="515" height="120" rx="4" fill="#FFFFFF" stroke="#0352A4" stroke-width="1.5"/>
    <text x="696" y="383" font-size="24" font-weight="bold" fill="#0352A4">主张 2：以严谨升级树彰显学术视野</text>
    <text x="696" y="420" font-size="24" fill="#334155">• 清晰论述 CuNb 纳米晶退火与快热壁垒；</text>
    <text x="696" y="450" font-size="24" fill="#334155">• 展现“知其然更知其所以然”的工程理性。</text>

    <rect x="680" y="480" width="515" height="150" rx="4" fill="#EBF3FB" stroke="#0352A4" stroke-width="1"/>
    <text x="696" y="520" font-size="24" font-weight="bold" fill="#0352A4">结语收束：</text>
    <text x="696" y="560" font-size="24" fill="#0F172A">材料选型不是追逐虚高指标的竞标，<tspan x="696" dy="35">而是尊重客观规律与实验条件的科学决断！</tspan></text>
  </g>"""
)

def generate_all():
    count = 0
    for filename, (kicker, title, pagenum, source_note, content_xml) in slides.items():
        svg_code = build_svg(kicker, title, pagenum, source_note, content_xml)
        filepath = os.path.join(OUTPUT_DIR, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(svg_code)
        count += 1
    print(f"Generated {count} revised SVG slides.")

if __name__ == "__main__":
    generate_all()
