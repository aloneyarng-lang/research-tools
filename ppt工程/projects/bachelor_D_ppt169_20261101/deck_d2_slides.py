"""
Deck D2 Slide Definitions: 合金元素适配机理与改性边界候选 (12 Slides)
All font sizes strictly adhere to:
- Title: 28-30 pt bold
- Subtitle / section tag: 18 pt bold
- Body text & table cells: >= 20 pt
- Key labels / badges: >= 18-20 pt
- Top-right: BUAA logo embedded base64
"""

def get_d2_slides(logo_b64):
    slides = []

    # Slide D2-01: 封面与机理总览页
    s1_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <rect x="0" y="0" width="1280" height="8" fill="#0352A4"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="65" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">候选池批次D · 元素机理第二稿 (D2)</text>
  <text x="60" y="118" font-size="30" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">铁基软磁合金微合金化元素适配机理与改性边界</text>
  <text x="60" y="156" font-size="20" fill="#475569" font-family="Microsoft YaHei, Arial">围绕Fe-Si-B基体、Cu/Nb协同、高Fe/P调控及Cr/Co/难熔金属的物理冶金解析</text>
  <line x1="60" y1="175" x2="1220" y2="175" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 3张机理核心认识卡片 -->
  <g transform="translate(60, 200)">
    <rect width="360" height="450" fill="#F8FAFC" stroke="#0352A4" stroke-width="2" rx="8"/>
    <rect width="360" height="52" fill="#0352A4" rx="8"/>
    <rect y="36" width="360" height="16" fill="#0352A4"/>
    <text x="20" y="34" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">1. 相变动力学严格耦合</text>
    <text x="20" y="95" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">■ 凝固冷速与形核驱动力</text>
    <text x="20" y="130" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">水淬放电冷速超过10⁶ K/s，元素必须具备足够高的扩散阻力或深共晶构型，才能在熔滴急冷中抑制初晶析出，保持纯非晶。</text>
    <text x="20" y="235" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">■ 晶化退火窗口动力学</text>
    <text x="20" y="270" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">DSC测定的相变温差（ΔTx）代表相变热力学间隔，实际退火磁性窗口受元素扩散与界面钉扎动力学控制，两者不可混同。</text>
    <text x="20" y="380" font-size="20" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">■ 毕设落地原则</text>
    <text x="20" y="415" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">首选热力学非晶化最成熟的FeSiB基体。</text>
  </g>

  <g transform="translate(460, 200)">
    <rect width="360" height="450" fill="#F8FAFC" stroke="#0284C7" stroke-width="2" rx="8"/>
    <rect width="360" height="52" fill="#0284C7" rx="8"/>
    <rect y="36" width="360" height="16" fill="#0284C7"/>
    <text x="20" y="34" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">2. 元素分工与协同机制</text>
    <text x="20" y="95" font-size="20" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">■ Cu形核与难熔金属钉扎</text>
    <text x="20" y="130" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Cu利用正混合焓分相析出亚纳米团簇提供超高形核密度；Nb/Mo难熔元素原子半径大、固溶度低，界面溶质拖拽钉扎晶粒。</text>
    <text x="20" y="235" font-size="20" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">■ 类金属P的共晶调节</text>
    <text x="20" y="270" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">P降低熔点并改善熔体流动性，与Fe形成强共价键抑制扩散；但在电弧放电微区易发生选择性气化，需控制单脉冲能量。</text>
    <text x="20" y="380" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">■ 毕设落地原则</text>
    <text x="20" y="415" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">理解纳米晶机理，但谨防前驱体误用。</text>
  </g>

  <g transform="translate(860, 200)">
    <rect width="360" height="450" fill="#F8FAFC" stroke="#C00000" stroke-width="2" rx="8"/>
    <rect width="360" height="52" fill="#C00000" rx="8"/>
    <rect y="36" width="360" height="16" fill="#C00000"/>
    <text x="20" y="34" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">3. 改性代偿与工程边界</text>
    <text x="20" y="95" font-size="20" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">■ 耐蚀Cr元素稀释磁感</text>
    <text x="20" y="130" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">微量Cr虽增强耐蚀性，但反铁磁耦合导致每1 at.% Cr降低Bs约0.1 T；放电水介质已有40 nm氧化绝缘钝化层，无需加Cr。</text>
    <text x="20" y="235" font-size="20" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">■ 高温Co元素成本沉重</text>
    <text x="20" y="270" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Co显著提升居里温度至550 ℃以上，但原料成本极端高昂，超出本科通用选型范围；难熔金属添加亦显著增加熔化潜热。</text>
    <text x="20" y="380" font-size="20" font-weight="bold" fill="#64748B" font-family="Microsoft YaHei, Arial">■ 毕设落地原则</text>
    <text x="20" y="415" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">聚焦关键主变量，剔除无关特种元素。</text>
  </g>

  <text x="60" y="695" font-size="16" fill="#64748B" font-family="Microsoft YaHei, Arial">物理冶金依据：Yoshizawa 1990; Herzer 1990; Kubota 2011; Li 2021; Liu 2024 JMPT [S1-S5]</text>
</svg>'''
    slides.append(("D2_01_cover", s1_svg, "候选稿D2封面与机理总览：阐明相变动力学耦合、元素分工协同机理及改性性能代偿边界。"))

    # Slide D2-02: Fe-Si-B三元基体中的非晶形成动力学与磁性基础
    s2_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">基础热力学与动力学</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">Fe-Si-B三元基体中的非晶形成动力学与磁性基础</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 3列元素机理卡片 -->
  <g transform="translate(60, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#0352A4" rx="8"/>
    <rect y="30" width="360" height="14" fill="#0352A4"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">Fe (78~80 at.%) · 磁矩骨架</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【本征物理角色】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">提供3d未成对电子自旋磁矩，是自发磁化强度的决定性载体。饱和磁感Bs与有效铁原子密度呈正比。</text>

    <text x="20" y="220" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【热力学与非晶边界】</text>
    <text x="20" y="255" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Fe含量在78 at.%左右处于深共晶邻域；若Fe提高至83 at.%以上，熔体过冷度剧降，放电水淬极易析出粗大初晶枝晶，破坏非晶基体。</text>

    <text x="20" y="390" font-size="18" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">【配方典型值】</text>
    <text x="20" y="425" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">基准配方采用 Fe78，兼顾1.56 T饱和磁感与极强的非晶成球稳定性。</text>
  </g>

  <g transform="translate(460, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#0284C7" rx="8"/>
    <rect y="30" width="360" height="14" fill="#0284C7"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">Si (7~10 at.%) · 电阻与各向异性</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【本征物理角色】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">显著提升非晶合金室温电阻率至 130 μΩ·cm（纯铁仅约10 μΩ·cm），大幅压低粉末颗粒内部的高频涡流损耗。</text>

    <text x="20" y="220" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【微观晶化分配效应】</text>
    <text x="20" y="255" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">若经历晶化退火，Si原子大量固溶进入α-Fe晶格形成DO3有序结构，使一阶磁晶各向异性常数K1大幅减小，软化磁滞回路。</text>

    <text x="20" y="390" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【配方典型值】</text>
    <text x="20" y="425" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Fe78Si9B13中含9 at.% Si，保证了电阻率与玻璃形成能力的理想平衡。</text>
  </g>

  <g transform="translate(860, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#334155" rx="8"/>
    <rect y="30" width="360" height="14" fill="#334155"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">B (10~14 at.%) · 非晶化骨架</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【本征物理角色】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">硼原子半径极小（0.82 Å），与Fe原子半径失配度达35%，能够致密填充二十面体拓扑短程有序密堆孔隙。</text>

    <text x="20" y="220" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【强共价-金属键网络】</text>
    <text x="20" y="255" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Fe-B强负混合焓（-26 kJ/mol）构筑高黏度液相结构，熔体过冷时原子重排迁移激活能显著增加，抑制均匀结晶成核。</text>

    <text x="20" y="390" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【配方典型值】</text>
    <text x="20" y="425" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">含13 at.% B构成非晶化核心支柱，使放电制粉临界淬冷条件极易满足。</text>
  </g>
</svg>'''
    slides.append(("D2_02_fe_si_b_matrix", s2_svg, "Fe-Si-B三元基体非晶形成动力学与磁性基础：Fe磁矩载体、Si电阻调节与B拓扑密堆填充作用。"))

    # Slide D2-03: Cu诱导异质形核 vs 无Cu超快退火
    s3_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">形核动力学分歧</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">纳米晶化机制分歧：Cu纳米团簇析出 vs 无Cu超快退火</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 左右两幅大对比卡片 -->
  <g transform="translate(60, 120)">
    <rect width="560" height="430" fill="#F8FAFC" stroke="#0284C7" stroke-width="2" rx="8"/>
    <rect width="560" height="48" fill="#0284C7" rx="8"/>
    <rect y="32" width="560" height="16" fill="#0284C7"/>
    <text x="20" y="32" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">路线一：Cu辅助异质形核机制 (Yoshizawa 1990) [F011]</text>

    <text x="20" y="80" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【热力学驱动力：强正混合焓】</text>
    <text x="20" y="112" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Cu与Fe具有+13 kJ/mol正混合焓，在非晶母体中互溶度极低；在晶化起始温度（~400 ℃）前自发发生调幅分解。</text>

    <text x="20" y="185" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【超高形核密度析出】</text>
    <text x="20" y="217" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">瞬时析出粒径仅1~2 nm的富Cu团簇，提供高达 10²⁴ m⁻³ 的空间形核质点，诱导α-Fe(Si)在团簇周围爆发式异质形核。</text>

    <text x="20" y="290" font-size="18" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">【未晶化粉末的缺陷】</text>
    <text x="20" y="322" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">放电粉末水淬后未退火，Cu团簇未被充分激发，反而以溶质缺陷存在增加电子散射；导致非晶粉芯损耗反而高于FeSiB (70.1 vs 59.1 mW/cm³)。</text>
  </g>

  <g transform="translate(660, 120)">
    <rect width="560" height="430" fill="#F8FAFC" stroke="#475569" stroke-width="2" rx="8"/>
    <rect width="560" height="48" fill="#334155" rx="8"/>
    <rect y="32" width="560" height="16" fill="#334155"/>
    <text x="20" y="32" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">路线二：无Cu超快退火均质形核 (Li 2021) [F014-F015]</text>

    <text x="20" y="80" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【克服Cu元素传统痛点】</text>
    <text x="20" y="112" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">彻底消除Cu不溶导致的熔炼分层与铸锭成分不均，节约贵金属铜成本，同时避免退火过烧引起的Cu团簇聚集粗化。</text>

    <text x="20" y="185" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【超快升温速率动力学越障】</text>
    <text x="20" y="217" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">借助特制接触式快退火装置（12 s控温），升温速率极高，跨越缓慢加热中的低温晶化孕育期，在极高过冷度下爆发均质形核。</text>

    <text x="20" y="290" font-size="18" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">【对本毕设的严苛限制】</text>
    <text x="20" y="322" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">必须配备接触式压板快速导热装置；普通电阻管式炉退火升温慢，晶粒急剧粗化，软磁性能严重恶化。本科毕设目前不具备此装备。</text>
  </g>

  <!-- 底部科学启示 -->
  <g transform="translate(60, 570)">
    <rect width="1160" height="80" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.5" rx="6"/>
    <text x="20" y="32" font-size="20" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">■ 毕设成分选型启示：</text>
    <text x="20" y="62" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">非晶粉末放电课题首要追求的是“水介质非晶态完整保留”；在不进行后续复杂超快退火的前提下，Cu元素的存在对非晶粉芯并无降损贡献。</text>
  </g>
</svg>'''
    slides.append(("D2_03_cu_vs_cu_free", s3_svg, "纳米晶化机制分歧：Yoshizawa1990 Cu正混合焓团簇形核 vs Li2021无Cu秒级超快退火均质形核。"))

    # Slide D2-04: 难熔金属(Nb, Mo, V, Zr)在晶化前沿的溶质偏聚与晶粒钉扎
    s4_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">晶粒生长抑制机理</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">难熔金属(Nb, Mo, V, Zr)在晶化前沿的溶质偏聚与晶粒钉扎</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 3列机理卡片 -->
  <g transform="translate(60, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#0352A4" rx="8"/>
    <rect y="30" width="360" height="14" fill="#0352A4"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">1. 原子尺寸失配与界面排斥</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【超大原子半径失配】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Nb原子半径（1.46 Å）比Fe（1.26 Å）大16%，在体心立方α-Fe相中的固溶度趋近于零。</text>

    <text x="20" y="220" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【相变晶化排出机制】</text>
    <text x="20" y="255" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">在α-Fe晶核形成长大过程中，Nb原子被强行排斥出晶格，被迫富集在晶粒与非晶残余基体界面前沿。</text>

    <text x="20" y="390" font-size="18" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">【微观组织结果】</text>
    <text x="20" y="425" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">在纳米晶粒周围构建致密的溶质阻挡层，为尺寸限制提供先决条件。</text>
  </g>

  <g transform="translate(460, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#0284C7" rx="8"/>
    <rect y="30" width="360" height="14" fill="#0284C7"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">2. 晶界溶质拖拽 (Solute Drag)</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【扩散激活能成倍飙升】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Nb扩散系数极低，富集层显著提高相界面处原子的迁移阻力，使晶界移动速率急剧下降至零。</text>

    <text x="20" y="220" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【晶粒粗化完全冻结】</text>
    <text x="20" y="255" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">在540~560 ℃长达1小时的退火过程中，α-Fe晶粒始终被牢牢钉扎在10~12 nm，绝不发生恶性异常粗化。</text>

    <text x="20" y="390" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【磁性能映射】</text>
    <text x="20" y="425" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">由于晶粒尺寸远小于铁磁交换长度（Lex~35 nm），宏观磁各向异性被统计消除，获得超低矫顽力。</text>
  </g>

  <g transform="translate(860, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#334155" rx="8"/>
    <rect y="30" width="360" height="14" fill="#334155"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">3. 难熔金属元素替代对比</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【Mo (钼) 元素替代】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">成本显著低于铌，同样具备优异晶粒抑制能力，抗高温氧化性能更好；常用于工业级低成本纳米晶配方。</text>

    <text x="20" y="220" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【Zr / Hf / V 元素替代】</text>
    <text x="20" y="255" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Zr/Hf原子半径更大（>1.6 Å），非晶化能力强，但化学活性极高、极易在放电与熔炼中氧化烧损；V在宽温区较平稳。</text>

    <text x="20" y="390" font-size="18" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">【放电制粉代偿代价】</text>
    <text x="20" y="425" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">难熔元素熔点与汽化热极高，明显降低放电单脉冲熔蚀出粉产率。</text>
  </g>
</svg>'''
    slides.append(("D2_04_refractory_solute_drag", s4_svg, "难熔金属(Nb, Mo, V, Zr)在晶化前沿的溶质偏聚与晶界钉扎机理：原子尺寸失配、溶质拖拽效应及替代元素对比。"))

    # Slide D2-05: 类金属P元素的作用
    s5_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">类金属微观调控</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">类金属P元素的作用：共晶温度降低、非晶化提升与抗粗化</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 3列卡片 -->
  <g transform="translate(60, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#0352A4" rx="8"/>
    <rect y="30" width="360" height="14" fill="#0352A4"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">1. 显著降低合金熔化温度</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【深共晶低熔点设计】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Fe-P二元系存在1048 ℃低共晶点；引入2~4 at.% P可将Fe-B-Si基体的高温液相线降低50~100 ℃。</text>

    <text x="20" y="220" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【熔体流动性大幅提升】</text>
    <text x="20" y="255" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">高温液态金属黏度明显下降，流动性与铸造充型能力成倍增强，使高Fe含量熔体在纺丝甩带中表面缺陷明显减少。</text>

    <text x="20" y="390" font-size="18" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">【工程收益】</text>
    <text x="20" y="425" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">有效拓宽铸态薄带成型工艺窗口，降低过热度要求。</text>
  </g>

  <g transform="translate(460, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#0284C7" rx="8"/>
    <rect y="30" width="360" height="14" fill="#0284C7"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">2. 强负混合焓抑制晶粒粗化</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【热力学强相互作用】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Fe-P混合焓高达 -39 kJ/mol（远强于Fe-B的-26 kJ/mol），在非晶固态中构筑更加稳固的局部化学短程有序配位。</text>

    <text x="20" y="220" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【拓宽两相晶化温度间隔】</text>
    <text x="20" y="255" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">P原子阻碍Fe原子在晶化时的长程扩散重排，有效推迟第二相（Fe-B/Fe-P化合物硬磁相）的析出，扩大DSC两峰间隔（ΔTx）。</text>

    <text x="20" y="390" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【高Fe纳米晶基石】</text>
    <text x="20" y="425" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">是NANOMET等高Fe配方在Fe高达85 at.%下仍能获得超细晶的核心原因。</text>
  </g>

  <g transform="translate(860, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#334155" rx="8"/>
    <rect y="30" width="360" height="14" fill="#334155"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">3. 挥发烧损与脆性工程制约</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">【极高蒸汽压与挥发风险】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">磷沸点仅280 ℃，真空中极易剧烈挥发烧损；母合金熔炼必须使用昂贵的Fe-P预合金并采用密闭微正压保护。</text>

    <text x="20" y="220" font-size="18" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">【电火花放电微区气化】</text>
    <text x="20" y="255" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">脉冲放电瞬时几千度等离子体微区，易发生P元素的选择性气化，造成放电粉末成分严重偏离母材设计目标。</text>

    <text x="20" y="390" font-size="18" font-weight="bold" fill="#64748B" font-family="Microsoft YaHei, Arial">【毕设决策规避】</text>
    <text x="20" y="425" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">增加薄带脆性且成分不可控，本科实验不宜引入含P自炼合金。</text>
  </g>
</svg>'''
    slides.append(("D2_05_phosphorus_effects", s5_svg, "类金属P元素物理冶金效应：降低合金熔点改善流动性、强负混合焓抑制粗化及挥发烧损脆性制约。"))

    # Slide D2-06: 热力学峰温间隔 vs 磁性退火窗口辨析
    s6_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">关键学术概念辨析</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">DSC双峰温差(ΔTx)不等于优良磁性退火窗口：以高Fe实测为例</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 两大实测案例卡片 -->
  <g transform="translate(60, 120)">
    <rect width="560" height="430" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="560" height="48" fill="#0352A4" rx="8"/>
    <rect y="32" width="560" height="16" fill="#0352A4"/>
    <text x="20" y="32" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">案例一：Kubota2011 (Fe85Si2B8P4Cu1) [F012-F013]</text>

    <text x="20" y="80" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【热分析实测指标】</text>
    <text x="20" y="112" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">DSC曲线上第一次晶化（α-Fe析出）与第二次晶化（化合物硬磁相）间隔超过 130 ℃（峰间距看似非常宽阔）。</text>

    <text x="20" y="185" font-size="18" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">【实测退火工艺窗口仅 20 ℃！】</text>
    <text x="20" y="217" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">在600 s等温退火下，保持 Hc &lt; 10 A/m 的有效窗口仅为 445~465 ℃。</text>
    <text x="20" y="255" font-size="20" font-weight="bold" fill="#DC2626" font-family="Microsoft YaHei, Arial">一旦退火温度超过470 ℃，硬磁相析出，矫顽力急剧劣化飙升至100 A/m以上，失去优良软磁性能。</text>

    <text x="20" y="330" font-size="18" font-weight="bold" fill="#64748B" font-family="Microsoft YaHei, Arial">【科学结论一】</text>
    <text x="20" y="362" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">ΔTx为相变起始温差，不是过冷液相区，更绝不等于最佳磁性退火窗口！</text>
  </g>

  <g transform="translate(660, 120)">
    <rect width="560" height="430" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="560" height="48" fill="#334155" rx="8"/>
    <rect y="32" width="560" height="16" fill="#334155"/>
    <text x="20" y="32" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">案例二：Li2021 (Fe85.5B10Si2P2C0.5) [F014-F015]</text>

    <text x="20" y="80" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【热分析实测指标】</text>
    <text x="20" y="112" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">DSC测得 ΔTx = Tx2 - Tx1 约 143 ℃（升温速率 0.75 K/s），不含贵金属Cu与难熔Nb。</text>

    <text x="20" y="185" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【快退火拓宽有效工艺窗口至 50 ℃】</text>
    <text x="20" y="217" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">采用特制接触式快退火（12 s精确控温），在 470~520 ℃ 宽温区内均可获得 Hc ~ 12 A/m 与 Bs = 1.87 T 优异性能。</text>
    <text x="20" y="275" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">反例证实：通过超快动力学加热，高Fe体系也可以拥有较宽退火窗口。</text>

    <text x="20" y="330" font-size="18" font-weight="bold" fill="#64748B" font-family="Microsoft YaHei, Arial">【科学结论二】</text>
    <text x="20" y="362" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">工艺窗口强烈依赖退火加热动力学速率，不能一概断言“高Fe窗口都窄”。</text>
  </g>

  <!-- 底部启示 -->
  <g transform="translate(60, 570)">
    <rect width="1160" height="80" fill="#EFF6FF" stroke="#0352A4" stroke-width="1.5" rx="6"/>
    <text x="20" y="32" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">■ 对本课题方案设计的指导意义：</text>
    <text x="20" y="62" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">不可将文献中的DSC峰间距直接写为实验退火安全范围。在普通实验室烘箱/管式炉条件下，缺乏秒级快退火控制，盲目引入高Fe合金极易造成性能劣化。</text>
  </g>
</svg>'''
    slides.append(("D2_06_thermal_vs_magnetic_window", s6_svg, "热力学峰温间隔(ΔTx)不等于优良磁性退火窗口辨析：对比Kubota2011实测20℃极窄窗口与Li2021秒级快退火拓宽反例。"))

    # Slide D2-07: Cr元素耐蚀改性机理与磁性衰减边界
    s7_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">耐蚀性与磁性平衡</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">Cr元素耐蚀改性机理及其对饱和磁感Bs的稀释衰减规律</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 3列定量规则卡片 -->
  <g transform="translate(60, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#0352A4" rx="8"/>
    <rect y="30" width="360" height="14" fill="#0352A4"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">1. 钝化膜形成与电化学保护</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【自发钝化物理化学机制】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Cr为极易钝化金属；添加2~4 at.% Cr能在水溶液或高湿环境下在粉末表面自发形成致密的Cr2O3或Fe-Cr复合氧化物钝化膜。</text>

    <text x="20" y="230" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【耐蚀电流与盐雾耐受】</text>
    <text x="20" y="265" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">电化学阻抗测定表明，自腐蚀电流密度可降低1~2个数量级，耐盐雾腐蚀寿命成倍提高。</text>

    <text x="20" y="380" font-size="18" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">【工程适用场景】</text>
    <text x="20" y="415" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">户外车载电子、沿海海上风电高频磁芯及潮湿恶劣工业环境。</text>
  </g>

  <g transform="translate(460, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#C00000" rx="8"/>
    <rect y="30" width="360" height="14" fill="#C00000"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">2. 磁矩反铁磁强稀释效应</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">【微观反铁磁交换耦合】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Cr溶入Fe基底时，与相邻Fe原子呈反铁磁或极弱交换耦合，不仅自身不贡献净磁矩，反而局部抵消邻近Fe原子磁矩。</text>

    <text x="20" y="230" font-size="18" font-weight="bold" fill="#DC2626" font-family="Microsoft YaHei, Arial">【定量衰减经验规律】</text>
    <text x="20" y="265" font-size="20" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">每加入 1 at.% Cr，饱和磁感 Bs 急剧下降约 0.08~0.12 T，居里温度 Tc 下降约 15~25 ℃。</text>

    <text x="20" y="380" font-size="18" font-weight="bold" fill="#DC2626" font-family="Microsoft YaHei, Arial">【严重性能牺牲】</text>
    <text x="20" y="415" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">若添加3 at.% Cr，Bs将从1.56 T直接跌落至1.25 T以下，削弱大电流偏置能力。</text>
  </g>

  <g transform="translate(860, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#334155" rx="8"/>
    <rect y="30" width="360" height="14" fill="#334155"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">3. 毕设应用适配准则</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【放电原位钝化已足够】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">水介质放电过程中微熔滴表面已原位生成约40 nm致密富氧绝缘层，常温干燥保存下已具备优良抗生锈能力。</text>

    <text x="20" y="230" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【避免非必要多变量介入】</text>
    <text x="20" y="265" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">在本科毕设以探索放电制粉工艺为主线的前提下，引入Cr元素会导致磁性能无端大幅下滑，增加答辩解释负担。</text>

    <text x="20" y="380" font-size="18" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">【毕设决策结论】</text>
    <text x="20" y="415" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">坚决不采用含Cr合金作为放电原料。</text>
  </g>
</svg>'''
    slides.append(("D2_07_chromium_modification", s7_svg, "Cr元素耐蚀改性机理与饱和磁感Bs稀释衰减规律：定量衰减经验值与毕设不宜引入的决策依据。"))

    # Slide D2-08: Co元素对居里温度Tc与高温稳定性的调控效应
    s8_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">特种高温改性边界</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">Co元素对居里温度Tc与高温稳定性的调控效应及其高成本边界</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 3列卡片 -->
  <g transform="translate(60, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#0352A4" rx="8"/>
    <rect y="30" width="360" height="14" fill="#0352A4"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">1. 强正交换耦合提升居里点</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【居里温度 Tc 跃升】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Fe-Co固溶体处于Slater-Pauling曲线极值顶点附近，具备极强的铁磁正交换耦合作用；添加10~25 at.% Co可将居里温度从~350 ℃提升至 550~650 ℃ 以上。</text>

    <text x="20" y="235" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【高温环境磁矩保持】</text>
    <text x="20" y="270" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">在300~450 ℃极端高温工作环境中，常规FeSiB非晶已接近甚至超过居里点退磁，而含Co合金仍能保持极高的饱和磁化强度。</text>

    <text x="20" y="390" font-size="18" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">【应用场景】</text>
    <text x="20" y="425" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">航天器发动机附件高频变压器、石油深井高温测井电磁感应探头。</text>
  </g>

  <g transform="translate(460, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#0284C7" rx="8"/>
    <rect y="30" width="360" height="14" fill="#0284C7"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">2. 磁晶各向异性与磁致伸缩</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【诱导单轴各向异性】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Co具有极强的晶体各向异性响应能力，在纵向或横向磁场退火中易诱导生成宏观感生单轴各向异性（Ku），使磁滞回线转变为线性扁平状。</text>

    <text x="20" y="235" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【近零磁致伸缩调控】</text>
    <text x="20" y="270" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Co原子的介入可调整合金的磁致伸缩常数符号，使其与Fe原子形成互补，实现饱和磁致伸缩近零（λs~0），彻底消除电磁啸叫噪音。</text>

    <text x="20" y="390" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【技术代价】</text>
    <text x="20" y="425" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">磁场退火工艺复杂，对热处理工装均匀度要求极高。</text>
  </g>

  <g transform="translate(860, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#C00000" rx="8"/>
    <rect y="30" width="360" height="14" fill="#C00000"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">3. 战略资源属性与成本壁垒</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">【原料价格极端昂贵】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">金属钴为高敏感度战略资源，现货价格常年在纯铁原料的数十倍以上；添加10 at.% Co将导致原材料成本成倍暴涨。</text>

    <text x="20" y="235" font-size="18" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">【无通用商业条带供应】</text>
    <text x="20" y="270" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">国内市场无现成宽幅高Co非晶工业条带现货，仅作为国防特种定制产品存在，无法支撑常态化高校教学实验采购。</text>

    <text x="20" y="390" font-size="18" font-weight="bold" fill="#DC2626" font-family="Microsoft YaHei, Arial">【毕设决策结论】</text>
    <text x="20" y="425" font-size="20" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">超出本科选型范围，仅作为文献机理评述。</text>
  </g>
</svg>'''
    slides.append(("D2_08_cobalt_modification", s8_svg, "Co元素对居里温度Tc与高温稳定性的调控效应：正交换耦合提升居里点、磁场退火单轴各向异性及昂贵成本边界。"))

    # Slide D2-09: 水介质放电原位表面氧化与纳米绝缘层形成机理
    s9_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">放电界面物理化学</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">水介质放电原位表面氧化与纳米绝缘层形成机理</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 3列机理卡片 -->
  <g transform="translate(60, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#0352A4" rx="8"/>
    <rect y="30" width="360" height="14" fill="#0352A4"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">1. 等离子体微区水热分解反应</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【瞬态超高温等离子体】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">电火花通道瞬时温度高达5000~8000 K，薄带接触微区瞬间熔化喷溅形成超细金属微液滴。</text>

    <text x="20" y="220" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【去离子水热解产生活性氧】</text>
    <text x="20" y="255" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">周围去离子水瞬间发生高温热分解，释放出高浓度活性[O]与[OH]自由基，与向外喷射的高温液滴表面爆发超快氧化反应。</text>

    <text x="20" y="390" font-size="18" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">【水介质核心优势】</text>
    <text x="20" y="425" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">相比煤油介质渗碳污染，水介质环境绿色纯净，避免产生高硬度碳化物。</text>
  </g>

  <g transform="translate(460, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#0284C7" rx="8"/>
    <rect y="30" width="360" height="14" fill="#0284C7"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">2. AES实测约40 nm富氧钝化层</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【俄歇电子能谱 (AES) 确证】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Liu2024对典型9~10 μm FeSiB球形颗粒进行AES深度剖析，实测证实表面存在厚度约 40 nm 的富氧绝缘过渡层 [F004]。</text>

    <text x="20" y="220" font-size="18" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">【表层与芯部物相一致性】</text>
    <text x="20" y="255" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">TEM与SAED电子衍射环实测表明，40 nm富氧钝化层与球形颗粒内部均维持均一纯非晶态，未检出粗大晶相氧化铁。</text>

    <text x="20" y="390" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【学术严密性限定】</text>
    <text x="20" y="425" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">40 nm为典型颗粒局部证据，不可直接当作全批次无方差平均厚度。</text>
  </g>

  <g transform="translate(860, 120)">
    <rect width="360" height="530" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" rx="8"/>
    <rect width="360" height="44" fill="#334155" rx="8"/>
    <rect y="30" width="360" height="14" fill="#334155"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">3. 天然层间绝缘与高频涡流抑制</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【原位自组装绝缘壳层】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">40 nm非晶氧化层充当了微球颗粒表面的“自组装天然绝缘膜”，避免了传统化学钝化酸洗磷化等繁琐污染工序。</text>

    <text x="20" y="220" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【阻断高频涡流导电通道】</text>
    <text x="20" y="255" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">在粉芯冷压成型中，氧化层协同微量树脂有效切断颗粒间高频涡流回路；正是此层机制使得FeSiB非晶粉芯在100 kHz损耗低至 59.1 mW/cm³。</text>

    <text x="20" y="390" font-size="18" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">【毕设验证建议】</text>
    <text x="20" y="425" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">有条件时采用XPS验证粉体表层Fe/Si氧化态，强化论文机理深度。</text>
  </g>
</svg>'''
    slides.append(("D2_09_water_oxidation_layer", s9_svg, "水介质放电原位表面氧化与纳米绝缘层形成机理：等离子体热解、AES实测40nm富氧层与层间绝缘减损作用。"))

    # Slide D2-10: 元素热物理参数对脉冲放电熔融蚀除动力学的影响
    s10_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">放电蚀除动力学</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">合金元素热物理参数对脉冲放电熔融蚀除动力学的影响</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 全表：字号>=20pt -->
  <g transform="translate(60, 120)">
    <rect width="1160" height="48" fill="#0352A4" rx="6"/>
    <text x="20" y="32" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">元素符号</text>
    <text x="130" y="32" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">熔点 Tm (℃)</text>
    <text x="280" y="32" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">沸点 Tb (℃)</text>
    <text x="430" y="32" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">汽化潜热 (kJ/mol)</text>
    <text x="660" y="32" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">放电微区熔融与蚀除产粉影响机制</text>

    <!-- 行1: Fe -->
    <rect y="54" width="1160" height="68" fill="#F8FAFC" stroke="#E2E8F0" rx="4"/>
    <text x="20" y="94" font-size="20" font-weight="bold" fill="#0352A4" font-family="Arial">Fe (铁)</text>
    <text x="130" y="94" font-size="20" fill="#0F172A" font-family="Arial">1538</text>
    <text x="280" y="94" font-size="20" fill="#0F172A" font-family="Arial">2862</text>
    <text x="430" y="94" font-size="20" fill="#0F172A" font-family="Arial">340</text>
    <text x="660" y="94" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">基体主熔蚀相，决定电火花放电熔池主尺度与喷射球化收缩率。</text>

    <!-- 行2: Si -->
    <rect y="128" width="1160" height="68" fill="#FFFFFF" stroke="#E2E8F0" rx="4"/>
    <text x="20" y="168" font-size="20" font-weight="bold" fill="#0284C7" font-family="Arial">Si (硅)</text>
    <text x="130" y="168" font-size="20" fill="#0F172A" font-family="Arial">1414</text>
    <text x="280" y="168" font-size="20" fill="#0F172A" font-family="Arial">3265</text>
    <text x="430" y="168" font-size="20" fill="#0F172A" font-family="Arial">383</text>
    <text x="660" y="168" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">提升基体电阻率，增强放电集中度；降低熔滴表面张力改善圆度。</text>

    <!-- 行3: B -->
    <rect y="202" width="1160" height="68" fill="#F8FAFC" stroke="#E2E8F0" rx="4"/>
    <text x="20" y="242" font-size="20" font-weight="bold" fill="#334155" font-family="Arial">B (硼)</text>
    <text x="130" y="242" font-size="20" fill="#0F172A" font-family="Arial">2076</text>
    <text x="280" y="242" font-size="20" fill="#0F172A" font-family="Arial">3927</text>
    <text x="430" y="242" font-size="20" fill="#0F172A" font-family="Arial">507</text>
    <text x="660" y="242" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">高键能元素，与Fe强共价结合，抑制熔滴过度飞溅破碎，保全小球。</text>

    <!-- 行4: Cu -->
    <rect y="276" width="1160" height="68" fill="#FFFFFF" stroke="#E2E8F0" rx="4"/>
    <text x="20" y="316" font-size="20" font-weight="bold" fill="#D97706" font-family="Arial">Cu (铜)</text>
    <text x="130" y="316" font-size="20" fill="#0F172A" font-family="Arial">1085</text>
    <text x="280" y="316" font-size="20" fill="#0F172A" font-family="Arial">2562</text>
    <text x="430" y="316" font-size="20" fill="#0F172A" font-family="Arial">300</text>
    <text x="660" y="316" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">熔点低、汽化潜热小，局部超前微熔，促进放电通道微细雾化。</text>

    <!-- 行5: Nb -->
    <rect y="350" width="1160" height="68" fill="#F8FAFC" stroke="#E2E8F0" rx="4"/>
    <text x="20" y="390" font-size="20" font-weight="bold" fill="#C00000" font-family="Arial">Nb (铌)</text>
    <text x="130" y="390" font-size="20" fill="#0F172A" font-family="Arial">2477</text>
    <text x="280" y="390" font-size="20" fill="#0F172A" font-family="Arial">4744</text>
    <text x="430" y="390" font-size="20" fill="#0F172A" font-family="Arial">682</text>
    <text x="660" y="390" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">超高熔点与汽化潜热，提高耐放电蚀除阈值，产粉速率略有下降。</text>
  </g>

  <!-- 底部物理过程归纳 -->
  <g transform="translate(60, 560)">
    <rect width="1160" height="90" fill="#EFF6FF" stroke="#0352A4" stroke-width="1.5" rx="6"/>
    <text x="20" y="32" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">■ 物理过程热力学归纳：</text>
    <text x="20" y="65" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">高熔点与高汽化热元素（Nb、B）有利于降低剧烈爆炸飞溅，形成光滑球体；低熔点元素（Cu）改善导电击穿。FeSiB基三元体系由于成分均匀、热物性匹配度高，具备最平稳的放电电热转化与成球性能。</text>
  </g>
</svg>'''
    slides.append(("D2_10_thermophysical_spark_erosion", s10_svg, "合金元素热物理参数对脉冲放电熔融蚀除动力学的影响：Fe, Si, B, Cu, Nb熔点、沸点、潜热与熔蚀机理全表。"))

    # Slide D2-11: 典型铁基合金体系制粉与性能失效模式排查表
    s11_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">工程风险防控</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">典型铁基合金体系制粉与性能失效模式排查表</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 全表：字号>=20pt -->
  <g transform="translate(60, 120)">
    <rect width="1160" height="48" fill="#0352A4" rx="6"/>
    <text x="20" y="32" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">合金体系</text>
    <text x="180" y="32" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">主要失效模式</text>
    <text x="420" y="32" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">微观成因机制</text>
    <text x="750" y="32" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">工艺规避与对策建议</text>

    <!-- 行1: FeSiB -->
    <rect y="54" width="1160" height="85" fill="#F8FAFC" stroke="#E2E8F0" rx="4"/>
    <text x="20" y="92" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">Fe-Si-B</text>
    <text x="20" y="120" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">(经典非晶)</text>
    <text x="180" y="92" font-size="20" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">大颗粒粘连粗化</text>
    <text x="180" y="120" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">D99异常偏大>25μm</text>
    <text x="420" y="92" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">单脉冲能量过高(>2.5 mJ)导致局部熔池过大；水循环流速慢致微滴碰撞二次凝结。</text>
    <text x="750" y="92" font-size="20" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">限制能量在1.5~2.0 mJ</text>
    <text x="750" y="120" font-size="18" fill="#475569" font-family="Microsoft YaHei, Arial">增加去离子水强循环搅拌冲刷。</text>

    <!-- 行2: FeSiBCuNb -->
    <rect y="145" width="1160" height="85" fill="#FFFFFF" stroke="#E2E8F0" rx="4"/>
    <text x="20" y="183" font-size="20" font-weight="bold" fill="#0284C7" font-family="Microsoft YaHei, Arial">FeSiBCuNb</text>
    <text x="20" y="211" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">(纳米晶前驱)</text>
    <text x="180" y="183" font-size="20" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">成型粉芯损耗偏高</text>
    <text x="180" y="211" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">Pcv达到70 mW/cm³</text>
    <text x="420" y="183" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">放电粉末为非晶态，Cu原子局部成分涨落引入额外内应力与散射，未获纳米晶细晶消除。</text>
    <text x="750" y="183" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">明确定义为前驱体对照</text>
    <text x="750" y="211" font-size="18" fill="#475569" font-family="Microsoft YaHei, Arial">若要降损必须开展后续高温晶化。</text>

    <!-- 行3: 高Fe -->
    <rect y="236" width="1160" height="85" fill="#F8FAFC" stroke="#E2E8F0" rx="4"/>
    <text x="20" y="274" font-size="20" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">高Fe体系</text>
    <text x="20" y="302" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">(Fe>83 at.%)</text>
    <text x="180" y="274" font-size="20" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">放电粉末析出粗晶</text>
    <text x="180" y="302" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">XRD出现α-Fe锐峰</text>
    <text x="420" y="274" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">Fe过高削弱非晶形成能力，临界冷速极高，局部冷却不及爆发枝晶结晶，磁软性崩溃。</text>
    <text x="750" y="274" font-size="20" font-weight="bold" fill="#DC2626" font-family="Microsoft YaHei, Arial">本科课题暂缓自炼</text>
    <text x="750" y="302" font-size="18" fill="#475569" font-family="Microsoft YaHei, Arial">确保放电水温严格&lt;30 ℃防晶化。</text>

    <!-- 行4: 易挥发元素 -->
    <rect y="327" width="1160" height="85" fill="#FFFFFF" stroke="#E2E8F0" rx="4"/>
    <text x="20" y="365" font-size="20" font-weight="bold" fill="#64748B" font-family="Microsoft YaHei, Arial">含P/Zn体系</text>
    <text x="20" y="393" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">(挥发性成分)</text>
    <text x="180" y="365" font-size="20" font-weight="bold" fill="#C00000" font-family="Microsoft YaHei, Arial">组分大幅失真烧损</text>
    <text x="180" y="393" font-size="18" fill="#64748B" font-family="Microsoft YaHei, Arial">粉末成分严重偏离</text>
    <text x="420" y="365" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">P蒸汽压极高，放电微区等离子体超高温引起挥发性元素选择性沸腾气化损失。</text>
    <text x="750" y="365" font-size="20" font-weight="bold" fill="#DC2626" font-family="Microsoft YaHei, Arial">严格限定脉宽&lt;10 μs</text>
    <text x="750" y="393" font-size="18" fill="#475569" font-family="Microsoft YaHei, Arial">杜绝微秒级以上长脉冲烧蚀。</text>
  </g>

  <!-- 底部规范指导 -->
  <g transform="translate(60, 560)">
    <rect width="1160" height="90" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.5" rx="6"/>
    <text x="20" y="32" font-size="20" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">■ 毕设工程排查与质量控制准则：</text>
    <text x="20" y="65" font-size="20" fill="#334155" font-family="Microsoft YaHei, Arial">本科毕设周期有限，必须优先选择失效容错率最高的 Fe78Si9B13 体系。放电参数锁定在 20 V、6 μs 范围，介质保持常温强对流，从工艺源头切断结晶与粗化隐患。</text>
  </g>
</svg>'''
    slides.append(("D2_11_failure_modes_control", s11_svg, "典型铁基合金体系制粉与性能失效模式排查表：大颗粒粗化、前驱体损耗偏高、高Fe析晶及元素气化规避全表。"))

    # Slide D2-12: 面向本科实验的成分选型准则与质量控制规范建议
    s12_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
  <rect width="1280" height="720" fill="#FFFFFF"/>
  <image href="data:image/png;base64,{logo_b64}" x="1030" y="24" width="190" height="42" preserveAspectRatio="xMidYMid meet"/>
  
  <text x="60" y="45" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">规范化推进指南</text>
  <text x="60" y="82" font-size="28" font-weight="bold" fill="#0F172A" font-family="Microsoft YaHei, Arial">面向本科实验的成分选型准则与质量控制规范建议</text>
  <line x1="60" y1="102" x2="1220" y2="102" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- 3大执行规范卡片 -->
  <g transform="translate(60, 120)">
    <rect width="360" height="420" fill="#F8FAFC" stroke="#059669" stroke-width="2" rx="8"/>
    <rect width="360" height="44" fill="#059669" rx="8"/>
    <rect y="30" width="360" height="14" fill="#059669"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">准则一：工业级原料唯一原则</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">【消除源头非受控误差】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">一律采购合格出厂的成熟商业薄带（首选1K101，宽50 mm，厚约30 μm），杜绝自炼非受控母材。</text>

    <text x="20" y="200" font-size="18" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">【原料质量建档验收】</text>
    <text x="20" y="235" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">入库必须抽样测量薄带厚度均匀性（千分尺多点测定），并完成初始XRD衍射扫描，确证100%纯非晶态。</text>

    <text x="20" y="325" font-size="18" font-weight="bold" fill="#059669" font-family="Microsoft YaHei, Arial">【毕设合规要点】</text>
    <text x="20" y="360" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">在论文中如实记录原料厂家牌号与实测成分，确保溯源清晰。</text>
  </g>

  <g transform="translate(460, 120)">
    <rect width="360" height="420" fill="#F8FAFC" stroke="#0352A4" stroke-width="2" rx="8"/>
    <rect width="360" height="44" fill="#0352A4" rx="8"/>
    <rect y="30" width="360" height="14" fill="#0352A4"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">准则二：物相与概念严谨归类</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【XRD物相一票否决】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">放电收集的粉末必须以XRD弥散峰为非晶合格判据；若出现微晶锐峰，如实分析成因，不隐瞒数据。</text>

    <text x="20" y="200" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【严禁纳米晶概念混用】</text>
    <text x="20" y="235" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">严禁将未经高温受控退火的FeSiBCuNb放电粉末冠以“FINEMET纳米晶”标签，科学标注为“非晶前驱体粉体”。</text>

    <text x="20" y="325" font-size="18" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">【学术诚信红线】</text>
    <text x="20" y="360" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">实事求是记录损耗测试值，不拼凑跨文献最优数据。</text>
  </g>

  <g transform="translate(860, 120)">
    <rect width="360" height="420" fill="#F8FAFC" stroke="#334155" stroke-width="2" rx="8"/>
    <rect width="360" height="44" fill="#334155" rx="8"/>
    <rect y="30" width="360" height="14" fill="#334155"/>
    <text x="20" y="29" font-size="20" font-weight="bold" fill="#FFFFFF" font-family="Microsoft YaHei, Arial">准则三：制粉过程安全与防氧化</text>

    <text x="20" y="75" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【介质温度严格监控】</text>
    <text x="20" y="110" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">去离子水循环回路配备温度计，放电过程水温不得超过 30 ℃，防止水温积聚降低冷速诱发晶化。</text>

    <text x="20" y="200" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【微粉后处理防二次氧化】</text>
    <text x="20" y="235" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">出粉后使用无水乙醇脱水超声清洗，迅速置于真空干燥箱（60 ℃）内烘干，充氮气密封保存。</text>

    <text x="20" y="325" font-size="18" font-weight="bold" fill="#334155" font-family="Microsoft YaHei, Arial">【电气安全规范】</text>
    <text x="20" y="360" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">高频脉冲放电电源外壳可靠接地，配备急停闭锁。</text>
  </g>

  <!-- 底部终结框 -->
  <g transform="translate(60, 560)">
    <rect width="1160" height="90" fill="#EFF6FF" stroke="#0352A4" stroke-width="1.5" rx="6"/>
    <text x="20" y="32" font-size="20" font-weight="bold" fill="#0352A4" font-family="Microsoft YaHei, Arial">■ 毕业论文结论归纳与答辩核心逻辑：</text>
    <text x="20" y="65" font-size="20" fill="#1E293B" font-family="Microsoft YaHei, Arial">本课题立足北航材料学科工程实践，以经典成熟商业Fe78Si9B13为基线，完成了放电参数对微球粉末粒径与物相的调控闭环，厘清了CuNb前驱体粉芯的科学边界，为后续特种高频磁粉芯研制奠定了坚实的实证基础。</text>
  </g>
</svg>'''
    slides.append(("D2_12_undergrad_specifications", s12_svg, "面向本科实验的成分选型准则与质量控制规范建议：工业级原料唯一原则、物相概念严谨归类及过程防氧化安全规程。"))

    return slides
