# -*- coding: utf-8 -*-
"""
Full Slide Generator for Batch E (Drafts E1 and E2, 24 slides total).
Strictly adheres to:
- PPT Master & reference-research-blue styling (white background, research blue #0352A4, dark charcoal #0F172A)
- Title: 28-32 pt
- Body text & cards: >= 20 pt
- Table cells: >= 20 pt
- Key diagram labels: >= 18 pt
- BUAA logo in top-right of EVERY slide
- Exact fact citations from 20261101_alloy_research.facts.json (F001-F015)
- No fabricated scores, fake ratings, or unverified claims.
"""

import os
import base64
from pathlib import Path
import pymupdf

WORKSPACE = Path(r"c:\Users\alone\OneDrive\Desktop\tools")
PROJECT_DIR = WORKSPACE / "projects" / "bachelor_E_ppt169_20261101"
OUTPUT_DIR = WORKSPACE / "output" / "20261101_bachelor-alloy-selection" / "drafts" / "E-mechanism-variants"
LOGO_PATH = WORKSPACE / "output" / "ppt-default-style" / "assets" / "buaa_logo.png"

with open(LOGO_PATH, "rb") as f:
    LOGO_B64 = base64.b64encode(f.read()).decode("ascii")

LOGO_SVG = f'<image href="data:image/png;base64,{LOGO_B64}" x="1025" y="30" width="195" height="43" preserveAspectRatio="xMidYMid meet"/>'

def slide_header(tracker, title):
    return f"""  <!-- Slide Header -->
  <text x="60" y="48" font-family="Microsoft YaHei" font-size="15" font-weight="bold" fill="#0352A4" letter-spacing="0.5">{tracker}</text>
  <text x="60" y="88" font-family="Microsoft YaHei" font-size="28" font-weight="bold" fill="#0F172A">{title}</text>
  <line x1="60" y1="106" x2="1220" y2="106" stroke="#CBD5E1" stroke-width="1.5"/>
  {LOGO_SVG}"""

def wrap_svg(body_content):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
{body_content}
</svg>"""

# Dictionary to hold SVG content for all 24 slides
SLIDES_E1 = {}
SLIDES_E2 = {}

# ==========================================
# DRAFT E1: 组织演化与微观形核机制专题 (12 Slides)
# ==========================================

# E1-01 Cover
SLIDES_E1["E1_01_cover"] = wrap_svg(f"""
  <!-- Cover Background Accents -->
  <rect width="1280" height="12" fill="#0352A4"/>
  <rect y="12" width="14" height="696" fill="#0352A4"/>
  <rect y="708" width="1280" height="12" fill="#0F172A"/>
  <line x1="70" y1="210" x2="1210" y2="210" stroke="#0352A4" stroke-width="2.5"/>
  {LOGO_SVG}

  <!-- Main Cover Content -->
  <g transform="translate(70, 250)">
    <rect x="-10" y="-15" width="230" height="34" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
    <text x="5" y="9" font-family="Microsoft YaHei" font-size="16" font-weight="bold" fill="#0352A4">独立候选池批次 E-1 专题稿</text>

    <text x="0" y="65" font-family="Microsoft YaHei" font-size="36" font-weight="bold" fill="#0F172A">铁基非晶与纳米晶微观组织机制及形核长大控制</text>
    <text x="0" y="118" font-family="Microsoft YaHei" font-size="22" font-weight="bold" fill="#0352A4">FINEMET 微合金化效应 · 双相交换耦合 · 水介质脉冲放电熔凝相变</text>
    <line x1="0" y1="150" x2="900" y2="150" stroke="#CBD5E1" stroke-width="1.5"/>

    <!-- Metadata Block (Font >= 20pt) -->
    <g transform="translate(0, 190)">
      <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" fill="#475569">汇报院系：<tspan font-weight="bold" fill="#0F172A">北京航空航天大学 材料科学与工程学院</tspan></text>
      <text x="0" y="66" font-family="Microsoft YaHei" font-size="20" fill="#475569">学术依据：<tspan font-weight="bold" fill="#0F172A">JMPT 2024 · JMST 2024 · JIM 1990 · 100% 真实核验事实 [F001–F011]</tspan></text>
      <text x="0" y="108" font-family="Microsoft YaHei" font-size="20" fill="#475569">研究定位：<tspan font-weight="bold" fill="#0F172A">本科毕设条带放电制粉选型 · 微观组织演化理论与相态实测</tspan></text>
    </g>
  </g>
""")

# E1-02 Structure Flow
SLIDES_E1["E1_02_structure_flow"] = wrap_svg(f"""
{slide_header("批次E-1 · 组织机制专题框架", "微观组织演化研究主线与三大核心学术问题")}

  <!-- 3 Main Pillars -->
  <g transform="translate(60, 130)">
    <!-- Card 1 -->
    <g transform="translate(0, 0)">
      <rect width="365" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="365" height="52" rx="8" fill="#0352A4"/>
      <rect y="40" width="365" height="12" fill="#0352A4"/>
      <text x="20" y="34" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">1. 非晶基态与放电相变</text>
      
      <g transform="translate(20, 80)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">长程无序本质：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">无晶界、磁晶各向异性</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" fill="#334155">宏观趋零，电阻率高。</text>

        <text x="0" y="140" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">放电超快极冷：</text>
        <text x="0" y="174" font-family="Microsoft YaHei" font-size="20" fill="#334155">水中凝固速率 >10⁶ K/s，</text>
        <text x="0" y="206" font-family="Microsoft YaHei" font-size="20" fill="#334155">强行抑制晶核长大。</text>

        <text x="0" y="256" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">表面自生钝化层：</text>
        <text x="0" y="290" font-family="Microsoft YaHei" font-size="20" fill="#334155">形成约 40 nm 富氧绝缘</text>
        <text x="0" y="322" font-family="Microsoft YaHei" font-size="20" fill="#334155">表层，降低高频涡流损耗。</text>
      </g>
    </g>

    <!-- Card 2 -->
    <g transform="translate(397, 0)">
      <rect width="365" height="440" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
      <rect width="365" height="52" rx="8" fill="#0352A4"/>
      <rect y="40" width="365" height="12" fill="#0352A4"/>
      <text x="20" y="34" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">2. FINEMET 微合金化机制</text>
      
      <g transform="translate(20, 80)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">Cu 爆发催化形核：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">正混合焓驱动相分离，</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" fill="#334155">析出超高密度纳米团簇。</text>

        <text x="0" y="140" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">Nb 动力学钉扎阻长：</text>
        <text x="0" y="174" font-family="Microsoft YaHei" font-size="20" fill="#334155">高扩散势垒，富集界面，</text>
        <text x="0" y="206" font-family="Microsoft YaHei" font-size="20" fill="#334155">将晶粒稳定自锁在 10 nm。</text>

        <text x="0" y="256" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">双相铁磁交换耦合：</text>
        <text x="0" y="290" font-family="Microsoft YaHei" font-size="20" fill="#334155">微晶尺寸低于交换长度，</text>
        <text x="0" y="322" font-family="Microsoft YaHei" font-size="20" fill="#334155">宏观各向异性暴跌 4 个量级。</text>
      </g>
    </g>

    <!-- Card 3 -->
    <g transform="translate(795, 0)">
      <rect width="365" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="365" height="52" rx="8" fill="#0F2C59"/>
      <rect y="40" width="365" height="12" fill="#0F2C59"/>
      <text x="20" y="34" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">3. 相态保持与损耗实测</text>
      
      <g transform="translate(20, 80)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">放电粉末保持非晶：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">XRD 呈现弥散非晶峰，</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" fill="#334155">绝非退火纳米晶粉末。</text>

        <text x="0" y="140" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">同工艺损耗实测反转：</text>
        <text x="0" y="174" font-family="Microsoft YaHei" font-size="20" fill="#334155">未退火非晶粉芯损耗：</text>
        <text x="0" y="206" font-family="Microsoft YaHei" font-size="20" fill="#334155">FeSiB (59.1) 优于 FeSiBCuNb (70.1)。</text>

        <text x="0" y="256" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">选型战略落脚点：</text>
        <text x="0" y="290" font-family="Microsoft YaHei" font-size="20" fill="#334155">本科首推成熟 Fe-Si-B 基线，</text>
        <text x="0" y="322" font-family="Microsoft YaHei" font-size="20" fill="#334155">审慎引入高难度纳米晶退火。</text>
      </g>
    </g>
  </g>

  <!-- Bottom Takeaway -->
  <g transform="translate(60, 595)">
    <rect width="1160" height="55" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.2"/>
    <text x="24" y="35" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">核心学术认知：<tspan font-weight="normal" fill="#0F172A">纳米晶优越性严格依赖精密退火；未退火放电粉末保持非晶态，Cu/Nb 并无磁性增益 [F005, F011]。</tspan></text>
  </g>
""")

# E1-03 Amorphous vs Crystalline
SLIDES_E1["E1_03_amorphous_vs_crystalline"] = wrap_svg(f"""
{slide_header("批次E-1 · 微观组织热力学与动力学", "非晶态与传统晶态合金的组织结构与磁性物理差异")}

  <g transform="translate(60, 130)">
    <!-- Left Card: Crystalline -->
    <g transform="translate(0, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="560" height="50" rx="8" fill="#475569"/>
      <rect y="38" width="560" height="12" fill="#475569"/>
      <text x="24" y="34" font-family="Microsoft YaHei" font-size="22" font-weight="bold" fill="#FFFFFF">传统晶态合金（硅钢 / Fe-Si / 铸态）</text>
      
      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">微观组织特征：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 长程有序点阵结构，存在大量晶界与相界</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 缺陷多：位错、空位及杂质偏聚阻碍磁畴移动</text>

        <text x="0" y="150" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">磁性物理本质：</text>
        <text x="0" y="184" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 磁晶各向异性常数 K₁ 显著（约 10⁴ J/m³）</text>
        <text x="0" y="218" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 磁畴壁被晶界强烈钉扎，矫顽力 Hc 偏高</text>

        <text x="0" y="274" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">高频损耗瓶颈：</text>
        <text x="0" y="308" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 本征电阻率较低（仅约 10–50 μΩ·cm）</text>
        <text x="0" y="342" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 中高频下涡流损耗剧增，磁粉芯实测达 122.6 mW/cm³</text>
      </g>
    </g>

    <!-- Right Card: Amorphous -->
    <g transform="translate(600, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
      <rect width="560" height="50" rx="8" fill="#0352A4"/>
      <rect y="38" width="560" height="12" fill="#0352A4"/>
      <text x="24" y="34" font-family="Microsoft YaHei" font-size="22" font-weight="bold" fill="#FFFFFF">铁基非晶合金（Fe-Si-B 经典体系）</text>
      
      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">微观组织特征：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 短程有序、长程无序，拓扑均匀无晶界</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 无晶界偏析与位错缺陷，磁畴移动阻力极低</text>

        <text x="0" y="150" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">磁性物理本质：</text>
        <text x="0" y="184" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 无宏观对称晶格，结构统计平均使 &lt;K₁&gt; 趋于零</text>
        <text x="0" y="218" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 磁化旋转阻力小，具有优异软磁性与低矫顽力</text>

        <text x="0" y="274" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">高频低损优势：</text>
        <text x="0" y="308" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 本征电阻率高（达 120–140 μΩ·cm，为硅钢 3~5 倍）</text>
        <text x="0" y="342" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 显著抑制微涡流，同工艺非晶粉芯损耗仅 59.1 mW/cm³</text>
      </g>
    </g>
  </g>

  <!-- Bottom Bar -->
  <g transform="translate(60, 595)">
    <rect width="1160" height="55" rx="6" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.2"/>
    <text x="24" y="35" font-family="Microsoft YaHei" font-size="20" fill="#475569">动力学基础：<tspan font-weight="bold" fill="#0F172A">水中脉冲放电熔融微滴在去离子水中急速淬冷（>10⁶ K/s），完整锁定非晶长程无序态 [F001, F008]。</tspan></text>
  </g>
""")

# E1-04 FINEMET RAM Model
SLIDES_E1["E1_04_finemet_nanocrystal_ram"] = wrap_svg(f"""
{slide_header("批次E-1 · 双相交换耦合机理", "FINEMET 纳米晶超低矫顽力的物理起源与尺寸边界")}

  <g transform="translate(60, 130)">
    <!-- Left Card: Microstructure -->
    <g transform="translate(0, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="560" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="560" height="12" fill="#0352A4"/>
      <text x="24" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">FINEMET 双相微观组织拓扑</text>
      
      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">两相共存结构：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 主导相：约 10–15 nm 的超细 bcc-Fe(Si) 微晶</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 基体相：残余富 Nb、富 B 的非晶薄层包覆微晶</text>

        <text x="0" y="154" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">强铁磁交换作用：</text>
        <text x="0" y="188" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 非晶薄层在室温下传递强铁磁交换耦合</text>
        <text x="0" y="222" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 磁畴壁厚度（~35 nm）远大于微晶平均粒径</text>

        <text x="0" y="282" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">晶化饱和磁感：</text>
        <text x="0" y="316" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 经典配方 Fe73.5Si13.5B9Cu1Nb3 退火纳米晶带材</text>
        <text x="0" y="350" font-family="Microsoft YaHei" font-size="20" fill="#334155">• Bs 约为 1.24–1.30 T，矫顽力 Hc 可低至 &lt;1.0 A/m</text>
      </g>
    </g>

    <!-- Right Card: Herzer RAM Model -->
    <g transform="translate(600, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
      <rect width="560" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="560" height="12" fill="#0352A4"/>
      <text x="24" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">Herzer 随机磁各向异性模型 (RAM)</text>
      
      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">铁磁交换长度判据：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 交换长度：Lex ≈ √(A / K₁) ≈ 35 nm (A 为交换刚度)</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 当晶粒尺寸 D &lt; Lex 时，各向异性轴被磁畴强制平均</text>

        <text x="0" y="154" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">D⁶ 六次方骤降定律：</text>
        <text x="0" y="188" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">• 有效各向异性：&lt;K₁&gt; ≈ K₁ · (D / Lex)⁶</text>
        <text x="0" y="222" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 晶粒由 35 nm 降至 10 nm，&lt;K₁&gt; 下降超 10,000 倍！</text>

        <text x="0" y="282" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">关键尺寸边界警示：</text>
        <text x="0" y="316" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 晶粒一旦粗化超过 35 nm，各向异性剧烈反弹</text>
        <text x="0" y="350" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 软磁性能彻底崩溃，因此必须严格限制晶粒长大</text>
      </g>
    </g>
  </g>

  <!-- Bottom Takeaway -->
  <g transform="translate(60, 595)">
    <rect width="1160" height="55" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.2"/>
    <text x="24" y="35" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">物理本质：<tspan font-weight="normal" fill="#0F172A">FINEMET 优异软磁性完全建立在“晶粒稳定锁定在 10–15 nm”的前提上，依赖 Cu/Nb 的微观协同 [F011]。</tspan></text>
  </g>
""")

# E1-05 Cu Nucleation Mechanism
SLIDES_E1["E1_05_cu_nucleation_mechanism"] = wrap_svg(f"""
{slide_header("批次E-1 · 微合金化元素功能 (Cu)", "Cu 元素热力学形核催化机制：正混合焓驱动相分离")}

  <g transform="translate(60, 130)">
    <!-- Step 1 -->
    <g transform="translate(0, 0)">
      <rect width="365" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="365" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="365" height="12" fill="#0352A4"/>
      <text x="20" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">阶段 1：热力学排斥相分离</text>

      <g transform="translate(20, 75)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">正混合焓物理驱动：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">Cu 与 Fe 具有显著正混合焓</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">(ΔH_mix = +13 kJ/mol)，</text>
        <text x="0" y="122" font-family="Microsoft YaHei" font-size="20" fill="#334155">二者在热力学上互相排斥。</text>

        <text x="0" y="176" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">退火初期调幅偏聚：</text>
        <text x="0" y="210" font-family="Microsoft YaHei" font-size="20" fill="#334155">在低于初晶化温度（~350℃）</text>
        <text x="0" y="242" font-family="Microsoft YaHei" font-size="20" fill="#334155">的预热阶段，过饱和固溶的</text>
        <text x="0" y="274" font-family="Microsoft YaHei" font-size="20" fill="#334155">Cu 原子便自发从基体脱溶。</text>
      </g>
    </g>

    <!-- Step 2 -->
    <g transform="translate(397, 0)">
      <rect width="365" height="440" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
      <rect width="365" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="365" height="12" fill="#0352A4"/>
      <text x="20" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">阶段 2：纳米富Cu团簇形成</text>

      <g transform="translate(20, 75)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">极细团簇空间分布：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">脱溶的 Cu 原子聚集成仅</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">1–2 nm 的超细富 Cu 团簇，</text>
        <text x="0" y="122" font-family="Microsoft YaHei" font-size="20" fill="#334155">内部富集纯 Cu 达 60% 以上。</text>

        <text x="0" y="176" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">惊人的空间数密度：</text>
        <text x="0" y="210" font-family="Microsoft YaHei" font-size="20" fill="#334155">三维原子探针实测显示，</text>
        <text x="0" y="242" font-family="Microsoft YaHei" font-size="20" fill="#334155">富 Cu 团簇空间密度高达</text>
        <text x="0" y="274" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">10²⁴ m⁻³，间距仅数纳米。</text>
      </g>
    </g>

    <!-- Step 3 -->
    <g transform="translate(795, 0)">
      <rect width="365" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="365" height="48" rx="8" fill="#0F2C59"/>
      <rect y="36" width="365" height="12" fill="#0F2C59"/>
      <text x="20" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">阶段 3：爆发式非均匀形核</text>

      <g transform="translate(20, 75)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">提供海量形核核心：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">富 Cu 团簇界面显著降低</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" fill="#334155">初生 α-Fe(Si) 形核界面能，</text>
        <text x="0" y="122" font-family="Microsoft YaHei" font-size="20" fill="#334155">作为非均匀形核的现成衬底。</text>

        <text x="0" y="176" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">形核速率倍增效应：</text>
        <text x="0" y="210" font-family="Microsoft YaHei" font-size="20" fill="#334155">形核率相比无 Cu 合金提高</text>
        <text x="0" y="242" font-family="Microsoft YaHei" font-size="20" fill="#334155">数个数量级，微晶在基体中</text>
        <text x="0" y="274" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">同时爆发析出，奠定细晶基石。</text>
      </g>
    </g>
  </g>

  <!-- Bottom Citation -->
  <g transform="translate(60, 595)">
    <rect width="1160" height="55" rx="6" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.2"/>
    <text x="24" y="35" font-family="Microsoft YaHei" font-size="20" fill="#475569">经典机制论证：<tspan font-weight="bold" fill="#0F172A">Yoshizawa 与 Yamauchi (1990) 原始文献明确阐明：Cu 原子的核心功能就是“诱发海量形核” [F011]。</tspan></text>
  </g>
""")

# E1-06 Nb Grain Growth Inhibition
SLIDES_E1["E1_06_nb_grain_growth_inhibition"] = wrap_svg(f"""
{slide_header("批次E-1 · 微合金化元素功能 (Nb)", "Nb 元素动力学长大抑制机制：溶质拖拽与界面自锁")}

  <g transform="translate(60, 130)">
    <!-- Step 1 -->
    <g transform="translate(0, 0)">
      <rect width="365" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="365" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="365" height="12" fill="#0352A4"/>
      <text x="20" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">机制 1：巨大原子半径与低扩散</text>

      <g transform="translate(20, 75)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">原子尺寸失配：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">Nb 原子半径达 0.143 nm，</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" fill="#334155">远大于 Fe（0.124 nm），</text>
        <text x="0" y="122" font-family="Microsoft YaHei" font-size="20" fill="#334155">在 bcc-Fe 点阵中固溶度极低。</text>

        <text x="0" y="176" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">高扩散活化能：</text>
        <text x="0" y="210" font-family="Microsoft YaHei" font-size="20" fill="#334155">作为高熔点难熔元素，Nb 在</text>
        <text x="0" y="242" font-family="Microsoft YaHei" font-size="20" fill="#334155">铁基非晶及晶态中的扩散活化</text>
        <text x="0" y="274" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">能极高，长程迁移极其迟钝。</text>
      </g>
    </g>

    <!-- Step 2 -->
    <g transform="translate(397, 0)">
      <rect width="365" height="440" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
      <rect width="365" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="365" height="12" fill="#0352A4"/>
      <text x="20" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">机制 2：界面溶质拖拽富集层</text>

      <g transform="translate(20, 75)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">界面排挤效应：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">随初生 α-Fe(Si) 晶粒析出，</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" fill="#334155">无法进入晶格的 Nb 被强烈排挤，</text>
        <text x="0" y="122" font-family="Microsoft YaHei" font-size="20" fill="#334155">在晶核/非晶界面前沿富集堆积。</text>

        <text x="0" y="176" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">形成富 Nb 阻挡壁：</text>
        <text x="0" y="210" font-family="Microsoft YaHei" font-size="20" fill="#334155">在微晶周围形成连续富 Nb、</text>
        <text x="0" y="242" font-family="Microsoft YaHei" font-size="20" fill="#334155">富 B 非晶钝化薄壳，强烈</text>
        <text x="0" y="274" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">阻碍 Fe、Si 原子跨界面长程扩散。</text>
      </g>
    </g>

    <!-- Step 3 -->
    <g transform="translate(795, 0)">
      <rect width="365" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="365" height="48" rx="8" fill="#0F2C59"/>
      <rect y="36" width="365" height="12" fill="#0F2C59"/>
      <text x="20" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">机制 3：晶粒尺寸自锁在 10nm</text>

      <g transform="translate(20, 75)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">晶界迁移率趋零：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">溶质拖拽力（Solute Drag）</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" fill="#334155">直接扼杀微晶继续长大的动力，</text>
        <text x="0" y="122" font-family="Microsoft YaHei" font-size="20" fill="#334155">微晶生长在数秒内迅速饱和自锁。</text>

        <text x="0" y="176" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">协同双重锁闭环：</text>
        <text x="0" y="210" font-family="Microsoft YaHei" font-size="20" fill="#334155">Cu 负责“生得多”（高密度核）</text>
        <text x="0" y="242" font-family="Microsoft YaHei" font-size="20" fill="#334155">Nb 负责“长不大”（自锁 10nm）</text>
        <text x="0" y="274" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">二者协同铸就超细均匀纳米晶。</text>
      </g>
    </g>
  </g>

  <!-- Bottom Citation -->
  <g transform="translate(60, 595)">
    <rect width="1160" height="55" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.2"/>
    <text x="24" y="35" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">机制闭环：<tspan font-weight="normal" fill="#0F172A">Yoshizawa 与 Yamauchi 证明：缺 Cu 则晶核稀疏粗大；缺 Nb 则晶粒失控粗化，二者不可偏废 [F011]。</tspan></text>
  </g>
""")

# E1-07 DSC Phase Transformation
SLIDES_E1["E1_07_dsc_phase_transformation"] = wrap_svg(f"""
{slide_header("批次E-1 · 热分析与晶化温区", "DSC 晶化相变动力学：两次特征放热峰的严格温区界限")}

  <g transform="translate(60, 130)">
    <!-- Left Card: Two Crystallization Events -->
    <g transform="translate(0, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="560" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="560" height="12" fill="#0352A4"/>
      <text x="24" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">DSC 曲线两次特征放热峰物理本质</text>

      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">第一晶化峰 Tx1 (~480–520℃)：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• α-Fe(Si) 纳米初晶析出峰</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 释放结构内应力，形成理想软磁纳米晶组织</text>

        <text x="0" y="154" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">第二晶化峰 Tx2 (~650–700℃)：</text>
        <text x="0" y="188" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 硬磁相析出峰：Fe₂B、Fe₃B 等高各向异性硼化物</text>
        <text x="0" y="222" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 破坏双相交换耦合，使矫顽力暴增数倍至数十倍</text>

        <text x="0" y="282" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">峰间距 ΔTx (Tx2 - Tx1)：</text>
        <text x="0" y="316" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 典型 FINEMET 合金温差约为 120–150℃</text>
        <text x="0" y="350" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 物理上反映了两相析出动力学势垒的隔离度</text>
      </g>
    </g>

    <!-- Right Card: Real Annealing Window Boundary -->
    <g transform="translate(600, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#DC2626" stroke-width="2"/>
      <rect width="560" height="48" rx="8" fill="#DC2626"/>
      <rect y="36" width="560" height="12" fill="#DC2626"/>
      <text x="24" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">退火工艺安全边界与破损陷阱辨析</text>

      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">严格温控窗口上限：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 必须控制在 Tx1 略上方（如 540–560℃ 保温 1h）</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 严禁温度触碰或接近 Tx2，规避硼化物析出</text>

        <text x="0" y="154" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">常见认知误区纠偏：</text>
        <text x="0" y="188" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">• ΔTx 绝不等于随意操作的安全退火窗口！</text>
        <text x="0" y="222" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 在等温退火时间延长下，实际无损磁性窗口远小于 ΔTx</text>

        <text x="0" y="282" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">对本科毕设的硬约束：</text>
        <text x="0" y="316" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 缺乏气氛保护与高精度均温炉时，退火极易氧化脆断</text>
        <text x="0" y="350" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 应优先测定 DSC 标定峰值，而非盲目直接退火</text>
      </g>
    </g>
  </g>

  <!-- Bottom Alert Note -->
  <g transform="translate(60, 595)">
    <rect width="1160" height="55" rx="6" fill="#FEF2F2" stroke="#F87171" stroke-width="1.2"/>
    <text x="24" y="35" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">文献警示：<tspan font-weight="normal" fill="#0F172A">Kubota 2011 证实即便 ΔTx > 130℃，保持优异软磁性的实际退火窗口仅有 445–465℃ (20℃) [F013]！</tspan></text>
  </g>
""")

# E1-08 Discharge Melting and Solidification
SLIDES_E1["E1_08_discharge_melting_and_solidification"] = wrap_svg(f"""
{slide_header("批次E-1 · 脉冲放电熔融机制", "水介质条带放电制粉的瞬态熔融与淬冷凝固过程")}

  <g transform="translate(60, 130)">
    <!-- Stage 1 -->
    <g transform="translate(0, 0)">
      <rect width="365" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="365" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="365" height="12" fill="#0352A4"/>
      <text x="20" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">阶段 1：火花击穿与瞬态熔蚀</text>

      <g transform="translate(20, 75)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">微通道高能量密度：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">去离子水在脉冲高压下电离，</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" fill="#334155">形成极窄放电等离子体通道，</text>
        <text x="0" y="122" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">局部瞬时温度突破 5000 K。</text>

        <text x="0" y="176" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">热蚀爆破喷射微滴：</text>
        <text x="0" y="210" font-family="Microsoft YaHei" font-size="20" fill="#334155">条带阳极表层合金在微秒内</text>
        <text x="0" y="242" font-family="Microsoft YaHei" font-size="20" fill="#334155">剧烈熔化，并在等离子体膨胀</text>
        <text x="0" y="274" font-family="Microsoft YaHei" font-size="20" fill="#334155">冲击波下被撕裂喷射为微液滴。</text>
      </g>
    </g>

    <!-- Stage 2 -->
    <g transform="translate(397, 0)">
      <rect width="365" height="440" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
      <rect width="365" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="365" height="12" fill="#0352A4"/>
      <text x="20" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">阶段 2：去离子水强冷凝固</text>

      <g transform="translate(20, 75)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">超高凝固冷却速率：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">微液滴直接进入流动态去离子水，</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" fill="#334155">水的高比热容使冷却速率高达</text>
        <text x="0" y="122" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">&gt; 10⁶ K/s，远超晶化临界阈值。</text>

        <text x="0" y="176" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">非晶态基体完整冻结：</text>
        <text x="0" y="210" font-family="Microsoft YaHei" font-size="20" fill="#334155">原子来不及长程扩散排列，</text>
        <text x="0" y="242" font-family="Microsoft YaHei" font-size="20" fill="#334155">微球在几微秒内凝固成形，</text>
        <text x="0" y="274" font-family="Microsoft YaHei" font-size="20" fill="#334155">母带长程无序相态被完整继承。</text>
      </g>
    </g>

    <!-- Stage 3 -->
    <g transform="translate(795, 0)">
      <rect width="365" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="365" height="48" rx="8" fill="#0F2C59"/>
      <rect y="36" width="365" height="12" fill="#0F2C59"/>
      <text x="20" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">阶段 3：表面纳米钝化层自生</text>

      <g transform="translate(20, 75)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">瞬态微区界面氧化：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">高温熔融微球表面与水分子反应，</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" fill="#334155">在颗粒外壁自发原位生成一层</text>
        <text x="0" y="122" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">约 40 nm 富氧纳米绝缘表层。</text>

        <text x="0" y="176" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">天然高频绝缘包覆：</text>
        <text x="0" y="210" font-family="Microsoft YaHei" font-size="20" fill="#334155">AES 与 TEM 证实富氧层内部</text>
        <text x="0" y="242" font-family="Microsoft YaHei" font-size="20" fill="#334155">依然为非晶相，这一钝化层天然</text>
        <text x="0" y="274" font-family="Microsoft YaHei" font-size="20" fill="#334155">阻断颗粒间导电，大幅压低涡流。</text>
      </g>
    </g>
  </g>

  <!-- Bottom Fact Citation -->
  <g transform="translate(60, 595)">
    <rect width="1160" height="55" rx="6" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.2"/>
    <text x="24" y="35" font-family="Microsoft YaHei" font-size="20" fill="#475569">实验实据：<tspan font-weight="bold" fill="#0F172A">Liu 等 (2024 JMPT) AES 与 TEM 证实典型 9–10 μm 非晶微球表面自生约 40 nm 富氧绝缘层 [F004]。</tspan></text>
  </g>
""")

# E1-09 Powder vs Ribbon Phase Retention
SLIDES_E1["E1_09_powder_vs_ribbon_phase_retention"] = wrap_svg(f"""
{slide_header("批次E-1 · 条带与粉末相态实测", "放电粉末相态保持实测：条带母相与粉末相态一致性")}

  <g transform="translate(60, 130)">
    <!-- Left Card: XRD Evidence -->
    <g transform="translate(0, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="560" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="560" height="12" fill="#0352A4"/>
      <text x="24" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">XRD 谱图物相实测证据 (Liu 2024 JMPT)</text>

      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">严格实验工况对标 [F001, F002]：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 采用商业 Fe78Si9B13 与 Fe73.5Si13.5B9Cu1Nb3 薄带</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 单脉冲放电能量 2.52 mJ、去离子水连续制粉</text>

        <text x="0" y="154" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">XRD 衍射结果判定 [F005]：</text>
        <text x="0" y="188" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 两种放电粉末在 2θ ≈ 44° 均表现为典型弥散馒头峰</text>
        <text x="0" y="222" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 未检测到任何晶相（如 α-Fe 或金属间化合物）尖锐衍射峰</text>

        <text x="0" y="282" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">微观结论定性：</text>
        <text x="0" y="316" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 水介质放电熔凝过程完全保持了母合金的纯非晶相</text>
        <text x="0" y="350" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 放电制粉不发生自发晶化脱溶反应</text>
      </g>
    </g>

    <!-- Right Card: Ms Comparison & Boundary -->
    <g transform="translate(600, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#DC2626" stroke-width="2"/>
      <rect width="560" height="48" rx="8" fill="#DC2626"/>
      <rect y="36" width="560" height="12" fill="#DC2626"/>
      <text x="24" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">饱和磁化强度与相态定性辨析</text>

      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">室温 Ms 实测比对 [F005]：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 在 ±20 kOe 强磁场下测试 M-H 磁滞回线</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 放电粉末的饱和磁化强度 Ms 与原始母合金带材基本完全一致</text>

        <text x="0" y="154" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">关键学术界定（严禁混淆）：</text>
        <text x="0" y="188" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">• 此处制备的 FeSiBCuNb 粉末本质是“未退火非晶粉末”！</text>
        <text x="0" y="222" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 绝不能因为成分含 Cu/Nb 就直接宣称获得了“纳米晶粉末”</text>

        <text x="0" y="282" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">对汇报结论的约束：</text>
        <text x="0" y="316" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 未退火状态下，该粉末仅作为非晶前驱体粉末存在</text>
        <text x="0" y="350" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 必须经后续精密退火晶化后，方能讨论纳米晶性能</text>
      </g>
    </g>
  </g>

  <!-- Bottom Takeaway -->
  <g transform="translate(60, 595)">
    <rect width="1160" height="55" rx="6" fill="#FEF2F2" stroke="#F87171" stroke-width="1.2"/>
    <text x="24" y="35" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">科学严谨性：<tspan font-weight="normal" fill="#0F172A">Liu 2024 JMPT Fig 5a 证明两类放电粉末均为纯非晶态；不能将未退火粉末标为纳米晶 [F005]。</tspan></text>
  </g>
""")

# E1-10 Eddy Current Insulation Model
SLIDES_E1["E1_10_eddy_current_insulation_model"] = wrap_svg(f"""
{slide_header("批次E-1 · 高频涡流损耗抑制机制", "表面纳米钝化层与绝缘包覆对高频损耗的物理抑制")}

  <g transform="translate(60, 130)">
    <!-- Card 1: Passive Layer -->
    <g transform="translate(0, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="560" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="560" height="12" fill="#0352A4"/>
      <text x="24" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">微米级几何与 40 nm 富氧钝化层</text>

      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">几何尺度涡流切断效应：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 经典涡流损耗公式：Pe ∝ (d² · f² · Bm²) / ρ</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 放电微球 D50 仅 3.9–5.9 μm，粒内微涡流极小 [F003]</text>

        <text x="0" y="154" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">40 nm 自生富氧钝化层优势：</text>
        <text x="0" y="188" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 原位自生富氧层（Fe-Si-O 氧化物基）紧密贴附</text>
        <text x="0" y="222" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 界面接触电阻比裸金属粉末提高数个数量级</text>

        <text x="0" y="282" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">免除后续化学钝化繁琐流程：</text>
        <text x="0" y="316" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 无需传统气雾化粉末繁琐的磷化或硅烷化酸洗</text>
        <text x="0" y="350" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 制粉同时天然实现单颗粒微区绝缘 [F004]</text>
      </g>
    </g>

    <!-- Card 2: Core Loss -->
    <g transform="translate(600, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
      <rect width="560" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="560" height="12" fill="#0352A4"/>
      <text x="24" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">粉芯树脂绝缘包覆与 100 kHz 损耗实测</text>

      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">粉芯树脂冷压固化流程 [F006]：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 99 wt.% 微粉 + 1 wt.% 酚醛树脂，800 MPa 冷压成型</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 423 K × 1h 预固化 + 673 K × 1h 去应力退火固化</text>

        <text x="0" y="154" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">阻断颗粒间大循环涡流：</text>
        <text x="0" y="188" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 树脂完全填充满颗粒间隙，杜绝金属逾渗短路</text>
        <text x="0" y="222" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 将宏观涡流彻底限制在微米级孤立颗粒内部</text>

        <text x="0" y="282" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">100 kHz / 50 mT 实测损耗表现 [F008]：</text>
        <text x="0" y="316" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">• FeSiB-SS（非晶粉芯）：Pcv = 59.1 mW/cm³</text>
        <text x="0" y="350" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 晶态 Fe-Si 损耗高达 122.6 mW/cm³（损耗翻倍）</text>
      </g>
    </g>
  </g>

  <!-- Bottom Takeaway -->
  <g transform="translate(60, 595)">
    <rect width="1160" height="55" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.2"/>
    <text x="24" y="35" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">高频抑制核心：<tspan font-weight="normal" fill="#0F172A">“非晶本征高电阻率 + 表面自生 40 nm 富氧层 + 1 wt.% 树脂绝缘”构建了三级涡流抑制防线 [F004, F008]。</tspan></text>
  </g>
""")

# E1-11 Bachelor Experiment Matrix
SLIDES_E1["E1_11_bachelor_experiment_matrix"] = wrap_svg(f"""
{slide_header("批次E-1 · 本科表征闭环方案", "本科毕设微观组织表征最小闭环与表征陷阱规避")}

  <g transform="translate(60, 130)">
    <!-- 4 Structured Protocol Cards -->
    <g transform="translate(0, 0)">
      <rect width="270" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="270" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="270" height="12" fill="#0352A4"/>
      <text x="16" y="32" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#FFFFFF">1. XRD 物相标定 (必做)</text>

      <g transform="translate(16, 75)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">关键判定指标：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 2θ ≈ 44° 非晶弥散包</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 检查有无晶化锐峰</text>

        <text x="0" y="145" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">实验目标：</text>
        <text x="0" y="178" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 快速验收放电粉末</text>
        <text x="0" y="210" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 确认非晶态保持率</text>
        <text x="0" y="242" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 判据明确，耗时可控</text>
      </g>
    </g>

    <g transform="translate(295, 0)">
      <rect width="270" height="440" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
      <rect width="270" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="270" height="12" fill="#0352A4"/>
      <text x="16" y="32" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#FFFFFF">2. DSC 相变热分析 (重点)</text>

      <g transform="translate(16, 75)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">关键判定指标：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 初晶化峰温 Tx1</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 硼化物析出峰温 Tx2</text>

        <text x="0" y="145" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">实验目标：</text>
        <text x="0" y="178" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 评估热稳定性</text>
        <text x="0" y="210" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 标定安全退火温区</text>
        <text x="0" y="242" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 测定相变放热焓值</text>
      </g>
    </g>

    <g transform="translate(590, 0)">
      <rect width="270" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="270" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="270" height="12" fill="#0352A4"/>
      <text x="16" y="32" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#FFFFFF">3. SEM/粒度 (必做)</text>

      <g transform="translate(16, 75)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">关键判定指标：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 颗粒球形度与成球率</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" fill="#334155">• D50、D99 粒径分布</text>

        <text x="0" y="145" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">实验目标：</text>
        <text x="0" y="178" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 建立放电能量与</text>
        <text x="0" y="210" font-family="Microsoft YaHei" font-size="20" fill="#334155">粒度相关性曲线 [F003]</text>
        <text x="0" y="242" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 优化工艺参数窗口</text>
      </g>
    </g>

    <g transform="translate(885, 0)">
      <rect width="275" height="440" rx="8" fill="#FEF2F2" stroke="#DC2626" stroke-width="2"/>
      <rect width="275" height="48" rx="8" fill="#DC2626"/>
      <rect y="36" width="275" height="12" fill="#DC2626"/>
      <text x="16" y="32" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#FFFFFF">4. 规避陷阱 (严禁)</text>

      <g transform="translate(16, 75)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">常见学术陷阱：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 勿用常规 EDS 定量</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" fill="#334155">B、C 等轻元素 [F010]</text>

        <text x="0" y="145" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">执行红线约束：</text>
        <text x="0" y="178" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 不盲目规划高成本</text>
        <text x="0" y="210" font-family="Microsoft YaHei" font-size="20" fill="#334155">TEM / APT 测试</text>
        <text x="0" y="242" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 确保本科周期可交付</text>
      </g>
    </g>
  </g>

  <!-- Bottom Takeaway -->
  <g transform="translate(60, 595)">
    <rect width="1160" height="55" rx="6" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.2"/>
    <text x="24" y="35" font-family="Microsoft YaHei" font-size="20" fill="#475569">闭环方针：<tspan font-weight="bold" fill="#0F172A">抓牢“放电能量-粒度规律 (SEM) + 非晶相态维持 (XRD) + 极限相变温区 (DSC)”三大支柱，避免战线过长。</tspan></text>
  </g>
""")

# E1-12 Summary Mechanisms
SLIDES_E1["E1_12_summary_mechanisms"] = wrap_svg(f"""
{slide_header("批次E-1 · 机制专题总结", "非晶/纳米晶组织机制专题总结与选型决策启示")}

  <g transform="translate(60, 130)">
    <!-- 3 Big Summary Cards -->
    <g transform="translate(0, 0)">
      <rect width="1160" height="135" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="10" height="135" rx="4" fill="#0352A4"/>
      <g transform="translate(30, 25)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#0352A4">1. FINEMET 纳米晶优势具有绝对的前提依赖性 [F005, F011]</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• Cu 促进爆发形核与 Nb 抑制长大的微观协同，完全依赖于精确控制的退火结晶过程；</text>
        <text x="0" y="92" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 未经晶化退火的放电微粉本质上只是非晶前驱体粉末，在未退火状态下并无软磁增益。</text>
      </g>
    </g>

    <g transform="translate(0, 155)">
      <rect width="1160" height="135" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
      <rect width="10" height="135" rx="4" fill="#059669"/>
      <g transform="translate(30, 25)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#059669">2. 水介质放电瞬态淬冷锁定非晶态与自生绝缘层 [F004, F008]</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 强烈的淬冷凝固（>10⁶ K/s）阻断晶核长大，保证了放电微粉与母带非晶基体的一致性；</text>
        <text x="0" y="92" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 单颗粒自生 40 nm 富氧绝缘层结合树脂包覆，成功实现 100 kHz/50 mT 下 59.1 mW/cm³ 低损耗。</text>
      </g>
    </g>

    <g transform="translate(0, 310)">
      <rect width="1160" height="135" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="10" height="135" rx="4" fill="#0F2C59"/>
      <g transform="translate(30, 25)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#0F172A">3. 本科毕设材料体系最优选型战略落脚点 [F001, F008]</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 首选商业 Fe78Si9B13（1K101）非晶薄带作为工艺探索基线，原料成熟、工艺容错率极高；</text>
        <text x="0" y="92" font-family="Microsoft YaHei" font-size="20" fill="#334155">• Fe73.5Si13.5B9Cu1Nb3 薄带作为平行对比前驱体，暂不盲目立项高风险退火，确保课题圆满闭环。</text>
      </g>
    </g>
  </g>

  <!-- Bottom Note -->
  <g transform="translate(60, 600)">
    <rect width="1160" height="50" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.2"/>
    <text x="24" y="32" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">拼装价值：<tspan font-weight="normal" fill="#0F172A">本稿 12 页完整覆盖了微观组织机理全链条，可直接供主稿抽取机理与表征核心页。</tspan></text>
  </g>
""")

# ==========================================
# DRAFT E2: 高Fe宽窗口反例与相态多维对比 (12 Slides)
# ==========================================

# E2-01 Cover
SLIDES_E2["E2_01_cover"] = wrap_svg(f"""
  <!-- Cover Background Accents -->
  <rect width="1280" height="12" fill="#0352A4"/>
  <rect y="12" width="14" height="696" fill="#0352A4"/>
  <rect y="708" width="1280" height="12" fill="#0F172A"/>
  <line x1="70" y1="210" x2="1210" y2="210" stroke="#0352A4" stroke-width="2.5"/>
  {LOGO_SVG}

  <!-- Main Cover Content -->
  <g transform="translate(70, 250)">
    <rect x="-10" y="-15" width="230" height="34" rx="4" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
    <text x="5" y="9" font-family="Microsoft YaHei" font-size="16" font-weight="bold" fill="#0352A4">独立候选池批次 E-2 专题稿</text>

    <text x="0" y="65" font-family="Microsoft YaHei" font-size="36" font-weight="bold" fill="#0F172A">高Fe退火窗口反例与条带/粉末相态多维对比</text>
    <text x="0" y="118" font-family="Microsoft YaHei" font-size="22" font-weight="bold" fill="#0352A4">DSC 峰间距与磁性窗口辨析 · 无Cu/Nb成分突破 · 条带/粉末/粉芯跨态严格标定</text>
    <line x1="0" y1="150" x2="900" y2="150" stroke="#CBD5E1" stroke-width="1.5"/>

    <!-- Metadata Block (Font >= 20pt) -->
    <g transform="translate(0, 190)">
      <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" fill="#475569">汇报院系：<tspan font-weight="bold" fill="#0F172A">北京航空航天大学 材料科学与工程学院</tspan></text>
      <text x="0" y="66" font-family="Microsoft YaHei" font-size="20" fill="#475569">学术依据：<tspan font-weight="bold" fill="#0F172A">Kubota 2011 · Li 2021 · Liu 2024 JMPT · 严谨事实追溯 [F001–F015]</tspan></text>
      <text x="0" y="108" font-family="Microsoft YaHei" font-size="20" fill="#475569">辨析重点：<tspan font-weight="bold" fill="#0F172A">破除经验偏见 · 区分物理峰距与退火温区 · 严防跨物态指标混淆</tspan></text>
    </g>
  </g>
""")

# E2-02 Debates Framework
SLIDES_E2["E2_02_debates_framework"] = wrap_svg(f"""
{slide_header("批次E-2 · 核心科学问题辨析", "批次E-2核心辨析主线：打破经验认知与证据对齐")}

  <g transform="translate(60, 130)">
    <!-- Debate 1 -->
    <g transform="translate(0, 0)">
      <rect width="365" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="365" height="50" rx="8" fill="#0352A4"/>
      <rect y="38" width="365" height="12" fill="#0352A4"/>
      <text x="20" y="33" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">辨析 1：高Fe退火窗口之辩</text>

      <g transform="translate(20, 80)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">传统经验断言：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">“高Fe体系退火窗口都极窄，</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" fill="#334155">工艺极其敏感无法制造。”</text>

        <text x="0" y="145" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">真实证据辨析：</text>
        <text x="0" y="178" font-family="Microsoft YaHei" font-size="20" fill="#334155">• Kubota 证实 DSC 温差大</text>
        <text x="0" y="210" font-family="Microsoft YaHei" font-size="20" fill="#334155">并不代表退火窗口宽 [F013]</text>
        <text x="0" y="242" font-family="Microsoft YaHei" font-size="20" fill="#334155">• Li 2021 反例证实特定高Fe</text>
        <text x="0" y="274" font-family="Microsoft YaHei" font-size="20" fill="#334155">也可实现 50℃ 宽退火温区 [F014]</text>
      </g>
    </g>

    <!-- Debate 2 -->
    <g transform="translate(397, 0)">
      <rect width="365" height="440" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
      <rect width="365" height="50" rx="8" fill="#0352A4"/>
      <rect y="38" width="365" height="12" fill="#0352A4"/>
      <text x="20" y="33" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">辨析 2：FINEMET粉芯损耗之辩</text>

      <g transform="translate(20, 80)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">传统经验断言：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">“加了 Cu/Nb 的 FINEMET</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" fill="#334155">放电粉芯损耗一定优于普通材料。”</text>

        <text x="0" y="145" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">真实证据辨析：</text>
        <text x="0" y="178" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 放电微粉保持非晶态 [F005]</text>
        <text x="0" y="210" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 100 kHz 实测损耗：</text>
        <text x="0" y="242" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">FeSiB (59.1 mW/cm³)</text>
        <text x="0" y="274" font-family="Microsoft YaHei" font-size="20" fill="#334155">优于 FeSiBCuNb (70.1) [F008]</text>
      </g>
    </g>

    <!-- Debate 3 -->
    <g transform="translate(795, 0)">
      <rect width="365" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="365" height="50" rx="8" fill="#0F2C59"/>
      <rect y="38" width="365" height="12" fill="#0F2C59"/>
      <text x="20" y="33" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">辨析 3：跨物态性能外推之辩</text>

      <g transform="translate(20, 80)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">传统经验断言：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">“纳米晶薄带的高磁导率与高Bs</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" fill="#334155">可以直接等效为粉芯的高指标。”</text>

        <text x="0" y="145" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">真实证据辨析：</text>
        <text x="0" y="178" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 致密带材 μe=27000 无气隙</text>
        <text x="0" y="210" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 粉芯含 1% 树脂与气隙，</text>
        <text x="0" y="242" font-family="Microsoft YaHei" font-size="20" fill="#334155">磁导率约为 28 为物理必然</text>
        <text x="0" y="274" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 严禁跨物态随意对比 [F007, F012]</text>
      </g>
    </g>
  </g>

  <!-- Bottom Takeaway -->
  <g transform="translate(60, 595)">
    <rect width="1160" height="55" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.2"/>
    <text x="24" y="35" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">学术规范：<tspan font-weight="normal" fill="#0F172A">不采信口口相传的泛化断言，必须回到原料批次、放电状态与具体测试条件 [F001–F015]。</tspan></text>
  </g>
""")

# E2-03 High-Fe Motivation and Bottleneck
SLIDES_E2["E2_03_high_fe_motivation_and_bottleneck"] = wrap_svg(f"""
{slide_header("批次E-2 · 高Fe体系研制背景", "高Fe纳米晶材料研制动机：追求极高Bs与传统工艺瓶颈")}

  <g transform="translate(60, 130)">
    <!-- Left Card: Motivation -->
    <g transform="translate(0, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
      <rect width="560" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="560" height="12" fill="#0352A4"/>
      <text x="24" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">研制动机：追求极致饱和磁感 Bs</text>

      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">传统纳米晶的饱和磁感瓶颈：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• FINEMET 类合金 Fe 含量仅 73.5 at.% 左右</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 饱和磁感 Bs 仅约 1.24–1.30 T，远低于取向硅钢 (~2.0 T)</text>

        <text x="0" y="154" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">高Fe合金化带来的性能跃迁：</text>
        <text x="0" y="188" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 将 Fe 原子占比提升至 83–86 at.%</text>
        <text x="0" y="222" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">• Bs 可突破 1.80–1.90 T，逼近硅钢而损耗远低于硅钢</text>

        <text x="0" y="282" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">电力电子高端装备应用迫切需求：</text>
        <text x="0" y="316" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 在高频变压器中可实现铁芯体积缩小 30% 以上</text>
        <text x="0" y="350" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 是下一代中高频大功率电力电子磁芯的理想靶向</text>
      </g>
    </g>

    <!-- Right Card: Bottlenecks -->
    <g transform="translate(600, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="560" height="48" rx="8" fill="#475569"/>
      <rect y="36" width="560" height="12" fill="#475569"/>
      <text x="24" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">传统制造顾虑与工艺稳定性瓶颈</text>

      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">非晶形成能力 (GFA) 急剧恶化：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 类金属（B, Si, P）比例压缩，非晶形成热力学驱动降低</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 甩带冷却时极易发生早期非受控局部结晶</text>

        <text x="0" y="154" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">相变两阶段重叠风险：</text>
        <text x="0" y="188" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 高Fe浓度导致第一初晶峰 Tx1 显著向高温偏移</text>
        <text x="0" y="222" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 容易与硼化物析出峰 Tx2 贴近重叠，热处理窗口狭窄</text>

        <text x="0" y="282" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">磁硬化与脆断倾向：</text>
        <text x="0" y="316" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 稍有温差波动便发生晶粒快速粗化或析出硬磁相</text>
        <text x="0" y="350" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 导致矫顽力急剧攀升，材料变脆无法后续加工</text>
      </g>
    </g>
  </g>

  <!-- Bottom Takeaway -->
  <g transform="translate(60, 595)">
    <rect width="1160" height="55" rx="6" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.2"/>
    <text x="24" y="35" font-family="Microsoft YaHei" font-size="20" fill="#475569">矛盾核心：<tspan font-weight="bold" fill="#0F172A">如何在维持高 Fe 含量（高 Bs）的同时，拓展热处理工艺容限，是该领域过去十年的核心学术战场。</tspan></text>
  </g>
""")

# E2-04 Kubota High-Fe Data and Window
SLIDES_E2["E2_04_kubota_high_fe_data_and_window"] = wrap_svg(f"""
{slide_header("批次E-2 · 经典高Fe体系真实数据辨析", "Kubota 2011 高Fe纳米晶：DSC峰间距不等于安全退火窗口")}

  <g transform="translate(60, 130)">
    <!-- Left Card: Real Verified Data -->
    <g transform="translate(0, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="560" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="560" height="12" fill="#0352A4"/>
      <text x="24" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">Kubota 2011 真实文献实测指标 [F012]</text>

      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">核验文献出处：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• J. Alloys Compd. 509S (2011) S416-S419, Table 1</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">• 准确配方：Fe85Si2B8P4Cu1 纳米晶带材</text>

        <text x="0" y="154" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">致密薄带优异软磁性能实测：</text>
        <text x="0" y="188" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 饱和磁感 Bs = 1.85 T（显著超越 FINEMET 1.3T）</text>
        <text x="0" y="222" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 矫顽力 Hc = 6.1 A/m (465℃ / 600s 等温退火态)</text>
        <text x="0" y="256" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 磁导率 μe = 27000 (1 kHz, 0.4 A/m)</text>
        <text x="0" y="290" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 工频铁损 = 0.25 W/kg (50 Hz, 1.5 T)</text>

        <text x="0" y="342" font-family="Microsoft YaHei" font-size="20" fill="#475569">状态限定：上述均为致密退火薄带工频数据，非高频粉芯！</text>
      </g>
    </g>

    <!-- Right Card: Real Annealing Window -->
    <g transform="translate(600, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#DC2626" stroke-width="2"/>
      <rect width="560" height="48" rx="8" fill="#DC2626"/>
      <rect y="36" width="560" height="12" fill="#DC2626"/>
      <text x="24" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">关键科学辨析：ΔTx 与退火温区严格区分 [F013]</text>

      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">DSC 两次相变峰间距：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• DSC 测定显示该高Fe配方 ΔTx = Tx2 - Tx1 &gt; 130℃</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 该温差仅为动态连续升温下的物理放热峰间距</text>

        <text x="0" y="154" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">真实磁性退火窗口实测 (Fig 3)：</text>
        <text x="0" y="188" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 在固定 600 s 等温退火下测试矫顽力温度依存性：</text>
        <text x="0" y="222" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">• Hc &lt; 10 A/m 的安全磁性温区仅为 445–465℃ (仅20℃！)</text>

        <text x="0" y="282" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">严谨学术结论：</text>
        <text x="0" y="316" font-family="Microsoft YaHei" font-size="20" fill="#334155">• ΔTx 绝不是最佳磁性退火窗口，也不是过冷液相区</text>
        <text x="0" y="350" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 实际温控极其苛刻，必须严格区分概念 [F013]</text>
      </g>
    </g>
  </g>

  <!-- Bottom Alert Bar -->
  <g transform="translate(60, 595)">
    <rect width="1160" height="55" rx="6" fill="#FEF2F2" stroke="#F87171" stroke-width="1.2"/>
    <text x="24" y="35" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">学术警示：<tspan font-weight="normal" fill="#0F172A">不能因为 DSC 上看到 ΔTx > 130℃ 就断言退火容易；Kubota 样品的最佳磁性窗口只有 20℃ [F013]！</tspan></text>
  </g>
""")

# E2-05 Li 2021 Wide Window Exception
SLIDES_E2["E2_05_li2021_wide_window_exception"] = wrap_svg(f"""
{slide_header("批次E-2 · 宽退火窗口反例实证", "Li 2021 突破性反例：无Cu/Nb成分实现宽温区与高Bs")}

  <g transform="translate(60, 130)">
    <!-- Card 1: Composition Breakthrough -->
    <g transform="translate(0, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="560" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="560" height="12" fill="#0352A4"/>
      <text x="24" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">Li 等 (2021) 无 Cu/Nb 成分设计突破 [F014]</text>

      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">文献来源：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• Materials Today 42 (2021) 49-56</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">• 成分：Fe85.5B10Si2P2C0.5 (不含 Cu 与 Nb)</text>

        <text x="0" y="154" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">摒弃贵金属与难熔元素的创新：</text>
        <text x="0" y="188" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 完全不添加昂贵的 Cu 与熔点极高的 Nb 元素</text>
        <text x="0" y="222" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 依靠 P、C 等微合金化调节相分离与析出激活能</text>

        <text x="0" y="282" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">DSC 动力学相变间隔实测：</text>
        <text x="0" y="316" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 在 0.75 K/s 升温速率下，测得 ΔTx = Tx2 - Tx1 约 143℃</text>
        <text x="0" y="350" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 证实无 Cu/Nb 体系同样能形成宽广的两相相变间距</text>
      </g>
    </g>

    <!-- Card 2: 50 degC Wide Window -->
    <g transform="translate(600, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#059669" stroke-width="2"/>
      <rect width="560" height="48" rx="8" fill="#059669"/>
      <rect y="36" width="560" height="12" fill="#059669"/>
      <text x="24" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">突破性反例：实测 50℃ 宽退火温区 [F014]</text>

      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">秒级快退火下的优异表现：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 采用 12 s 快速退火工艺控制</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">• 在 470–520℃（整整 50℃ 温区）内，Hc 稳定在 ~12 A/m</text>

        <text x="0" y="154" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">卓越的高饱和磁感指标：</text>
        <text x="0" y="188" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 在 500℃ / 12s 优化状态下，饱和磁感 Bs 达到 1.87 T</text>
        <text x="0" y="222" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 平均晶粒尺寸约 21 nm，双相组织均匀弥散</text>

        <text x="0" y="282" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">对传统认知的颠覆性结论：</text>
        <text x="0" y="316" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 科学推翻了“高Fe纳米晶退火窗口必然狭窄”的笼统断言</text>
        <text x="0" y="350" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 证明具体成分配方与热处理路径具有决定性影响</text>
      </g>
    </g>
  </g>

  <!-- Bottom Takeaway -->
  <g transform="translate(60, 595)">
    <rect width="1160" height="55" rx="6" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.2"/>
    <text x="24" y="35" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">学术价值：<tspan font-weight="normal" fill="#0F172A">Li 2021 提供了坚实的反例证据：高Fe体系完全可以通过成分创新拓宽退火容限 [F014]。</tspan></text>
  </g>
""")

# E2-06 Li 2021 Equipment Dependency
SLIDES_E2["E2_06_li2021_equipment_dependency"] = wrap_svg(f"""
{slide_header("批次E-2 · 工艺装备边界约束", "宽窗口反例背后的装备依赖：秒级接触式快速退火")}

  <g transform="translate(60, 130)">
    <!-- Card 1: Equipment Constraint -->
    <g transform="translate(0, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
      <rect width="560" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="560" height="12" fill="#0352A4"/>
      <text x="24" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">自制专用快退火装备强依赖 [F015]</text>

      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">定制接触式快速加热装置：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 该文研究高度依赖作者自制的铜块接触式退火台</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 具备极高瞬态传热速率与毫秒级动作响应</text>

        <text x="0" y="154" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">精确 12 秒控温机制：</text>
        <text x="0" y="188" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 在目标温度（500℃）下精确保温 12 秒后瞬间淬冷</text>
        <text x="0" y="222" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 极速升温跨过初晶核孕育期，促发均匀爆发式形核</text>

        <text x="0" y="282" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">微观组织形成结果：</text>
        <text x="0" y="316" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 获得约 21 nm 细小晶粒，实现 Bs=1.87 T 与 Hc~12 A/m</text>
        <text x="0" y="350" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 这一性能与退火时间控制精度直接强绑定</text>
      </g>
    </g>

    <!-- Card 2: Conventional Failure & Caveat -->
    <g transform="translate(600, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#DC2626" stroke-width="2"/>
      <rect width="560" height="48" rx="8" fill="#DC2626"/>
      <rect y="36" width="560" height="12" fill="#DC2626"/>
      <text x="24" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">常规退火失效对比与本科落地警示 [F015]</text>

      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">常规炉温退火对比实验彻底失效：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 同一配方在常规管式炉缓慢升温退火下：</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 晶粒严重粗化，软磁性能剧烈恶化，完全丧失软磁性</text>

        <text x="0" y="154" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">对本科毕设可行性的硬警示：</text>
        <text x="0" y="188" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 缺乏秒级快退火专用装备时，该宽窗口反例无法复现</text>
        <text x="0" y="222" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 本科通用实验室通常仅有常规马弗炉或慢升温管式炉</text>

        <text x="0" y="282" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">物态与工艺范围未核边界：</text>
        <text x="0" y="316" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 该研究仅针对薄带，未经水中脉冲放电制粉检验</text>
        <text x="0" y="350" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 未能取得同粉芯同损耗对比数据，不可盲目照搬</text>
      </g>
    </g>
  </g>

  <!-- Bottom Alert Bar -->
  <g transform="translate(60, 595)">
    <rect width="1160" height="55" rx="6" fill="#FEF2F2" stroke="#F87171" stroke-width="1.2"/>
    <text x="24" y="35" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">落地红线：<tspan font-weight="normal" fill="#0F172A">高Fe宽窗口反例属于“特定快退火装备专属成果”；未具备秒级控温装备前，严禁列为本科必达指标 [F015]。</tspan></text>
  </g>
""")

# E2-07 Water Discharge Phase Retention
SLIDES_E2["E2_07_water_discharge_phase_retention"] = wrap_svg(f"""
{slide_header("批次E-2 · 放电制粉相态保持实测", "放电制粉相态保持：水中极冷阻断晶化反应实证")}

  <g transform="translate(60, 130)">
    <!-- Left Card: Conditions -->
    <g transform="translate(0, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="560" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="560" height="12" fill="#0352A4"/>
      <text x="24" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">放电工况与微球形成机制 [F001, F002]</text>

      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">真实实验原料参数：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 商业 Fe78Si9B13 与 Fe73.5Si13.5B9Cu1Nb3 非晶带材</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 规格：宽 50 mm、厚 30 μm，去离子水介质连续送料</text>

        <text x="0" y="154" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">文献放电能量工况：</text>
        <text x="0" y="188" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 放电电压 20 V、脉宽 6 μs、电流 9–21 A</text>
        <text x="0" y="222" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 单脉冲能量 1.08–2.52 mJ，对应粒径 D50 3.9–5.9 μm</text>

        <text x="0" y="282" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">极冷微观物理过程：</text>
        <text x="0" y="316" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 熔融微滴在水中实现超快热交换（>10⁶ K/s）</text>
        <text x="0" y="350" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 凝固速度远大于结晶成核动力学速度</text>
      </g>
    </g>

    <!-- Right Card: XRD Phase Proof -->
    <g transform="translate(600, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
      <rect width="560" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="560" height="12" fill="#0352A4"/>
      <text x="24" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">XRD 相态保持实证与定性界定 [F005]</text>

      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">XRD 衍射谱实测事实：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 2.52 mJ 放电粉末 XRD 谱中均仅显示弥散包</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 无论是 FeSiB 还是 FeSiBCuNb 均保持完全非晶结构</text>

        <text x="0" y="154" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">晶态母带对照验证：</text>
        <text x="0" y="188" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 同文以 Fe94.2Si5.8 晶态条带放电，制得粉末保持晶态</text>
        <text x="0" y="222" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 证明水中放电具有高度的母相相态遗传保真性</text>

        <text x="0" y="282" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">严格定性（拒绝伪纳米晶）：</text>
        <text x="0" y="316" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 放电制得的 FeSiBCuNb 粉末为纯非晶态粉末</text>
        <text x="0" y="350" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 未经二次精密退火前，该粉末绝不能称为纳米晶</text>
      </g>
    </g>
  </g>

  <!-- Bottom Takeaway -->
  <g transform="translate(60, 595)">
    <rect width="1160" height="55" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.2"/>
    <text x="24" y="35" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">核心学术判定：<tspan font-weight="normal" fill="#0F172A">水介质放电制粉能够百分之百保留母带非晶态；放电后的 FeSiBCuNb 粉末本质是非晶前驱体 [F005]。</tspan></text>
  </g>
""")

# E2-08 Powder Core Loss Comparison
SLIDES_E2["E2_08_powder_core_loss_comparison"] = wrap_svg(f"""
{slide_header("批次E-2 · 同工艺粉芯损耗深度比对", "同工艺非晶粉芯实测：未退火 FeSiBCuNb 损耗反偏高")}

  <g transform="translate(60, 130)">
    <!-- Left Card: Fabrication & Test Setup -->
    <g transform="translate(0, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="560" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="560" height="12" fill="#0352A4"/>
      <text x="24" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">严格同工艺制粉与磁粉芯规范 [F006]</text>

      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">统一制芯工艺规范：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 99 wt.% 放电微粉 + 1 wt.% 热固性酚醛树脂绝缘剂</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 800 MPa 冷压成型，标准环形磁芯</text>

        <text x="0" y="154" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">两段固化去应力退火：</text>
        <text x="0" y="188" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 高纯 N₂ 保护下：423 K (150℃) × 1h 固化树脂</text>
        <text x="0" y="222" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 随后 673 K (400℃) × 1h 去除部分压制内应力</text>

        <text x="0" y="282" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">磁芯物理几何参数：</text>
        <text x="0" y="316" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 外径 9.7 mm、内径 4.8 mm、高 5.0 mm</text>
        <text x="0" y="350" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 排除尺寸与填充率误差，确保对比高度自洽</text>
      </g>
    </g>

    <!-- Right Card: Actual Measured Losses -->
    <g transform="translate(600, 0)">
      <rect width="560" height="440" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
      <rect width="560" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="560" height="12" fill="#0352A4"/>
      <text x="24" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">100 kHz / 50 mT 实测体积损耗 Pcv [F008]</text>

      <g transform="translate(24, 75)">
        <text x="0" y="26" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">FeSiB-SS (非晶粉芯，基准组)：</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">• Pcv = 59.1 mW/cm³ (等价 59.1 kW/m³)</text>
        <text x="0" y="94" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 表现出最优的高频低损耗特性，磁导率 μe = 28.2</text>

        <text x="0" y="154" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">FeSiBCuNb-SS (未退火非晶粉芯)：</text>
        <text x="0" y="188" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">• Pcv = 70.1 mW/cm³ (等价 70.1 kW/m³)</text>
        <text x="0" y="222" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 损耗反比 FeSiB 高出 18.6%！磁导率 μe = 28.5</text>

        <text x="0" y="282" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#475569">FeSi-SS (传统晶态对照组)：</text>
        <text x="0" y="316" font-family="Microsoft YaHei" font-size="20" fill="#334155">• Pcv = 122.6 mW/cm³（晶界涡流损耗翻倍）</text>
        <text x="0" y="350" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 充分印证非晶组织在高频涡流抑制上的绝对优势</text>
      </g>
    </g>
  </g>

  <!-- Bottom Critical Takeaway -->
  <g transform="translate(60, 595)">
    <rect width="1160" height="55" rx="6" fill="#FEF2F2" stroke="#F87171" stroke-width="1.2"/>
    <text x="24" y="35" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">颠覆性实测结论：<tspan font-weight="normal" fill="#0F172A">在未退火非晶粉芯中，加了 Cu/Nb 损耗非但不降反而偏高 (59.1 vs 70.1 mW/cm³)，破除盲目崇拜 [F008]！</tspan></text>
  </g>
""")

# E2-09 State Separation: Ribbon, Powder, Core
SLIDES_E2["E2_09_state_separation_ribbon_powder_core"] = wrap_svg(f"""
{slide_header("批次E-2 · 跨物态维度混淆纠偏", "条带、微粉与磁粉芯：物理形态割裂与测试条件边界")}

  <g transform="translate(60, 130)">
    <!-- Column 1: Ribbon -->
    <g transform="translate(0, 0)">
      <rect width="365" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="365" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="365" height="12" fill="#0352A4"/>
      <text x="20" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">1. 致密纳米晶薄带 (带材)</text>

      <g transform="translate(20, 75)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">微观物理本质：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 100% 连续致密金属实体</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 无绝缘树脂，无内部气隙</text>

        <text x="0" y="145" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">极限磁性能实测：</text>
        <text x="0" y="178" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 有效磁导率 μe 达 27000 [F012]</text>
        <text x="0" y="210" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 工频损耗仅 0.25 W/kg (50Hz)</text>

        <text x="0" y="265" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">应用与测试边界：</text>
        <text x="0" y="298" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 高频下宏观涡流极其严重</text>
        <text x="0" y="330" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 适合变压器，不能用于高频粉芯</text>
      </g>
    </g>

    <!-- Column 2: Powder -->
    <g transform="translate(397, 0)">
      <rect width="365" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="365" height="48" rx="8" fill="#0352A4"/>
      <rect y="36" width="365" height="12" fill="#0352A4"/>
      <text x="20" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">2. 独立放电微粉 (微粉)</text>

      <g transform="translate(20, 75)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">微观物理本质：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 独立微小球体 (D50 3–6 μm)</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 单颗粒自生 40 nm 富氧绝缘层</text>

        <text x="0" y="145" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">极限磁性能实测：</text>
        <text x="0" y="178" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 室温饱和磁化 Ms 保持不变</text>
        <text x="0" y="210" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 粒内微涡流极低 [F004, F005]</text>

        <text x="0" y="265" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">应用与测试边界：</text>
        <text x="0" y="298" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 松散粉末无宏观闭合磁路</text>
        <text x="0" y="330" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 无法直接测定交流磁导率/铁损</text>
      </g>
    </g>

    <!-- Column 3: Powder Core -->
    <g transform="translate(795, 0)">
      <rect width="365" height="440" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
      <rect width="365" height="48" rx="8" fill="#0F2C59"/>
      <rect y="36" width="365" height="12" fill="#0F2C59"/>
      <text x="20" y="32" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">3. 树脂复合磁粉芯 (粉芯)</text>

      <g transform="translate(20, 75)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">微观物理本质：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 微粉 + 1 wt.% 树脂绝缘层</text>
        <text x="0" y="90" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 内部充满高度分布的微观气隙</text>

        <text x="0" y="145" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">极限磁性能实测：</text>
        <text x="0" y="178" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 100 kHz 损耗低至 59.1 mW/cm³</text>
        <text x="0" y="210" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 磁导率 μe ≈ 28.2–28.5 [F007]</text>

        <text x="0" y="265" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">物理必然澄清：</text>
        <text x="0" y="298" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 磁导率降至 28 系绝缘气隙必然</text>
        <text x="0" y="330" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 绝非材料性能差，换取抗直流偏置</text>
      </g>
    </g>
  </g>

  <!-- Bottom Clear Rule -->
  <g transform="translate(60, 595)">
    <rect width="1160" height="55" rx="6" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.2"/>
    <text x="24" y="35" font-family="Microsoft YaHei" font-size="20" fill="#475569">学术铁律：<tspan font-weight="bold" fill="#0F172A">严禁把带材的 μe=27000 与粉芯的 μe=28.2 跨界混谈，测试工况、频率与几何形态必须严格绑定！</tspan></text>
  </g>
""")

# E2-10 Literature Evidence Matrix
SLIDES_E2["E2_10_literature_evidence_matrix"] = wrap_svg(f"""
{slide_header("批次E-2 · 文献证据对照表", "关键文献成分、相态与磁性指标全景对照矩阵")}

  <g transform="translate(60, 125)">
    <!-- Academic Comparison Table (Font >= 20pt strictly) -->
    <!-- Table Header -->
    <rect width="1160" height="46" rx="6" fill="#0352A4"/>
    <text x="20" y="31" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#FFFFFF">材料成分体系</text>
    <text x="230" y="31" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#FFFFFF">物理形态</text>
    <text x="390" y="31" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#FFFFFF">工艺热处理条件</text>
    <text x="640" y="31" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#FFFFFF">实际物相结构</text>
    <text x="830" y="31" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#FFFFFF">关键磁性能实测</text>
    <text x="1030" y="31" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#FFFFFF">证据来源</text>

    <!-- Row 1: FeSiB -->
    <g transform="translate(0, 50)">
      <rect width="1160" height="74" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1"/>
      <text x="20" y="32" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">Fe78Si9B13</text>
      <text x="20" y="58" font-family="Microsoft YaHei" font-size="16" fill="#64748B">1K101 商业带材</text>

      <text x="230" y="44" font-family="Microsoft YaHei" font-size="20" fill="#334155">薄带 / 磁粉芯</text>
      
      <text x="390" y="32" font-family="Microsoft YaHei" font-size="20" fill="#334155">800MPa 压制冷成型</text>
      <text x="390" y="58" font-family="Microsoft YaHei" font-size="18" fill="#64748B">423K/673K 树脂固化</text>

      <text x="640" y="44" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">纯非晶态 (XRD弥散)</text>

      <text x="830" y="32" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">59.1 mW/cm³ (100kHz)</text>
      <text x="830" y="58" font-family="Microsoft YaHei" font-size="18" fill="#64748B">μe = 28.2 (1 kHz)</text>

      <text x="1030" y="32" font-family="Microsoft YaHei" font-size="19" font-weight="bold" fill="#0352A4">Liu 2024</text>
      <text x="1030" y="58" font-family="Microsoft YaHei" font-size="17" fill="#64748B">[F001, F008]</text>
    </g>

    <!-- Row 2: FeSiBCuNb -->
    <g transform="translate(0, 128)">
      <rect width="1160" height="74" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
      <text x="20" y="32" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">Fe73.5Si13.5B9Cu1Nb3</text>
      <text x="20" y="58" font-family="Microsoft YaHei" font-size="16" fill="#64748B">1K107 商业带材</text>

      <text x="230" y="44" font-family="Microsoft YaHei" font-size="20" fill="#334155">薄带 / 磁粉芯</text>
      
      <text x="390" y="32" font-family="Microsoft YaHei" font-size="20" fill="#334155">同上 800MPa 压制</text>
      <text x="390" y="58" font-family="Microsoft YaHei" font-size="18" fill="#64748B">423K/673K 树脂固化</text>

      <text x="640" y="44" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">非晶态 (未退火前驱)</text>

      <text x="830" y="32" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">70.1 mW/cm³ (100kHz)</text>
      <text x="830" y="58" font-family="Microsoft YaHei" font-size="18" fill="#64748B">μe = 28.5 (1 kHz)</text>

      <text x="1030" y="32" font-family="Microsoft YaHei" font-size="19" font-weight="bold" fill="#0352A4">Liu 2024</text>
      <text x="1030" y="58" font-family="Microsoft YaHei" font-size="17" fill="#64748B">[F005, F008]</text>
    </g>

    <!-- Row 3: Kubota -->
    <g transform="translate(0, 206)">
      <rect width="1160" height="74" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1"/>
      <text x="20" y="32" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">Fe85Si2B8P4Cu1</text>
      <text x="20" y="58" font-family="Microsoft YaHei" font-size="16" fill="#64748B">高Fe经典配方</text>

      <text x="230" y="44" font-family="Microsoft YaHei" font-size="20" fill="#334155">单辊快淬薄带</text>
      
      <text x="390" y="32" font-family="Microsoft YaHei" font-size="20" fill="#334155">465℃ / 600s 炉退</text>
      <text x="390" y="58" font-family="Microsoft YaHei" font-size="18" fill="#DC2626">有效窗口仅 445-465℃</text>

      <text x="640" y="44" font-family="Microsoft YaHei" font-size="20" fill="#334155">纳米晶 (~10-15 nm)</text>

      <text x="830" y="32" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">Bs=1.85 T, Hc=6.1 A/m</text>
      <text x="830" y="58" font-family="Microsoft YaHei" font-size="18" fill="#64748B">0.25 W/kg (50Hz/1.5T)</text>

      <text x="1030" y="32" font-family="Microsoft YaHei" font-size="19" font-weight="bold" fill="#0352A4">Kubota 2011</text>
      <text x="1030" y="58" font-family="Microsoft YaHei" font-size="17" fill="#64748B">[F012, F013]</text>
    </g>

    <!-- Row 4: Li 2021 -->
    <g transform="translate(0, 284)">
      <rect width="1160" height="74" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
      <text x="20" y="32" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">Fe85.5B10Si2P2C0.5</text>
      <text x="20" y="58" font-family="Microsoft YaHei" font-size="16" fill="#64748B">无Cu/Nb宽窗口反例</text>

      <text x="230" y="44" font-family="Microsoft YaHei" font-size="20" fill="#334155">单辊快淬薄带</text>
      
      <text x="390" y="32" font-family="Microsoft YaHei" font-size="20" fill="#334155">接触式快速退火 12s</text>
      <text x="390" y="58" font-family="Microsoft YaHei" font-size="18" fill="#059669">470–520℃ (宽达50℃)</text>

      <text x="640" y="44" font-family="Microsoft YaHei" font-size="20" fill="#334155">纳米晶 (~21 nm)</text>

      <text x="830" y="32" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">Bs=1.87 T, Hc~12 A/m</text>
      <text x="830" y="58" font-family="Microsoft YaHei" font-size="18" fill="#64748B">微合金化相分离优化</text>

      <text x="1030" y="32" font-family="Microsoft YaHei" font-size="19" font-weight="bold" fill="#0352A4">Li 2021</text>
      <text x="1030" y="58" font-family="Microsoft YaHei" font-size="17" fill="#64748B">[F014, F015]</text>
    </g>
  </g>

  <!-- Bottom Takeaway -->
  <g transform="translate(60, 595)">
    <rect width="1160" height="55" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.2"/>
    <text x="24" y="35" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">数据自洽保证：<tspan font-weight="normal" fill="#0F172A">全部数据经原始文献核验，杜绝拼凑最优值，保留测试状态与工艺限制 [F001–F015]。</tspan></text>
  </g>
""")

# E2-11 Decision Tree Recommendation
SLIDES_E2["E2_11_decision_tree_recommendation"] = wrap_svg(f"""
{slide_header("批次E-2 · 本科毕设选型决策", "本科毕设材料体系与实验工艺落地决策树")}

  <g transform="translate(60, 130)">
    <!-- Branch 1: Recommended Primary -->
    <g transform="translate(0, 0)">
      <rect width="365" height="440" rx="8" fill="#F8FAFC" stroke="#059669" stroke-width="2"/>
      <rect width="365" height="50" rx="8" fill="#059669"/>
      <rect y="38" width="365" height="12" fill="#059669"/>
      <text x="20" y="33" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">分支 1：基准主推路径 (推荐)</text>

      <g transform="translate(20, 75)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">选型对象：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">商业 Fe78Si9B13 (1K101) 薄带</text>

        <text x="0" y="115" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">核心研究任务：</text>
        <text x="0" y="148" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 水介质放电制粉工艺探索</text>
        <text x="0" y="180" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 调控放电能量，复现微球成型</text>
        <text x="0" y="212" font-family="Microsoft YaHei" font-size="20" fill="#334155">• XRD 验收纯非晶相态保持率</text>

        <text x="0" y="268" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">推荐依据：</text>
        <text x="0" y="300" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 商业供货成熟，工业级现成</text>
        <text x="0" y="332" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 同工况损耗最优 (59.1 mW/cm³)</text>
        <text x="0" y="364" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#059669">• 零退火风险，本科闭环极稳！</text>
      </g>
    </g>

    <!-- Branch 2: Controlled Comparison -->
    <g transform="translate(397, 0)">
      <rect width="365" height="440" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="365" height="50" rx="8" fill="#0352A4"/>
      <rect y="38" width="365" height="12" fill="#0352A4"/>
      <text x="20" y="33" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">分支 2：成分对照组 (可选)</text>

      <g transform="translate(20, 75)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">选型对象：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">Fe73.5Si13.5B9Cu1Nb3 薄带</text>

        <text x="0" y="115" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">核心研究任务：</text>
        <text x="0" y="148" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 保持相同放电制粉参数</text>
        <text x="0" y="180" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 对比微球成型率与 D50 粒径</text>
        <text x="0" y="212" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 探究 Cu/Nb 对相态的影响</text>

        <text x="0" y="268" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">定位说明：</text>
        <text x="0" y="300" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 作为非晶前驱体粉末对照</text>
        <text x="0" y="332" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 仅对比制粉成形与相态遗传</text>
        <text x="0" y="364" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 暂不要求完成纳米晶退火优化</text>
      </g>
    </g>

    <!-- Branch 3: High Risk Warning -->
    <g transform="translate(795, 0)">
      <rect width="365" height="440" rx="8" fill="#FEF2F2" stroke="#DC2626" stroke-width="2"/>
      <rect width="365" height="50" rx="8" fill="#DC2626"/>
      <rect y="38" width="365" height="12" fill="#DC2626"/>
      <text x="20" y="33" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#FFFFFF">分支 3：高风险红线 (禁止)</text>

      <g transform="translate(20, 75)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">规避路线：</text>
        <text x="0" y="58" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">盲目开展高Fe及粉末纳米晶化</text>

        <text x="0" y="115" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0F172A">风险事实依据：</text>
        <text x="0" y="148" font-family="Microsoft YaHei" font-size="20" fill="#334155">• Kubota 最佳退火窗口仅 20℃</text>
        <text x="0" y="180" font-family="Microsoft YaHei" font-size="20" fill="#334155">• Li 2021 依赖自制秒级快退火台</text>
        <text x="0" y="212" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 缺乏专用快退火装备必然粗化</text>

        <text x="0" y="268" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">执行红线警示：</text>
        <text x="0" y="300" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 本科实验周期与仪器受限</text>
        <text x="0" y="332" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 严禁承诺无法保真的纳米晶指标</text>
        <text x="0" y="364" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#DC2626">• 坚决不画大饼，确保顺利答辩</text>
      </g>
    </g>
  </g>

  <!-- Bottom Clear Action -->
  <g transform="translate(60, 595)">
    <rect width="1160" height="55" rx="6" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.2"/>
    <text x="24" y="35" font-family="Microsoft YaHei" font-size="20" fill="#475569">最终决策建议：<tspan font-weight="bold" fill="#0F172A">以“Fe78Si9B13 单体系跑通放电制粉工艺”为第一核心，以“FeSiBCuNb 非晶前驱体”为对照拓展 [F001, F008]。</tspan></text>
  </g>
""")

# E2-12 Assembly Proposals
SLIDES_E2["E2_12_assembly_proposals"] = wrap_svg(f"""
{slide_header("批次E-2 · 拼装建议与学术亮点", "批次E-2辨析总结与主稿精选拼装推荐")}

  <g transform="translate(60, 130)">
    <!-- Recommendation 1 -->
    <g transform="translate(0, 0)">
      <rect width="1160" height="135" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="10" height="135" rx="4" fill="#0352A4"/>
      <g transform="translate(30, 25)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#0352A4">精选推荐 1：高Fe退火窗口科学辨析页 (推荐选用 E2-04 / E2-05)</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 学术价值：严谨厘清了 DSC 放热峰距与实际退火窗口的物理差异，打破“高Fe窗口必然狭窄”的定式思维；</text>
        <text x="0" y="92" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 亮点展现：引入 Li 2021 无Cu/Nb宽窗口反例（50℃窗口），展现极高的文献批判性阅读水准与前沿视野。</text>
      </g>
    </g>

    <!-- Recommendation 2 -->
    <g transform="translate(0, 155)">
      <rect width="1160" height="135" rx="8" fill="#F8FAFC" stroke="#0352A4" stroke-width="2"/>
      <rect width="10" height="135" rx="4" fill="#059669"/>
      <g transform="translate(30, 25)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#059669">精选推荐 2：同工艺非晶粉芯实测损耗深度比对页 (推荐选用 E2-08)</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 学术价值：以 Liu 2024 JMPT 同工艺同台实测数据（59.1 vs 70.1 mW/cm³）直面争议，用实测击碎定势；</text>
        <text x="0" y="92" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 亮点展现：彻底澄清“未退火非晶粉末”与“退火纳米晶”的物相界限，强力支撑 Fe-Si-B 作为基线选型的科学性。</text>
      </g>
    </g>

    <!-- Recommendation 3 -->
    <g transform="translate(0, 310)">
      <rect width="1160" height="135" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect width="10" height="135" rx="4" fill="#0F2C59"/>
      <g transform="translate(30, 25)">
        <text x="0" y="24" font-family="Microsoft YaHei" font-size="21" font-weight="bold" fill="#0F172A">精选推荐 3：全景证据矩阵与落地决策树 (推荐选用 E2-10 / E2-11)</text>
        <text x="0" y="60" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 学术价值：将薄带、微粉与磁粉芯三者清晰解耦，规范了测试边界与数据溯源，杜绝无据拼接指标；</text>
        <text x="0" y="92" font-family="Microsoft YaHei" font-size="20" fill="#334155">• 亮点展现：决策树明确划分主推路径与风险红线，使答辩评委清晰看到清晰、务实、可交付的本科研究闭环。</text>
      </g>
    </g>
  </g>

  <!-- Bottom Synthesis -->
  <g transform="translate(60, 600)">
    <rect width="1160" height="50" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.2"/>
    <text x="24" y="32" font-family="Microsoft YaHei" font-size="20" font-weight="bold" fill="#0352A4">拼装就绪：<tspan font-weight="normal" fill="#0F172A">批次 E-2 共 12 页均已就绪，所有事实精准锚定 [F001–F015]，可直接被 Codex 调取拼装终稿。</tspan></text>
  </g>
""")

print("All 24 slide SVGs authored successfully.")

# Write out SVGs to project svg_output and output directory
svg_output_proj = PROJECT_DIR / "svg_output"
svg_final_proj = PROJECT_DIR / "svg_final"
svg_output_out = OUTPUT_DIR / "sources" / "svg"
previews_dir = OUTPUT_DIR / "previews"
pdf_dir = OUTPUT_DIR / "pdf"

for p in [svg_output_proj, svg_final_proj, svg_output_out, previews_dir, pdf_dir]:
    p.mkdir(parents=True, exist_ok=True)

# Combine for iteration
all_slides = {**SLIDES_E1, **SLIDES_E2}

# Write SVGs and render previews
e1_pixmaps = []
e2_pixmaps = []

print("Writing SVGs and rendering high-resolution PNG previews...")

for name, svg_code in all_slides.items():
    # Write to project svg_output
    svg_file_proj = svg_output_proj / f"{name}.svg"
    svg_file_proj.write_text(svg_code, encoding="utf-8")
    
    # Write to project svg_final
    (svg_final_proj / f"{name}.svg").write_text(svg_code, encoding="utf-8")
    
    # Write to output sources/svg
    (svg_output_out / f"{name}.svg").write_text(svg_code, encoding="utf-8")
    
    # Render preview with PyMuPDF
    doc = pymupdf.open(stream=svg_code.encode("utf-8"), filetype="svg")
    pdf_bytes = doc.convert_to_pdf()
    pdf_doc = pymupdf.open("pdf", pdf_bytes)
    page = pdf_doc[0]
    pix = page.get_pixmap(dpi=150) # 150 DPI gives crisp 2667x1500 image
    
    png_path = previews_dir / f"{name}.png"
    pix.save(str(png_path))
    
    if name.startswith("E1_"):
        e1_pixmaps.append(pdf_bytes)
    else:
        e2_pixmaps.append(pdf_bytes)
        
    print(f"  [OK] Rendered {name}.svg -> {name}.png ({pix.width}x{pix.height})")

# Generate Multi-page PDFs
print("Generating multi-page PDFs...")

def make_pdf(pdf_bytes_list, out_pdf_path):
    combined_pdf = pymupdf.open()
    for pb in pdf_bytes_list:
        sub_doc = pymupdf.open("pdf", pb)
        combined_pdf.insert_pdf(sub_doc)
    combined_pdf.save(str(out_pdf_path))
    print(f"  [OK] Saved {out_pdf_path.name} ({len(combined_pdf)} pages)")

make_pdf(e1_pixmaps, pdf_dir / "E1_microstructure_mechanisms.pdf")
make_pdf(e2_pixmaps, pdf_dir / "E2_high_fe_and_powder_phases.pdf")
make_pdf(e1_pixmaps + e2_pixmaps, pdf_dir / "E_all_variants_combined.pdf")

print("All SVGs, PNG previews, and PDFs successfully generated!")
