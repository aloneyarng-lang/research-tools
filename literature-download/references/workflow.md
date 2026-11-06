# 操作与来源

本技能从2026-11-03批量检索下载、2026-11-04清理与交接提炼，重新编写为不依赖旧目录的流程。旧版脚本及完整记录归档于桌面 `codex workspace/history/20261103_softmag-acquisition/`，只作历史资料，不重跑旧删除或迁移脚本。

## 文件约定

- `candidates.json`：对象列表；字段包括 id、doi、title、authors、journal、year、abstract、pdf_urls、decision、reason、role、status、path、sha256、downloaded_from、downloaded_at。decision默认为review，未经筛选不下载。
- `pdfs/`：校验后的PDF；文件名为题名片段加标识哈希，兼容Windows，目录索引保留完整题名。
- `catalog.csv`：当前候选与获取状态，UTF-8 BOM，路径相对工作目录。
- `audit.json`：PDF页数、SHA256、首页文字、解析问题；不修改或删除原件。
- `search-log.jsonl`：查询、时间与数量，不记录凭证。

可用直链也可填入候选的 `pdf_url`。对已有题录，只补齐缺失字段，保留原始DOI和原文件名以利核对。

## 检索边界示例

非晶软磁粉末项目优先分体系检索 Fe-Si-B、Fe-B-P、FINEMET、NANOPERM、HITPERM 与 powder/atomization/mechanical alloying/coating/compaction/sintering 的组合。带材、丝材、薄膜、铸造块体不自动等于无用；按当前问题决定是否作为背景，并给出理由。粉末和磁粉芯性能不可混为一谈。

“质量低”需要可指出的内容问题；主题不符、文章类型、重复、文件失效与学术质量要分开。正文成分、单位或工艺自相矛盾可隔离待核验，不能据此武断断言造假。

## 官方接口（2026-11-04核对）

- [OpenAlex认证](https://help.openalex.org/api/authentication/)：支持Authorization Bearer或api_key；跨首个游标页需要key。脚本默认每页最多100，不硬编码旧版200上限。
- [OpenAlex分页](https://help.openalex.org/api/paging/)：游标从`*`开始，使用`meta.next_cursor`；无key不继续翻页。
- [Unpaywall API](https://data.unpaywall.org/products/api)：DOI查询`/v2/:doi`需真实联系邮箱；其旧search接口已退休，检索使用OpenAlex。

运行批量检索前按需再核对官方限制。脚本不请求付费内容下载端点，不创建账号，不主动获取API密钥。
