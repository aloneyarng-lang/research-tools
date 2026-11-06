# Batch F Revision 02: 证据大图第2轮收尾报告

## 一、修订背景与执行边界
根据 `output/20261101_bachelor-alloy-selection/review/round-1200/repair-F-02.md` 指令：
1. **原稿保留**：完整保留原 24 页初稿与 `revision_01` 修订稿，在 `revision_02` 独立交付。
2. **三页精准修正**：
   - **Slide 1**：删除“调低能量可有效收缩熔滴”独立机制推断，调整为“以上为该文4个工况的实测关联”；标题缩为“单脉冲能量与粒径的文献对照”，避免长标题逼近右上角北航校徽。
   - **Slide 2**：修复右侧卡片与底部脚注的边界裁切问题。将右侧卡片左移并加宽（x=830, width=400），严格保留指定正文：“1wt%酚醛，800MPa；N₂下423K×1h、673K×1h。粒径、密度不同，不能归因于成分单一因素。”（不用摄氏换算）。标题与副标题明确为“两种非晶粉芯与晶态FeSi对照”，防止误把全部三组合称非晶。来源脚注彻底删除制作过程评注。
   - **Slide 3**：保留真实 Fig. 5(a) 原始实验谱线并进一步放大。标题更新为“原文XRD：粉末的非晶特征”，不写“确证主体/100%”。彻底删除非必要的定量 Ms 表述。右侧文字严格控制为：“FeSiB与FeSiBCuNb粉末显示非晶弥散特征。不能由含Cu/Nb直接称为纳米晶FINEMET；XRD不能据此给出全样100%非晶。”
3. **交付标准**：仅交付源 SVG、高分辨率预览 PNG、矢量合订 PDF、数据表及溯源说明，不手写 OOXML 简化导出器，PPTX 由 Codex 环境统一编译导出。

---

## 二、页面数据核实与来源定位

### 1. Slide 1: 单脉冲能量与粒径的文献对照
- **文献出处**：Liu et al., JMPT 333 (2024) 118610, pp. 4–5, Table 1 & Fig. 2.
- **实测数据保持**：
  - $E = 1.08\text{ mJ}$: $D_{50} = 3.9\,\mu\text{m}$, $D_{99} = 12.5\,\mu\text{m}$
  - $E = 1.56\text{ mJ}$: $D_{50} = 4.5\,\mu\text{m}$, $D_{99} = 14.3\,\mu\text{m}$
  - $E = 1.98\text{ mJ}$: $D_{50} = 5.0\,\mu\text{m}$, $D_{99} = 15.8\,\mu\text{m}$
  - $E = 2.52\text{ mJ}$: $D_{50} = 5.9\,\mu\text{m}$, $D_{99} = 17.7\,\mu\text{m}$
- **科学说明**：$D_{99}$ 为累计体积分数 99% 的名义粒径，非绝对最大颗粒尺寸；文中标注为该文 4 个工况的实测关联。

### 2. Slide 2: 同工艺软磁粉芯损耗对照 (100 kHz, 50 mT)
- **文献出处**：Liu et al., JMPT 333 (2024) 118610, p. 8, Fig. 5(f).
- **制备与成型工艺参数**：
  - 1 wt.% 酚醛树脂包覆，800 MPa 冷压成型；
  - 高纯 $\text{N}_2$ 保护下 $423\text{ K} \times 1\text{ h}$ 与 $673\text{ K} \times 1\text{ h}$ 两段退火（保持原文绝对温度 K 标定）。
- **核准体积损耗数据 ($100\text{ kHz}, 50\text{ mT}$)**：
  - **FeSiB-SS (微细非晶粉芯)**：$59.1\text{ mW/cm}^3$
  - **FeSiBCuNb-SS (非晶前驱体粉芯)**：$70.1\text{ mW/cm}^3$
  - **晶态 FeSi-SS (工业晶态对照组)**：$122.6\text{ mW/cm}^3$
- **科学说明**：各粉体粒径、生坯密度不同，不能归因于成分单一因素；亦不否定优化退火析出纳米晶的 FINEMET 合金性能。

### 3. Slide 3: 原文XRD：粉末的非晶特征
- **文献出处**：Liu et al., JMPT 333 (2024) 118610, pp. 8–9, Fig. 5(a) 及正文.
- **谱线特征**：
  - FeSiB 与 FeSiBCuNb 粉末均呈现典型非晶弥散馒头峰；
  - 对照组 FeSi 晶态合金呈现尖锐 bcc 衍射峰；
  - 明确指出不能由含 Cu/Nb 直接称为纳米晶 FINEMET；XRD 衍射技术本身不能据此断言全样 100% 非晶。

---

## 三、文件清单
- `svg/01_energy_vs_particle_size.svg`
- `svg/02_smc_core_loss_comparison.svg`
- `svg/03_raw_xrd_phase_evidence.svg`
- `previews/01_energy_vs_particle_size.png`
- `previews/02_smc_core_loss_comparison.png`
- `previews/03_raw_xrd_phase_evidence.png`
- `F_evidence_charts_revision_02.pdf`
- `data/revision_02_charts_data.csv`
- `images/liu2024_fig5a_xrd.png`
- `images/buaa_logo.png`
