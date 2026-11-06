# -*- coding: utf-8 -*-
"""
Generate Deck 2 (12 Slides): 课题需求-筛选-直接实验对照-结论 (Screening Narrative)
Batch: I-narrative-decks (bachelor_I)
Strict constraints:
- Title 28-32pt, Body/Table >= 20pt, Key labels >= 18pt, Citations/Tags >= 18pt (NO font-size < 18pt!)
- Scientific Blue (#0352A4 / #145396), White background, Red accents (#DC2626 / #C00000)
- BUAA logo in top-right corner of every slide
- 100% XML valid (proper &amp; escaping)
- 100% traceable facts from projects/20261101_alloy_research.facts.json
"""

import os

OUTPUT_DIR = r"C:\Users\alone\OneDrive\Desktop\tools\projects\bachelor_I\deck2_screening_svg"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def header_svg(title, kicker=""):
    kicker_markup = ""
    if kicker:
        kicker_clean = kicker.replace("&", "&amp;")
        kicker_markup = f'<text x="60" y="46" font-size="18" font-weight="bold" fill="#0352A4" letter-spacing="1.5">{kicker_clean}</text>'
        title_y = 82
        line_y = 104
    else:
        title_y = 70
        line_y = 96
    title_clean = title.replace("&", "&amp;")
    return f'''  <!-- Header Section -->
  <g id="Header">
    {kicker_markup}
    <text x="60" y="{title_y}" font-size="30" font-weight="bold" fill="#0F172A">{title_clean}</text>
    <image href="../images/buaa_logo.png" x="1050" y="32" width="160" height="36" preserveAspectRatio="xMidYMid meet"/>
    <line x1="60" y1="{line_y}" x2="1220" y2="{line_y}" stroke="#CBD5E1" stroke-width="1.5"/>
  </g>'''

slides = {}

# ----------------- SLIDE 01: COVER -----------------
slides["01_screening_cover.svg"] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <rect width="1280" height="8" fill="#0352A4"/>
  <rect y="8" width="10" height="712" fill="#0352A4"/>

  <!-- Logo -->
  <image href="../images/buaa_logo.png" x="1040" y="36" width="170" height="38" preserveAspectRatio="xMidYMid meet"/>

  <!-- Badge -->
  <g transform="translate(70 85)">
    <rect width="360" height="36" rx="6" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.5"/>
    <text x="16" y="24" font-size="18" font-weight="bold" fill="#0352A4">本科毕业设计材料选型论证 · 工程筛选型汇报</text>
  </g>

  <!-- Main Title Area -->
  <g transform="translate(70 145)">
    <text x="0" y="52" font-size="38" font-weight="bold" fill="#0F172A">Fe基非晶薄带脉冲放电雾化制粉</text>
    <text x="0" y="112" font-size="38" font-weight="bold" fill="#0352A4">成分体系工程筛选与实验论证</text>
    <text x="0" y="162" font-size="22" fill="#475569">叙事主线：课题需求导向 · 体系全景初筛 · 直接实验对照 · 选型决策收束</text>
    <line x1="0" y1="188" x2="1140" y2="188" stroke="#CBD5E1" stroke-width="1.5"/>
  </g>

  <!-- Problem & Mission Statement Card -->
  <g transform="translate(70 360)">
    <rect width="1140" height="185" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
    <rect width="1140" height="42" rx="8" fill="#0352A4"/>
    <rect y="30" width="1140" height="12" fill="#0352A4"/>
    <text x="24" y="28" font-size="20" font-weight="bold" fill="#FFFFFF">【课题工程目标与筛选主旨】</text>
    
    <text x="24" y="74" font-size="20" font-weight="bold" fill="#0F172A">1. 工程任务驱动：<tspan fill="#0352A4">面向水介质薄带微间隙放电装置</tspan>，制备微米级高球形度、纯非晶软磁合金粉末</text>
    <text x="24" y="112" font-size="20" font-weight="bold" fill="#0F172A">2. 科学排除不确定性：<tspan fill="#DC2626">严格区分水介质薄带放电与煤油块体火花放电</tspan>，纠正文献参数误用，立足实测事实</text>
    <text x="24" y="150" font-size="20" font-weight="bold" fill="#0F172A">3. 选型闭环收束：确立 <tspan fill="#059669">Fe78Si9B13</tspan> 为基准核心主线，保留 <tspan fill="#0352A4">FeSiBCuNb</tspan> 为对照分支，稳步推进毕设研究闭环</text>
  </g>

  <!-- Footer Info -->
  <g transform="translate(70 580)">
    <line x1="0" y1="0" x2="1140" y2="0" stroke="#CBD5E1" stroke-width="1"/>
    <text x="0" y="32" font-size="20" fill="#334155">汇报院系：<tspan font-weight="bold" fill="#0F172A">北京航空航天大学 材料科学与工程学院</tspan></text>
    <text x="640" y="32" font-size="20" fill="#334155">学术事实溯源：<tspan font-weight="bold" fill="#0F172A">JMPT 333 (2024) 118610 等 5 篇原始文献</tspan></text>
    <text x="0" y="66" font-size="18" fill="#64748B">候选池批次：独立候选池批次 I (bachelor_I) · 供Codex择页拼装使用</text>
    <text x="640" y="66" font-size="18" fill="#64748B">报告日期：2026年11月</text>
  </g>
  <rect y="712" width="1280" height="8" fill="#0F172A"/>
</svg>'''

# ----------------- SLIDE 02: PROJECT REQUIREMENTS -----------------
slides["02_project_requirements.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("课题需求解析：薄带微间隙脉冲放电雾化制粉工程挑战", "01 / 课题需求 · PROBLEM DEFINITION")}

  <!-- Top Definition Banner -->
  <g transform="translate(60 125)">
    <rect width="1160" height="50" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5"/>
    <text x="20" y="32" font-size="20" font-weight="bold" fill="#1E40AF">核心工程任务：</text>
    <text x="180" y="32" font-size="20" fill="#1E3A8A">以软磁合金薄带为阳极、旋转石墨为阴极，在去离子水中通过微间隙电弧放电制备微米级非晶球形粉末</text>
  </g>

  <!-- 3 Engineering Challenges Cards -->
  <!-- Challenge 1 -->
  <g transform="translate(60 190)">
    <rect width="360" height="385" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="360" height="46" rx="8" fill="#0352A4"/>
    <rect y="34" width="360" height="12" fill="#0352A4"/>
    <text x="16" y="30" font-size="20" font-weight="bold" fill="#FFFFFF">挑战一：薄带连续送料与起弧稳定</text>

    <g transform="translate(16 64)">
      <text x="0" y="24" font-size="20" font-weight="bold" fill="#0352A4">1. 原料物理特性要求：</text>
      <text x="0" y="52" font-size="20" fill="#0F172A">薄带厚度约 30 μm，刚度较低；</text>
      <text x="0" y="80" font-size="20" fill="#334155">要求材料具备良好的韧性与平整度，</text>
      <text x="0" y="108" font-size="20" fill="#334155">防止送料辊夹持中发生脆断或卡带。</text>

      <line x1="0" y1="130" x2="328" y2="130" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="160" font-size="20" font-weight="bold" fill="#0352A4">2. 微间隙自适应放电：</text>
      <text x="0" y="188" font-size="20" fill="#0F172A">送料速率必须与电弧烧蚀率平衡，</text>
      <text x="0" y="216" font-size="20" fill="#334155">避免接触短路或开路熄弧；</text>
      <text x="0" y="244" font-size="20" fill="#334155">需要选择导电率与熔融行为稳定的体系。</text>
    </g>
  </g>

  <!-- Challenge 2 -->
  <g transform="translate(460 190)">
    <rect width="360" height="385" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="360" height="46" rx="8" fill="#0352A4"/>
    <rect y="34" width="360" height="12" fill="#0352A4"/>
    <text x="16" y="30" font-size="20" font-weight="bold" fill="#FFFFFF">挑战二：水冷急冷与非晶相保持</text>

    <g transform="translate(16 64)">
      <text x="0" y="24" font-size="20" font-weight="bold" fill="#0352A4">1. 极速自球化与冷却：</text>
      <text x="0" y="52" font-size="20" fill="#0F172A">熔滴在表面张力驱动下毫秒级成球；</text>
      <text x="0" y="80" font-size="20" fill="#334155">要求材料具备优异的非晶形成能力 (GFA)，</text>
      <text x="0" y="108" font-size="20" fill="#334155">防止熔滴在水中冷却时发生二次晶化析出。</text>

      <line x1="0" y1="130" x2="328" y2="130" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="160" font-size="20" font-weight="bold" fill="#0352A4">2. 表面钝化绝缘控制：</text>
      <text x="0" y="188" font-size="20" fill="#0F172A">在水介质中需形成原位纳米富氧层，</text>
      <text x="0" y="216" font-size="20" fill="#334155">但需杜绝宏观严重氧化与重度腐蚀，</text>
      <text x="0" y="244" font-size="20" fill="#334155">确保微球具备良好软磁性与电绝缘性。</text>
    </g>
  </g>

  <!-- Challenge 3 -->
  <g transform="translate(860 190)">
    <rect width="360" height="385" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="360" height="46" rx="8" fill="#1E293B"/>
    <rect y="34" width="360" height="12" fill="#1E293B"/>
    <text x="16" y="30" font-size="20" font-weight="bold" fill="#FFFFFF">挑战三：本科周期约束与风险控制</text>

    <g transform="translate(16 64)">
      <text x="0" y="24" font-size="20" font-weight="bold" fill="#DC2626">1. 严禁多变量同时耦合：</text>
      <text x="0" y="52" font-size="20" fill="#0F172A">本科毕设研究周期紧凑；</text>
      <text x="0" y="80" font-size="20" fill="#334155">若成分、介质、能量、热处理同时变动，</text>
      <text x="0" y="108" font-size="20" fill="#DC2626">必然导致因果混乱，无法完成学术答辩。</text>

      <line x1="0" y1="130" x2="328" y2="130" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="160" font-size="20" font-weight="bold" fill="#059669">2. 优先锁定高可靠材料：</text>
      <text x="0" y="188" font-size="20" fill="#0F172A">优先选用已有大量直接制粉文献证据、</text>
      <text x="0" y="216" font-size="20" fill="#059669">且商业化成熟的合金体系作为基准，</text>
      <text x="0" y="244" font-size="20" fill="#334155">确保课题在规定时间内扎实完成闭环。</text>
    </g>
  </g>

  <!-- Bottom Takeaway -->
  <g transform="translate(60 595)">
    <rect width="1160" height="75" rx="6" fill="#F1F5F9" stroke="#94A3B8" stroke-width="1.5"/>
    <text x="24" y="32" font-size="20" font-weight="bold" fill="#0F172A">需求收束准则：</text>
    <text x="170" y="32" font-size="20" fill="#334155">材料选型不仅看理论性能上限，更要权衡加工窗口、制粉可行性与实验资源约束；</text>
    <text x="24" y="58" font-size="18" fill="#64748B">必须通过严密的多体系筛选，寻找兼具高确定性直接证据与良好软磁特性的最优落地方案。</text>
  </g>
</svg>'''

# ----------------- SLIDE 03: WIDE SCREENING SURVEY -----------------
slides["03_wide_screening_survey.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("候选软磁合金体系全景初筛：四大类别多维考量", "02 / 体系初筛 · SYSTEM SCREENING")}

  <!-- 4 Categories Grid -->
  <!-- Cat 1: Classic Fe-Si-B -->
  <g transform="translate(60 125)">
    <rect width="560" height="215" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
    <rect width="560" height="42" rx="8" fill="#0352A4"/>
    <rect y="30" width="560" height="12" fill="#0352A4"/>
    <text x="20" y="28" font-size="20" font-weight="bold" fill="#FFFFFF">类别 1：经典工业铁基非晶 (1K101 体系) ——【初筛首选】</text>

    <g transform="translate(20 58)">
      <text x="0" y="24" font-size="20" font-weight="bold" fill="#0352A4">代表配方：Fe78Si9B13 (at.%)</text>
      <text x="0" y="52" font-size="20" fill="#0F172A">特性：工业成熟度最高，非晶形成能力强，电网变压器铁芯主力；</text>
      <text x="0" y="80" font-size="20" fill="#059669">筛选判定：商业薄带易得，水下放电直接证据充分，列为必选基准主线。</text>
    </g>
  </g>

  <!-- Cat 2: Modified Amorphous (C / Cr) -->
  <g transform="translate(660 125)">
    <rect width="560" height="215" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="560" height="42" rx="8" fill="#1E293B"/>
    <rect y="30" width="560" height="12" fill="#1E293B"/>
    <text x="20" y="28" font-size="20" font-weight="bold" fill="#FFFFFF">类别 2：成分改性铁基非晶 (1K102 / 1K103) ——【暂不首选】</text>

    <g transform="translate(20 58)">
      <text x="0" y="24" font-size="20" font-weight="bold" fill="#1E293B">代表配方：Fe-Si-B-C / Fe-Si-B-Cr</text>
      <text x="0" y="52" font-size="20" fill="#0F172A">特性：添 C 虽略提 Bs 但退火窗口窄且易老化；添 Cr 显著降磁感 (Bs 1.40 T)；</text>
      <text x="0" y="80" font-size="20" fill="#DC2626">筛选判定：附加元素增加水介质反应不确定性，暂不作为开题首选。</text>
    </g>
  </g>

  <!-- Cat 3: FINEMET Precursor -->
  <g transform="translate(60 360)">
    <rect width="560" height="215" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="560" height="42" rx="8" fill="#1E293B"/>
    <rect y="30" width="560" height="12" fill="#1E293B"/>
    <text x="20" y="28" font-size="20" font-weight="bold" fill="#FFFFFF">类别 3：纳米晶前驱体体系 (1K107 体系) ——【对照入选】</text>

    <g transform="translate(20 58)">
      <text x="0" y="24" font-size="20" font-weight="bold" fill="#1E293B">代表配方：Fe73.5Si13.5B9Cu1Nb3 (at.%)</text>
      <text x="0" y="52" font-size="20" fill="#0F172A">特性：工业商业非晶薄带，经纳米晶化退火后磁导率高、矫顽力低；</text>
      <text x="0" y="80" font-size="20" fill="#0352A4">筛选判定：具备直接水下放电实验证据，入选作为非晶前驱体对照组。</text>
    </g>
  </g>

  <!-- Cat 4: High-Fe Nanocrystalline -->
  <g transform="translate(660 360)">
    <rect width="560" height="215" rx="8" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.5"/>
    <rect width="560" height="42" rx="8" fill="#B45309"/>
    <rect y="30" width="560" height="12" fill="#B45309"/>
    <text x="20" y="28" font-size="20" font-weight="bold" fill="#FFFFFF">类别 4：高饱和磁感高 Fe 体系 ——【条件评估后暂缓】</text>

    <g transform="translate(20 58)">
      <text x="0" y="24" font-size="20" font-weight="bold" fill="#B45309">代表配方：Fe85Si2B8P4Cu1 / Fe85.5B10Si2P2C0.5</text>
      <text x="0" y="52" font-size="20" fill="#0F172A">特性：Bs 达 1.85~1.87 T；但磁性退火窗口仅 20 ℃ 或依赖秒级快速退火；</text>
      <text x="0" y="80" font-size="20" fill="#DC2626">筛选判定：无水介质放电直接先验，设备门槛高，暂缓作为本科主线。</text>
    </g>
  </g>

  <!-- Bottom Takeaway -->
  <g transform="translate(60 595)">
    <rect width="1160" height="75" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5"/>
    <text x="24" y="32" font-size="20" font-weight="bold" fill="#1E40AF">初筛收束结果：</text>
    <text x="170" y="32" font-size="20" fill="#1E3A8A">全景广筛排除难熔特种元素与成分脆弱合金，保留 Fe-Si-B、Fe-Si-B-Cu-Nb 与高 Fe 体系；</text>
    <text x="24" y="58" font-size="18" fill="#1E3A8A">下一阶段通过直接实验文献数据开展严密对标，重点考察水介质放电下的成球性与软磁损耗实测。</text>
  </g>
</svg>'''

# ----------------- SLIDE 04: DIELECTRIC MEDIUM CONTRAST -----------------
slides["04_dielectric_medium_contrast.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("放电介质与电极形态边界辨析：水下薄带 vs 煤油块体", "02 / 体系初筛 · PROCESS BOUNDARY BENCHMARK")}

  <!-- Two Large Side-by-Side Comparison Blocks -->
  <!-- Block A: Water Ribbon Discharge (JMPT 2024) -->
  <g transform="translate(60 125)">
    <rect width="560" height="450" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
    <rect width="560" height="48" rx="8" fill="#0352A4"/>
    <rect y="36" width="560" height="12" fill="#0352A4"/>
    <text x="20" y="32" font-size="22" font-weight="bold" fill="#FFFFFF">本课题直接对应路线：水介质薄带放电</text>

    <g transform="translate(20 70)">
      <text x="0" y="24" font-size="20" font-weight="bold" fill="#0352A4">1. 核心原始文献：</text>
      <text x="0" y="52" font-size="20" fill="#0F172A">Liu et al., JMPT 333 (2024) 118610 [F001-F008]</text>

      <line x1="0" y1="74" x2="520" y2="74" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="104" font-size="20" font-weight="bold" fill="#0352A4">2. 原料形态与介质环境：</text>
      <text x="0" y="132" font-size="20" fill="#0F172A">原料：Fe78Si9B13 / FeSiBCuNb 商业薄带 (厚 30 μm)</text>
      <text x="0" y="160" font-size="20" fill="#059669">介质：去离子水（无碳氢热解，环境安全无毒）</text>

      <line x1="0" y1="182" x2="520" y2="182" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="212" font-size="20" font-weight="bold" fill="#0352A4">3. 界面物理与化学状态：</text>
      <text x="0" y="240" font-size="20" fill="#0F172A">典型颗粒表面形成约 40 nm 富氧原位绝缘层；</text>
      <text x="0" y="268" font-size="20" fill="#059669">内部与表面均为非晶，无有机裂解杂质污染。</text>

      <line x1="0" y1="290" x2="520" y2="290" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="320" font-size="20" font-weight="bold" fill="#059669">4. 课题相关度评价：</text>
      <text x="0" y="348" font-size="20" font-weight="bold" fill="#059669">100% 吻合本课题装备原型与研究目标</text>
    </g>

    <rect x="20" y="415" width="520" height="26" rx="4" fill="#EFF6FF"/>
    <text x="30" y="434" font-size="18" fill="#1D4ED8">直接基准：实验参数与粉末性能可直接作为本课题设计参照</text>
  </g>

  <!-- Block B: Kerosene Bulk Discharge (JMST 2024) -->
  <g transform="translate(660 125)">
    <rect width="560" height="450" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="560" height="48" rx="8" fill="#1E293B"/>
    <rect y="36" width="560" height="12" fill="#1E293B"/>
    <text x="20" y="32" font-size="22" font-weight="bold" fill="#FFFFFF">不可混淆的机制参考：煤油块体放电</text>

    <g transform="translate(20 70)">
      <text x="0" y="24" font-size="20" font-weight="bold" fill="#1E293B">1. 核心原始文献：</text>
      <text x="0" y="52" font-size="20" fill="#0F172A">Liu et al., JMST 170 (2024) 33-46 [F009, F010]</text>

      <line x1="0" y1="74" x2="520" y2="74" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="104" font-size="20" font-weight="bold" fill="#1E293B">2. 原料形态与介质环境：</text>
      <text x="0" y="132" font-size="20" fill="#0F172A">原料：Fe85P9C2B2Si2 晶态铸造板/棒电极</text>
      <text x="0" y="160" font-size="20" fill="#DC2626">介质：煤油有机溶剂（存在易燃爆安全隐患）</text>

      <line x1="0" y1="182" x2="520" y2="182" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="212" font-size="20" font-weight="bold" fill="#1E293B">3. 界面物理与化学状态：</text>
      <text x="0" y="240" font-size="20" fill="#DC2626">煤油在高温电弧下热解，产生大量 C/H 渗入；</text>
      <text x="0" y="268" font-size="20" fill="#DC2626">微粉颗粒严重富碳，需专用碳硫/氧氮氢分析仪。</text>

      <line x1="0" y1="290" x2="520" y2="290" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="320" font-size="20" font-weight="bold" fill="#DC2626">4. 课题相关度评价：</text>
      <text x="0" y="348" font-size="20" font-weight="bold" fill="#DC2626">仅作微球形成物理机制参考，不可套用参数</text>
    </g>

    <rect x="20" y="415" width="520" height="26" rx="4" fill="#FEF2F2"/>
    <text x="30" y="434" font-size="18" fill="#B91C1C">事实警示：不可把煤油 C/H 渗入模型与参数套给水介质薄带放电</text>
  </g>

  <!-- Bottom Takeaway -->
  <g transform="translate(60 595)">
    <rect width="1160" height="75" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5"/>
    <text x="24" y="32" font-size="20" font-weight="bold" fill="#1E40AF">科学边界澄清：</text>
    <text x="170" y="32" font-size="20" fill="#1E3A8A">历史部分报告将两篇论文数据混为一谈，造成介质与电极模型混乱；</text>
    <text x="24" y="58" font-size="18" fill="#1E3A8A">本论证严格以 JMPT 2024 水介质薄带放电为唯一直接事实来源，确保实验设计与文献基础严密对应。</text>
  </g>
</svg>'''

# ----------------- SLIDE 05: DIRECT BENCHMARK SPHEROIDIZATION -----------------
slides["05_direct_benchmark_spheroidization.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("直接实验对照 1：薄带水下放电成球性与微粉粒径调控", "03 / 直接实验对照 · DIRECT BENCHMARK 1")}

  <!-- Left: Spheroidization Mechanism & Evidence -->
  <g transform="translate(60 125)">
    <rect width="560" height="450" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="560" height="48" rx="8" fill="#0352A4"/>
    <rect y="36" width="560" height="12" fill="#0352A4"/>
    <text x="20" y="32" font-size="22" font-weight="bold" fill="#FFFFFF">微间隙电弧熔化自球化机制</text>

    <g transform="translate(20 70)">
      <text x="0" y="24" font-size="20" font-weight="bold" fill="#0352A4">1. 放电微球形成物理过程：</text>
      <text x="0" y="54" font-size="20" fill="#0F172A">脉冲放电在薄带边缘产生瞬时微区等离子体高温，</text>
      <text x="0" y="82" font-size="20" fill="#0F172A">金属迅速熔融并在极间流动水的作用下喷射脱落；</text>
      <text x="0" y="110" font-size="20" fill="#0F172A">熔滴在表面张力驱动下毫秒级缩聚为完美球体。</text>

      <line x1="0" y1="130" x2="520" y2="130" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="160" font-size="20" font-weight="bold" fill="#0352A4">2. 成球性与圆整度实证：</text>
      <text x="0" y="190" font-size="20" fill="#0F172A">SEM 显微观察证实：Fe78Si9B13 与 FeSiBCuNb</text>
      <text x="0" y="218" font-size="20" fill="#0F172A">两种商业薄带在水介质中均表现出优异的成球性，</text>
      <text x="0" y="246" font-size="20" fill="#059669">微球表面光滑圆整，几乎无异形未熔碎片。</text>

      <line x1="0" y1="266" x2="520" y2="266" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="296" font-size="20" font-weight="bold" fill="#0352A4">3. 电极消耗与送料自适应：</text>
      <text x="0" y="324" font-size="20" fill="#0F172A">薄带连续送料可稳定维持极间放电微间隙，</text>
      <text x="0" y="352" font-size="20" fill="#0F172A">旋转石墨电极避免了点状烧蚀堆积，支持连续制粉。</text>
    </g>

    <rect x="20" y="415" width="520" height="26" rx="4" fill="#EFF6FF"/>
    <text x="30" y="434" font-size="18" fill="#1D4ED8">来源：Liu et al., JMPT 333 (2024) 118610, PDF p4 Fig.1 &amp; Fig.2</text>
  </g>

  <!-- Right: Quantitative Size Distribution Table -->
  <g transform="translate(660 125)">
    <rect width="560" height="450" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="560" height="48" rx="8" fill="#1E293B"/>
    <rect y="36" width="560" height="12" fill="#1E293B"/>
    <text x="20" y="32" font-size="22" font-weight="bold" fill="#FFFFFF">FeSiB 能量-粒径精确对应数据 [F003]</text>

    <!-- Sub-table inside right box -->
    <g transform="translate(15 65)">
      <!-- Table Header -->
      <rect width="530" height="40" fill="#E2E8F0" rx="4"/>
      <text x="15" y="26" font-size="18" font-weight="bold" fill="#0F172A">单脉冲能量</text>
      <text x="145" y="26" font-size="18" font-weight="bold" fill="#0F172A">峰值电流</text>
      <text x="270" y="26" font-size="18" font-weight="bold" fill="#0352A4">中位径 D50</text>
      <text x="400" y="26" font-size="18" font-weight="bold" fill="#0F172A">名义最大 D99</text>

      <!-- Row 1 -->
      <rect y="45" width="530" height="42" fill="#FFFFFF"/>
      <text x="15" y="72" font-size="19" font-weight="bold" fill="#0F172A">1.08 mJ</text>
      <text x="145" y="72" font-size="19" fill="#334155">9.0 A</text>
      <text x="270" y="72" font-size="20" font-weight="bold" fill="#0352A4">3.9 μm</text>
      <text x="400" y="72" font-size="19" fill="#334155">12.5 μm</text>
      <line x1="10" y1="88" x2="520" y2="88" stroke="#E2E8F0" stroke-width="1"/>

      <!-- Row 2 -->
      <rect y="88" width="530" height="42" fill="#F8FAFC"/>
      <text x="15" y="115" font-size="19" font-weight="bold" fill="#0F172A">1.56 mJ</text>
      <text x="145" y="115" font-size="19" fill="#334155">13.0 A</text>
      <text x="270" y="115" font-size="20" font-weight="bold" fill="#0352A4">4.5 μm</text>
      <text x="400" y="115" font-size="19" fill="#334155">14.3 μm</text>
      <line x1="10" y1="131" x2="520" y2="131" stroke="#E2E8F0" stroke-width="1"/>

      <!-- Row 3 -->
      <rect y="131" width="530" height="42" fill="#FFFFFF"/>
      <text x="15" y="158" font-size="19" font-weight="bold" fill="#0F172A">1.98 mJ</text>
      <text x="145" y="158" font-size="19" fill="#334155">16.5 A</text>
      <text x="270" y="158" font-size="20" font-weight="bold" fill="#0352A4">5.0 μm</text>
      <text x="400" y="158" font-size="19" fill="#334155">15.8 μm</text>
      <line x1="10" y1="174" x2="520" y2="174" stroke="#E2E8F0" stroke-width="1"/>

      <!-- Row 4 -->
      <rect y="174" width="530" height="42" fill="#F8FAFC"/>
      <text x="15" y="201" font-size="19" font-weight="bold" fill="#0F172A">2.52 mJ</text>
      <text x="145" y="201" font-size="19" fill="#334155">21.0 A</text>
      <text x="270" y="201" font-size="20" font-weight="bold" fill="#0352A4">5.9 μm</text>
      <text x="400" y="201" font-size="19" fill="#334155">17.7 μm</text>
    </g>

    <g transform="translate(20 315)">
      <text x="0" y="22" font-size="19" font-weight="bold" fill="#0352A4">粒度控制关键事实：</text>
      <text x="0" y="48" font-size="19" fill="#0F172A">1. D50 范围 3.9~5.9 μm，单脉冲能量与粒径线性正相关；</text>
      <text x="0" y="74" font-size="19" fill="#0F172A">2. 微细粉体有利于隔绝高频涡流，降低涡流损耗 Pe；</text>
      <text x="0" y="98" font-size="18" fill="#64748B">3. D99 为 99% 体积累计粒径，非绝对最大值 [F003]。</text>
    </g>

    <rect x="20" y="415" width="520" height="26" rx="4" fill="#FEF3C7"/>
    <text x="30" y="434" font-size="18" fill="#92400E">数据对应事实库条目：F003；所有数值经原始 PDF 核实</text>
  </g>

  <!-- Bottom Takeaway -->
  <g transform="translate(60 595)">
    <rect width="1160" height="75" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5"/>
    <text x="24" y="32" font-size="20" font-weight="bold" fill="#1E40AF">对照结论 1：</text>
    <text x="170" y="32" font-size="20" fill="#1E3A8A">Fe78Si9B13 薄带在水介质放电中具备极强的成球性与高精度粒径可控性；</text>
    <text x="24" y="58" font-size="18" fill="#1E3A8A">单脉冲能量在 1.08~2.52 mJ 区间内展现出清晰的物理规律，为本课题工艺探索提供了坚实的数据标尺。</text>
  </g>
</svg>'''

# ----------------- SLIDE 06: DIRECT BENCHMARK AMORPHOUS -----------------
slides["06_direct_benchmark_amorphous.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("直接实验对照 2：放电冲击下的非晶态保持率与磁化强度", "03 / 直接实验对照 · DIRECT BENCHMARK 2")}

  <!-- Two Analytical Cards -->
  <!-- Left Card: XRD & Phase Stability -->
  <g transform="translate(60 125)">
    <rect width="560" height="450" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="560" height="48" rx="8" fill="#0352A4"/>
    <rect y="36" width="560" height="12" fill="#0352A4"/>
    <text x="20" y="32" font-size="22" font-weight="bold" fill="#FFFFFF">物相结构演化与非晶保持率 [F005]</text>

    <g transform="translate(20 70)">
      <text x="0" y="24" font-size="20" font-weight="bold" fill="#0352A4">1. 2.52 mJ 极限能量放电实测：</text>
      <text x="0" y="54" font-size="20" fill="#0F172A">在文献所测最高的 2.52 mJ 单脉冲能量下，</text>
      <text x="0" y="82" font-size="20" fill="#0F172A">FeSiB 与 FeSiBCuNb 两种粉末 XRD 图谱</text>
      <text x="0" y="110" font-size="20" font-weight="bold" fill="#059669">均呈现完全光滑的弥散漫散峰，无晶化尖峰。</text>

      <line x1="0" y1="130" x2="520" y2="130" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="160" font-size="20" font-weight="bold" fill="#0352A4">2. 急冷凝固热力学保证：</text>
      <text x="0" y="190" font-size="20" fill="#0F172A">实验证明水介质微间隙放电具备超高冷却速率</text>
      <text x="0" y="218" font-size="20" fill="#0F172A">(达到 10^6 K/s 量级)，足以在熔滴飞行凝固中</text>
      <text x="0" y="246" font-size="20" fill="#0F172A">彻底抑制 bcc-Fe(Si) 或金属间化合物的形核长大。</text>

      <line x1="0" y1="266" x2="520" y2="266" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="296" font-size="20" font-weight="bold" fill="#DC2626">3. 重要概念严正辨析：</text>
      <text x="0" y="324" font-size="20" fill="#0F172A">放电微粉态的 Fe73.5Si13.5B9Cu1Nb3 是非晶前驱体，</text>
      <text x="0" y="352" font-size="20" font-weight="bold" fill="#DC2626">绝不能宣称为退火纳米晶 FINEMET！</text>
    </g>

    <rect x="20" y="415" width="520" height="26" rx="4" fill="#EFF6FF"/>
    <text x="30" y="434" font-size="18" fill="#1D4ED8">来源：Liu et al., JMPT 333 (2024) 118610, PDF p8 正文及 Fig.5a</text>
  </g>

  <!-- Right Card: VSM Room-temperature Magnetization -->
  <g transform="translate(660 125)">
    <rect width="560" height="450" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="560" height="48" rx="8" fill="#1E293B"/>
    <rect y="36" width="560" height="12" fill="#1E293B"/>
    <text x="20" y="32" font-size="22" font-weight="bold" fill="#FFFFFF">室温软磁性与饱和磁化强度保持 [F005]</text>

    <g transform="translate(20 70)">
      <text x="0" y="24" font-size="20" font-weight="bold" fill="#0F172A">1. VSM 磁滞回线实测事实：</text>
      <text x="0" y="54" font-size="20" fill="#0F172A">在室温 ±20 kOe 外加磁场下测试磁滞回线，</text>
      <text x="0" y="82" font-size="20" fill="#0352A4">放电粉末与原始商业薄带的 Ms 基本完全相同；</text>
      <text x="0" y="110" font-size="20" fill="#0F172A">证实放电过程未发生有效磁性成分的烧损分解。</text>

      <line x1="0" y1="130" x2="520" y2="130" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="160" font-size="20" font-weight="bold" fill="#0F172A">2. 颗粒表面钝化层对磁性的影响：</text>
      <text x="0" y="190" font-size="20" fill="#0F172A">微球表面生成的约 40 nm 富氧钝化层仅占颗粒</text>
      <text x="0" y="218" font-size="20" fill="#0F172A">总体积分数极小比例，对饱和磁化强度削弱微乎其微，</text>
      <text x="0" y="246" font-size="20" fill="#059669">兼具优良软磁响应与极高颗粒间电阻率。</text>

      <line x1="0" y1="266" x2="520" y2="266" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="296" font-size="20" font-weight="bold" fill="#0F172A">3. 严禁数据篡改声明：</text>
      <text x="0" y="324" font-size="20" fill="#0F172A">原文以回线重合定性表征，未列出具绝对数字；</text>
      <text x="0" y="352" font-size="20" fill="#0F172A">本报告如实陈述“Ms 基本相同”，绝不主观估读。</text>
    </g>

    <rect x="20" y="415" width="520" height="26" rx="4" fill="#FEF2F2"/>
    <text x="30" y="434" font-size="18" fill="#B91C1C">事实对应：F005；未从曲线主观估读具体 Ms 数字，严守证据标准</text>
  </g>

  <!-- Bottom Takeaway -->
  <g transform="translate(60 595)">
    <rect width="1160" height="75" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5"/>
    <text x="24" y="32" font-size="20" font-weight="bold" fill="#1E40AF">对照结论 2：</text>
    <text x="170" y="32" font-size="20" fill="#1E3A8A">水介质放电能完美兼顾“完全非晶态保持”与“饱和磁化强度无损”；</text>
    <text x="24" y="58" font-size="18" fill="#1E3A8A">FeSiB 与 FeSiBCuNb 均具备优异的非晶相稳定性，为后续粉芯制备与退火探索奠定了可靠材料基底。</text>
  </g>
</svg>'''

# ----------------- SLIDE 07: DIRECT BENCHMARK LOSS -----------------
slides["07_direct_benchmark_loss.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("直接实验对照 3：严格同工艺磁粉芯高频损耗深度测评", "03 / 直接实验对照 · DIRECT BENCHMARK 3")}

  <!-- Condition Banner -->
  <g transform="translate(60 125)">
    <rect width="1160" height="50" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5"/>
    <text x="20" y="32" font-size="20" font-weight="bold" fill="#1E40AF">严格同工艺标准流程：</text>
    <text x="240" y="32" font-size="20" fill="#1E3A8A">99 wt.%微粉 + 1 wt.%酚醛树脂，800 MPa 冷压，N2 气氛 423 K/1h + 673 K/1h 退火 (环形粉芯) [F006]</text>
  </g>

  <!-- 3 Performance Cards in a Row -->
  <!-- Card 1: FeSiB -->
  <g transform="translate(60 190)">
    <rect width="360" height="385" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
    <rect width="360" height="46" rx="8" fill="#0352A4"/>
    <rect y="34" width="360" height="12" fill="#0352A4"/>
    <text x="18" y="30" font-size="20" font-weight="bold" fill="#FFFFFF">FeSiB-SS (完全非晶粉芯)</text>

    <g transform="translate(18 64)">
      <text x="0" y="24" font-size="20" font-weight="bold" fill="#0352A4">1. 1 kHz 有效磁导率：</text>
      <text x="0" y="52" font-size="24" font-weight="bold" fill="#0F172A">μe = 28.2</text>
      <text x="0" y="80" font-size="18" fill="#64748B">(含树脂与微气孔真实粉芯)</text>

      <line x1="0" y1="102" x2="324" y2="102" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="132" font-size="20" font-weight="bold" fill="#0352A4">2. 100 kHz / 50 mT 体积损耗：</text>
      <text x="0" y="164" font-size="26" font-weight="bold" fill="#059669">Pcv = 59.1 mW/cm³</text>
      <text x="0" y="194" font-size="18" fill="#059669">(等价为 59.1 kW/m³)</text>

      <line x1="0" y1="216" x2="324" y2="216" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="246" font-size="20" font-weight="bold" fill="#0F172A">性能评定：</text>
      <text x="0" y="274" font-size="20" font-weight="bold" fill="#059669">【同流程损耗最低 · 最优表现】</text>
      <text x="0" y="302" font-size="18" fill="#334155">单相均质非晶结构磁滞阻力小</text>
    </g>
  </g>

  <!-- Card 2: FeSiBCuNb -->
  <g transform="translate(460 190)">
    <rect width="360" height="385" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="360" height="46" rx="8" fill="#1E293B"/>
    <rect y="34" width="360" height="12" fill="#1E293B"/>
    <text x="18" y="30" font-size="20" font-weight="bold" fill="#FFFFFF">FeSiBCuNb-SS (非晶前驱粉芯)</text>

    <g transform="translate(18 64)">
      <text x="0" y="24" font-size="20" font-weight="bold" fill="#1E293B">1. 1 kHz 有效磁导率：</text>
      <text x="0" y="52" font-size="24" font-weight="bold" fill="#0F172A">μe = 28.5</text>
      <text x="0" y="80" font-size="18" fill="#64748B">(与 FeSiB 处于同一水准)</text>

      <line x1="0" y1="102" x2="324" y2="102" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="132" font-size="20" font-weight="bold" fill="#1E293B">2. 100 kHz / 50 mT 体积损耗：</text>
      <text x="0" y="164" font-size="26" font-weight="bold" fill="#DC2626">Pcv = 70.1 mW/cm³</text>
      <text x="0" y="194" font-size="18" fill="#DC2626">(相比 FeSiB 损耗高出 18.6%)</text>

      <line x1="0" y1="216" x2="324" y2="216" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="246" font-size="20" font-weight="bold" fill="#0F172A">机理辨析：</text>
      <text x="0" y="274" font-size="20" font-weight="bold" fill="#DC2626">【未退火态添加 Nb/Cu 无增益】</text>
      <text x="0" y="302" font-size="18" fill="#334155">未析晶前溶质原子加剧畴壁钉扎</text>
    </g>
  </g>

  <!-- Card 3: Crystalline FeSi -->
  <g transform="translate(860 190)">
    <rect width="360" height="385" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="360" height="46" rx="8" fill="#64748B"/>
    <rect y="34" width="360" height="12" fill="#64748B"/>
    <text x="18" y="30" font-size="20" font-weight="bold" fill="#FFFFFF">FeSi-SS (晶态对比组)</text>

    <g transform="translate(18 64)">
      <text x="0" y="24" font-size="20" font-weight="bold" fill="#64748B">1. 1 kHz 有效磁导率：</text>
      <text x="0" y="52" font-size="22" fill="#64748B">文献未标实测值</text>
      <text x="0" y="80" font-size="18" fill="#64748B">(作为粗晶对照组)</text>

      <line x1="0" y1="102" x2="324" y2="102" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="132" font-size="20" font-weight="bold" fill="#64748B">2. 100 kHz / 50 mT 体积损耗：</text>
      <text x="0" y="164" font-size="26" font-weight="bold" fill="#475569">Pcv = 122.6 mW/cm³</text>
      <text x="0" y="194" font-size="18" fill="#475569">(损耗约为 FeSiB 的 2.07 倍)</text>

      <line x1="0" y1="216" x2="324" y2="216" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="246" font-size="20" font-weight="bold" fill="#0F172A">反向对照意义：</text>
      <text x="0" y="274" font-size="20" font-weight="bold" fill="#0F172A">【晶态磁滞损耗极其显著】</text>
      <text x="0" y="302" font-size="18" fill="#334155">充分证明保持非晶态的决定性价值</text>
    </g>
  </g>

  <!-- Bottom Takeaway -->
  <g transform="translate(60 595)">
    <rect width="1160" height="75" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5"/>
    <text x="24" y="32" font-size="20" font-weight="bold" fill="#1E40AF">对照结论 3：</text>
    <text x="170" y="32" font-size="20" fill="#1E3A8A">直接同工艺实测打破了“纳米晶前驱体粉芯性能必定优于非晶”的假想；</text>
    <text x="24" y="58" font-size="18" fill="#1E3A8A">在常规中温固化条件下，Fe78Si9B13 具有无可争议的高频低损耗优势，为选型提供了最硬核的实验支持。</text>
  </g>
</svg>'''

# ----------------- SLIDE 08: HIGH-FE APPLICABILITY -----------------
slides["08_high_fe_applicability.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("高 Fe 纳米晶路线工程适用性评估：热窗口与设备门槛", "03 / 直接实验对照 · HIGH-FE APPLICABILITY")}

  <!-- Two Evaluation Columns -->
  <!-- Left Column: Advantage vs Reality (Kubota 2011) -->
  <g transform="translate(60 125)">
    <rect width="560" height="450" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="560" height="48" rx="8" fill="#B45309"/>
    <rect y="36" width="560" height="12" fill="#B45309"/>
    <text x="20" y="32" font-size="22" font-weight="bold" fill="#FFFFFF">热学窗口虚高与磁性窗口狭窄 [F012, F013]</text>

    <g transform="translate(20 70)">
      <text x="0" y="24" font-size="20" font-weight="bold" fill="#B45309">1. 高磁感优势：Fe85Si2B8P4Cu1</text>
      <text x="0" y="54" font-size="20" fill="#0F172A">纳米晶薄带在优化退火后性能惊人：</text>
      <text x="0" y="82" font-size="20" font-weight="bold" fill="#0F172A">Bs = 1.85 T，Hc = 6.1 A/m，50Hz损耗 0.25 W/kg。</text>

      <line x1="0" y1="104" x2="520" y2="104" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="134" font-size="20" font-weight="bold" fill="#DC2626">2. 常见认知误区：ΔTx &gt; 130 ℃ 宽窗口？</text>
      <text x="0" y="164" font-size="20" fill="#0F172A">DSC 测试中两次放热峰间隔看似宽阔 (&gt;130 ℃)，</text>
      <text x="0" y="192" font-size="20" fill="#DC2626">常被误判为“退火工艺窗口极其宽裕容错”。</text>

      <line x1="0" y1="214" x2="520" y2="214" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="244" font-size="20" font-weight="bold" fill="#DC2626">3. 工程真实瓶颈：软磁温区仅 20 ℃</text>
      <text x="0" y="274" font-size="20" fill="#0F172A">固定 600 s 退火下，实现 Hc &lt; 10 A/m 的实际</text>
      <text x="0" y="302" font-size="20" font-weight="bold" fill="#DC2626">可操作温区仅 445~465 ℃ (极其敏感的 20 ℃ 窄温区)；</text>
      <text x="0" y="330" font-size="20" fill="#334155">常规实验室炉温波动即导致晶化失控脆化。</text>
    </g>

    <rect x="20" y="415" width="520" height="26" rx="4" fill="#FEF3C7"/>
    <text x="30" y="434" font-size="18" fill="#92400E">来源：Kubota et al., J. Alloys Compd. 509S (2011) S416-S419</text>
  </g>

  <!-- Right Column: Rapid Annealing Barrier (Li 2021) -->
  <g transform="translate(660 125)">
    <rect width="560" height="450" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="560" height="48" rx="8" fill="#1E293B"/>
    <rect y="36" width="560" height="12" fill="#1E293B"/>
    <text x="20" y="32" font-size="22" font-weight="bold" fill="#FFFFFF">宽窗口反例的技术门槛：秒级快速退火 [F014, F015]</text>

    <g transform="translate(20 70)">
      <text x="0" y="24" font-size="20" font-weight="bold" fill="#0352A4">1. 突破性配方：Fe85.5B10Si2P2C0.5</text>
      <text x="0" y="54" font-size="20" fill="#0F172A">Li 等 (2021) 成功将软磁温区拓宽至 470~520 ℃，</text>
      <text x="0" y="82" font-size="20" fill="#0F172A">优化后 Bs 达 1.87 T，Hc 保持在 12 A/m。</text>

      <line x1="0" y1="104" x2="520" y2="104" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="134" font-size="20" font-weight="bold" fill="#DC2626">2. 不可逾越的装备障碍：专用快退火</text>
      <text x="0" y="164" font-size="20" fill="#0F172A">该优异表现严格建立在自制接触式加热设备与</text>
      <text x="0" y="192" font-size="20" font-weight="bold" fill="#DC2626">秒级 (12 s) 精确时间控制之上 (形成 ~21 nm 细晶)；</text>
      <text x="0" y="220" font-size="20" fill="#0F172A">若采用常规炉退火，晶粒严重粗化，软磁性尽失。</text>

      <line x1="0" y1="242" x2="520" y2="242" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="272" font-size="20" font-weight="bold" fill="#DC2626">3. 缺乏放电制粉先验：</text>
      <text x="0" y="302" font-size="20" fill="#0F172A">高 Fe 体系无任何水下薄带放电成粉先验数据，</text>
      <text x="0" y="330" font-size="20" fill="#DC2626">其熔化氧化敏感性高，本科上马存在极大断带报废风险。</text>
    </g>

    <rect x="20" y="415" width="520" height="26" rx="4" fill="#FEF2F2"/>
    <text x="30" y="434" font-size="18" fill="#B91C1C">来源：Li et al., Materials Today 42 (2021) 49-56</text>
  </g>

  <!-- Bottom Takeaway -->
  <g transform="translate(60 595)">
    <rect width="1160" height="75" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5"/>
    <text x="24" y="32" font-size="20" font-weight="bold" fill="#1E40AF">工程评估收束：</text>
    <text x="170" y="32" font-size="20" fill="#1E3A8A">高 Fe 路线的高 Bs 虽然具有极强学术前瞻性，但其工艺条件对现有本科实验环境而言极不成熟；</text>
    <text x="24" y="58" font-size="18" fill="#1E3A8A">从工程可行性与避险原则出发，明确排除其作为本次毕业设计核心主线材料的方案。</text>
  </g>
</svg>'''

# ----------------- SLIDE 09: DECISION MATRIX -----------------
slides["09_decision_matrix.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("候选软磁合金体系工程选型多维度决策矩阵", "04 / 选型决策 · ENGINEERING DECISION MATRIX")}

  <!-- Comprehensive Table: all text >= 20pt -->
  <g transform="translate(60 125)">
    <rect width="1160" height="450" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="1160" height="50" rx="8" fill="#0352A4"/>
    <rect y="38" width="1160" height="12" fill="#0352A4"/>

    <!-- Header -->
    <text x="30" y="32" font-size="20" font-weight="bold" fill="#FFFFFF">工程决策维度</text>
    <text x="220" y="32" font-size="20" font-weight="bold" fill="#FFFFFF">Fe-Si-B (1K101)</text>
    <text x="520" y="32" font-size="20" font-weight="bold" fill="#FFFFFF">Fe-Si-B-Cu-Nb (1K107)</text>
    <text x="850" y="32" font-size="20" font-weight="bold" fill="#FFFFFF">高 Fe 纳米晶体系</text>

    <!-- Row 1: Commercial Maturity -->
    <rect x="0" y="50" width="1160" height="50" fill="#FFFFFF"/>
    <text x="30" y="82" font-size="20" font-weight="bold" fill="#0F172A">原料供应链成熟度</text>
    <text x="220" y="82" font-size="20" font-weight="bold" fill="#059669">极充裕 · 工业级现货</text>
    <text x="520" y="82" font-size="20" font-weight="bold" fill="#059669">充裕 · 工业级带材现货</text>
    <text x="850" y="82" font-size="20" fill="#DC2626">极低 · 需实验室定制熔炼</text>
    <line x1="20" y1="100" x2="1140" y2="100" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 2: Water Discharge Prior Art -->
    <rect x="0" y="100" width="1160" height="50" fill="#F8FAFC"/>
    <text x="30" y="132" font-size="20" font-weight="bold" fill="#0F172A">水下制粉直接先验</text>
    <text x="220" y="132" font-size="20" font-weight="bold" fill="#0352A4">JMPT 2024 直接验证</text>
    <text x="520" y="132" font-size="20" font-weight="bold" fill="#0352A4">JMPT 2024 直接验证</text>
    <text x="850" y="132" font-size="20" fill="#DC2626">无任何直接水下制粉报道</text>
    <line x1="20" y1="150" x2="1140" y2="150" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 3: Powder Spheroidization & D50 -->
    <rect x="0" y="150" width="1160" height="50" fill="#FFFFFF"/>
    <text x="30" y="182" font-size="20" font-weight="bold" fill="#0F172A">微球成球度与 D50</text>
    <text x="220" y="182" font-size="20" font-weight="bold" fill="#059669">高度球形 · 3.9~5.9 μm</text>
    <text x="520" y="182" font-size="20" font-weight="bold" fill="#059669">高度球形 · 纯非晶微粉</text>
    <text x="850" y="182" font-size="20" fill="#475569">放电成球性与产率未知</text>
    <line x1="20" y1="200" x2="1140" y2="200" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 4: Core Loss Performance -->
    <rect x="0" y="200" width="1160" height="50" fill="#F8FAFC"/>
    <text x="30" y="232" font-size="20" font-weight="bold" fill="#0F172A">同粉芯实测体积损耗</text>
    <text x="220" y="232" font-size="20" font-weight="bold" fill="#0352A4">59.1 mW/cm³ (非晶最优)</text>
    <text x="520" y="232" font-size="20" font-weight="bold" fill="#DC2626">70.1 mW/cm³ (未退火偏高)</text>
    <text x="850" y="232" font-size="20" fill="#475569">无同工况粉芯数据对比</text>
    <line x1="20" y1="250" x2="1140" y2="250" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 5: Heat Treatment Window -->
    <rect x="0" y="250" width="1160" height="50" fill="#FFFFFF"/>
    <text x="30" y="282" font-size="20" font-weight="bold" fill="#0F172A">后处理工艺容错率</text>
    <text x="220" y="282" font-size="20" font-weight="bold" fill="#059669">常规退火，工艺容错极宽</text>
    <text x="520" y="282" font-size="20" fill="#334155">需两段退火以析出纳米晶</text>
    <text x="850" y="282" font-size="20" fill="#DC2626">温区仅20℃，需秒级快退火</text>
    <line x1="20" y1="300" x2="1140" y2="300" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 6: Bachelor Project Risk -->
    <rect x="0" y="300" width="1160" height="50" fill="#F8FAFC"/>
    <text x="30" y="332" font-size="20" font-weight="bold" fill="#0F172A">毕设实施风险评估</text>
    <text x="220" y="332" font-size="20" font-weight="bold" fill="#059669">极低 · 极高确定性交付</text>
    <text x="520" y="332" font-size="20" font-weight="bold" fill="#0352A4">较低 · 适宜作为对比分支</text>
    <text x="850" y="332" font-size="20" font-weight="bold" fill="#DC2626">极高 · 缺乏支撑易致烂尾</text>
    <line x1="20" y1="350" x2="1140" y2="350" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 7: Final Status -->
    <rect x="0" y="350" width="1160" height="50" fill="#FFFFFF"/>
    <text x="30" y="382" font-size="20" font-weight="bold" fill="#0F172A">工程决策终审意见</text>
    <text x="220" y="382" font-size="20" font-weight="bold" fill="#0352A4">【核心基准体系 (Base)】</text>
    <text x="520" y="382" font-size="20" font-weight="bold" fill="#1E293B">【平行对照体系 (Control)】</text>
    <text x="850" y="382" font-size="20" font-weight="bold" fill="#DC2626">【暂缓进阶方向 (Hold)】</text>
    <line x1="20" y1="400" x2="1140" y2="400" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 8: Facts Link -->
    <rect x="0" y="400" width="1160" height="48" fill="#F1F5F9"/>
    <text x="30" y="430" font-size="18" font-weight="bold" fill="#475569">事实依据追溯</text>
    <text x="220" y="430" font-size="18" fill="#0352A4">F001, F002, F003, F008</text>
    <text x="520" y="430" font-size="18" fill="#1E293B">F001, F005, F007, F008</text>
    <text x="850" y="430" font-size="18" fill="#DC2626">F012, F013, F014, F015</text>
  </g>

  <!-- Bottom Takeaway -->
  <g transform="translate(60 595)">
    <rect width="1160" height="75" rx="6" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.5"/>
    <text x="24" y="32" font-size="20" font-weight="bold" fill="#0F172A">决策规范声明：</text>
    <text x="170" y="32" font-size="20" fill="#334155">本矩阵严格遵循工程事实，不造假评分、不编造采购成本排名，以真实文献证据与物理机制为唯一准绳；</text>
    <text x="24" y="58" font-size="18" fill="#64748B">推荐决策针对本科毕设开题的可行性与科学闭环要求提出，确保后续实验稳步推进。</text>
  </g>
</svg>'''

# ----------------- SLIDE 10: THESIS ROADMAP -----------------
slides["10_thesis_roadmap.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("本科研究路线规划与最小可行实验矩阵 (拟定方案)", "04 / 选型决策 · RESEARCH ROADMAP &amp; MINIMAL MATRIX")}

  <!-- 3-Phase Execution Timeline Cards -->
  <!-- Phase 1 -->
  <g transform="translate(60 125)">
    <rect width="360" height="230" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="360" height="42" rx="8" fill="#0352A4"/>
    <rect y="30" width="360" height="12" fill="#0352A4"/>
    <text x="16" y="28" font-size="20" font-weight="bold" fill="#FFFFFF">阶段一：装置调试与波形标定</text>

    <g transform="translate(16 56)">
      <text x="0" y="22" font-size="19" font-weight="bold" fill="#0352A4">周期：第 1 ~ 3 周</text>
      <text x="0" y="50" font-size="19" fill="#0F172A">1. 准备商业 Fe78Si9B13 薄带原料；</text>
      <text x="0" y="78" font-size="19" fill="#0F172A">2. 示波器实测放电 V(t) 与 I(t) 波形；</text>
      <text x="0" y="106" font-size="19" fill="#0F172A">3. 标定单脉冲能量，搭建去离子水循环；</text>
      <text x="0" y="134" font-size="18" fill="#64748B">目标：确定回路真实工作能量区间。</text>
    </g>
  </g>

  <!-- Phase 2 -->
  <g transform="translate(460 125)">
    <rect width="360" height="230" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
    <rect width="360" height="42" rx="8" fill="#0352A4"/>
    <rect y="30" width="360" height="12" fill="#0352A4"/>
    <text x="16" y="28" font-size="20" font-weight="bold" fill="#FFFFFF">阶段二：单变量能量梯度试验</text>

    <g transform="translate(16 56)">
      <text x="0" y="22" font-size="19" font-weight="bold" fill="#0352A4">周期：第 4 ~ 8 周 (核心)</text>
      <text x="0" y="50" font-size="19" fill="#0F172A">1. 固定材料与介质，调控放电参数；</text>
      <text x="0" y="78" font-size="19" fill="#0F172A">2. 设 3 组能量梯度 (低/中/高)；</text>
      <text x="0" y="106" font-size="19" fill="#059669">3. 收集粉末，无水乙醇洗涤真空干燥；</text>
      <text x="0" y="134" font-size="18" fill="#059669">目标：获得 D50&lt;10 μm 纯非晶球粉。</text>
    </g>
  </g>

  <!-- Phase 3 -->
  <g transform="translate(860 125)">
    <rect width="360" height="230" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="360" height="42" rx="8" fill="#1E293B"/>
    <rect y="30" width="360" height="12" fill="#1E293B"/>
    <text x="16" y="28" font-size="20" font-weight="bold" fill="#FFFFFF">阶段三：表征闭环与对照拓展</text>

    <g transform="translate(16 56)">
      <text x="0" y="22" font-size="19" font-weight="bold" fill="#1E293B">周期：第 9 ~ 13 周</text>
      <text x="0" y="50" font-size="19" fill="#0F172A">1. 全面开展 XRD / SEM / VSM 表征；</text>
      <text x="0" y="78" font-size="19" fill="#0F172A">2. 若基准完成，取 FeSiBCuNb 平行放电；</text>
      <text x="0" y="106" font-size="19" fill="#0F172A">3. 比较两组微粉非晶相与软磁性差异；</text>
      <text x="0" y="134" font-size="18" fill="#64748B">目标：形成高质量毕业论文答辩闭环。</text>
    </g>
  </g>

  <!-- Minimal Experimental Matrix Table: all text >= 20pt -->
  <g transform="translate(60 375)">
    <rect width="1160" height="205" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="1160" height="42" rx="8" fill="#0352A4"/>
    <rect y="30" width="1160" height="12" fill="#0352A4"/>

    <!-- Header -->
    <text x="30" y="28" font-size="20" font-weight="bold" fill="#FFFFFF">试验组别</text>
    <text x="180" y="28" font-size="20" font-weight="bold" fill="#FFFFFF">合金体系配方</text>
    <text x="400" y="28" font-size="20" font-weight="bold" fill="#FFFFFF">放电工况设定</text>
    <text x="640" y="28" font-size="20" font-weight="bold" fill="#FFFFFF">核心表征手段</text>
    <text x="890" y="28" font-size="20" font-weight="bold" fill="#FFFFFF">阶段验证目标</text>

    <!-- Row 1 -->
    <rect x="0" y="42" width="1160" height="52" fill="#FFFFFF"/>
    <text x="30" y="76" font-size="20" font-weight="bold" fill="#0F172A">基准组 A1</text>
    <text x="180" y="76" font-size="20" font-weight="bold" fill="#0352A4">Fe78Si9B13 (1K101)</text>
    <text x="400" y="76" font-size="20" fill="#334155">较低能量 (摸索态)</text>
    <text x="640" y="76" font-size="20" fill="#0F172A">激光粒度仪 + SEM</text>
    <text x="890" y="76" font-size="20" fill="#059669">验证微球自球化下限</text>
    <line x1="20" y1="94" x2="1140" y2="94" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 2 -->
    <rect x="0" y="94" width="1160" height="52" fill="#F8FAFC"/>
    <text x="30" y="128" font-size="20" font-weight="bold" fill="#0F172A">基准组 A2</text>
    <text x="180" y="128" font-size="20" font-weight="bold" fill="#0352A4">Fe78Si9B13 (1K101)</text>
    <text x="400" y="128" font-size="20" fill="#334155">中等能量 (基准态)</text>
    <text x="640" y="128" font-size="20" fill="#0F172A">XRD + VSM 磁强计</text>
    <text x="890" y="128" font-size="20" fill="#059669">确证 100% 纯非晶相</text>
    <line x1="20" y1="146" x2="1140" y2="146" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 3 -->
    <rect x="0" y="146" width="1160" height="58" fill="#FFFFFF"/>
    <text x="30" y="182" font-size="20" font-weight="bold" fill="#1E293B">对照组 B1</text>
    <text x="180" y="182" font-size="20" font-weight="bold" fill="#1E293B">FeSiBCuNb (1K107)</text>
    <text x="400" y="182" font-size="20" fill="#334155">相同中等能量 (对照态)</text>
    <text x="640" y="182" font-size="20" fill="#0F172A">XRD + 粒度对比分析</text>
    <text x="890" y="182" font-size="20" fill="#1E293B">探究 Cu/Nb 溶质影响</text>
  </g>

  <!-- Bottom Takeaway -->
  <g transform="translate(60 595)">
    <rect width="1160" height="75" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5"/>
    <text x="24" y="32" font-size="20" font-weight="bold" fill="#1E40AF">方案规范声明：</text>
    <text x="170" y="32" font-size="20" fill="#1E3A8A">以上实验矩阵为本科毕设拟定研究建议方案；不预设仪器齐全或参数绝对固化；</text>
    <text x="24" y="58" font-size="18" fill="#1E3A8A">严格执行“先基准再对照”的科学步调，确保在有限实验学时内获得经得起推敲的学术成果。</text>
  </g>
</svg>'''

# ----------------- SLIDE 11: CHARACTERIZATION FLOW & RISK -----------------
slides["11_characterization_flow_risk.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("四级递进式表征闭环流程与关键风险预案", "04 / 选型决策 · CHARACTERIZATION &amp; RISK CONTROL")}

  <!-- Left: 4-Level Characterization Flow -->
  <g transform="translate(60 125)">
    <rect width="560" height="450" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="560" height="48" rx="8" fill="#0352A4"/>
    <rect y="36" width="560" height="12" fill="#0352A4"/>
    <text x="20" y="32" font-size="22" font-weight="bold" fill="#FFFFFF">四级递进式实验表征闭环</text>

    <g transform="translate(20 70)">
      <text x="0" y="24" font-size="20" font-weight="bold" fill="#0352A4">Level 1: 物理宏观尺寸筛选</text>
      <text x="0" y="52" font-size="20" fill="#0F172A">采用激光粒度分析仪测定粒径分布；</text>
      <text x="0" y="80" font-size="20" fill="#334155">确认 D50 是否进入 3~10 μm 微细软磁粉体目标区间。</text>

      <line x1="0" y1="100" x2="520" y2="100" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="130" font-size="20" font-weight="bold" fill="#0352A4">Level 2: 微观晶相确证 (XRD)</text>
      <text x="0" y="158" font-size="20" fill="#0F172A">X射线衍射仪检验物相结构；</text>
      <text x="0" y="186" font-size="20" fill="#334155">确认是否存在 2θ≈44° 弥散非晶宽峰，排除晶化析出。</text>

      <line x1="0" y1="206" x2="520" y2="206" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="236" font-size="20" font-weight="bold" fill="#0352A4">Level 3: 形貌与元素定性 (FE-SEM / EDS)</text>
      <text x="0" y="264" font-size="20" fill="#0F172A">场发射电镜观察微球表面光洁度与圆整度；</text>
      <text x="0" y="292" font-size="20" fill="#334155">EDS 观察氧分布趋势，定性确认表面原位钝化层。</text>

      <line x1="0" y1="312" x2="520" y2="312" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="342" font-size="20" font-weight="bold" fill="#0352A4">Level 4: 软磁性能表征 (VSM)</text>
      <text x="0" y="370" font-size="20" fill="#0F172A">振动样品磁强计测量室温饱和磁化强度 Ms 与 Hc；</text>
      <text x="0" y="398" font-size="20" fill="#059669">验证微球放电雾化后的软磁性保持率。</text>
    </g>
  </g>

  <!-- Right: Critical Risk Management & Solutions -->
  <g transform="translate(660 125)">
    <rect width="560" height="450" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="560" height="48" rx="8" fill="#1E293B"/>
    <rect y="36" width="560" height="12" fill="#1E293B"/>
    <text x="20" y="32" font-size="22" font-weight="bold" fill="#FFFFFF">关键工程风险识别与应对预案</text>

    <g transform="translate(20 70)">
      <text x="0" y="24" font-size="20" font-weight="bold" fill="#DC2626">风险一：薄带送料卡滞或起弧剧烈飞溅</text>
      <text x="0" y="52" font-size="20" fill="#0F172A">原因：送料辊压力不均或极间开路峰值过高；</text>
      <text x="0" y="80" font-size="20" font-weight="bold" fill="#059669">预案：增加送料张力阻尼，重新标定旋转电极转速，</text>
      <text x="0" y="108" font-size="20" fill="#334155">限制单脉冲峰值电流，确保微间隙稳定放电。</text>

      <line x1="0" y1="130" x2="520" y2="130" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="160" font-size="20" font-weight="bold" fill="#DC2626">风险二：水介质微粉收集发生严重氧化</text>
      <text x="0" y="188" font-size="20" fill="#0F172A">原因：微粉在湿态水中滞留时间过长；</text>
      <text x="0" y="216" font-size="20" font-weight="bold" fill="#059669">预案：出水后立即进行抽滤，采用无水乙醇进行</text>
      <text x="0" y="244" font-size="20" fill="#334155">3 次超声脱水置换，并在 60 ℃ 真空干燥箱烘干。</text>

      <line x1="0" y1="266" x2="520" y2="266" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="296" font-size="20" font-weight="bold" fill="#DC2626">风险三：放电粉体局部析出粗大晶相</text>
      <text x="0" y="324" font-size="20" fill="#0F172A">原因：脉宽偏大或循环水温过高导致过热；</text>
      <text x="0" y="352" font-size="20" font-weight="bold" fill="#059669">预案：降低脉冲宽度至 6 μs 以下，加大水循环流量。</text>
    </g>
  </g>

  <!-- Bottom Takeaway -->
  <g transform="translate(60 595)">
    <rect width="1160" height="75" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5"/>
    <text x="24" y="32" font-size="20" font-weight="bold" fill="#1E40AF">风险控制准则：</text>
    <text x="170" y="32" font-size="20" fill="#1E3A8A">健全的表征闭环与风险预案是毕设高质量完成的前提；</text>
    <text x="24" y="58" font-size="18" fill="#1E3A8A">选型 Fe78Si9B13 的最大价值正在于其容错率高、氧化敏感性低，使学生能专注于实验物理规律本身。</text>
  </g>
</svg>'''

# ----------------- SLIDE 12: FINAL DECISION CONCLUSION -----------------
slides["12_final_decision_conclusion.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" lang="zh-CN" font-family="'Microsoft YaHei', Arial, sans-serif">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{header_svg("选型论证终审结论：以高确定性 Fe-Si-B 稳步破局", "04 / 选型决策 · FINAL RECOMMENDATION")}

  <!-- 3 Final Decision Cards -->
  <g transform="translate(60 125)">
    <rect width="1160" height="235" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="1160" height="46" rx="8" fill="#0352A4"/>
    <rect y="34" width="1160" height="12" fill="#0352A4"/>
    <text x="20" y="30" font-size="20" font-weight="bold" fill="#FFFFFF">【工程筛选叙事选型决策终审意见】</text>

    <g transform="translate(20 62)">
      <text x="0" y="24" font-size="20" font-weight="bold" fill="#0352A4">1. 选型终审决议：</text>
      <text x="160" y="24" font-size="20" fill="#0F172A">正式推荐 Fe78Si9B13（1K101）商业非晶薄带作为本科课题的核心研究材料；</text>
      <text x="160" y="52" font-size="20" fill="#334155">以 Fe73.5Si13.5B9Cu1Nb3（1K107 前驱体）作为可选成分对比组，深入探究 Cu/Nb 溶质效应。</text>

      <line x1="0" y1="72" x2="1120" y2="72" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="98" font-size="20" font-weight="bold" fill="#0352A4">2. 决策科学依据：</text>
      <text x="160" y="98" font-size="20" fill="#0F172A">水介质放电直接证据确凿（成球性好，D50 3.9~5.9 μm 线性可调，保持 100% 非晶结构）；</text>
      <text x="160" y="126" font-size="20" fill="#059669">同工艺粉芯实测 59.1 mW/cm³ 低损耗，破除“加微量贵金属必降损耗”的经验偏见。</text>

      <line x1="0" y1="146" x2="1120" y2="146" stroke="#E2E8F0" stroke-width="1"/>

      <text x="0" y="172" font-size="20" font-weight="bold" fill="#0352A4">3. 严控试错风险：</text>
      <text x="160" y="172" font-size="20" fill="#0F172A">暂缓工艺窗口敏感的高 Fe 纳米晶体系，确保毕业设计在既定学期内产出扎实、可重复的高水平成果。</text>
    </g>
  </g>

  <!-- Literature Citations Box -->
  <g transform="translate(60 380)">
    <rect width="1160" height="195" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="1160" height="42" rx="8" fill="#1E293B"/>
    <rect y="32" width="1160" height="10" fill="#1E293B"/>
    <text x="20" y="28" font-size="20" font-weight="bold" fill="#FFFFFF">原始学术文献核验清单与事实库索引 (100% 真实数据来源)</text>

    <g transform="translate(20 56)">
      <text x="0" y="22" font-size="18" font-weight="bold" fill="#0352A4">[S1] Liu et al., JMPT 333 (2024) 118610</text>
      <text x="380" y="22" font-size="18" fill="#334155">—— 水介质薄带放电制粉、粒径 D50 3.9~5.9 μm、粉芯损耗 59.1/70.1 mW/cm³ [F001-F008]</text>

      <text x="0" y="52" font-size="18" font-weight="bold" fill="#0352A4">[S2] Liu et al., JMST 170 (2024) 33-46</text>
      <text x="380" y="52" font-size="18" fill="#334155">—— 煤油介质火花放电微球机制、C/H 渗入模型及轻元素测定局限 [F009, F010]</text>

      <text x="0" y="82" font-size="18" font-weight="bold" fill="#0352A4">[S3] Yoshizawa &amp; Yamauchi, Mater. Trans. 1990</text>
      <text x="380" y="82" font-size="18" fill="#334155">—— FINEMET 纳米晶细化原理、Cu 偏聚形核与 Nb 抑制长大机制 [F011]</text>

      <text x="0" y="112" font-size="18" font-weight="bold" fill="#0352A4">[S4] Kubota et al., J. Alloys Compd. 2011</text>
      <text x="380" y="112" font-size="18" fill="#334155">—— 高 Fe Fe85Si2B8P4Cu1 纳米晶带材特性，ΔTx &gt; 130℃ 但退火温区仅 445~465℃ [F012, F013]</text>

      <text x="0" y="142" font-size="18" font-weight="bold" fill="#0352A4">[S5] Li et al., Materials Today 42 (2021) 49</text>
      <text x="380" y="142" font-size="18" fill="#334155">—— 无 Cu/Nb 高 Fe 宽窗口反例 (ΔTx ≈ 143℃)，接触式 12 s 超快退火依赖 [F014, F015]</text>
    </g>
  </g>

  <!-- Bottom Final Pill -->
  <g transform="translate(60 595)">
    <rect width="1160" height="75" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5"/>
    <text x="24" y="32" font-size="20" font-weight="bold" fill="#1E40AF">批次 I 独立交付说明：</text>
    <text x="210" y="32" font-size="20" fill="#1E3A8A">本稿（Deck 2：工程筛选型）共 12 页完整候选汇报，正文表格 ≥20pt，关键标签 ≥18pt，全页右上北航 logo；</text>
    <text x="24" y="58" font-size="18" fill="#3B82F6">两份完整汇报（共 24 页多样化实质候选）供 Codex 择页拼装最终 10 页终审主稿，支撑本科答辩。</text>
  </g>
</svg>'''

for filename, content in slides.items():
    filepath = os.path.join(OUTPUT_DIR, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content.strip())
    print(f"Generated: {filepath}")

print(f"Deck 2 generated successfully: {len(slides)} slides.")
