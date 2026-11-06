---
name: literature-download
description: 按研究范围检索文献、审核候选、下载全文、校验PDF、去重并导出可追溯文献库；适用于批量文献获取和已有下载库补全，不代替全文精读或实验数据提取。
---

# 文献获取与交接

在当前研究项目中运行，输出目录由 `--workdir` 明确指定，不把用户文献写入本技能目录。

## 实际流程

1. 从用户目标和项目资料确定材料体系、样品形态、用途、年份与背景文献边界。数量只是上限，不为凑数扩大范围。材料课题不要把 soft matter、soft computing、地核 core、光纤 core 等当成软磁粉末。
2. 先读 [操作与来源](references/workflow.md)。使用 `scripts/literature.py search` 检索，可重复提交不同细分体系查询；元数据、摘要和下载候选链接写入 `candidates.json`。已有 DOI/题录可按同结构导入，不重复下载。
3. 逐项核对题名和可用摘要，在候选里填写 `decision: include|review|exclude` 与 `reason`。直接相关与方法/综述参考分开标注 `role`。不能只因出现 powder、core、magnetic、review 就保留；不能只因期刊分区或陌生作者就判定低质量。证据不足标 review。撤稿、更正及会议消息不算独立研究。
4. 运行 `download`，仅处理 include。优先元数据中的直链、出版商/机构库，再按 DOI 查询 Unpaywall；用户提供的可访问全文链接也可加入 pdf_urls。不硬编码镜像域名，不自动绕过访问限制，不携带旧项目账号或伪造邮箱。需要机构访问的记入失败清单，由用户现有访问方式处理。
5. 下载到临时文件，检查传输长度、PDF头、页数、密码、解析修复状态和所有页可加载后才记 downloaded。`audit` 对本地PDF检查并导出首页文字；核对标题/DOI与正文首页对应，补充材料附属于正文。扫描件需目视核对。能打开PDF不等于全文对应正确，也不等于已经读过正文。
6. DOI/规范化完整题名用于提示版本组；SHA256只认定字节重复。预印本与期刊版不算两项研究，但不要把不同附件或版本静默删除。导出 catalog.csv、audit.json、失败记录；每篇保留实际URL、时间、SHA256和相对路径。
7. 交给取证项目时，复制并核验哈希、登记稳定ID、交接题录及筛选依据，状态应为 queued。确认目标接收成功后再移动或归档源目录。清理或删除按用户当次授权范围执行。

## 命令

依赖：Python、requests、PyMuPDF。无需模型API。先运行 `python scripts/literature.py --help`。

```powershell
python scripts/literature.py --workdir C:/research/acquisition search --query "Fe Si B amorphous powder core" --limit 100
# 审核 candidates.json 的 decision、reason、role 后：
python scripts/literature.py --workdir C:/research/acquisition download
python scripts/literature.py --workdir C:/research/acquisition audit
```

`OPENALEX_API_KEY` 与 `UNPAYWALL_EMAIL` 从环境读取，不能把值写入技能或提交记录。无 OpenAlex key 时只取首个游标页并明确提示；遇401/403停止该来源，429/5xx最多重试3次，仍失败则保存进度并停止，不无限轮询。`--limit` 是候选数量上限，不能承诺下载成功篇数。

重复运行会验证既有文件并跳过完好的下载；新增候选保留已有审核结果。失败原因和断点均保存在工作目录。交付时分别报告候选数、纳入数、有效PDF数、待核验数和失败数，禁止把“已下载”写成“已实读核实”。
