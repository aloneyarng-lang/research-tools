# Batch F Revision 01: 证据大图来源与数据核验报告

## 一、修订背景与执行边界
根据 `output/20261101_bachelor-alloy-selection/review/round-1100/repair-F.md` 及 `CRITICAL-CORRECTIONS.md` 指令：
1. **保留旧稿**：完整保留原 24 页初稿（`F-evidence-charts/` 原目录），不覆盖、不删除原初稿。
2. **独立重做**：于 `F-evidence-charts/revision_01/` 重新制作 3 张独立核心证据大图。
3. **彻底纠偏**：
   - 彻底删除 Slide 2 中未经核验且与原图不符的密度数值（5.61、5.58、5.53 g/cm³）。
   - 彻底删除非必要且存在歧义的 FeSiB-LS 84.5（原文图示实为 150.3 mW/cm³）数据。
   - Slide 3 严禁绘制伪造的矢量 XRD 曲线，直接裁剪并嵌入 Liu2024 论文 Page 9 Fig. 5(a) 原始高清实验子图（完整保留坐标轴、标尺、曲线与图例）。
   - 严禁出现“保证100%全非晶”、“未析出任何纳米晶”、“极低试错成本”等学术不严谨表述。
   - 明确指出实验中 FeSiBCuNb 为未经退火的**非晶前驱体**状态，而非经受控退火析出纳米晶粒的 FINEMET 状态。
   - 主要正文严格控制在 120 汉字以内，大幅留白，以证据大图为视觉主体。
   - 严格遵循字号规范：标题 40px、正文 28px、轴标签/图例/数值 callout ≥ 24px、来源脚注 20px、右上角北航校徽。

---

## 二、页面数据核实与来源定位

### 1. Slide 1: FeSiB单脉冲放电能量与粉末粒径(D50/D99)实测关联
- **文献出处**：Liu et al., *Synthesis of small-sized spherical Fe-based amorphous powders with insulating nanolayer from ribbon*, Journal of Materials Processing Technology 333 (2024) 118610, pp. 4–5, Table 1 及 Fig. 2.
- **核准实验数据**：
  - 单脉冲放电能量 $E = 1.08\text{ mJ}$ 时：$D_{50} = 3.9\,\mu\text{m}$, $D_{99} = 12.5\,\mu\text{m}$
  - 单脉冲放电能量 $E = 1.56\text{ mJ}$ 时：$D_{50} = 4.5\,\mu\text{m}$, $D_{99} = 14.3\,\mu\text{m}$
  - 单脉冲放电能量 $E = 1.98\text{ mJ}$ 时：$D_{50} = 5.0\,\mu\text{m}$, $D_{99} = 15.8\,\mu\text{m}$
  - 单脉冲放电能量 $E = 2.52\text{ mJ}$ 时：$D_{50} = 5.9\,\mu\text{m}$, $D_{99} = 17.7\,\mu\text{m}$
- **科学说明与定义**：
  - $D_{99}$ 严格定义为粉体累计体积分数达到 99% 的名义粒径，而非粉体中绝对最大单颗粒尺寸。
  - 数据规律明确显示：随单脉冲放电能量降低，放电通道熔蚀液滴尺度明显收缩，能够稳定获得数微米级微细粉末。
  - 剔除了多余的外推拟合、经验公式和先入为主的特定能量强制推荐。

### 2. Slide 2: 同工艺非晶软磁粉芯体积损耗对比 (100 kHz, 50 mT)
- **文献出处**：Liu et al., JMPT 333 (2024) 118610, p. 8, Fig. 5(f).
- **制备与成型工艺参数**：
  - 绝缘层：$1\text{ wt.\%}$ 酚醛树脂包覆；
  - 压制：800 MPa 冷压成型；
  - 退火：高纯 $\text{N}_2$ 保护下，经 $150^\circ\text{C} \times 1\text{ h}$ 初步固化后进行 $400^\circ\text{C} \times 1\text{ h}$ 释应力退火。
- **核准体积损耗数据 ($100\text{ kHz}, 50\text{ mT}$)**：
  - **FeSiB-SS (微细非晶粉芯)**：$59.1\text{ mW/cm}^3$
  - **FeSiBCuNb-SS (非晶前驱体粉芯)**：$70.1\text{ mW/cm}^3$
  - **晶态 FeSi-SS (工业晶态对照组)**：$122.6\text{ mW/cm}^3$
- **纠偏与边界说明**：
  - 剔除了错误且不必要的成型密度数值与 LS 数据。
  - 明确指出各粉体虽然成型与退火工艺相同，但不同材料颗粒级配与压制生坯密度仍有客观物理差异，此损耗对比反映该特定工艺下的粉芯实测损耗排序，不证明成分独立因果关系，亦不否定经过针对性纳米晶化退火优化后的 FINEMET 合金性能。

### 3. Slide 3: 2.52 mJ 放电粉末原始 XRD 衍射谱与非晶态确证
- **文献出处**：Liu et al., JMPT 333 (2024) 118610, pp. 8–9, Fig. 5(a) 及正文描述.
- **图表真实性**：直接提取自论文 PDF 原始位图，未做任何人工重绘或伪造曲线。
- **实验实测结论**：
  - 经 $2.52 \times 10^{-3}\text{ J}$ 较大放电能量制得的 FeSiB 与 FeSiBCuNb 粉末，其 XRD 衍射谱均与母合金条带高度一致，呈现宽阔平缓的弥散馒头峰，未检测到尖锐布拉格衍射峰。
  - 对照组 FeSi 晶态合金粉末与母合金条带则呈现尖锐 bcc 晶相衍射峰。
  - 原文在室温 $\pm 20\text{ kOe}$ 外加磁场下的磁滞回线测试表明，放电制粉后条带与粉末的饱和磁化强度 $M_s$ 基本保持恒定。
  - 严谨声明：该实验中 FeSiBCuNb 处于未退火状态（即非晶前驱体），并未进行常规的纳米晶析出热处理；本证据仅证明电蚀制粉过程保留了母合金非晶态特征，不外推“全能量 100% 非晶”。

---

## 三、文件输出清单
- `svg/01_energy_vs_particle_size.svg`：单脉冲放电能量与粒径实测关联源 SVG
- `svg/02_smc_core_loss_comparison.svg`：同工艺非晶软磁粉芯体积损耗对比源 SVG
- `svg/03_raw_xrd_phase_evidence.svg`：2.52 mJ 原始 XRD 衍射谱与非晶态判定源 SVG
- `previews/01_energy_vs_particle_size.png`：高清渲染预览图（2667×1500）
- `previews/02_smc_core_loss_comparison.png`：高清渲染预览图（2667×1500）
- `previews/03_raw_xrd_phase_evidence.png`：高清渲染预览图（2667×1500）
- `F_evidence_charts_revision_01.pdf`：高质量 3 页矢量合订 PDF
- `data/revision_01_charts_data.csv`：核准数据表
- `images/liu2024_fig5a_xrd.png`：论文原始 Fig. 5(a) 高清子图
- `images/buaa_logo.png`：北航校徽素材
