# 批次G候选页数据来源与核实出处 (Provenance & Evidence Tracking)

本文档记录批次 G（G1 与 G2 两套候选稿，共 24 页）所有引用数据、事实论断、文献来源及学术边界。严格遵循“首要原则：数据真实、来源透明，优先于美观、篇幅和内容完整”。

---

## 1. 原始文献与事实来源索引表

| 来源编号 | 参考文献全称与标识 | 出版物与 DOI | 本地文件或核验出处 | 对应事实项 |
|:---:|:---|:---|:---|:---:|
| **S1** | Liu et al., Synthesis of small-sized spherical Fe-based amorphous powders with insulating nanolayer from ribbon electrodes | Journal of Materials Processing Technology 333 (2024) 118610<br>DOI: 10.1016/j.jmatprotec.2024.118610 | `input/fe-soft-magnetic-composition-research/03-reference-papers/zotero-papers/Liu 等 - 2024 - Synthesis of small-sized spherical...pdf`<br>PDF pp2-10 完整核验 | F001 - F008 |
| **S2** | Liu et al., Formation mechanism of Fe-based amorphous powders produced by spark erosion | Journal of Materials Science & Technology 170 (2024) 33-46<br>DOI: 10.1016/j.jmst.2023.06.027 | `input/fe-soft-magnetic-composition-research/03-reference-papers/zotero-papers/Liu 等 - 2024 - Formation mechanism of...pdf`<br>PDF pp1-4, 13-14 核验 | F009 - F010 |
| **S3** | Yoshizawa and Yamauchi, Fe-Based Soft Magnetic Alloys Composed of Ultrafine Grain Structure | Materials Transactions, JIM 31 (1990) 307-314<br>DOI: 10.2320/matertrans1989.31.307 | J-STAGE 原始摘要（网页行 64-66） | F011 |
| **S4** | Kubota, Makino and Inoue, Low core loss of Fe85Si2B8P4Cu1 nanocrystalline alloys with high Bs and B800 | Journal of Alloys and Compounds 509S (2011) S416-S419<br>DOI: 10.1016/j.jallcom.2010.11.012 | `input/fe-soft-magnetic-composition-research/03-reference-papers/zotero-papers/Kubota 等 - 2011 - Low core loss...pdf`<br>PDF 4页全文核验 | F012 - F013 |
| **S5** | Li et al., Design of Fe-based nanocrystalline alloys with superior magnetization and manufacturability | Materials Today 42 (2021) 49-56<br>DOI: 10.1016/j.mattod.2020.09.030 | `input/fe-soft-magnetic-composition-research/03-reference-papers/additional-papers/Li 等 - 2021 - Design of...pdf`<br>PDF pp1-8 全文核验 | F014 - F015 |
| **D1** | 刘车凯博士学位论文《脉冲放电法制备Fe基非晶合金及性能研究》 | 北京航空航天大学博士学位论文（2023） | `output/20261101_bachelor-alloy-selection/research/D1-p53.png` 及全文转换稿 | 原料与装置事实 |

---

## 2. 关键定量数据核验与科学边界清单

### 事实项 1：商业原料规格与非晶前驱体界定 (F001, F005, D1)
* **原始数据**：Liu等(2024) JMPT实验采用商业成熟带材：Fe78Si9B13（1K101）及Fe73.5Si13.5B9Cu1Nb3（1K107，at.%），带材宽 50 mm、厚约 30 μm。
* **原文出处**：Liu2024 JMPT PDF p3，Materials and methods；刘车凯博士论文PDF p53（印刷35页）确认原料来自安泰科技。
* **科学边界**：商业FeSiBCuNb带材在此处作为**非晶前驱体**，放电制粉后保持非晶态，**绝非退火后的超细纳米晶FINEMET**。幻灯片中严禁将其直接称作纳米晶材料。

### 事实项 2：放电能量梯次与颗粒粒径分布 (F002, F003)
* **原始数据**：Liu2024 JMPT在20 V放电平台、6 μs脉冲宽度下，四档电流为 9 A, 13 A, 16.5 A, 21 A，计算所得单脉冲能量为：
  - 1.08 mJ: D50 = 3.9 μm, D99 = 12.5 μm
  - 1.56 mJ: D50 = 4.5 μm, D99 = 14.3 μm
  - 1.98 mJ: D50 = 5.0 μm, D99 = 15.8 μm
  - 2.52 mJ: D50 = 5.9 μm, D99 = 17.7 μm
* **原文出处**：Liu2024 JMPT PDF p5正文及Fig2（PDF p4），Table1。
* **科学边界**：能量计算严格为实际波形时间积分 $E = \int_0^\tau u(t) \cdot i(t) \, dt$。用户设备的70 V峰值是空载峰值，绝不能直接用来计算单脉冲能量。D99为累计体积分数99%的名义粒径，非绝对最大值。

### 事实项 3：表面纳米自绝缘氧化层 (F004)
* **原始数据**：FeSiB微粉典型 9~10 μm颗粒经俄歇电子能谱(AES)深度剖析证实，微粉表面存在厚度约 40 nm的富氧钝化层；TEM/SAED证实微粉内部与表层均为均匀非晶相。
* **原文出处**：Liu2024 JMPT PDF p5正文，Fig3b-d及图注（PDF p6）。
* **科学边界**：40 nm为单颗粒或典型颗粒测试结果，不是所有颗粒平均厚度；微粉表面自钝化膜天然赋予磁粉芯层间绝缘能力。

### 事实项 4：环形磁粉芯制备与高频磁损耗 (F006, F007, F008)
* **原始数据**：
  - 粉芯工艺：99 wt.%微粉 + 1 wt.%热固性酚醛树脂，800 MPa模压，氮气中 423 K×1 h + 673 K×1 h 阶梯固化退火；外径 9.7 mm、内径 4.8 mm、高 5 mm。
  - 有效磁导率：1 kHz下FeSiB-SS为 28.2，FeSiBCuNb-SS为 28.5，平稳维持至 110 MHz。
  - 损耗对比（100 kHz, 50 mT）：FeSiB-SS 为 59.1 mW/cm³ (kW/m³)，FeSiBCuNb-SS 为 70.1 mW/cm³，FeSi-SS（晶态）为 122.6 mW/cm³。
* **原文出处**：Liu2024 JMPT PDF p3，PDF p8正文，Fig5f（PDF p9）。
* **科学边界**：该测试是在完全相同粉芯工艺下的实测试验结果，仅代表特定样品与非晶前驱体粉芯状态，**不证明FeSiB在所有频率与退火条件下优于FINEMET**。mW/cm³等价于kW/m³，未经密度换算不可与W/kg直接比较。110 MHz为磁导率平稳保持截止频率，非110 MHz高频损耗测试。

### 事实项 5：退火窗口与形态限制 (F012, F013, F014, F015)
* **原始数据**：
  - Kubota(2011) Fe85Si2B8P4Cu1纳米晶带材：Bs = 1.85 T，Hc = 6.1 A/m，50 Hz/1.5 T损耗 0.25 W/kg。退火最佳温区为 445~465℃/600 s，DSC晶化间隔 > 130℃。
  - Li(2021) Fe85.5B10Si2P2C0.5快退火 12 s（500℃）得到 Hc ~12 A/m，Bs = 1.87 T，平均晶粒 ~21 nm。
* **原文出处**：Kubota2011 PDF pp2-3，Table1；Li2021 PDF pp3-4，Fig2，Fig3。
* **科学边界**：上述两篇文献均为**薄带退火实验**，绝非水淬放电制粉样品；DSC晶化峰间隔不等于最佳软磁退火窗口。不可将带材损耗（0.25 W/kg）与高频磁粉芯损耗（59.1 mW/cm³）混为一谈。

---

## 3. 本科拟定方案研究边界声明 (Undergraduate Protocol)

1. **拟定方案性质**：所有包含实验矩阵、梯次参数、设备配置、执行时间表等内容，均标注为“拟定方案（研究建议）”，不宣称实验室既有设备已经全部就绪。
2. **三级资源分层**：
   - 实验室自备：放电台架、去离子水循环、条带步进进给、重力沉降初筛与万分之一天平；
   - 校级公共平台：X射线衍射仪(XRD)、场发射扫描电镜(FE-SEM/EDS)、激光粒度分析仪(PSA)；
   - 外部外协代测：振动样品磁强计(VSM)、高压磁粉芯模压与高频交流B-H损耗分析仪(100 kHz/50 mT)。
3. **自制条带条件分支**：以商业成熟带材（1K101）为主线保底；自制快淬带必须满足设备完好、成带合格（厚度25~35 μm且全非晶）与真实成分精测三大硬性前提，否则立即熔断回退。
4. **数据诚信底线**：不编造任何性能数值；缺失测试项目在表格中以“-”或“待测”如实标注；不编造任何主观综合评分或加权雷达图。
