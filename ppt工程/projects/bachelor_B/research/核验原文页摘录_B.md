# 候选稿B：材料体系横向比较 原始文献核验摘录与证据链

本文件记录候选稿B（5–7页成分体系比较PPT）所引用的全部关键实验数据、来源文献、PDF页码、图表号与证据限制，严禁跨工况、跨样品拼接极值。

---

## 1. 核心对比事实：同工艺放电制粉与粉芯实测 (Liu et al., JMPT 2024)

- **文献题录**：Liu et al., *Synthesis of small-sized spherical Fe-based amorphous powders with insulating nanolayer from ribbon electrodes*, Journal of Materials Processing Technology 333 (2024) 118610. DOI: 10.1016/j.jmatprotec.2024.118610.
- **本地PDF路径**：`input/fe-soft-magnetic-composition-research/03-reference-papers/zotero-papers/Liu 等 - 2024 - Synthesis of small-sized spherical Fe-based amorphous powders with insulating nanolayer from ribbon.pdf`
- **核验页码与摘录**：
  1. **原料规格 (PDF p3)**：安泰科技商业非晶薄带 Fe78Si9B13（1K101）与 Fe73.5Si13.5B9Cu1Nb3（1K107前驱体），宽 50 mm、厚 30 μm；另有晶态 Fe94.2Si5.8 硅钢薄带作为对照。
  2. **放电制粉参数 (PDF pp2-3, Table 1)**：去离子水介质，薄带正极，旋转石墨圆柱负极。脉宽 6 μs，放电电压 20 V，电流 9/13/16.5/21 A，单脉冲能量为 1.08/1.56/1.98/2.52 mJ。额定功率 300 W。
  3. **粒径分布调控 (PDF pp4-5, Fig 2, p5正文)**：
     - E = 1.08 mJ: D50 = 3.9 μm, D99 = 12.5 μm
     - E = 1.56 mJ: D50 = 4.5 μm, D99 = 14.3 μm
     - E = 1.98 mJ: D50 = 5.0 μm, D99 = 15.8 μm
     - E = 2.52 mJ: D50 = 5.9 μm, D99 = 17.7 μm
  4. **放电产物物相 (PDF p8正文, Fig 5a)**：在 2.52 mJ 放电能量下，Fe78Si9B13 和 Fe73.5Si13.5B9Cu1Nb3 放电制得的粉末（FeSiB-S 与 FeSiBCuNb-S）XRD 谱线均仅呈现宽弥散非晶衍射峰，无结晶峰。**该状态下的 FeSiBCuNb 粉末为非晶态，绝不能混同为完成纳米晶退火的 FINEMET！**
  5. **粉芯制备与热处理条件 (PDF p3)**：
     - 99 wt.% 合金粉末 + 1 wt.% 热固性酚醛树脂（BR2130），无润滑剂；
     - 800 MPa 冷压成型为环形磁粉芯（外径 9.7 mm，内径 4.8 mm，高 5 mm）；
     - 氮气气氛下 423 K (150 ℃) 保温 1 h，随后 673 K (400 ℃) 保温 1 h。
  6. **有效磁导率 μe (PDF p8正文, 1 kHz)**：
     - FeSiB-SS: 28.2
     - FeSiBCuNb-SS: 28.5
     - FeSi-SS (晶态对照): 20.4
  7. **磁粉芯高频体积损耗 Pcv (PDF p8正文, Fig 5f, 100 kHz, 50 mT)**：
     - FeSiB-SS (非晶): 59.1 mW/cm³ (等价 59.1 kW/m³)
     - FeSiBCuNb-SS (非晶): 70.1 mW/cm³ (等价 70.1 kW/m³)
     - FeSi-SS (晶态): 122.6 mW/cm³
     - 证据意义：在完全相同的条带放电制粉、同一树脂包覆及相同热处理工艺下，FeSiBCuNb 磁粉芯并未体现出损耗优势（70.1 vs 59.1 mW/cm³），说明未退火纳米晶化前 Cu/Nb 添加无法发挥降低损耗的作用。

---

## 2. 高Fe纳米晶体系数据与处理窗口 (Kubota et al., 2011)

- **文献题录**：Kubota, Makino and Inoue, *Low core loss of Fe85Si2B8P4Cu1 nanocrystalline alloys with high Bs and B800*, Journal of Alloys and Compounds 509S (2011) S416–S419. DOI: 10.1016/j.jallcom.2010.11.012.
- **本地PDF路径**：`input/fe-soft-magnetic-composition-research/03-reference-papers/zotero-papers/Kubota 等 - 2011 - Low core loss of Fe85Si2B8P4Cu1 nanocrystalline alloys with high Bs and B800.pdf`
- **核验页码与摘录**：
  1. **成分与性能 (PDF p3/印刷S418, Table 1)**：
     - 合金成分：Fe85Si2B8P4Cu1 (at.%)
     - 退火后平均晶粒尺寸 D = 16 nm
     - 饱和磁感应强度 Bs = 1.85 T，B800 = 1.82 T
     - 矫顽力 Hc = 6.1 A/m
     - 有效磁导率 μe (1 kHz, 0.4 A/m) = 27,000
     - 电阻率 ρ = 0.727 μΩ·m
     - 铁损：W1.5/50 = 0.25 W/kg, W1.7/50 = 0.38 W/kg（工频 50 Hz）
  2. **退火条件与温区 (PDF pp2-3, Fig 3, Fig 4, 正文)**：
     - 退火规范：真空无磁场退火 600 s。
     - DSC 曲线显示两次放热晶化峰（α-Fe 析出与化合物相析出），峰温间隔 ΔTx > 130 ℃。
     - **关键认知纠正**：DSC 两次晶化峰间隔（>130 ℃）不等于最佳软磁退火窗口！在固定 600 s 退火下，矫顽力 Hc < 10 A/m 的有效温区仅为 445–465 ℃（仅约 20 ℃ 窄温区）；高于 475 ℃ 时 B800 发生骤降（PDF p3 Fig 4）。
     - 限制：带材工频数据不可与 100 kHz/50 mT 磁粉芯损耗直接跨状态对比；高Fe高Bs带材尚未在水中放电制粉中验证同等低损耗。

---

## 3. 高Fe无Cu/Nb快退火路线 (Li et al., Materials Today 2021)

- **文献题录**：Li et al., *Design of Fe-based nanocrystalline alloys with superior magnetization and manufacturability*, Materials Today 42 (2021) 49–56. DOI: 10.1016/j.mattod.2020.09.030.
- **本地PDF路径**：`input/fe-soft-magnetic-composition-research/03-reference-papers/additional-papers/Li 等 - 2021 - Design of Fe-based nanocrystalline alloys with superior magnetization and manufacturability.pdf`
- **核验页码与摘录**：
  1. **成分与设计策略 (PDF pp2-4)**：Fe85.5B10Si2P2C0.5 (at.%)，完全去除 Cu、Nb 等重元素，利用甩带快淬引入的原子团簇作为非均质形核核心。
  2. **温区与性能 (PDF pp3-4, Fig 2)**：
     - ΔTx = Tx2 - Tx1 约为 143 ℃；
     - 采用接触式快速热处理（Fast Annealing, FA）：升温速率高，12 s 快速退火即可在 470–520 ℃ 获得低矫顽力（Hc 约 12 A/m）；
     - 优化后饱和磁感应强度 Bs = 1.87 T，有效磁导率 μe (1 kHz) 达 (1.0–2.5)×10⁴；平均晶粒尺寸约 21 nm。
  3. **限制与工艺依赖**：该路线极其依赖自制接触式秒级加热装置（12 s）；普通慢速退火试样晶粒粗化且软磁性急剧恶化。目前无该成分在水介质中放电制粉及粉芯制造的先例。

---

## 4. FINEMET 组织机制溯源 (Yoshizawa and Yamauchi, 1990)

- **文献题录**：Yoshizawa and Yamauchi, *Fe-Based Soft Magnetic Alloys Composed of Ultrafine Grain Structure*, Materials Transactions, JIM 31 (1990) 307–314. DOI: 10.2320/matertrans1989.31.307.
- **机制要点**：
  - 典型成分：Fe73.5Si13.5B9Cu1Nb3 (at.%)。
  - 先获得非晶条带前驱体，再在晶化温度以上（通常 540–560 ℃）进行受控等温退火；
  - Cu 形成亚微观富 Cu 团簇促进 α-Fe 超细形核；Nb 偏析在晶界显著抑制 α-Fe 晶粒长大，最终形成 10~15 nm 的超细晶粒与残余非晶基体双相结构。
  - **核心边界**：未经历特定高温精密退火的放电态粉末仅保持普通非晶态，无法获得 FINEMET 纳晶态的高磁导率与超低损耗。

---

## 5. 合金化改性元素作用机制 (综合教科书与文献基线)

- **Cr (1~3 at%)**：提高自钝化能力与表面化学稳定性，提高电阻率 ρ，减小涡流损耗；但显著稀释 Fe 磁矩，造成 Bs 降低及居里温度 Tc 明显下降。
- **Co**：大幅提高磁交换耦合能与居里温度 Tc，提升高场磁化强度；但材料成本急剧上升，磁致伸缩系数 λs 增大，工艺窗口窄。
- **难熔元素 (Nb, Mo, Zr, W)**：降低晶化驱动力、抑制界面扩散，但显著稀释 Bs 并增加熔炼与放电蚀除难度。
