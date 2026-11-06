# -*- coding: utf-8 -*-
"""
Generate detailed .note.txt files for each slide in Batch E,
explaining slide job, visual carrier, exact fact references, and presenter talking points.
"""

from pathlib import Path

WORKSPACE = Path(r"c:\Users\alone\OneDrive\Desktop\tools")
PROJECT_DIR = WORKSPACE / "projects" / "bachelor_E_ppt169_20261101"
OUTPUT_DIR = WORKSPACE / "output" / "20261101_bachelor-alloy-selection" / "drafts" / "E-mechanism-variants"

NOTES = {
    # Draft E1
    "E1_01_cover": "封面页：明确批次E-1定位为非晶与纳米晶微观组织演化及形核长大机制专题。严格标注北航院系信息及100%核验事实依据[F001-F011]。",
    "E1_02_structure_flow": "框架页：梳理从非晶基态、FINEMET微合金化到相态保持与损耗实测三大逻辑主线。确立'纳米晶优势依赖退火、未退火粉末保持非晶'的核心认知。",
    "E1_03_amorphous_vs_crystalline": "对比页：对比传统晶态合金与非晶态合金的组织与磁性物理差异。指出非晶态无晶界、磁晶各向异性趋零及高电阻率优势，奠定高频降损基础[F001, F008]。",
    "E1_04_finemet_nanocrystal_ram": "机理页：解析FINEMET双相纳米晶组织（10-15nm微晶+富Nb/B非晶基体）及Herzer随机磁各向异性模型（RAM）。强调D<Lex(35nm)时各向异性呈D^6骤降的物理边界。",
    "E1_05_cu_nucleation_mechanism": "机理页：解析Cu元素形核催化机制。Cu与Fe正混合焓(+13 kJ/mol)在退火初期驱动相分离，析出高密度(10^24 m^-3)1-2nm富Cu团簇，提供爆发式形核位点[F011]。",
    "E1_06_nb_grain_growth_inhibition": "机理页：解析Nb元素长大抑制机制。Nb大原子半径与高扩散活化能形成相界面富Nb溶质拖拽层，动力学钉扎阻碍晶界迁移，将晶粒自锁在10-15nm[F011]。",
    "E1_07_dsc_phase_transformation": "热分析页：解析DSC两次相变放热峰物理本质。Tx1为初晶析出，Tx2为硬磁相硼化物析出。严正指出DSC峰温差Delta Tx绝不等于安全退火窗口[F013]。",
    "E1_08_discharge_melting_and_solidification": "工艺机理页：解析水介质条带放电制粉的瞬态熔融与淬冷凝固过程。>10^6 K/s超高冷却速率锁定非晶态，表面自生约40nm富氧绝缘层[F004]。",
    "E1_09_powder_vs_ribbon_phase_retention": "实测证据页：核实Liu 2024 JMPT Fig 5a-b实测事实。2.52 mJ放电粉末XRD均呈现纯非晶弥散馒头峰，Ms与母带持平。严格定性放电粉末为非晶前驱体[F005]。",
    "E1_10_eddy_current_insulation_model": "物理模型页：解析颗粒微米几何断开、40nm自生钝化层与1 wt.%树脂包覆对高频涡流的三级抑制模型。展示非晶粉芯59.1 mW/cm^3优异损耗[F004, F006, F008]。",
    "E1_11_bachelor_experiment_matrix": "实验方案页：给出本科毕设微观表征最小闭环（XRD相态判定+DSC相变温区+SEM粒度分布）。严厉规避轻元素普通EDS定量与盲目高成本TEM陷阱[F003, F010]。",
    "E1_12_summary_mechanisms": "专题总结页：归纳FINEMET前提依赖性、水中放电相态保真性及本科首选Fe78Si9B13选型建议，明确指出可供终稿抽取的黄金页。",

    # Draft E2
    "E2_01_cover": "封面页：明确批次E-2定位为高Fe退火窗口反例与条带/粉末相态多维证据对比专题。标注Kubota 2011、Li 2021与Liu 2024等核心学术依据[F001-F015]。",
    "E2_02_debates_framework": "辨析主线页：确立高Fe退火窗口之辩、FINEMET粉芯损耗之辩与跨物态性能外推之辩三大核心争辩，以实测数据击碎传统经验定式。",
    "E2_03_high_fe_motivation_and_bottleneck": "背景动机页：分析高Fe体系追求Bs>1.8T以替代硅钢的工业动力，剖析非晶形成能力降低与相变重叠导致的传统工艺顾虑。",
    "E2_04_kubota_high_fe_data_and_window": "文献批判页：辨析Kubota 2011真实数据。虽然DSC峰间距Delta Tx>130℃，但在等温退火下保持Hc<10 A/m的实际温区仅有445-465℃(20℃苛刻窗口)[F012, F013]。",
    "E2_05_li2021_wide_window_exception": "反例实证页：展示Li 2021无Cu/Nb高Fe宽窗口突破。Fe85.5B10Si2P2C0.5在12s秒级快退火下实现470-520℃(50℃宽温区)内Hc~12 A/m，优化Bs达1.87T[F014]。",
    "E2_06_li2021_equipment_dependency": "边界约束页：剖析Li 2021宽窗口反例深度依赖自制接触式快速退火专用装备（秒级控温）。常规退火必然粗化失效，警示本科通用实验室切勿照搬[F015]。",
    "E2_07_water_discharge_phase_retention": "相态保持页：详述水介质放电极冷动力学阻断晶化反应实证。Liu 2024中FeSiB与FeSiBCuNb放电后均保持XRD非晶弥散包，绝非退火纳米晶[F001, F005]。",
    "E2_08_powder_core_loss_comparison": "损耗实测页：深度对比Liu 2024同工艺非晶粉芯损耗。实测表明未退火非晶粉芯中FeSiB(59.1 mW/cm^3)损耗优于FeSiBCuNb(70.1)，击碎加Cu/Nb必降损崇拜[F008]。",
    "E2_09_state_separation_ribbon_powder_core": "物态解耦页：彻底解耦致密薄带(mu_e=27000)、独立微粉(40nm绝缘层)与树脂复合粉芯(mu_e~28)三个物理维度，厘清测试条件与气隙物理必然[F007, F012]。",
    "E2_10_literature_evidence_matrix": "全景矩阵页：严格列出FeSiB、FeSiBCuNb、Kubota高Fe与Li高Fe四组典型合金的物态、工艺、物相与性能对照表，字号全部>=20pt[F001-F015]。",
    "E2_11_decision_tree_recommendation": "选型决策页：构建本科毕设清晰决策树。主推Fe78Si9B13基线探索，可选FeSiBCuNb前驱体对比，设立禁止盲目立项高Fe纳米晶退火的风险红线[F001, F008, F015]。",
    "E2_12_assembly_proposals": "拼装建议页：提炼高Fe退火窗口辨析页、同工艺损耗实测对比页与全景对照决策树三项核心推荐页，阐明直接供Codex拼装10页终稿的学术亮点。"
}

# Write note files
for name, note in NOTES.items():
    (PROJECT_DIR / "svg_output" / f"{name}.note.txt").write_text(note, encoding="utf-8")
    (PROJECT_DIR / "notes" / f"{name}.note.txt").write_text(note, encoding="utf-8")
    (OUTPUT_DIR / "sources" / "svg" / f"{name}.note.txt").write_text(note, encoding="utf-8")

print(f"Generated {len(NOTES)} note files.")
