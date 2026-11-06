# -*- coding: utf-8 -*-
"""
Full Generator for Batch F Candidate Decks (24 Slides):
- Deck F1 (Slides 01-12): 同工艺制粉能量与粉末组织演化证据候选集
- Deck F2 (Slides 13-24): 同工艺非晶粉芯高频损耗与体系边界核验候选集
Strict PPT Master reference-research-blue compliant:
- Fonts: Microsoft YaHei / Arial
- Title: 30-32 pt
- Body / Table text: >= 20 pt (20-22 px)
- Key labels: >= 18 pt (18-20 px)
- BUAA logo in top-right of every slide
- Accurate data from Liu2024 (JMPT/JMST), Kubota2011, Li2021, Yoshizawa1990
"""

import os
import sys

def build_svg_deck():
    slides = []

    # ==========================================
    # DECK F1: 制粉参数与组织演变证据 (Slides 1-12)
    # ==========================================

    # --- Slide F1-01: Cover ---
    s1 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .main-title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 34px; font-weight: bold; fill: #0F4C81; }
      .sub-title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 22px; font-weight: normal; fill: #334155; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 16px; font-weight: bold; fill: #0284C7; letter-spacing: 1px; }
      .card-title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 22px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #334155; }
      .label-strong { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #0369A1; }
      .meta { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 16px; fill: #64748B; }
    </style>
    <linearGradient id="blueBar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0F4C81" />
      <stop offset="100%" stop-color="#0284C7" />
    </linearGradient>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="6" fill="url(#blueBar)" />

  <!-- Top-Right BUAA Logo -->
  <image href="../images/buaa_logo.png" x="1050" y="26" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Cover Content -->
  <g transform="translate(80, 110)">
    <text x="0" y="30" class="tag">【批次F 独立候选稿 1】同工艺制粉证据与核验数据图表</text>
    <text x="0" y="85" class="main-title">铁基非晶条带同工艺放电制粉：能量与组织演变证据集</text>
    <text x="0" y="130" class="sub-title">面向本科毕设选型的直接实验参数、粒径标度律与全非晶微观保留分析</text>

    <!-- Key Takeaway Card -->
    <rect x="0" y="170" width="1120" height="230" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect x="0" y="170" width="8" height="230" rx="4" fill="#0F4C81" />
    
    <text x="35" y="215" class="card-title">核心执行基线与核验原则（结论先行）</text>
    
    <text x="35" y="260" class="body-bold">1. 直接制粉证据确立：</text>
    <text x="250" y="260" class="body">商业 Fe78Si9B13 与 Fe73.5Si13.5B9Cu1Nb3 薄带水介质放电，成功制备高球形微粉。</text>
    
    <text x="35" y="305" class="body-bold">2. 能量-粒度确定性关联：</text>
    <text x="270" y="305" class="body">单脉冲 1.08–2.52 mJ 调控 D50 (3.9–5.9 μm)，拟合律 Dmax = 1297.14 · E^0.72 (R=0.997)。</text>
    
    <text x="35" y="350" class="body-bold">3. 严禁虚构与重复算据：</text>
    <text x="270" y="350" class="body">同组 D50/D99/球形度不拆为独立证据；2.52 mJ 放电 FeSiBCuNb 确证为非晶态前驱体。</text>

    <!-- 3 Bottom Metric Tiles -->
    <g transform="translate(0, 425)">
      <rect x="0" y="0" width="355" height="95" rx="8" fill="#F1F5F9" stroke="#E2E8F0" stroke-width="1" />
      <text x="25" y="38" class="label-strong">原料规格与介质体系</text>
      <text x="25" y="72" class="body">50 mm × 30 μm 条带 ｜ 去离子水</text>

      <rect x="382" y="0" width="355" height="95" rx="8" fill="#F1F5F9" stroke="#E2E8F0" stroke-width="1" />
      <text x="407" y="38" class="label-strong">粉末相态与球形度</text>
      <text x="407" y="72" class="body">XRD 弥散馒头峰 ｜ 球形度 &gt; 99.3%</text>

      <rect x="765" y="0" width="355" height="95" rx="8" fill="#F1F5F9" stroke="#E2E8F0" stroke-width="1" />
      <text x="790" y="38" class="label-strong">原位绝缘纳米层</text>
      <text x="790" y="72" class="body">约 40 nm 富氧层 ｜ 电阻率 &gt; 2100 Ω·cm</text>
    </g>
  </g>

  <!-- Footer -->
  <line x1="80" y1="670" x2="1200" y2="670" stroke="#E2E8F0" stroke-width="1" />
  <text x="80" y="696" class="meta">北京航空航天大学 ｜ 本科毕设材料选型独立候选池批次F ｜ 事实核验依据 [F001–F005]</text>
  <text x="1200" y="696" class="meta" text-anchor="end">Slide 01 / 12 (Draft F1)</text>
</svg>'''
    slides.append(("01_f1_01_cover.svg", s1))

    # --- Slide F1-02: 装置原理与几何进料 ---
    s2 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .card-hdr { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }
      .label-alert { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #DC2626; }
      .label-blue { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #0369A1; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">制粉装置与进料几何 ｜ DIRECT APPARATUS SETUP</text>
  <text x="60" y="78" class="title">条带正极水介质放电制粉装置原理与回路参数 (Liu2024 S1)</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Left Card: Apparatus Configuration -->
  <g transform="translate(60, 110)">
    <rect width="560" height="540" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="560" height="48" rx="8" fill="#E2E8F0" />
    <text x="24" y="32" class="card-hdr">放电制粉硬件架构与送料机制 [F001, F002]</text>
    
    <g transform="translate(24, 75)">
      <text x="0" y="20" class="label-blue">● 阳极电极（正极）：</text>
      <text x="20" y="55" class="body">商业快淬非晶薄带（宽 50 mm、厚 30 μm）</text>
      <text x="20" y="85" class="body">材料：Fe78Si9B13、Fe73.5Si13.5B9Cu1Nb3（at.%）</text>
      
      <text x="0" y="135" class="label-blue">● 阴极电极（负极）：</text>
      <text x="20" y="170" class="body">旋转石墨圆柱（Graphite Cylinder），转速稳定</text>
      <text x="20" y="200" class="body">提供连续动态放电接触点，避免单点过度电蚀</text>

      <text x="0" y="250" class="label-blue">● 放电介质与电源：</text>
      <text x="20" y="285" class="body">介质：高阻去离子水（热分解温度约 2000 K）</text>
      <text x="20" y="315" class="body">额定功率：300 W，脉冲持续时间固定 6 μs</text>
      <text x="20" y="345" class="body">放电间隙电压：文献实测稳定维持在 20 V</text>
      
      <text x="0" y="395" class="label-blue">● 进料方式：</text>
      <text x="20" y="430" class="body">卷盘驱动条带连续向旋转负极送料，动态产粉</text>
    </g>
  </g>

  <!-- Right Card: Parameters & Undergraduate Boundary -->
  <g transform="translate(655, 110)">
    <rect width="565" height="540" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="565" height="48" rx="8" fill="#FEE2E2" />
    <text x="24" y="32" class="label-alert">参数定义与本科毕设严正边界核验</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="label-alert">1. 严禁混淆放电电压与电源峰值电压：</text>
      <text x="20" y="55" class="body">文献中 20 V 是间隙击穿放电维持电压；</text>
      <text x="20" y="85" class="body">用户实验台确认的 70 V 是电源开路峰值电压，</text>
      <text x="20" y="115" class="body">两者物理概念完全不同，严禁直接等同套用！</text>

      <text x="0" y="170" class="label-blue">2. 放电单脉冲能量的科学定义：</text>
      <text x="20" y="205" class="body">文献中 1.08–2.52 mJ 单脉冲能量源自电压与</text>
      <text x="20" y="235" class="body">电流实测瞬态波形的时间积分：E = ∫ u(t) · i(t) dt，</text>
      <text x="20" y="265" class="body">不是简单按额定功率或直流电压静态相乘。</text>

      <text x="0" y="320" class="label-blue">3. 本科毕设装置落地建议：</text>
      <text x="20" y="355" class="body">建立示波器电流探头与差分电压检测回路；</text>
      <text x="20" y="385" class="body">初期先以低电流、短脉冲作为起步工况；</text>
      <text x="20" y="415" class="body">去离子水需定期更换循环，防止电导率过高。</text>
    </g>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">核验出处：Liu et al., JMPT 333 (2024) 118610, PDF pp2-3, Fig 1 ｜ 严禁擅改文献硬件条件</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 02 / 12 (Draft F1)</text>
</svg>'''
    slides.append(("02_f1_02_apparatus_setup.svg", s2))

    # --- Slide F1-03: 能量-粒度参数对照表 ---
    s3 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .th { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #FFFFFF; text-anchor: middle; }
      .td { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; fill: #1E293B; text-anchor: middle; }
      .td-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F4C81; text-anchor: middle; }
      .td-alert { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #DC2626; text-anchor: middle; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
      .takeaway { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; fill: #0F172A; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">放电工况与粒度量化 ｜ ENERGY VS PARTICLE SIZE</text>
  <text x="60" y="78" class="title">Liu2024 放电单脉冲能量 (1.08–2.52 mJ) 与粒径分布参数表</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Data Table Container -->
  <g transform="translate(60, 110)">
    <rect width="1160" height="380" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" />
    
    <!-- Table Header (y=0 to 60) -->
    <rect width="1160" height="60" rx="8" fill="#0F4C81" />
    <text x="90" y="38" class="th">样品序号</text>
    <text x="240" y="38" class="th">放电能量 E</text>
    <text x="390" y="38" class="th">间隙电压 / 电流</text>
    <text x="560" y="38" class="th">脉冲时间</text>
    <text x="730" y="38" class="th">中位径 D50</text>
    <text x="910" y="38" class="th">名义最大径 D99</text>
    <text x="1070" y="38" class="th">颗粒球形度</text>

    <!-- Row 1 (y=60) -->
    <rect x="0" y="60" width="1160" height="75" fill="#F8FAFC" stroke="#E2E8F0" />
    <text x="90" y="105" class="td-bold">Sample 1</text>
    <text x="240" y="105" class="td-bold">1.08 mJ</text>
    <text x="390" y="105" class="td">20 V ｜ 9 A</text>
    <text x="560" y="105" class="td">6 μs</text>
    <text x="730" y="105" class="td-alert">3.9 μm</text>
    <text x="910" y="105" class="td">12.5 μm</text>
    <text x="1070" y="105" class="td">99.3 ± 0.27 %</text>

    <!-- Row 2 (y=135) -->
    <rect x="0" y="135" width="1160" height="75" fill="#FFFFFF" stroke="#E2E8F0" />
    <text x="90" y="180" class="td-bold">Sample 2</text>
    <text x="240" y="180" class="td-bold">1.56 mJ</text>
    <text x="390" y="180" class="td">20 V ｜ 13 A</text>
    <text x="560" y="180" class="td">6 μs</text>
    <text x="730" y="180" class="td-bold">4.5 μm</text>
    <text x="910" y="180" class="td">14.3 μm</text>
    <text x="1070" y="180" class="td">99.5 ± 0.24 %</text>

    <!-- Row 3 (y=210) -->
    <rect x="0" y="210" width="1160" height="75" fill="#F8FAFC" stroke="#E2E8F0" />
    <text x="90" y="255" class="td-bold">Sample 3</text>
    <text x="240" y="255" class="td-bold">1.98 mJ</text>
    <text x="390" y="255" class="td">20 V ｜ 16.5 A</text>
    <text x="560" y="255" class="td">6 μs</text>
    <text x="730" y="255" class="td-bold">5.0 μm</text>
    <text x="910" y="255" class="td">15.8 μm</text>
    <text x="1070" y="255" class="td">99.4 ± 0.27 %</text>

    <!-- Row 4 (y=285) -->
    <rect x="0" y="285" width="1160" height="75" fill="#FFFFFF" stroke="#E2E8F0" />
    <text x="90" y="330" class="td-bold">Sample 4</text>
    <text x="240" y="330" class="td-bold">2.52 mJ</text>
    <text x="390" y="330" class="td">20 V ｜ 21 A</text>
    <text x="560" y="330" class="td">6 μs</text>
    <text x="730" y="330" class="td-bold">5.9 μm</text>
    <text x="910" y="330" class="td">17.7 μm</text>
    <text x="1070" y="330" class="td">99.7 ± 0.19 %</text>
  </g>

  <!-- Key Bottom Takeaway Card -->
  <g transform="translate(60, 510)">
    <rect width="1160" height="140" rx="8" fill="#F1F5F9" stroke="#94A3B8" stroke-width="1" />
    <text x="25" y="38" font-family="'Microsoft YaHei', Arial" font-size="20px" font-weight="bold" fill="#0F4C81">事实核验与红线界定 [F002, F003]：</text>
    <text x="25" y="75" class="takeaway">1. 严禁同数据重复计算独立证据：D50、D99 与球形度属于同一次放电粒度筛查，严禁拆分成三项独立成功佐证。</text>
    <text x="25" y="110" class="takeaway">2. D99 定义：D99 为累计体积分数 99% 的名义最大粒径（Nominal Max Size），不是物理绝对上限颗粒。</text>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">数据核验：Liu et al., JMPT 333 (2024) 118610, Table 1 (PDF p3) 与 Fig 2b (PDF p4) ｜ 原文完全一致</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 03 / 12 (Draft F1)</text>
</svg>'''
    slides.append(("03_f1_03_energy_size_table.svg", s3))

    # --- Slide F1-04: 能量-粒径拟合标度律大图 ---
    s4 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .card-hdr { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }
      .chart-label { font-family: Arial, sans-serif; font-size: 18px; font-weight: bold; fill: #475569; }
      .chart-val { font-family: Arial, sans-serif; font-size: 18px; font-weight: bold; fill: #0F4C81; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">粒度标度律与能量拟合 ｜ SCALING LAW</text>
  <text x="60" y="78" class="title">放电能量调控粒度标度律图表：Dmax = 1297.14 · E^0.72</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Left: Vector Chart Graphic (w=680) -->
  <g transform="translate(60, 110)">
    <rect width="680" height="540" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <text x="30" y="40" class="card-hdr">单脉冲能量 E 与最大粒径 Dmax 拟合曲线大图</text>
    
    <!-- Plot Area: x=80..630, y=90..450 -->
    <g transform="translate(40, 40)">
      <!-- Axes -->
      <line x1="60" y1="420" x2="580" y2="420" stroke="#64748B" stroke-width="2" />
      <line x1="60" y1="420" x2="60" y2="60" stroke="#64748B" stroke-width="2" />
      <text x="320" y="460" class="chart-label" text-anchor="middle">单脉冲能量 Pulse Energy E (mJ)</text>
      <text x="30" y="50" class="chart-label" text-anchor="middle">粒径 (μm)</text>

      <!-- Grid lines -->
      <line x1="60" y1="330" x2="580" y2="330" stroke="#E2E8F0" stroke-width="1" stroke-dasharray="4,4" />
      <text x="50" y="335" class="chart-label" text-anchor="end">5.0</text>
      <line x1="60" y1="240" x2="580" y2="240" stroke="#E2E8F0" stroke-width="1" stroke-dasharray="4,4" />
      <text x="50" y="245" class="chart-label" text-anchor="end">10.0</text>
      <line x1="60" y1="150" x2="580" y2="150" stroke="#E2E8F0" stroke-width="1" stroke-dasharray="4,4" />
      <text x="50" y="155" class="chart-label" text-anchor="end">15.0</text>
      <line x1="60" y1="60" x2="580" y2="60" stroke="#E2E8F0" stroke-width="1" stroke-dasharray="4,4" />
      <text x="50" y="65" class="chart-label" text-anchor="end">20.0</text>

      <!-- X-axis ticks: 1.0 mJ -> x=130; 1.5 mJ -> x=270; 2.0 mJ -> x=410; 2.5 mJ -> x=550 -->
      <text x="130" y="445" class="chart-label" text-anchor="middle">1.08</text>
      <text x="270" y="445" class="chart-label" text-anchor="middle">1.56</text>
      <text x="410" y="445" class="chart-label" text-anchor="middle">1.98</text>
      <text x="550" y="445" class="chart-label" text-anchor="middle">2.52</text>

      <!-- D99 Fit Curve (Power-Law) -->
      <path d="M 130 195 Q 340 145 550 101" fill="none" stroke="#DC2626" stroke-width="3" />
      <circle cx="130" cy="195" r="7" fill="#DC2626" />
      <text x="130" y="180" class="chart-val" fill="#DC2626" text-anchor="middle">12.5 μm</text>
      <circle cx="270" cy="162" r="7" fill="#DC2626" />
      <text x="270" y="147" class="chart-val" fill="#DC2626" text-anchor="middle">14.3 μm</text>
      <circle cx="410" cy="135" r="7" fill="#DC2626" />
      <text x="410" y="120" class="chart-val" fill="#DC2626" text-anchor="middle">15.8 μm</text>
      <circle cx="550" cy="101" r="7" fill="#DC2626" />
      <text x="550" y="86" class="chart-val" fill="#DC2626" text-anchor="middle">17.7 μm</text>

      <!-- D50 Curve -->
      <path d="M 130 350 L 270 339 L 410 330 L 550 314" fill="none" stroke="#0F4C81" stroke-width="3" stroke-dasharray="6,4" />
      <circle cx="130" cy="350" r="7" fill="#0F4C81" />
      <text x="130" y="380" class="chart-val" text-anchor="middle">3.9 μm</text>
      <circle cx="270" cy="339" r="7" fill="#0F4C81" />
      <text x="270" y="370" class="chart-val" text-anchor="middle">4.5 μm</text>
      <circle cx="410" cy="330" r="7" fill="#0F4C81" />
      <text x="410" y="360" class="chart-val" text-anchor="middle">5.0 μm</text>
      <circle cx="550" cy="314" r="7" fill="#0F4C81" />
      <text x="550" y="345" class="chart-val" text-anchor="middle">5.9 μm</text>

      <!-- Legend -->
      <rect x="260" y="10" width="310" height="36" rx="4" fill="#FFFFFF" stroke="#CBD5E1" />
      <line x1="275" y1="28" x2="305" y2="28" stroke="#DC2626" stroke-width="3" />
      <circle cx="290" cy="28" r="4" fill="#DC2626" />
      <text x="315" y="34" class="chart-label">D99 拟合曲线</text>
      <line x1="420" y1="28" x2="450" y2="28" stroke="#0F4C81" stroke-width="3" stroke-dasharray="4,2" />
      <circle cx="435" cy="28" r="4" fill="#0F4C81" />
      <text x="460" y="34" class="chart-label">D50 实测中位径</text>
    </g>
  </g>

  <!-- Right: Interpretation & Mechanism (w=470) -->
  <g transform="translate(760, 110)">
    <rect width="460" height="540" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="460" height="48" rx="8" fill="#E2E8F0" />
    <text x="24" y="32" class="card-hdr">标度律机理与本科调控指导</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" font-family="'Microsoft YaHei', Arial" font-size="20px" font-weight="bold" fill="#0F4C81">1. 幂律拟合公式：</text>
      <rect x="10" y="35" width="410" height="50" rx="6" fill="#F1F5F9" stroke="#0284C7" stroke-width="1" />
      <text x="215" y="68" font-family="Arial" font-size="20px" font-weight="bold" fill="#0F4C81" text-anchor="middle">Dmax = 1297.14 · E^0.72  (R = 0.997)</text>

      <text x="0" y="125" class="body-bold">2. 单脉冲能量对熔滴尺度的调控：</text>
      <text x="20" y="160" class="body">较低输入能量限制放电通道等离子体爆轰体积，</text>
      <text x="20" y="190" class="body">促使熔池表面毛细波快速失稳剥离成微细液滴；</text>
      <text x="20" y="220" class="body">能量提高至 2.52 mJ 时，初生熔滴体积明显放大。</text>

      <text x="0" y="275" class="body-bold">3. 本科毕设实验工况优选：</text>
      <text x="20" y="310" class="body">若目标是制备适用于高频磁粉芯的微细粉体</text>
      <text x="20" y="340" class="body">（D50 &lt; 5 μm），必须将放电能量压低至</text>
      <text x="20" y="370" class="body">1.08–1.56 mJ 档位，避免粗大颗粒恶化涡流损耗。</text>

      <text x="0" y="420" font-family="'Microsoft YaHei', Arial" font-size="19px" font-weight="bold" fill="#DC2626">核验红线：严禁将公式外推至非水介质！</text>
    </g>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">核验出处：Liu et al., JMPT 333 (2024) 118610, PDF p4 Fig 2d 及 p5 正文 ｜ 严禁以二次推导算作新增证据</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 04 / 12 (Draft F1)</text>
</svg>'''
    slides.append(("04_f1_04_energy_scaling_chart.svg", s4))

    # --- Slide F1-05: 球形度与传统制粉对比 ---
    s5 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .card-hdr { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }
      .kpi-num { font-family: Arial, sans-serif; font-size: 32px; font-weight: bold; fill: #0F4C81; text-anchor: middle; }
      .kpi-lbl { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 18px; fill: #475569; text-anchor: middle; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">粉体形貌与球形度分析 ｜ SPHERICITY COMPARISON</text>
  <text x="60" y="78" class="title">放电粉末高球形度 (&gt;99.3%) 证据与传统制粉方法横向对比</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- 4 KPI Tiles for Sphericity at 4 Energies -->
  <g transform="translate(60, 110)">
    <rect x="0" y="0" width="270" height="100" rx="8" fill="#F8FAFC" stroke="#CBD5E1" />
    <text x="135" y="48" class="kpi-num">99.3 ± 0.27 %</text>
    <text x="135" y="80" class="kpi-lbl">1.08 mJ 放电粉末球形度</text>

    <rect x="295" y="0" width="270" height="100" rx="8" fill="#F8FAFC" stroke="#CBD5E1" />
    <text x="430" y="48" class="kpi-num">99.5 ± 0.24 %</text>
    <text x="430" y="80" class="kpi-lbl">1.56 mJ 放电粉末球形度</text>

    <rect x="590" y="0" width="270" height="100" rx="8" fill="#F8FAFC" stroke="#CBD5E1" />
    <text x="725" y="48" class="kpi-num">99.4 ± 0.27 %</text>
    <text x="725" y="80" class="kpi-lbl">1.98 mJ 放电粉末球形度</text>

    <rect x="885" y="0" width="275" height="100" rx="8" fill="#F0FDF4" stroke="#86EFAC" stroke-width="1.5" />
    <text x="1022" y="48" class="kpi-num" fill="#15803D">99.7 ± 0.19 %</text>
    <text x="1022" y="80" class="kpi-lbl" fill="#166534">2.52 mJ 放电粉末球形度</text>
  </g>

  <!-- Process Comparison Cards -->
  <g transform="translate(60, 230)">
    <rect width="1160" height="420" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="1160" height="48" rx="8" fill="#E2E8F0" />
    <text x="24" y="32" class="card-hdr">传统制粉法与薄带放电制粉的形貌与绝缘包覆适配度对比 [Fig 2e]</text>

    <!-- 4 Comparative Columns -->
    <g transform="translate(24, 70)">
      <!-- Col 1: Water Atomization -->
      <rect x="0" y="0" width="265" height="325" rx="6" fill="#FFFFFF" stroke="#E2E8F0" />
      <text x="20" y="35" class="body-bold" fill="#DC2626">传统水雾化法</text>
      <text x="20" y="70" class="body">● 形貌：严重不规则多角状</text>
      <text x="20" y="105" class="body">● 球形度：通常 &lt; 75%</text>
      <text x="20" y="140" class="body">● 缺陷：尖角密集，压制时</text>
      <text x="20" y="170" class="body">极易刺破颗粒绝缘包覆层，</text>
      <text x="20" y="200" class="body">导致粉芯局部涡流击穿短路。</text>
      <text x="20" y="240" font-family="'Microsoft YaHei', Arial" font-size="18px" fill="#64748B">堆积密度较低，流动性差</text>

      <!-- Col 2: Gas Atomization -->
      <rect x="285" y="0" width="265" height="325" rx="6" fill="#FFFFFF" stroke="#E2E8F0" />
      <text x="305" y="35" class="body-bold" fill="#D97706">传统气雾化法</text>
      <text x="305" y="70" class="body">● 形貌：球形度中等（85–92%）</text>
      <text x="305" y="105" class="body">● 缺陷：伴随大量卫星粉粘连</text>
      <text x="305" y="140" class="body">● 粒径：常规 D50 &gt; 25 μm，</text>
      <text x="305" y="170" class="body">细粉收得率低，高频下涡流</text>
      <text x="305" y="200" class="body">回路大，难以满足百kHz要求。</text>
      <text x="305" y="240" font-family="'Microsoft YaHei', Arial" font-size="18px" fill="#64748B">冷却速度 10^3–10^4 K/s</text>

      <!-- Col 3: Mechanical Milling -->
      <rect x="570" y="0" width="265" height="325" rx="6" fill="#FFFFFF" stroke="#E2E8F0" />
      <text x="590" y="35" class="body-bold" fill="#4B5563">高能球磨粉碎</text>
      <text x="590" y="70" class="body">● 形貌：片状或不规则薄片</text>
      <text x="590" y="105" class="body">● 缺陷：剧烈温升与内应力</text>
      <text x="590" y="140" class="body">易引发非晶早期晶化与相变；</text>
      <text x="590" y="170" class="body">且球磨引入磨损杂质污染，</text>
      <text x="590" y="200" class="body">恶化矫顽力 Hc 与磁导率。</text>
      <text x="590" y="240" font-family="'Microsoft YaHei', Arial" font-size="18px" fill="#64748B">不可逆塑性形变与晶化</text>

      <!-- Col 4: Ribbon Spark Erosion (Selected) -->
      <rect x="855" y="0" width="260" height="325" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5" />
      <text x="875" y="35" class="body-bold" fill="#0F4C81">薄带水放电制粉 (本路线)</text>
      <text x="875" y="70" class="body">● 形貌：极高真球度 (&gt;99.3%)</text>
      <text x="875" y="105" class="body">● 粒径：超细中位径 (3.9–5.9 μm)</text>
      <text x="875" y="140" class="body">● 优势：无尖角缺陷，表面原位</text>
      <text x="875" y="170" class="body">生成 40 nm 富氧纳米绝缘层，</text>
      <text x="875" y="200" class="body">压制磁粉芯流动性极佳。</text>
      <text x="875" y="240" font-family="'Microsoft YaHei', Arial" font-size="18px" font-weight="bold" fill="#0284C7">冷却速率 &gt; 10^6 K/s 保全非晶</text>
    </g>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">核验出处：Liu et al., JMPT 333 (2024) 118610, Fig 2c, 2e 与 PDF p5 ｜ 严禁以球形度冒充独立制粉佐证</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 05 / 12 (Draft F1)</text>
</svg>'''
    slides.append(("05_f1_05_sphericity_comparison.svg", s5))

    # --- Slide F1-06: 薄带 vs 块体电极动力学 ---
    s6 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .card-hdr { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }
      .label-alert { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #DC2626; }
      .label-blue { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #0369A1; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">电蚀流体动力学机制 ｜ EROSION DYNAMICS</text>
  <text x="60" y="78" class="title">薄带电极与块体电极放电熔池剥离动力学对比 (Liu2024 Fig 4)</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Left: Bulk Electrode -->
  <g transform="translate(60, 110)">
    <rect width="560" height="540" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="560" height="48" rx="8" fill="#FEE2E2" />
    <text x="24" y="32" class="label-alert">块体电极 (Bulk Electrode) 的几何热力学陷阱</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="body-bold">1. 严峻的空间三维约束：</text>
      <text x="20" y="55" class="body">块体电极厚度大，放电点被周围大体积固态金属包围；</text>
      <text x="20" y="85" class="body">等离子体爆炸压力受到强烈侧向束缚，熔体难以飞溅脱离。</text>

      <text x="0" y="140" class="body-bold">2. 熔体回吸与粗大重铸层 (Recast Layer)：</text>
      <text x="20" y="175" class="body">高达 60–80% 的熔化合金无法脱离熔池凹坑，</text>
      <text x="20" y="205" class="body">在基底固态金属导热下重新冷凝，形成粗大重铸层；</text>
      <text x="20" y="235" class="body">经多次脉冲热循环，重铸层发生晶化并累积内应力。</text>

      <text x="0" y="290" class="body-bold">3. 制粉产率与相态劣势：</text>
      <text x="20" y="325" class="body">有效金属蚀除剥离率低，产粉效率低下；</text>
      <text x="20" y="355" class="body">脱落粉末中混杂部分剥落的晶体碎屑，破坏非晶纯度。</text>
    </g>
  </g>

  <!-- Right: Ribbon Electrode -->
  <g transform="translate(655, 110)">
    <rect width="565" height="540" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="565" height="48" rx="8" fill="#EFF6FF" />
    <text x="24" y="32" class="card-hdr">薄带电极 (Ribbon Electrode) 的自由剥离与非晶保持</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="label-blue">1. 无横向几何约束自由脱离：</text>
      <text x="20" y="55" class="body">条带厚度仅 30 μm，单脉冲放电熔融坑贯穿或近贯穿截面；</text>
      <text x="20" y="85" class="body">等离子体膨胀冲击波直接将熔滴以半月形自由喷射入水。</text>

      <text x="0" y="140" class="label-blue">2. 几乎无重铸层回吸污染：</text>
      <text x="20" y="175" class="body">熔化金属去除效率接近 100%，条带边缘呈现规整圆凹坑；</text>
      <text x="20" y="205" class="body">避免了块体电极常见的熔化回吸与反复受热晶化现象。</text>

      <text x="0" y="260" class="label-blue">3. 绝热液滴水介质超急冷 (&gt;10^6 K/s)：</text>
      <text x="20" y="295" class="body">微细熔滴（数微米级）与常温去离子水直接接触，</text>
      <text x="20" y="325" class="body">在表面张力作用下极速球化并在微秒级完成固化，</text>
      <text x="20" y="355" class="body">100% 锁死母带非晶组织，实现超高球形度与高纯非晶态。</text>

      <text x="0" y="415" class="body-bold">结论：薄带电极是保证水介质放电非晶纯度的根本工艺保障。</text>
    </g>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">核验出处：Liu et al., JMPT 333 (2024) 118610, Fig 4a-c 及正文 PDF p5 ｜ 几何约束消除重铸层理论</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 06 / 12 (Draft F1)</text>
</svg>'''
    slides.append(("06_f1_06_ribbon_bulk_erosion.svg", s6))

    # --- Slide F1-07: 强放电(2.52 mJ)下 XRD 非晶保持证据 ---
    s7 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .card-hdr { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }
      .label-alert { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #DC2626; }
      .label-blue { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #0369A1; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">物相结构演化核验 ｜ XRD PHASE STABILITY</text>
  <text x="60" y="78" class="title">2.52 mJ 强放电下 FeSiB 与 FeSiBCuNb 粉末 XRD 非晶保留证据</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- XRD Schematic Visual Card -->
  <g transform="translate(60, 110)">
    <rect width="1160" height="270" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <text x="30" y="40" class="card-hdr">三类材料母带与放电粉末 XRD 衍射图谱对照 (Liu2024 Fig 5a)</text>

    <!-- 3 Spectral Rows -->
    <g transform="translate(30, 65)">
      <!-- System 1: Fe78Si9B13 -->
      <rect x="0" y="0" width="1100" height="55" rx="6" fill="#EFF6FF" stroke="#BFDBFE" />
      <text x="20" y="35" class="body-bold" fill="#0F4C81">Fe78Si9B13 (1K101 商业带)</text>
      <text x="340" y="35" class="body">条带：典型 2θ ≈ 40°–50° 弥散宽包峰</text>
      <text x="730" y="35" class="body-bold" fill="#0284C7">粉末：完整保留非晶弥散包，无晶体峰</text>

      <!-- System 2: Fe73.5Si13.5B9Cu1Nb3 -->
      <rect x="0" y="65" width="1100" height="55" rx="6" fill="#EFF6FF" stroke="#BFDBFE" />
      <text x="20" y="100" class="body-bold" fill="#0F4C81">Fe73.5Si13.5B9Cu1Nb3 (1K107 前驱体)</text>
      <text x="340" y="100" class="body">条带：典型 2θ ≈ 40°–50° 弥散宽包峰</text>
      <text x="730" y="100" class="body-bold" fill="#0284C7">粉末：完整保留非晶弥散包，无晶体峰</text>

      <!-- System 3: Fe94.2Si5.8 Crystalline Control -->
      <rect x="0" y="130" width="1100" height="55" rx="6" fill="#F1F5F9" stroke="#E2E8F0" />
      <text x="20" y="165" class="body-bold" fill="#475569">Fe94.2Si5.8 (晶态硅钢对照组)</text>
      <text x="340" y="165" class="body">条带：尖锐 α-Fe(Si) (110) 等晶化锐峰</text>
      <text x="730" y="165" class="body" fill="#DC2626">粉末：同样呈现完整晶态布拉格锐峰</text>
    </g>
  </g>

  <!-- Bottom Academic Boundary & Redline Box -->
  <g transform="translate(60, 405)">
    <rect width="1160" height="245" rx="8" fill="#FFFBEB" stroke="#FCD34D" stroke-width="1.5" />
    <rect width="1160" height="44" rx="8" fill="#FEF3C7" />
    <text x="25" y="30" class="label-alert">事实核验严正红线：FeSiBCuNb 放电粉末是非晶态，绝非纳米晶！ [F005]</text>

    <g transform="translate(25, 65)">
      <text x="0" y="22" class="body-bold">1. 严禁改写物相状态：</text>
      <text x="20" y="55" class="body">经 2.52 mJ 放电制得的 Fe73.5Si13.5B9Cu1Nb3 粉末未经过纳米晶化退火，</text>
      <text x="20" y="85" class="body">XRD 明确无晶粒析出，属于非晶态前驱体粉末，绝不能宣传为“FINEMET 纳米晶粉末”！</text>

      <text x="0" y="125" class="body-bold">2. 水介质强放电下的淬火能力：</text>
      <text x="20" y="155" class="body">即使在最大文献能量 2.52 mJ 下，微熔滴进入去离子水依然实现微秒级凝固淬火，</text>
      <text x="20" y="185" class="body">表明该工艺窗口对于 Fe-Si-B 基础非晶合金具有充足的玻璃形成容限与抗晶化稳定性。</text>
    </g>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">核验出处：Liu et al., JMPT 333 (2024) 118610, PDF p8 正文与 PDF p9 Fig 5a ｜ 严禁篡改物相定性</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 07 / 12 (Draft F1)</text>
</svg>'''
    slides.append(("07_f1_07_xrd_amorphous_proof.svg", s7))

    # --- Slide F1-08: TEM 与选区电子衍射 (SAED) ---
    s8 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .card-hdr { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }
      .label-blue { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #0369A1; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">微观组织与界面相态 ｜ TEM &amp; SAED VERIFICATION</text>
  <text x="60" y="78" class="title">典型单颗粒微观组织与选区电子衍射 (TEM/SAED) 截面分析</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Left: HRTEM Observation Panel -->
  <g transform="translate(60, 110)">
    <rect width="560" height="540" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="560" height="48" rx="8" fill="#E2E8F0" />
    <text x="24" y="32" class="card-hdr">典型 ~9–10 μm 颗粒截面 HRTEM 观察 [F004]</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="label-blue">● 区域 A（颗粒心部 Interior）：</text>
      <text x="20" y="55" class="body">高分辨透射电镜 (HRTEM) 图像中无任何晶格条纹；</text>
      <text x="20" y="85" class="body">呈现典型非晶态的迷宫状均匀拓扑原子堆排，</text>
      <text x="20" y="115" class="body">证实放电后中心区域未发生熔核结晶相分离。</text>

      <text x="0" y="170" class="label-blue">● 区域 B（颗粒表面 Shell）：</text>
      <text x="20" y="205" class="body">外层原位纳米层截面观察同样未见任何晶体析出；</text>
      <text x="20" y="235" class="body">表明水介质氧化反应生成的富氧纳米表层</text>
      <text x="20" y="265" class="body">同样保持完全的非晶玻璃态结构。</text>

      <text x="0" y="320" class="body-bold">微观均匀性结论：</text>
      <text x="20" y="355" class="body">从表面到内部不存在过渡相晶核，微观组织高度连续，</text>
      <text x="20" y="385" class="body">为后续磁粉芯成型消除颗粒界面形核钉扎点奠定基础。</text>
    </g>
  </g>

  <!-- Right: SAED Rings & Boundary Verification -->
  <g transform="translate(655, 110)">
    <rect width="565" height="540" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="565" height="48" rx="8" fill="#EFF6FF" />
    <text x="24" y="32" class="card-hdr">选区电子衍射 (SAED) 环图与边界核定</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="label-blue">● SAED 衍射环特征：</text>
      <text x="20" y="55" class="body">区域 A 与区域 B 的 SAED 图样均表现为宽阔漫散的</text>
      <text x="20" y="85" class="body">弥散非晶晕环（Diffuse Halo Rings），</text>
      <text x="20" y="115" class="body">无任何离散的布拉格衍射斑点或尖锐多晶同心环。</text>

      <text x="0" y="170" font-family="'Microsoft YaHei', Arial" font-size="20px" font-weight="bold" fill="#DC2626">● 证据边界严正申明 [事实核验红线]：</text>
      <text x="20" y="205" class="body">1. 该数据属于单个直径约 9–10 μm 典型颗粒的局部证据，</text>
      <text x="20" y="235" class="body">正文称约 9 μm、图注称约 10 μm，不可外推为所有颗粒；</text>
      <text x="20" y="275" class="body">2. 单颗粒未见晶相，不代表全样在统计上绝对零晶核；</text>
      <text x="20" y="315" class="body">3. 本科实验表征时，应以宏观粉末整体 XRD 衍射谱为主，</text>
      <text x="20" y="345" class="body">TEM/SAED 仅作为深层机理探索的辅助选做手段。</text>

      <text x="0" y="405" class="body-bold">表征启示：常规 XRD 是本科毕设最为经济可靠的验收工具。</text>
    </g>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">核验出处：Liu et al., JMPT 333 (2024) 118610, PDF p5 正文与 PDF p6 Fig 3d ｜ 单颗粒微观证据</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 08 / 12 (Draft F1)</text>
</svg>'''
    slides.append(("08_f1_08_tem_saed_nanostructure.svg", s8))

    # --- Slide F1-09: 原位富氧纳米绝缘层 AES ---
    s9 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .card-hdr { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }
      .label-blue { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #0369A1; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">原位纳米绝缘表层 ｜ AES DEPTH PROFILING</text>
  <text x="60" y="78" class="title">水介质原位生成约 40 nm 富氧绝缘纳米层 AES 深度剖析证据</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Left: AES Depth Profiling Card (w=580) -->
  <g transform="translate(60, 110)">
    <rect width="570" height="540" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="570" height="48" rx="8" fill="#EFF6FF" />
    <text x="24" y="32" class="card-hdr">俄歇电子能谱 (AES) 深度剖析关键实测数据 [F004]</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="label-blue">● 离子束溅射测试基准：</text>
      <text x="20" y="55" class="body">氩离子束溅射速率：20.5 nm/min（基于标准硅标样校准）</text>
      <text x="20" y="85" class="body">测试对象：直径约 9–10 μm 的典型 FeSiB-S 微球颗粒</text>

      <text x="0" y="140" class="label-blue">● 深度元素浓度分布特征：</text>
      <text x="20" y="175" class="body">0–40 nm 表层区：氧（O）元素剧烈富集形成高阻层；</text>
      <text x="20" y="205" class="body">40 nm 深度处：O 信号迅速陡降至基线；</text>
      <text x="20" y="235" class="body">&gt;40 nm 心部区：Fe、Si、B 原子比稳定在 78:9:13，</text>
      <text x="20" y="265" class="body">表现出极高的成分稳定性，与母带标称配方完全吻合。</text>

      <text x="0" y="320" class="label-blue">● 氧化层精确厚度判定：</text>
      <text x="20" y="355" class="body">实测纳米氧化层厚度约为 40 nm，</text>
      <text x="20" y="385" class="body">与颗粒截面 AES 面扫描能谱图结果形成完美互证。</text>
    </g>
  </g>

  <!-- Right: In-situ Synthesis Mechanism & Boundary (w=560) -->
  <g transform="translate(660, 110)">
    <rect width="560" height="540" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="560" height="48" rx="8" fill="#E2E8F0" />
    <text x="24" y="32" class="card-hdr">原位自限制合成机理与证据红线</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="body-bold">1. 原位纳米层形成动力学：</text>
      <text x="20" y="55" class="body">放电等离子体瞬间温度高达 4000–8000 K，</text>
      <text x="20" y="85" class="body">去离子水在界面受热分解（分解温度约 2000 K）；</text>
      <text x="20" y="115" class="body">活性氧与微熔滴表面活泼金属（Fe/Si）发生自限制反应，</text>
      <text x="20" y="145" class="body">形成极薄致密的钝化膜，阻断内部进一步氧化。</text>

      <text x="0" y="200" font-family="'Microsoft YaHei', Arial" font-size="20px" font-weight="bold" fill="#DC2626">2. 事实边界与不可外推警示：</text>
      <text x="20" y="235" class="body">● 严禁将 40 nm 当做所有粉末的绝对平均值；</text>
      <text x="20" y="270" class="body">● XRD 未检出晶态氧化物峰，不等于没有氧化层，</text>
      <text x="20" y="300" class="body">因为 40 nm 纳米层处于非晶态且体积分数微小；</text>
      <text x="20" y="340" class="body">● 普通 EDS 难以精确定量 B/O 轻元素，</text>
      <text x="20" y="370" class="body">本科毕设不宜以简易 EDS 结论否定原位富氧层存在。</text>
    </g>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">核验出处：Liu et al., JMPT 333 (2024) 118610, PDF p5 正文与 PDF p6 Fig 3b, 3c ｜ 严禁以典型测点夸大为全样恒定均值</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 09 / 12 (Draft F1)</text>
</svg>'''
    slides.append(("09_f1_09_aes_depth_profiling.svg", s9))

    # --- Slide F1-10: CAFM 与电阻率跃升 ---
    s10 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .card-hdr { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }
      .kpi-num { font-family: Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">原位绝缘电学特性 ｜ ELECTRICAL INSULATION</text>
  <text x="60" y="78" class="title">CAFM 绝缘特性与粉体体积电阻率超 3 个数量级跃升实测证据</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Left: CAFM Micro-Current Characterization -->
  <g transform="translate(60, 110)">
    <rect width="560" height="540" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="560" height="48" rx="8" fill="#EFF6FF" />
    <text x="24" y="32" class="card-hdr">导电原子力显微镜 (CAFM) 局部 I-V 特性 [Fig 3e]</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="body-bold">● 纳米级局域导电性测试方法：</text>
      <text x="20" y="55" class="body">将放电粉末与商用粉末分散于 Cu 导电金属基体中；</text>
      <text x="20" y="85" class="body">采用导电 AFM 探针逐点扫描颗粒表面电导分布。</text>

      <text x="0" y="140" class="body-bold">● 显著电学反差：</text>
      <text x="20" y="175" class="body">1. 放电非晶粉 (FeSiB-S)：连续多次 I-V 扫描探针电流</text>
      <text x="20" y="205" class="body">几乎为零（在形貌图中完全呈现黑色绝缘区）；</text>
      <text x="20" y="245" class="body">2. 商用筛分粉 (FeSiB-C)：探针电流迅速饱和上升</text>
      <text x="20" y="275" class="body">（呈现明亮黄色高导电区），无任何绝缘阻隔能力。</text>

      <text x="0" y="335" class="body-bold">● 物理意义：</text>
      <text x="20" y="370" class="body">证实原位 40 nm 富氧层具有高度致密性和高击穿场强，</text>
      <text x="20" y="400" class="body">有效切断颗粒之间的欧姆接触电阻。</text>
    </g>
  </g>

  <!-- Right: 30 MPa Compacted Resistivity Jump -->
  <g transform="translate(655, 110)">
    <rect width="565" height="540" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="565" height="48" rx="8" fill="#E2E8F0" />
    <text x="24" y="32" class="card-hdr">30 MPa 加压下粉体宏观电阻率飞跃对比 [Fig 3f]</text>

    <g transform="translate(24, 65)">
      <!-- Box 1: FeSiB-S -->
      <rect x="0" y="15" width="515" height="110" rx="8" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5" />
      <text x="25" y="50" class="body-bold" fill="#0F4C81">放电制备微细非晶粉 (FeSiB-S) 原位绝缘：</text>
      <text x="25" y="95" class="kpi-num">2132.8 Ω · cm</text>
      <text x="260" y="95" class="body" fill="#15803D">(在 30 MPa 成型压力下)</text>

      <!-- Box 2: FeSiB-C -->
      <rect x="0" y="145" width="515" height="110" rx="8" fill="#F1F5F9" stroke="#94A3B8" />
      <text x="25" y="180" class="body-bold" fill="#475569">传统商用筛分非晶粉 (FeSiB-C) 无包覆：</text>
      <text x="25" y="225" class="kpi-num" fill="#DC2626">0.3 Ω · cm</text>
      <text x="200" y="225" class="body" fill="#64748B">(同压力 30 MPa 下)</text>

      <g transform="translate(0, 275)">
        <text x="0" y="20" class="body-bold">● 电阻率跃升逾 3 个数量级（超 7000 倍！）：</text>
        <text x="20" y="55" class="body">高球形度确保压制时绝缘层受力均匀，避免毛刺破膜；</text>
        <text x="20" y="85" class="body">这一巨大的电阻率增量是后续软磁粉芯在高频下</text>
        <text x="20" y="115" class="body">彻底压制涡流损耗 Pe 的核心物理支撑。</text>
        <text x="20" y="155" font-family="'Microsoft YaHei', Arial" font-size="19px" font-weight="bold" fill="#0369A1">省去外加化学涂层工序，工艺极为简洁稳健。</text>
      </g>
    </g>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">核验出处：Liu et al., JMPT 333 (2024) 118610, PDF p5 正文与 PDF p6 Fig 3e, 3f ｜ 原位包覆电阻率跃升事实</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 10 / 12 (Draft F1)</text>
</svg>'''
    slides.append(("10_f1_10_cafm_resistivity_jump.svg", s10))

    # --- Slide F1-11: 条带母材与粉末 Ms 恒定性 ---
    s11 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .card-hdr { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }
      .label-blue { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #0369A1; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">磁学本征特性保真度 ｜ MAGNETIZATION INVARIANCE</text>
  <text x="60" y="78" class="title">条带母材与放电粉末室温饱和磁化强度 (Ms) 恒定性证据</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Left: Hysteresis Loop Invariance -->
  <g transform="translate(60, 110)">
    <rect width="560" height="540" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="560" height="48" rx="8" fill="#EFF6FF" />
    <text x="24" y="32" class="card-hdr">±20 kOe 磁滞回线母材与粉体完全重合 [F005]</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="label-blue">● 测试条件与测量范围：</text>
      <text x="20" y="55" class="body">测量仪器：振动样品磁强计 (VSM)</text>
      <text x="20" y="85" class="body">外加磁场范围：室温 ±20 kOe 强磁场闭环回线</text>

      <text x="0" y="140" class="label-blue">● 实测磁化曲线对比结果：</text>
      <text x="20" y="175" class="body">1. Fe78Si9B13 条带母材与其放电粉末 M-H 曲线高度重叠；</text>
      <text x="20" y="215" class="body">2. Fe73.5Si13.5B9Cu1Nb3 条带母材与其放电粉末同样完全重叠；</text>
      <text x="20" y="255" class="body">3. 矫顽力 Hc 极低，表现出优异的本征软磁响应。</text>

      <text x="0" y="310" class="body-bold">● 严谨核验申明：</text>
      <text x="20" y="345" class="body">原文未在正文中给出 Ms 的具体阿拉伯数字量值，</text>
      <text x="20" y="375" class="body">因此本报告严格遵守红线，不擅自肉眼估读具体数值，</text>
      <text x="20" y="405" class="body">仅陈述原文确证事实：“条带与对应粉末的 Ms 基本恒定”。</text>
    </g>
  </g>

  <!-- Right: Chemical Fidelity Mechanism -->
  <g transform="translate(655, 110)">
    <rect width="565" height="540" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="565" height="48" rx="8" fill="#E2E8F0" />
    <text x="24" y="32" class="card-hdr">微区成分保真机制与成分偏析抑制</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="body-bold">1. 传统合金熔炼与气雾化成分失控痛点：</text>
      <text x="20" y="55" class="body">高温熔池长时间保温易导致轻质元素（如 B、P）挥发烧损；</text>
      <text x="20" y="85" class="body">大尺寸坩埚冷却缓慢，极易产生晶界宏观成分偏析。</text>

      <text x="0" y="145" class="label-blue">2. 薄带放电制粉微区成分高保真机制：</text>
      <text x="20" y="180" class="body">● 商业非晶薄带（1K101）出厂成分极其均匀；</text>
      <text x="20" y="215" class="body">● 单脉冲放电仅持续 6 μs，电弧局域熔化瞬间完成，</text>
      <text x="20" y="245" class="body">Fe/Si/B 元素无法发生长程扩散或选择性气化；</text>
      <text x="20" y="280" class="body">● EPMA 微区电子探针证实：不同粒径颗粒心部的元素</text>
      <text x="20" y="310" class="body">化学计量比与母带完全保持一致。</text>

      <text x="0" y="375" class="body-bold">本科毕设价值：原料采购商业薄带即可确保成分可靠，</text>
      <text x="20" y="405" class="body">省去复杂配料与熔炼验证环节，大幅降低实验风险。</text>
    </g>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">核验出处：Liu et al., JMPT 333 (2024) 118610, PDF p8 正文与 PDF p9 Fig 5b ｜ 磁化强度基本恒定事实</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 11 / 12 (Draft F1)</text>
</svg>'''
    slides.append(("11_f1_11_ms_hysteresis_invariance.svg", s11))

    # --- Slide F1-12: 批次F1 综合证据核验链与本科复现边界 ---
    s12 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .card-hdr { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }
      .label-alert { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #DC2626; }
      .label-blue { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #0369A1; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">批次F1 综合核验 ｜ EVIDENCE SYNTHESIS</text>
  <text x="60" y="78" class="title">制粉环节全证据闭环链路与本科实验复现边界红线</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Top: 4-Step Synthesis Pipeline (h=210) -->
  <g transform="translate(60, 110)">
    <rect width="1160" height="210" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="1160" height="44" rx="8" fill="#0F4C81" />
    <text x="24" y="30" font-family="'Microsoft YaHei', Arial" font-size="20px" font-weight="bold" fill="#FFFFFF">批次F1 全证据链闭环逻辑图 (Verified Evidence Pipeline)</text>

    <g transform="translate(24, 60)">
      <!-- Step 1 -->
      <rect x="0" y="10" width="260" height="120" rx="6" fill="#EFF6FF" stroke="#3B82F6" />
      <text x="15" y="40" class="body-bold" fill="#0F4C81">1. 工艺输入与调控</text>
      <text x="15" y="75" class="body">● 能量 1.08–2.52 mJ</text>
      <text x="15" y="105" class="body">● D50 从 3.9 至 5.9 μm</text>

      <!-- Step 2 -->
      <rect x="285" y="10" width="260" height="120" rx="6" fill="#EFF6FF" stroke="#3B82F6" />
      <text x="300" y="40" class="body-bold" fill="#0F4C81">2. 形貌与相态保留</text>
      <text x="300" y="75" class="body">● 球形度 &gt; 99.3%</text>
      <text x="300" y="105" class="body">● 2.52 mJ 仍呈纯非晶</text>

      <!-- Step 3 -->
      <rect x="570" y="10" width="260" height="120" rx="6" fill="#EFF6FF" stroke="#3B82F6" />
      <text x="585" y="40" class="body-bold" fill="#0F4C81">3. 表面原位绝缘</text>
      <text x="585" y="75" class="body">● 约 40 nm 富氧纳米层</text>
      <text x="585" y="105" class="body">● 电阻率升超 3 个量级</text>

      <!-- Step 4 -->
      <rect x="855" y="10" width="255" height="120" rx="6" fill="#EFF6FF" stroke="#3B82F6" />
      <text x="870" y="40" class="body-bold" fill="#0F4C81">4. 磁本征高保真</text>
      <text x="870" y="75" class="body">● 母材与粉末 Ms 恒定</text>
      <text x="870" y="105" class="body">● 无成分烧损偏析</text>
    </g>
  </g>

  <!-- Bottom: Strict Experimental Boundaries (h=315) -->
  <g transform="translate(60, 340)">
    <rect width="1160" height="315" rx="8" fill="#FFFBEB" stroke="#FCD34D" stroke-width="1.5" />
    <rect width="1160" height="44" rx="8" fill="#FEF3C7" />
    <text x="24" y="30" class="label-alert">本科毕设实验复现严正边界红线（严防伪实证）</text>

    <g transform="translate(24, 65)">
      <text x="0" y="22" class="body-bold" fill="#DC2626">1. 严禁把文献 20 V 放电间隙等同于用户电源 70 V 峰值电压：</text>
      <text x="20" y="55" class="body">文献 20 V 为间隙放电弧压，70 V 为直流电源峰值，不可混同；单脉冲能量必须经积分波形核准。</text>

      <text x="0" y="95" class="body-bold" fill="#DC2626">2. 严禁将同批粒径参数算作独立证据：</text>
      <text x="20" y="125" class="body">D50、D99 与球形度属于同一次筛查数据，在综述论证中不可拆为多项“独立成功论据”。</text>

      <text x="0" y="165" class="body-bold" fill="#0F4C81">3. 严禁将单颗粒典型 AES 40 nm 厚度外推为全样恒定均值：</text>
      <text x="20" y="195" class="body">40 nm 是单颗粒截面定点证据，本科毕设需以宏观电阻率与 XRD 为准，不编造全样均匀性。</text>

      <text x="0" y="235" font-family="'Microsoft YaHei', Arial" font-size="20px" font-weight="bold" fill="#15803D">4. 本科首选路线：以商用 Fe78Si9B13（1K101）为起步基线，固定水介质探索低能量放电。</text>
    </g>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">核验总结：综合事实依据 [F001–F005] ｜ 批次F1 候选稿完备度自查通过</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 12 / 12 (Draft F1)</text>
</svg>'''
    slides.append(("12_f1_12_f1_evidence_gate.svg", s12))

    # ==========================================
    # DECK F2: 非晶粉芯损耗与体系边界核验 (Slides 13-24)
    # ==========================================

    # --- Slide F2-01: Cover ---
    s13 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .main-title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 33px; font-weight: bold; fill: #0F4C81; }
      .sub-title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 22px; font-weight: normal; fill: #334155; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 16px; font-weight: bold; fill: #0284C7; letter-spacing: 1px; }
      .card-title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 22px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #334155; }
      .label-strong { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #0369A1; }
      .meta { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 16px; fill: #64748B; }
    </style>
    <linearGradient id="blueBar2" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0F4C81" />
      <stop offset="100%" stop-color="#0284C7" />
    </linearGradient>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="6" fill="url(#blueBar2)" />

  <!-- Top-Right BUAA Logo -->
  <image href="../images/buaa_logo.png" x="1050" y="26" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Cover Content -->
  <g transform="translate(80, 110)">
    <text x="0" y="30" class="tag">【批次F 独立候选稿 2】同工艺粉芯损耗与体系边界核验集</text>
    <text x="0" y="85" class="main-title">同工艺非晶磁粉芯高频损耗对比与外部体系边界核验</text>
    <text x="0" y="130" class="sub-title">100 kHz/50 mT 实测基准、未纳米晶化前驱体辨析与煤油/高Fe边界审定</text>

    <!-- Key Takeaway Card -->
    <rect x="0" y="170" width="1120" height="230" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect x="0" y="170" width="8" height="230" rx="4" fill="#0F4C81" />

    <text x="35" y="215" class="card-title">核心执行基线与核验原则（结论先行）</text>

    <text x="35" y="260" class="body-bold">1. 同工艺粉芯直接实测：</text>
    <text x="250" y="260" class="body">100 kHz/50 mT 下 FeSiB-SS 为 59.1 mW/cm³，FeSiBCuNb-SS 为 70.1 mW/cm³。</text>

    <text x="35" y="305" class="body-bold">2. 前驱体与纳米晶严格辨析：</text>
    <text x="290" y="305" class="body">文献中 FeSiBCuNb 磁粉芯为纯非晶态，未纳米晶化，不可代表 FINEMET 极限性能。</text>

    <text x="35" y="350" class="body-bold">3. 体系不可通约红线：</text>
    <text x="250" y="350" class="body">煤油介质与铸体放电不套用水介质；带材工频损耗不可与高频粉芯跨量纲排序。</text>

    <!-- 3 Bottom Metric Tiles -->
    <g transform="translate(0, 425)">
      <rect x="0" y="0" width="355" height="95" rx="8" fill="#F1F5F9" stroke="#E2E8F0" stroke-width="1" />
      <text x="25" y="38" class="label-strong">粉芯成型标准参数</text>
      <text x="25" y="72" class="body">1 wt% 树脂 ｜ 800 MPa ｜ 400℃ 退火</text>

      <rect x="382" y="0" width="355" height="95" rx="8" fill="#F1F5F9" stroke="#E2E8F0" stroke-width="1" />
      <text x="407" y="38" class="label-strong">同条件体积损耗对比</text>
      <text x="407" y="72" class="body">FeSiB 59.1 vs FeSiBCuNb 70.1 mW/cm³</text>

      <rect x="765" y="0" width="355" height="95" rx="8" fill="#F1F5F9" stroke="#E2E8F0" stroke-width="1" />
      <text x="790" y="38" class="label-strong">高频磁导率保持率</text>
      <text x="790" y="72" class="body">稳定至 110 MHz (非 110 MHz 低损耗)</text>
    </g>
  </g>

  <!-- Footer -->
  <line x1="80" y1="670" x2="1200" y2="670" stroke="#E2E8F0" stroke-width="1" />
  <text x="80" y="696" class="meta">北京航空航天大学 ｜ 本科毕设材料选型独立候选池批次F ｜ 事实核验依据 [F006–F015]</text>
  <text x="1200" y="696" class="meta" text-anchor="end">Slide 13 / 24 (Draft F2)</text>
</svg>'''
    slides.append(("13_f2_01_cover.svg", s13))

    # --- Slide F2-02: 粉芯标准制备流程 ---
    s14 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .card-hdr { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }
      .step-num { font-family: Arial, sans-serif; font-size: 26px; font-weight: bold; fill: #0F4C81; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">磁粉芯工艺标准化 ｜ SMC FABRICATION FLOW</text>
  <text x="60" y="78" class="title">同工艺非晶软磁粉芯 (SMC) 标准制备全流程与固化参数 [F006]</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- 3 Sequential Process Cards -->
  <g transform="translate(60, 110)">
    <!-- Step 1 -->
    <rect x="0" y="0" width="365" height="380" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect x="0" y="0" width="365" height="48" rx="8" fill="#EFF6FF" />
    <text x="20" y="33" class="step-num">Step 1：超声树脂分散</text>
    <g transform="translate(20, 75)">
      <text x="0" y="20" class="body-bold">● 粘结剂精确配比：</text>
      <text x="20" y="55" class="body">99 wt.% 放电非晶微球粉</text>
      <text x="20" y="85" class="body">+ 1 wt.% 热固性酚醛树脂</text>
      <text x="0" y="140" class="body-bold">● 介质与无润滑剂分散：</text>
      <text x="20" y="175" class="body">将树脂溶解于丙酮溶剂中；</text>
      <text x="20" y="205" class="body">采用超声震荡均匀涂覆；</text>
      <text x="20" y="235" class="body">完全不添加外部硬脂酸盐等润滑剂，</text>
      <text x="20" y="265" class="body">确保磁粉接触界面纯洁性。</text>
    </g>

    <!-- Step 2 -->
    <rect x="395" y="0" width="365" height="380" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect x="0" y="0" width="365" height="48" rx="8" fill="#EFF6FF" transform="translate(395,0)" />
    <text x="415" y="33" class="step-num">Step 2：800 MPa 冷压模压</text>
    <g transform="translate(415, 75)">
      <text x="0" y="20" class="body-bold">● 成型压力与加载模式：</text>
      <text x="20" y="55" class="body">常温单轴双向高压冷压；</text>
      <text x="20" y="85" class="body">成型压力恒定为 800 MPa</text>
      <text x="0" y="140" class="body-bold">● 标准环形试样几何：</text>
      <text x="20" y="175" class="body">外径 (OD)：9.7 mm</text>
      <text x="20" y="205" class="body">内径 (ID)：4.8 mm</text>
      <text x="20" y="235" class="body">高度 (H)：5.0 mm</text>
      <text x="20" y="265" class="body">紧凑环形几何专用于闭路高频测试</text>
    </g>

    <!-- Step 3 -->
    <rect x="790" y="0" width="370" height="380" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect x="0" y="0" width="370" height="48" rx="8" fill="#EFF6FF" transform="translate(790,0)" />
    <text x="810" y="33" class="step-num">Step 3：双阶氮气退火</text>
    <g transform="translate(810, 75)">
      <text x="0" y="20" class="body-bold">● 气氛保护：高纯 N2 保护</text>
      <text x="0" y="65" class="body-bold">● 第一阶段（低温交联）：</text>
      <text x="20" y="100" class="body">423 K (150 ℃) 保温 1 h</text>
      <text x="20" y="130" class="body">促使酚醛树脂深度交联固化</text>
      <text x="0" y="185" class="body-bold">● 第二阶段（去应力退火）：</text>
      <text x="20" y="220" class="body">673 K (400 ℃) 保温 1 h</text>
      <text x="20" y="250" class="body">释放高压成型微观机械应力</text>
      <text x="20" y="280" font-family="'Microsoft YaHei', Arial" font-size="19px" font-weight="bold" fill="#DC2626">注意：400℃ 远未达晶化温区！</text>
    </g>
  </g>

  <!-- Bottom Notice Card -->
  <g transform="translate(60, 510)">
    <rect width="1160" height="140" rx="8" fill="#F1F5F9" stroke="#94A3B8" stroke-width="1" />
    <text x="25" y="38" font-family="'Microsoft YaHei', Arial" font-size="20px" font-weight="bold" fill="#0F4C81">工艺绑定说明与本科毕设边界：</text>
    <text x="25" y="75" class="body">1. 损耗强绑定：上述 1 wt% 树脂、800 MPa 与 400℃ 双阶退火参数必须与所有粉芯损耗数据严格绑定，脱离工艺对比毫无意义。</text>
    <text x="25" y="110" class="body">2. 本科阶段定位：该整套工艺是文献验证工况，不要求本科毕设必须全套复现，若无 800 MPa 模具则只做到粉末表征。</text>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">核验出处：Liu et al., JMPT 333 (2024) 118610, PDF p3 Materials and Methods ｜ 磁粉芯制备基准</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 14 / 24 (Draft F2)</text>
</svg>'''
    slides.append(("14_f2_02_smc_process_standard.svg", s14))

    # --- Slide F2-03: 100 kHz / 50 mT 损耗直接对照大图 ---
    s15 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .card-hdr { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }
      .kpi-title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F4C81; }
      .kpi-val { font-family: Arial, sans-serif; font-size: 36px; font-weight: bold; fill: #0F4C81; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">同工况高频损耗对比 ｜ CORE LOSS DIRECT BENCHMARK</text>
  <text x="60" y="78" class="title">100 kHz / 50 mT 下同工艺磁粉芯体积损耗 (Pcv) 直接对照大图</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- 3 Prominent Comparison Cards for Pcv -->
  <g transform="translate(60, 110)">
    <!-- Card 1: FeSiB-SS -->
    <rect x="0" y="0" width="365" height="380" rx="8" fill="#F0FDF4" stroke="#86EFAC" stroke-width="2" />
    <rect x="0" y="0" width="365" height="48" rx="8" fill="#DCFCE7" />
    <text x="24" y="32" class="kpi-title" fill="#15803D">FeSiB-SS 微细非晶粉芯</text>

    <g transform="translate(24, 70)">
      <text x="0" y="45" class="kpi-val" fill="#15803D">59.1</text>
      <text x="120" y="45" font-family="'Microsoft YaHei', Arial" font-size="22px" font-weight="bold" fill="#15803D">mW/cm³</text>
      <text x="0" y="80" class="body" fill="#166534">等价值：59.1 kW/m³</text>
      
      <line x1="0" y1="105" x2="315" y2="105" stroke="#BBF7D0" stroke-width="1.5" />

      <text x="0" y="140" class="body-bold">● 原料配方：</text>
      <text x="20" y="170" class="body">Fe78Si9B13 商业条带水放电</text>
      <text x="0" y="210" class="body-bold">● 物相与密度：</text>
      <text x="20" y="240" class="body">完全非晶态 ｜ 密度 5.61 g/cm³</text>
      <text x="0" y="280" class="body-bold">● 损耗表现：</text>
      <text x="20" y="310" class="body-bold" fill="#15803D">同工艺三体系中损耗最低！</text>
    </g>

    <!-- Card 2: FeSiBCuNb-SS -->
    <rect x="395" y="0" width="365" height="380" rx="8" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1.5" />
    <rect x="395" y="0" width="365" height="48" rx="8" fill="#DBEAFE" />
    <text x="419" y="32" class="kpi-title">FeSiBCuNb-SS 非晶前驱体粉芯</text>

    <g transform="translate(419, 70)">
      <text x="0" y="45" class="kpi-val" fill="#0F4C81">70.1</text>
      <text x="120" y="45" font-family="'Microsoft YaHei', Arial" font-size="22px" font-weight="bold" fill="#0F4C81">mW/cm³</text>
      <text x="0" y="80" class="body" fill="#1E40AF">等价值：70.1 kW/m³</text>

      <line x1="0" y1="105" x2="315" y2="105" stroke="#BFDBFE" stroke-width="1.5" />

      <text x="0" y="140" class="body-bold">● 原料配方：</text>
      <text x="20" y="170" class="body">Fe73.5Si13.5B9Cu1Nb3 条带水放电</text>
      <text x="0" y="210" class="body-bold">● 物相与密度：</text>
      <text x="20" y="240" class="body">非晶前驱体 ｜ 密度 5.58 g/cm³</text>
      <text x="0" y="280" class="body-bold">● 损耗表现：</text>
      <text x="20" y="310" class="body" fill="#0F4C81">非晶态下损耗高于 FeSiB-SS</text>
    </g>

    <!-- Card 3: FeSi-SS Crystalline Control -->
    <rect x="790" y="0" width="370" height="380" rx="8" fill="#FEF2F2" stroke="#FCA5A5" stroke-width="1.5" />
    <rect x="790" y="0" width="370" height="48" rx="8" fill="#FEE2E2" />
    <text x="814" y="32" class="kpi-title" fill="#DC2626">FeSi-SS 晶态硅钢粉芯 (对照组)</text>

    <g transform="translate(814, 70)">
      <text x="0" y="45" class="kpi-val" fill="#DC2626">122.6</text>
      <text x="140" y="45" font-family="'Microsoft YaHei', Arial" font-size="22px" font-weight="bold" fill="#DC2626">mW/cm³</text>
      <text x="0" y="80" class="body" fill="#991B1B">等价值：122.6 kW/m³</text>

      <line x1="0" y1="105" x2="320" y2="105" stroke="#FECACA" stroke-width="1.5" />

      <text x="0" y="140" class="body-bold">● 原料配方：</text>
      <text x="20" y="170" class="body">Fe94.2Si5.8 晶态条带放电</text>
      <text x="0" y="210" class="body-bold">● 物相与密度：</text>
      <text x="20" y="240" class="body">晶态结构 ｜ 密度 5.53 g/cm³</text>
      <text x="0" y="280" class="body-bold">● 损耗表现：</text>
      <text x="20" y="310" class="body" fill="#DC2626">损耗高达非晶体系的 2 倍以上！</text>
    </g>
  </g>

  <!-- Bottom Evaluation & Anti-Fabrication Box -->
  <g transform="translate(60, 510)">
    <rect width="1160" height="140" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <text x="25" y="38" font-family="'Microsoft YaHei', Arial" font-size="20px" font-weight="bold" fill="#0F4C81">科学结论与严正红线申明 [F008]：</text>
    <text x="25" y="75" class="body">1. 有限结论：该实测直接支持“同工艺水放电制粉与粉芯流程下，非晶态 FeSiB 损耗胜过 FeSiBCuNb”；</text>
    <text x="25" y="110" class="body">2. 严禁篡改与换算外推：mW/cm³ 与 kW/m³ 数值完全相同，禁止算作两笔独立测试；不得在无实测密度下与 W/kg 盲目互换。</text>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">核验出处：Liu et al., JMPT 333 (2024) 118610, PDF p8 正文与 PDF p9 Fig 5f ｜ 同一粉芯工艺实测比对</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 15 / 24 (Draft F2)</text>
</svg>'''
    slides.append(("15_f2_03_loss_100k_50m_benchmark.svg", s15))

    # --- Slide F2-04: 损耗分离机理 (Ph 与 Pe 协同抑制) ---
    s16 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .card-hdr { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }
      .formula-box { font-family: Arial, sans-serif; font-size: 22px; font-weight: bold; fill: #0F4C81; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">物理损耗分离机制 ｜ LOSS SEPARATION PHYSICS</text>
  <text x="60" y="78" class="title">非晶磁粉芯损耗分离物理机制：磁滞损耗 (Ph) 与涡流损耗 (Pe) 协同抑制</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Top Equation Card (h=95) -->
  <g transform="translate(60, 110)">
    <rect width="1160" height="95" rx="8" fill="#F1F5F9" stroke="#0284C7" stroke-width="1.5" />
    <text x="580" y="42" class="formula-box" text-anchor="middle">经典损耗分离公式：Pcv = Ph + Pe + Pr = Ch · f · Bm^x + Ce · (d² · f² · Bm²) / ρ + Pr</text>
    <text x="580" y="75" font-family="'Microsoft YaHei', Arial" font-size="18px" fill="#475569" text-anchor="middle">其中：d 为颗粒等效导电直径，ρ 为颗粒电阻率，f 为工作频率，Bm 为峰值工作磁通密度</text>
  </g>

  <!-- Left: Hysteresis Loss Ph Suppression -->
  <g transform="translate(60, 225)">
    <rect width="565" height="425" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="565" height="48" rx="8" fill="#EFF6FF" />
    <text x="24" y="32" class="card-hdr">1. 磁滞损耗 (Ph) 的结构抑制途径</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="body-bold">● 高球形度消除应力集中：</text>
      <text x="20" y="55" class="body">放电球形粉（&gt;99.3%）无水雾化粉的尖锐毛刺，</text>
      <text x="20" y="85" class="body">消除接触尖角的局部塑性变形与残余应力区；</text>

      <text x="0" y="140" class="body-bold">● 优化颗粒级配提升致密度：</text>
      <text x="20" y="175" class="body">FeSiB-SS 堆积压实密度达 5.61 g/cm³（高于粗粉），</text>
      <text x="20" y="205" class="body">粉芯内部气孔与退磁场显著减少；</text>

      <text x="0" y="260" class="body-bold">● 磁畴壁位移阻力骤降：</text>
      <text x="20" y="295" class="body">磁畴反转过程受到的结构障碍最少，矫顽力低，</text>
      <text x="20" y="325" class="body">使准静态磁滞回线面积大幅收窄，显著压低 Ph。</text>
    </g>
  </g>

  <!-- Right: Eddy Current Loss Pe Suppression -->
  <g transform="translate(655, 225)">
    <rect width="565" height="425" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="565" height="48" rx="8" fill="#EFF6FF" />
    <text x="24" y="32" class="card-hdr">2. 涡流损耗 (Pe) 的微观绝缘切断途径</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="body-bold">● 超细粒径 d 的平方级缩减：</text>
      <text x="20" y="55" class="body">根据 Pe ∝ d²，D50 从常规 25 μm 压低至 3.9 μm，</text>
      <text x="20" y="85" class="body">微细微球使单个颗粒内部涡流回路缩减逾 40 倍！</text>

      <text x="0" y="140" class="body-bold">● 原位富氧层增大电阻率 ρ：</text>
      <text x="20" y="175" class="body">表面约 40 nm 富氧纳米层将粉末电阻率提升至</text>
      <text x="20" y="205" class="body">2132.8 Ω·cm，彻底截断颗粒间宏观大涡流通道；</text>

      <text x="0" y="260" class="body-bold">● 双重电绝缘协同防护：</text>
      <text x="20" y="295" class="body">原位无机氧化层 + 1 wt% 树脂实现内生与外生复合绝缘，</text>
      <text x="20" y="325" class="body">确保在 100 kHz 以上高频段损耗不会发生指数暴增。</text>
    </g>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">核验出处：Liu et al., JMPT 333 (2024) 118610, PDF pp8-10 与 Fig S3, Fig S5 ｜ 损耗分离物理诠释</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 16 / 24 (Draft F2)</text>
</svg>'''
    slides.append(("16_f2_04_loss_separation_physics.svg", s16))

    # --- Slide F2-05: 磁导率频谱特性与 110 MHz 频响 ---
    s17 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .card-hdr { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }
      .kpi-num { font-family: Arial, sans-serif; font-size: 32px; font-weight: bold; fill: #0F4C81; text-anchor: middle; }
      .kpi-lbl { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 18px; fill: #475569; text-anchor: middle; }
      .label-alert { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #DC2626; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">高频频响与磁导率谱 ｜ PERMEABILITY SPECTRUM</text>
  <text x="60" y="78" class="title">磁导率频谱特性与 110 MHz 频响保持实测及严正纠偏说明</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- 3 Permeability Tiles (h=100) -->
  <g transform="translate(60, 110)">
    <rect x="0" y="0" width="365" height="100" rx="8" fill="#F8FAFC" stroke="#CBD5E1" />
    <text x="182" y="48" class="kpi-num">28.2</text>
    <text x="182" y="80" class="kpi-lbl">FeSiB-SS 粉芯有效磁导率 (1 kHz)</text>

    <rect x="395" y="0" width="365" height="100" rx="8" fill="#F8FAFC" stroke="#CBD5E1" />
    <text x="577" y="48" class="kpi-num">28.5</text>
    <text x="577" y="80" class="kpi-lbl">FeSiBCuNb-SS 粉芯磁导率 (1 kHz)</text>

    <rect x="790" y="0" width="370" height="100" rx="8" fill="#F8FAFC" stroke="#CBD5E1" />
    <text x="975" y="48" class="kpi-num" fill="#DC2626">20.4</text>
    <text x="975" y="80" class="kpi-lbl">FeSi-SS 晶态粉芯有效磁导率</text>
  </g>

  <!-- Left: Frequency Spectrum Stability -->
  <g transform="translate(60, 230)">
    <rect width="560" height="420" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="560" height="48" rx="8" fill="#EFF6FF" />
    <text x="24" y="32" class="card-hdr">归一化磁导率频谱实测表现 (Fig 5d)</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="body-bold">● 100 kHz 至 110 MHz 宽频恒定性：</text>
      <text x="20" y="55" class="body">实测归一化相对磁导率 μ/μ0 随频率升高，</text>
      <text x="20" y="85" class="body">在高达 110 MHz 范围内呈现极平缓的水平直线，</text>
      <text x="20" y="115" class="body">没有发生铁氧体常见的低频共振跌落现象。</text>

      <text x="0" y="170" class="body-bold">● 物理内涵：分布式气隙与绝缘隔离：</text>
      <text x="20" y="205" class="body">高球形微粉与均匀树脂包覆形成理想的分布式气隙，</text>
      <text x="20" y="235" class="body">显著展宽了磁粉芯的工作频带极限；</text>
      <text x="20" y="265" class="body">而晶态 FeSi 粉芯在数十兆赫兹即开始出现明显衰减。</text>
    </g>
  </g>

  <!-- Right: Critical Redline Warning -->
  <g transform="translate(655, 230)">
    <rect width="565" height="420" rx="8" fill="#FFFBEB" stroke="#FCD34D" stroke-width="1.5" />
    <rect width="565" height="48" rx="8" fill="#FEF3C7" />
    <text x="24" y="32" class="label-alert">严正学术纠偏：110 MHz 保持 ≠ 110 MHz 低损耗！</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" font-family="'Microsoft YaHei', Arial" font-size="20px" font-weight="bold" fill="#DC2626">1. 严禁偷换概念夸大性能：</text>
      <text x="20" y="55" class="body">原文 110 MHz 测试是**归一化相对磁导率频响测试**；</text>
      <text x="20" y="85" class="body">绝不是在 110 MHz 频率下开展了低损耗功率测试！</text>

      <text x="0" y="140" class="body-bold">2. 高频损耗的物理极限：</text>
      <text x="20" y="175" class="body">在 110 MHz 超高频下，即使是最好的绝缘磁粉芯，</text>
      <text x="20" y="205" class="body">由于涡流损耗与残余损耗剧增，磁芯损耗也会极大；</text>
      <text x="20" y="235" class="body">此频段通常仅用于微型电感滤波，不能等同电源工况。</text>

      <text x="0" y="290" class="body-bold">3. 严禁与致密带材直接比大小：</text>
      <text x="20" y="325" class="body">28.2 是含树脂/气孔的磁粉芯磁导率，不可与未粉化</text>
      <text x="20" y="355" class="body">致密带材的数千甚至数万磁导率直接作同条件排名！</text>
    </g>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">核验出处：Liu et al., JMPT 333 (2024) 118610, PDF p8 正文与 PDF p9 Fig 5d ｜ 频响保持概念纠偏事实</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 17 / 24 (Draft F2)</text>
</svg>'''
    slides.append(("17_f2_05_permeability_spectrum_110mhz.svg", s17))

    # --- Slide F2-06: 直流偏置与压坯密度 ---
    s18 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .card-hdr { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }
      .kpi-num { font-family: Arial, sans-serif; font-size: 32px; font-weight: bold; fill: #0F4C81; text-anchor: middle; }
      .kpi-lbl { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 18px; fill: #475569; text-anchor: middle; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">偏置特性与压坯密度 ｜ DC BIAS &amp; COMPACTED DENSITY</text>
  <text x="60" y="78" class="title">非晶磁粉芯直流偏置叠加特性与压坯密度实测核验 [Fig 5c, 5e]</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- 3 Density KPI Tiles (h=100) -->
  <g transform="translate(60, 110)">
    <rect x="0" y="0" width="365" height="100" rx="8" fill="#F8FAFC" stroke="#CBD5E1" />
    <text x="182" y="48" class="kpi-num">5.61 g/cm³</text>
    <text x="182" y="80" class="kpi-lbl">FeSiB-SS 磁粉芯压实密度 (800 MPa)</text>

    <rect x="395" y="0" width="365" height="100" rx="8" fill="#F8FAFC" stroke="#CBD5E1" />
    <text x="577" y="48" class="kpi-num">5.58 g/cm³</text>
    <text x="577" y="80" class="kpi-lbl">FeSiBCuNb-SS 磁粉芯压实密度</text>

    <rect x="790" y="0" width="370" height="100" rx="8" fill="#F8FAFC" stroke="#CBD5E1" />
    <text x="975" y="48" class="kpi-num" fill="#DC2626">5.53 g/cm³</text>
    <text x="975" y="80" class="kpi-lbl">FeSi-SS 晶态磁粉芯压实密度</text>
  </g>

  <!-- Left: Compacted Density Physics -->
  <g transform="translate(60, 230)">
    <rect width="560" height="420" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="560" height="48" rx="8" fill="#EFF6FF" />
    <text x="24" y="32" class="card-hdr">微细高球形粉末的高压密实化行为 [Fig 5c]</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="body-bold">● 球形颗粒滑动排布优势：</text>
      <text x="20" y="55" class="body">高球形度粉末在 800 MPa 压力下无摩擦自锁阻碍，</text>
      <text x="20" y="85" class="body">颗粒间滑动顺畅，能够最大化填充模腔缝隙，</text>
      <text x="20" y="115" class="body">获得 5.61 g/cm³ 的高堆积密度（商用粉仅 5.45 g/cm³）。</text>

      <text x="0" y="170" class="body-bold">● 磁性能联动收益：</text>
      <text x="20" y="205" class="body">致密度提升显著提高了磁粉芯的有效饱和磁感应强度，</text>
      <text x="20" y="235" class="body">同时消除了局部微孔洞对磁化域反转的杂散钉扎效应。</text>
    </g>
  </g>

  <!-- Right: DC Bias Capability -->
  <g transform="translate(655, 230)">
    <rect width="565" height="420" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="565" height="48" rx="8" fill="#EFF6FF" />
    <text x="24" y="32" class="card-hdr">直流偏置磁场下磁导率保持特性 [Fig 5e]</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="body-bold">● 100 kHz 下抗偏流能力实测：</text>
      <text x="20" y="55" class="body">随着外加直流磁场由 0 增加至 100 Oe 以上，</text>
      <text x="20" y="85" class="body">FeSiB-SS 磁导率保持平缓下降，表现出优良抗饱和性；</text>
      <text x="20" y="115" class="body">粗粒径粉末与商用粉末则迅速跌落。</text>

      <text x="0" y="170" class="body-bold">● 工程应用价值：</text>
      <text x="20" y="205" class="body">优异的直流偏置叠加特性使其极为适用于</text>
      <text x="20" y="235" class="body">开关电源储能电感、PFC 功率因数校正扼流圈等</text>
      <text x="20" y="265" class="body">承载较大直流偏置工作电流的高频电力电子应用场合。</text>
    </g>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">核验出处：Liu et al., JMPT 333 (2024) 118610, PDF p8 正文与 PDF p9 Fig 5c, 5e ｜ 偏置特性与密度实测</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 18 / 24 (Draft F2)</text>
</svg>'''
    slides.append(("18_f2_06_dc_bias_compacted_density.svg", s18))

    # --- Slide F2-07: 严正辨析：非晶前驱体 vs FINEMET ---
    s19 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .card-hdr { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }
      .label-alert { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #DC2626; }
      .label-blue { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #0369A1; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">物相边界严正辨析 ｜ PRECURSOR VS NANOCRYSTAL</text>
  <text x="60" y="78" class="title">严正辨析：未纳米晶化非晶前驱体粉芯 vs 致密退火态 FINEMET</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Left: Liu2024 实测状态 -->
  <g transform="translate(60, 110)">
    <rect width="560" height="540" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="560" height="48" rx="8" fill="#EFF6FF" />
    <text x="24" y="32" class="card-hdr">Liu2024 实测的 FeSiBCuNb-SS [F005, F008]</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="label-blue">● 热处理状态：</text>
      <text x="20" y="55" class="body">退火温度仅 673 K (400 ℃)，远低于该体系的</text>
      <text x="20" y="85" class="body">第一晶化起始温度 Tx1（通常约 510–540 ℃）；</text>

      <text x="0" y="140" class="label-blue">● 真实微观结构：</text>
      <text x="20" y="175" class="body">XRD 明确保持宽阔弥散馒头峰，为纯非晶态；</text>
      <text x="20" y="205" class="body">完全没有析出 α-Fe(Si) 纳米晶粒，属于非晶前驱体；</text>

      <text x="0" y="260" class="label-blue">● 损耗 70.1 mW/cm³ 的真实物理含义：</text>
      <text x="20" y="295" class="body">在“未经纳米晶化的非晶前驱体”状态下，</text>
      <text x="20" y="325" class="body">添加 Cu/Nb 增大了原子错配与微观异质性，</text>
      <text x="20" y="355" class="body">导致损耗反而略高于基础 FeSiB-SS (59.1 mW/cm³)。</text>
    </g>
  </g>

  <!-- Right: 经典 FINEMET 纳米晶机制 -->
  <g transform="translate(655, 110)">
    <rect width="565" height="540" rx="8" fill="#FFFBEB" stroke="#FCD34D" stroke-width="1.5" />
    <rect width="565" height="48" rx="8" fill="#FEF3C7" />
    <text x="24" y="32" class="label-alert">Yoshizawa 1990 经典 FINEMET 纳米晶机制 [S3, F011]</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="body-bold">● 纳米晶优势源自严格的相变受控：</text>
      <text x="20" y="55" class="body">必须在 540–560 ℃ 狭窄温区进行精密恒温退火；</text>
      <text x="20" y="85" class="body">Cu 元素促进高密度 bcc 相形核；</text>
      <text x="20" y="115" class="body">Nb 元素富集于晶界阻碍晶粒长大，获得约 10 nm 细晶。</text>

      <text x="0" y="170" font-family="'Microsoft YaHei', Arial" font-size="20px" font-weight="bold" fill="#DC2626">● 事实核验严正禁令（红线）：</text>
      <text x="20" y="205" class="body">1. 严禁用 70.1 vs 59.1 论证“FeSiB 优于 FINEMET”，</text>
      <text x="20" y="235" class="body">因为前者根本不是纳米晶 FINEMET！</text>
      <text x="20" y="275" class="body">2. 仅采购该元素原料而未完成受控高温纳米晶化，</text>
      <text x="20" y="305" class="body">绝不能自动获得经典 FINEMET 的超低损耗特性；</text>
      <text x="20" y="345" class="body">3. 本科毕设若无精密控温纳米晶化退火炉，</text>
      <text x="20" y="375" class="body">盲目选用 1K107 无法发挥其预期性能。</text>
    </g>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">核验出处：Yoshizawa et al. (1990) [S3] ｜ Liu et al. (2024) [S1] ｜ 物相态与工艺绑定严禁混淆</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 19 / 24 (Draft F2)</text>
</svg>'''
    slides.append(("19_f2_07_finemet_precursor_boundary.svg", s19))

    # --- Slide F2-08: 介质与原料不可通约性：煤油 vs 水 ---
    s20 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .card-hdr { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }
      .label-alert { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #DC2626; }
      .label-blue { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #0369A1; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">文献实验不可通约性 ｜ INCOMMENSURABILITY CHECK</text>
  <text x="60" y="78" class="title">介质与原料不可通约性：煤油+铸态FePCBSi vs 水+非晶薄带</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Left: Liu2024 JMST Kerosene Study -->
  <g transform="translate(60, 110)">
    <rect width="560" height="540" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="560" height="48" rx="8" fill="#FEE2E2" />
    <text x="24" y="32" class="label-alert">Liu2024 JMST 形成机制论文 (S2) [F009, F010]</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="body-bold">● 电极原料：</text>
      <text x="20" y="55" class="body">铜模铸造 Fe85P9C2B2Si2（at.%）粗大晶态板/棒</text>
      <text x="0" y="105" class="body-bold">● 放电介质：</text>
      <text x="20" y="140" class="body">煤油介质 (Kerosene)，发生裂解渗 C、渗 H</text>
      <text x="0" y="190" class="body-bold">● 放电电流与粒径：</text>
      <text x="20" y="225" class="body">40 A, 60 A, 85 A, 115 A 强电流档位；</text>
      <text x="20" y="255" class="body">对应中位径 D50 为 8.2, 12.5, 17.6, 19.9 μm</text>
      <text x="0" y="305" font-family="'Microsoft YaHei', Arial" font-size="20px" font-weight="bold" fill="#DC2626">● 文本抽取出错警告：</text>
      <text x="20" y="340" class="body">该 PDF 文本层存在将 μm/μs 错抽为 mm/ms 的严重错误，</text>
      <text x="20" y="370" class="body">禁止盲目引用歧义脉宽；且煤油渗碳模型完全不适用水中！</text>
    </g>
  </g>

  <!-- Right: Liu2024 JMPT Water Study -->
  <g transform="translate(655, 110)">
    <rect width="565" height="540" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="565" height="48" rx="8" fill="#EFF6FF" />
    <text x="24" y="32" class="card-hdr">Liu2024 JMPT 条带水放电制粉论文 (S1) [F001–F005]</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="label-blue">● 电极原料：</text>
      <text x="20" y="55" class="body">50 mm 宽、30 μm 厚商业 Fe78Si9B13 非晶薄带</text>
      <text x="0" y="105" class="label-blue">● 放电介质：</text>
      <text x="20" y="140" class="body">高阻去离子水 (Deionized Water)，热分解原位氧化</text>
      <text x="0" y="190" class="label-blue">● 放电工况与粒径：</text>
      <text x="20" y="225" class="body">间隙电压 20 V、单脉冲 1.08–2.52 mJ；</text>
      <text x="20" y="255" class="body">超细中位径 D50 为 3.9, 4.5, 5.0, 5.9 μm</text>
      <text x="0" y="305" class="body-bold">● 事实审查结论：</text>
      <text x="20" y="340" class="body">两篇论文原料状态、放电介质、电流幅值与反应机理</text>
      <text x="20" y="370" class="body">属于两套截然不同的实验，严禁直接拼接参数或跨论文杂交！</text>
    </g>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">核验出处：Liu et al., JMST 170 (2024) [S2] ｜ Liu et al., JMPT 333 (2024) [S1] ｜ 严禁两文混淆拼接</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 20 / 24 (Draft F2)</text>
</svg>'''
    slides.append(("20_f2_08_kerosene_incommensurability.svg", s20))

    # --- Slide F2-09: 高Fe路线外部基准核验：Kubota2011 ---
    s21 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .card-hdr { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }
      .kpi-num { font-family: Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; text-anchor: middle; }
      .kpi-lbl { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 18px; fill: #475569; text-anchor: middle; }
      .label-alert { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #DC2626; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">高Fe体系实测与边界 ｜ HIGH-FE ALLOY BENCHMARK</text>
  <text x="60" y="78" class="title">高Fe路线外部基准核验：Kubota2011 真实参数与DSC温差辨析</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- 3 Parameter KPI Tiles (h=100) -->
  <g transform="translate(60, 110)">
    <rect x="0" y="0" width="365" height="100" rx="8" fill="#F8FAFC" stroke="#CBD5E1" />
    <text x="182" y="48" class="kpi-num">1.85 T</text>
    <text x="182" y="80" class="kpi-lbl">饱和磁感应强度 Bs (Fe85Si2B8P4Cu1)</text>

    <rect x="395" y="0" width="365" height="100" rx="8" fill="#F8FAFC" stroke="#CBD5E1" />
    <text x="577" y="48" class="kpi-num">6.1 A/m</text>
    <text x="577" y="80" class="kpi-lbl">退火态条带矫顽力 Hc (465℃ / 600s)</text>

    <rect x="790" y="0" width="370" height="100" rx="8" fill="#F8FAFC" stroke="#CBD5E1" />
    <text x="975" y="48" class="kpi-num" fill="#0284C7">0.25 W/kg</text>
    <text x="975" y="80" class="kpi-lbl">工频铁损 (50 Hz, 1.5 T 工况)</text>
  </g>

  <!-- Left: Kubota2011 Real Condition -->
  <g transform="translate(60, 230)">
    <rect width="560" height="420" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="560" height="48" rx="8" fill="#EFF6FF" />
    <text x="24" y="32" class="card-hdr">Kubota2011 纳米晶带材核验事实 [F012]</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="body-bold">● 试样物理状态：</text>
      <text x="20" y="55" class="body">纳米晶快淬薄带（Ribbon），不是磁粉芯！</text>
      <text x="0" y="105" class="body-bold">● 退火条件差异保留：</text>
      <text x="20" y="140" class="body">表 1 正文写 465 ℃ / 600 s，图 6 曲线写 460 ℃；</text>
      <text x="20" y="170" class="body">按文献事实各自保留原始状态，不人工擅自拼接。</text>
      <text x="0" y="220" class="body-bold">● 弃用疑点配方：</text>
      <text x="20" y="255" class="body">表内另一 Fe83.3Si4B8P3Cu0.7 配方组分合计仅 99 at.%，</text>
      <text x="20" y="285" class="body">存在原文印刷瑕疵，本报告坚决不予采用。</text>
    </g>
  </g>

  <!-- Right: Critical Physical Boundary -->
  <g transform="translate(655, 230)">
    <rect width="565" height="420" rx="8" fill="#FFFBEB" stroke="#FCD34D" stroke-width="1.5" />
    <rect width="565" height="48" rx="8" fill="#FEF3C7" />
    <text x="24" y="32" class="label-alert">DSC 晶化峰差 ≠ 安全退火窗口！ [F013]</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" font-family="'Microsoft YaHei', Arial" font-size="20px" font-weight="bold" fill="#DC2626">1. 关键热力学概念纠偏：</text>
      <text x="20" y="55" class="body">高Fe配方两次 DSC 放热峰间隔虽 &gt; 130 ℃，</text>
      <text x="20" y="85" class="body">但这只是两次晶化事件的峰值间距；</text>
      <text x="20" y="115" class="body">实测在 600 s 退火下获得 Hc &lt; 10 A/m 的软磁温区</text>
      <text x="20" y="145" class="body">仅为 445–465 ℃（有效工艺温区仅 20 ℃ 狭窄窗口）！</text>

      <text x="0" y="200" font-family="'Microsoft YaHei', Arial" font-size="20px" font-weight="bold" fill="#DC2626">2. 跨量纲跨工况严正禁令：</text>
      <text x="20" y="235" class="body">严禁把 50 Hz/1.5 T 下的带材铁损 (0.25 W/kg)</text>
      <text x="20" y="265" class="body">与 100 kHz/50 mT 下的粉芯损耗 (mW/cm³) 放在同表混排；</text>
      <text x="20" y="295" class="body">两者物理量纲、测试频率与磁通密度完全不可比！</text>
    </g>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">核验出处：Kubota et al., J Alloys Compd 509S (2011) S416-S419 [S4], Table 1 与 Fig 3 ｜ 严禁跨工况排名</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 21 / 24 (Draft F2)</text>
</svg>'''
    slides.append(("21_f2_09_high_fe_kubota2011_facts.svg", s21))

    # --- Slide F2-10: 快速退火反例：Li2021 ---
    s22 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .card-hdr { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }
      .kpi-num { font-family: Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; text-anchor: middle; }
      .kpi-lbl { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 18px; fill: #475569; text-anchor: middle; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">快速退火与装备依赖 ｜ FAST ANNEALING EQUIPMENT</text>
  <text x="60" y="78" class="title">高Fe退火窗口反例：Li2021 12s 超快加热与专用装备依赖度</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- 3 Parameter KPI Tiles (h=100) -->
  <g transform="translate(60, 110)">
    <rect x="0" y="0" width="365" height="100" rx="8" fill="#F8FAFC" stroke="#CBD5E1" />
    <text x="182" y="48" class="kpi-num">1.87 T</text>
    <text x="182" y="80" class="kpi-lbl">高Fe快退火带材 Bs (Fe85.5B10Si2P2C0.5)</text>

    <rect x="395" y="0" width="365" height="100" rx="8" fill="#F8FAFC" stroke="#CBD5E1" />
    <text x="577" y="48" class="kpi-num">12 秒</text>
    <text x="577" y="80" class="kpi-lbl">专用快速接触加热保温时间</text>

    <rect x="790" y="0" width="370" height="100" rx="8" fill="#F8FAFC" stroke="#CBD5E1" />
    <text x="975" y="48" class="kpi-num" fill="#15803D">470–520 ℃</text>
    <text x="975" y="80" class="kpi-lbl">有效退火温区 (宽达 50 ℃ 窗口)</text>
  </g>

  <!-- Left: Innovation Counterexample -->
  <g transform="translate(60, 230)">
    <rect width="560" height="420" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="560" height="48" rx="8" fill="#EFF6FF" />
    <text x="24" y="32" class="card-hdr">高Fe未必“窗口狭窄”的有益反例 [F014]</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="body-bold">● 不含 Cu/Nb 的低成本微合金化设计：</text>
      <text x="20" y="55" class="body">Li et al. (2021) 研发的 Fe85.5B10Si2P2C0.5 合金，</text>
      <text x="20" y="85" class="body">其 DSC 实测温差 ΔTx = Tx2 - Tx1 达 143 ℃；</text>

      <text x="0" y="140" class="body-bold">● 宽退火温区确证：</text>
      <text x="20" y="175" class="body">在 470–520 ℃ 较宽温区内保持 Hc ≈ 12 A/m，</text>
      <text x="20" y="205" class="body">打破了“高Fe体系必然难退火、窗口极窄”的绝对化断言，</text>
      <text x="20" y="235" class="body">证实具体微观成分调控可以拓展热力学窗口。</text>
    </g>
  </g>

  <!-- Right: Rigorous Equipment Limitations -->
  <g transform="translate(655, 230)">
    <rect width="565" height="420" rx="8" fill="#FFFBEB" stroke="#FCD34D" stroke-width="1.5" />
    <rect width="565" height="48" rx="8" fill="#FEF3C7" />
    <text x="24" y="32" class="card-hdr" fill="#DC2626">装备强约束与本科不可行性核定 [F015]</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" font-family="'Microsoft YaHei', Arial" font-size="20px" font-weight="bold" fill="#DC2626">1. 严苛的专用秒级快热装备依赖：</text>
      <text x="20" y="55" class="body">该优异性能完全依赖自制传导接触式快退火炉；</text>
      <text x="20" y="85" class="body">若采用实验室普通管式炉慢速退火，晶粒粗化至 &gt;50 nm，</text>
      <text x="20" y="115" class="body">矫顽力剧烈恶化，完全丧失软磁性！</text>

      <text x="0" y="170" font-family="'Microsoft YaHei', Arial" font-size="20px" font-weight="bold" fill="#DC2626">2. 缺乏直接条带放电制粉验证：</text>
      <text x="20" y="205" class="body">该论文仅有甩带与退火数据，目前世界上完全没有</text>
      <text x="20" y="235" class="body">该成分在水介质中放电制粉的任何公开数据；</text>
      <text x="20" y="265" class="body">本科毕设周期内强行引入该成分将面临极高失败风险。</text>
    </g>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">核验出处：Li et al., Materials Today 42 (2021) 49-56 [S5] ｜ 专用快退火装备强依赖事实</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 22 / 24 (Draft F2)</text>
</svg>'''
    slides.append(("22_f2_10_fast_annealing_li2021_counterexample.svg", s22))

    # --- Slide F2-11: 严禁重复计算红线总表 ---
    s23 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .th { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #FFFFFF; text-anchor: middle; }
      .td { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; fill: #1E293B; }
      .td-alert { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #DC2626; }
      .td-id { font-family: Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F4C81; text-anchor: middle; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">独立证据审查红线 ｜ INDEPENDENT EVIDENCE AUDIT</text>
  <text x="60" y="78" class="title">跨工况/跨量纲不可比性核查与独立证据严禁重复计算红线表</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Data Table Container -->
  <g transform="translate(60, 110)">
    <rect width="1160" height="425" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" />
    
    <!-- Table Header (y=0..55) -->
    <rect width="1160" height="55" rx="8" fill="#0F4C81" />
    <text x="60" y="35" class="th">规则</text>
    <text x="240" y="35" class="th">原始直接实测事实</text>
    <text x="540" y="35" class="th">衍生特征或换算属性</text>
    <text x="890" y="35" class="th">绝对禁止的推论红线 (Audit Redlines)</text>

    <!-- Row 1 (y=55..130) -->
    <rect x="0" y="55" width="1160" height="72" fill="#F8FAFC" stroke="#E2E8F0" />
    <text x="60" y="98" class="td-id">R01</text>
    <text x="130" y="98" class="td">能量对应 D50=3.9 μm</text>
    <text x="430" y="98" class="td">D99=12.5 μm 与球形度 99.3%</text>
    <text x="730" y="98" class="td-alert">严禁将 D99/球形度拆为第二项独立成功佐证</text>

    <!-- Row 2 (y=127..202) -->
    <rect x="0" y="127" width="1160" height="75" fill="#FFFFFF" stroke="#E2E8F0" />
    <text x="60" y="172" class="td-id">R02</text>
    <text x="130" y="172" class="td">损耗 Pcv=59.1 mW/cm³</text>
    <text x="430" y="172" class="td">单位等价值 59.1 kW/m³</text>
    <text x="730" y="172" class="td-alert">严禁将单位等价换算宣称为额外复现测点</text>

    <!-- Row 3 (y=202..277) -->
    <rect x="0" y="202" width="1160" height="75" fill="#F8FAFC" stroke="#E2E8F0" />
    <text x="60" y="247" class="td-id">R03</text>
    <text x="130" y="247" class="td">FeSiBCuNb 保持 XRD 宽包</text>
    <text x="430" y="247" class="td">400℃ 退火粉芯 (70.1 mW/cm³)</text>
    <text x="730" y="247" class="td-alert">严禁将该非晶前驱体粉芯篡称为 FINEMET</text>

    <!-- Row 4 (y=277..352) -->
    <rect x="0" y="277" width="1160" height="75" fill="#FFFFFF" stroke="#E2E8F0" />
    <text x="60" y="322" class="td-id">R04</text>
    <text x="130" y="322" class="td">单颗粒 AES 富氧层 40 nm</text>
    <text x="430" y="322" class="td">CAFM 局部高阻断态</text>
    <text x="730" y="322" class="td-alert">严禁将单颗粒典型层厚外推为全样恒定均值</text>

    <!-- Row 5 (y=352..425) -->
    <rect x="0" y="352" width="1160" height="73" fill="#F8FAFC" stroke="#E2E8F0" />
    <text x="60" y="397" class="td-id">R05</text>
    <text x="130" y="397" class="td">带材工频铁损 0.25 W/kg</text>
    <text x="430" y="397" class="td">50 Hz, 1.5 T 工频薄带</text>
    <text x="730" y="397" class="td-alert">严禁与高频粉芯 mW/cm³ 无换算跨工况排序</text>
  </g>

  <!-- Bottom Notice -->
  <g transform="translate(60, 555)">
    <rect width="1160" height="95" rx="8" fill="#F1F5F9" stroke="#94A3B8" />
    <text x="25" y="38" font-family="'Microsoft YaHei', Arial" font-size="20px" font-weight="bold" fill="#0F4C81">学术诚信总结：</text>
    <text x="25" y="72" class="td">宁缺毋滥：资料不足时如实陈述工艺边界与设备依赖，绝不通过重复核算、拼造分数或跨量纲排序迎合形式上的“完备性”。</text>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">核验规范：遵循 tools/AGENTS.md 第一原则与底层风格约束 ｜ 严防数据造假与逻辑套叠</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 23 / 24 (Draft F2)</text>
</svg>'''
    slides.append(("23_f2_11_prohibited_deductions_matrix.svg", s23))

    # --- Slide F2-12: 选型论证全景证据链决策支撑 ---
    s24 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <defs>
    <style>
      .title { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 30px; font-weight: bold; fill: #0F4C81; }
      .tag { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; font-weight: bold; fill: #0284C7; }
      .card-hdr { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 21px; font-weight: bold; fill: #0F4C81; }
      .body-bold { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: bold; fill: #0F172A; }
      .body { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 20px; font-weight: normal; fill: #1E293B; }
      .label-blue { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #0369A1; }
      .label-alert { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 19px; font-weight: bold; fill: #DC2626; }
      .footnote { font-family: 'Microsoft YaHei', Arial, sans-serif; font-size: 15px; fill: #64748B; }
    </style>
  </defs>

  <rect width="1280" height="720" fill="#FFFFFF" />
  <rect x="0" y="0" width="1280" height="5" fill="#0F4C81" />
  <text x="60" y="44" class="tag">选型决策与毕设建议 ｜ STRATEGIC RECOMMENDATIONS</text>
  <text x="60" y="78" class="title">选型论证全景证据链决策支撑与本科实验最小验证闭环</text>
  <image href="../images/buaa_logo.png" x="1050" y="24" width="170" height="42" preserveAspectRatio="xMidYMid meet" />

  <!-- Left: Material Selection Decision (w=560) -->
  <g transform="translate(60, 110)">
    <rect width="560" height="540" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="560" height="48" rx="8" fill="#EFF6FF" />
    <text x="24" y="32" class="card-hdr">成分体系选型综合推荐结论</text>

    <g transform="translate(24, 75)">
      <!-- Tier 1 -->
      <rect x="0" y="10" width="510" height="115" rx="6" fill="#F0FDF4" stroke="#86EFAC" stroke-width="1.5" />
      <text x="18" y="40" class="body-bold" fill="#15803D">【第一优先级 · 首选基准】Fe78Si9B13 (1K101)</text>
      <text x="18" y="70" class="body">● 具有唯一完整的条带水放电制粉与粉芯实测直接证据；</text>
      <text x="18" y="100" class="body">● 100 kHz/50 mT 损耗最低 (59.1 mW/cm³)，原料易购。</text>

      <!-- Tier 2 -->
      <rect x="0" y="145" width="510" height="115" rx="6" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1.5" />
      <text x="18" y="175" class="body-bold" fill="#0F4C81">【第二优先级 · 条件对照】Fe73.5Si13.5B9Cu1Nb3 (1K107)</text>
      <text x="18" y="205" class="body">● 作为非晶前驱体平行对照，验证 Cu/Nb 在未退火态影响；</text>
      <text x="18" y="235" class="body">● 仅在具备精密高温真空退火炉时才尝试纳米晶化。</text>

      <!-- Tier 3 -->
      <rect x="0" y="280" width="510" height="115" rx="6" fill="#FEF2F2" stroke="#FCA5A5" />
      <text x="18" y="310" class="body-bold" fill="#DC2626">【暂缓优先级 · 风险路线】高Fe体系 (FeSiBPCu / FeBPSiC)</text>
      <text x="18" y="340" class="body">● 极度依赖秒级接触式超快退火装备，普通退火晶粒粗化；</text>
      <text x="18" y="370" class="body">● 缺乏水中放电直接证据，本科周期内不建议作为主线。</text>
    </g>
  </g>

  <!-- Right: Minimal Thesis Closed-Loop -->
  <g transform="translate(655, 110)">
    <rect width="565" height="540" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <rect width="565" height="48" rx="8" fill="#E2E8F0" />
    <text x="24" y="32" class="card-hdr">本科毕设最小实验矩阵与表征闭环建议</text>

    <g transform="translate(24, 75)">
      <text x="0" y="20" class="body-bold">1. 严控变量，避免多因素同时震荡：</text>
      <text x="20" y="55" class="body">严格固定 Fe78Si9B13 单一成分与去离子水介质，</text>
      <text x="20" y="85" class="body">单向探索放电电参数（峰值电流、脉宽）对粒度的影响。</text>

      <text x="0" y="140" class="body-bold">2. 本科阶段必做核心表征闭环：</text>
      <text x="20" y="175" class="body">● 激光粒度分析：测定 D50/D90，拟合能量-粒径关系；</text>
      <text x="20" y="205" class="body">● SEM 形貌观察：检验颗粒球化度与表面质量；</text>
      <text x="20" y="235" class="body">● XRD 衍射分析：确认放电后非晶相态是否完整保留。</text>

      <text x="0" y="295" class="body-bold">3. 选做拓展与分阶段停止准则：</text>
      <text x="20" y="330" class="body">若高压模具或振动磁强计资源到位，再进行粉芯压制</text>
      <text x="20" y="360" class="body">与磁性测试；若未到位，以“高球形微粉制备工艺规律”</text>
      <text x="20" y="390" class="body">作为毕业设计的高质量学术收束，不强行编造测试指标。</text>
    </g>
  </g>

  <!-- Footer -->
  <line x1="60" y1="675" x2="1220" y2="675" stroke="#E2E8F0" stroke-width="1" />
  <text x="60" y="698" class="footnote">决策支撑：综合事实库 [F001–F015] ｜ 批次F 候选池 24 页证据集构建完毕</text>
  <text x="1220" y="698" class="footnote" text-anchor="end">Slide 24 / 24 (Draft F2)</text>
</svg>'''
    slides.append(("24_f2_12_f2_strategic_recommendations.svg", s24))

    return slides

def main():
    slides = build_svg_deck()
    print(f"Total slides built: {len(slides)}")

    # Target directories
    proj_dir = r"C:\Users\alone\OneDrive\Desktop\tools\projects\bachelor_F_ppt169_20261101"
    proj_svg_dir = os.path.join(proj_dir, "svg_output")
    out_base = r"C:\Users\alone\OneDrive\Desktop\tools\ppt工程\output\20261101_bachelor-alloy-selection\drafts\F-evidence-charts"
    out_svg_dir = os.path.join(out_base, "svg_output")
    out_prev_dir = os.path.join(out_base, "previews")
    f1_dir = os.path.join(out_base, "F1-powder-evidence")
    f2_dir = os.path.join(out_base, "F2-core-loss-evidence")

    for d in [proj_svg_dir, out_svg_dir, out_prev_dir, f1_dir, f2_dir]:
        os.makedirs(d, exist_ok=True)

    for idx, (fname, content) in enumerate(slides):
        # 1. Project svg_output
        p_path = os.path.join(proj_svg_dir, fname)
        with open(p_path, "w", encoding="utf-8") as f:
            f.write(content)

        # 2. Output svg_output
        o_path = os.path.join(out_svg_dir, fname)
        with open(o_path, "w", encoding="utf-8") as f:
            f.write(content)

        # 3. Output previews (with local image href)
        prev_content = content.replace('href="../images/buaa_logo.png"', 'href="../images/buaa_logo.png"')
        prev_path = os.path.join(out_prev_dir, fname)
        with open(prev_path, "w", encoding="utf-8") as f:
            f.write(prev_content)

        # 4. Split into F1 / F2 decks
        if idx < 12:
            f1_path = os.path.join(f1_dir, fname)
            with open(f1_path, "w", encoding="utf-8") as f:
                f.write(content)
        else:
            f2_path = os.path.join(f2_dir, fname)
            with open(f2_path, "w", encoding="utf-8") as f:
                f.write(content)

    print("All 24 SVG slides successfully written to project and output directories.")

    # Create Interactive HTML Deck Viewer
    html_content = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <title>批次F 候选池：同工艺制粉证据与核验数据图表全景浏览 (24页)</title>
  <style>
    body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Microsoft YaHei", sans-serif; background: #0F172A; color: #F8FAFC; margin: 0; padding: 20px; }
    h1 { font-size: 24px; margin-bottom: 8px; color: #38BDF8; }
    .subtitle { font-size: 14px; color: #94A3B8; margin-bottom: 20px; }
    .nav-tabs { display: flex; gap: 10px; margin-bottom: 20px; }
    .tab-btn { background: #1E293B; border: 1px solid #334155; color: #E2E8F0; padding: 10px 20px; border-radius: 6px; cursor: pointer; font-size: 15px; font-weight: bold; }
    .tab-btn.active { background: #0284C7; border-color: #38BDF8; color: #FFFFFF; }
    .deck-container { display: grid; grid-template-columns: repeat(auto-fill, minmax(600px, 1fr)); gap: 24px; }
    .slide-card { background: #1E293B; border-radius: 8px; padding: 12px; border: 1px solid #334155; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.3); }
    .slide-hdr { display: flex; justify-content: space-between; font-size: 14px; color: #94A3B8; margin-bottom: 8px; font-weight: bold; }
    .slide-frame { width: 100%; aspect-ratio: 16/9; background: #FFFFFF; border-radius: 4px; overflow: hidden; }
    .slide-frame object { width: 100%; height: 100%; display: block; }
  </style>
</head>
<body>
  <h1>批次F 候选池：同工艺制粉证据与核验数据图表全景审查预览</h1>
  <div class="subtitle">北京航空航天大学 ｜ 本科毕设材料选型独立候选池批次F ｜ 24页矢量高清审查总览</div>

  <div class="nav-tabs">
    <button class="tab-btn active" onclick="showDeck('all')">全部候选页 (24页)</button>
    <button class="tab-btn" onclick="showDeck('f1')">Draft F1: 制粉参数与组织相态 (12页)</button>
    <button class="tab-btn" onclick="showDeck('f2')">Draft F2: 粉芯损耗与体系边界 (12页)</button>
  </div>

  <div class="deck-container" id="deckContainer">
'''
    for idx, (fname, _) in enumerate(slides):
        deck_tag = "f1" if idx < 12 else "f2"
        slide_title = fname.replace(".svg", "")
        html_content += f'''
    <div class="slide-card" data-deck="{deck_tag}">
      <div class="slide-hdr">
        <span>Slide {idx+1:02d} / 24 ｜ {fname}</span>
        <span>{'Draft F1' if idx < 12 else 'Draft F2'}</span>
      </div>
      <div class="slide-frame">
        <object data="{fname}" type="image/svg+xml"></object>
      </div>
    </div>'''

    html_content += '''
  </div>

  <script>
    function showDeck(deck) {
      document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
      event.target.classList.add('active');
      document.querySelectorAll('.slide-card').forEach(card => {
        if (deck === 'all' || card.getAttribute('data-deck') === deck) {
          card.style.display = 'block';
        } else {
          card.style.display = 'none';
        }
      });
    }
  </script>
</body>
</html>'''

    html_path = os.path.join(out_prev_dir, "index.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Interactive HTML preview deck created at: {html_path}")

if __name__ == "__main__":
    main()
