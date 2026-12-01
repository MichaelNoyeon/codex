# 共享能力选择索引

本索引是精选入口；完整本机索引位于 .local/asset-sources.json，未随Git传输。统计与覆盖边界见 migration/harness-inventory/REPORT.md。索引收录不代表安装、授权或功能验证通过。

## 按任务选择

| 任务 | 优先读取 | 原始资料线索 | 执行边界 |
|---|---|---|---|
| 客户需求诊断、销售回复 | agents/sales-controller.md | Antigravity销售总控；Accio客户分层/谈判资料 | 草稿与建议；对外回复需人工审核 |
| 产品主图、详情图和标签素材 | agents/product-visual.md | Antigravity详情图专家；WorkBuddy详情图相关技能 | 原始产品与已核验事实优先，不带入旧MOQ/认证 |
| 阿里商品资料、发布准备与诊断 | agents/platform-operations.md | 本地发布执行/主数据/质检角色；现有发品Skills | Codex准备，Accio核验平台，发布前人工审核 |
| 报价前核验、商业条件与合规 | agents/commercial-review.md | 本地报价核算/合规风控角色 | 不形成未经批准的价格和交期承诺 |
| 规则、Skill、智能体和项目记忆 | agents/knowledge-steward.md | Accio共享进化模板；production-self-audit；project-handoff | 只沉淀确认事实，运行状态需物理证据 |
| 旧产出修订、跨格式交付 | agents/deliverable-review.md | Accio deliverable-revision；WorkBuddy research-summary | 保留用户指定语言、图片、产品身份；实际检查产出 |

角色卡是跨客户端可读的流程参考，不会注册成各产品的原生Agent，也不授予工具/账号权限。

## 检索本机收藏

在本共享根目录运行 `node asset-search.mjs "关键词"`。默认只返回10项，优先共享源及非备份版本。命中结果后才读取相应源文件；不要全量执行或安装。

若需要查大型下载合集，可显式运行 `node asset-search.mjs --library "关键词"`；结果只有未审阅的文件登记，不代表可运行或允许安装。

本机原始资产分为：当前使用、账号/智能体私有、平台托管、历史备份、下载参考合集。多个账号中的相同能力和不同版本均保留来源。大型参考合集仅有文件级登记，尚未审阅其全部内容。

发现疑似密钥的资产不进入共享内容。平台托管组件与原生工具依赖保留在原客户端管理。未迁入的私有资料不通过索引假装为其他电脑已拥有。
