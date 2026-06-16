---
name: noyeon-alibaba-b2b-product-selection
description: Noyeon Alibaba International Station cosmetic B2B product selection and launch decision system for OEM, ODM, private label, custom formula, packaging customization, trend research, competitor and VoC analysis, formula and compliance screening, factory capability matching, MOQ and margin analysis, A/B/C product grading, and conversion-focused visual planning. Use when evaluating cosmetic product opportunities, choosing products for Alibaba.com, researching ingredients or categories, building a product opportunity report, planning samples or quotations, or preparing B2B listing visuals.
---

# NYXX选品工具

把市场热点转化为适合 Noyeon 工厂、客户和阿里巴巴国际站成交的产品机会。面向品牌商、进口商、分销商、批发商及 Amazon/TikTok 卖家，不按零售消费者逻辑选品。

## 工作原则

- 默认使用中文说明；英文标题、卖点和询盘文案使用自然商务英语。
- 区分已验证事实、分析推断和待确认信息，不虚构数据、认证、配方、成本或工厂能力。
- 使用最新趋势、法规或平台信息时检索并记录来源、链接和采集日期。
- 合规结果仅作为初步风险筛查，不宣称法律意义上的“完全合规”。
- 未经用户确认，不登录后台、不写入 Alibaba 或 OKKI、不发布产品、不发送消息。
- 图片阶段先生成创意简报；正式出图前必须获得用户确认。

## 节省 Token 的阶段执行协议

用户指定读取范围或执行阶段时，本协议优先于后文的完整工作流。

### 1. 锁定读取范围

- 只读取用户明确列出的文件、图片、网页或系统页面。
- 不扫描文件夹，不自动发现相邻文件，不读取未列出的参考资料。
- 同一内容只读取一次；已有足够信息时不重复打开。
- 如果读取范围为空或无法识别，只询问一次需要读取的具体对象，然后停止。

### 2. 锁定本次阶段

- 只执行用户指定的一个阶段，不提前准备或执行后续阶段。
- 后续阶段所需信息只记录为 `data_gaps` 或“下一阶段所需输入”，不在本次展开研究。
- 用户未指定阶段时，默认只执行“阶段 1：项目定义与输入整理”，完成后停止。

### 3. 最多五个主要步骤

每个阶段最多执行以下五类动作：

1. 确认本阶段目标与允许读取范围。
2. 一次性读取指定内容并提取必要事实。
3. 完成本阶段分析或制作。
4. 保存本阶段要求的输出。
5. 简洁汇报结果、风险和文件路径。

不为凑足五步增加无关动作。

### 4. 工具与 Skill 限制

- 只调用完成当前阶段必需的工具。
- 不调用无关 Skill、插件、浏览器或外部平台。
- 只有用户要求最新市场、法规、竞品或网页数据，且网页在允许读取范围内时，才使用浏览器。
- 只有当前阶段明确需要时，才读取 `references/` 中对应的一份规则文件，避免一次加载全部参考资料。

### 5. 停止条件

- 当前阶段输出完成后立即停止。
- 只汇报本阶段结果，不主动执行、预生成或详细规划下一阶段。
- 不以“顺便完成”为理由扩展产品、市场、文案、图片或发品任务。
- 只有用户明确说“直接完整输出”或明确授权连续阶段时，才继续执行多个阶段。

### 推荐任务格式

```text
【读取范围】
只允许读取：[文件、图片或网页]

【执行阶段】
本次只执行第 X 阶段：[阶段内容]

【限制】
- 最多执行 5 个主要步骤
- 不调用无关 Skill、插件或浏览器
- 不重复读取相同内容
- 不扩展需求
- 使用简洁输出

【停止条件】
完成本阶段后立即停止，只汇报结果，不主动开始下一阶段。
```

## 选择执行模式

1. 使用标准模式：分析公开趋势、搜索、电商、社媒、竞品和评论。
2. 使用实战模式：在标准模式基础上，读取用户授权的 Alibaba 后台、OKKI、产品库、配方库和图片银行。
3. 如果内部系统不可用，继续完成公开数据部分，并在 `data_gaps` 中标明缺口，不伪造内部信号。

## 启动项目

获取或合理推断以下信息：

- 产品大类或研究方向
- 目标国家或地区
- 目标买家类型
- 优先功效、成分、形态或价格带
- 标准模式或实战模式
- 已有配方、包材、产品图和真实资质

缺少关键输入且会显著影响结论时，只询问最关键的一个问题。否则先建立项目，使用明确标注的假设继续。

运行：

```powershell
python scripts/initialize_project.py --name "项目名称" --market "目标市场" --buyer "目标买家" --mode standard
```

默认项目根目录为用户桌面的 `Accio_Selection`。可用 `--output-root` 指定其他位置。

## 分阶段执行

详细角色和交接要求见 [references/workflow.md](references/workflow.md) 与 [references/role-guidelines.md](references/role-guidelines.md)。

1. 阶段 1：项目定义与输入整理，写入 `project_config.json`。
2. 阶段 2：趋势与信号初筛，写入 `source_log.json`、`candidate_products.json` 和 `trend_report.json`。
3. 阶段 3：竞品与 VoC 深挖，写入 `competitor_voc.json`。
4. 阶段 4：配方与合规筛查，写入 `formula_compliance_report.json`。
5. 阶段 5：工厂能力、MOQ、成本与利润，写入 `product_data.json`。
6. 阶段 6：五维评分与决策，写入 `decision_report.json` 和 `final_opportunity_report.md`。
7. 阶段 7：仅为确认推进的产品生成 `creative_brief.json` 和 `creative_brief.md`。
8. 阶段 8：用户确认后生成图片；用户另行授权后再准备发品或客户跟进。

默认一次只执行一个阶段。不要因为完整工作流列出了后续阶段而自动连续执行。

## 确认节点

- 节点一：候选方向初筛完成后，确认需要深入研究的方向。
- 节点二：A/B/C 决策完成后，确认开发、打样或暂缓。
- 节点三：创意简报完成后，确认是否正式生成 10 张图片。

用户明确要求“直接完整输出”时，可连续完成节点一和节点二；正式生成图片仍需确保真实产品、标签、资质和素材边界明确。

## 评分与风险

读取 [references/scoring-rules.md](references/scoring-rules.md)。总分 100：

- 市场机会：25
- 竞争差异化：20
- 利润与执行：25
- Noyeon 店铺适配：20
- 素材可表达度：10

运行：

```powershell
python scripts/calculate_decision_score.py --input path\to\score_input.json --output path\to\decision_report.json
```

存在重大合规、知识产权、真实性或不可生产风险时，不得评为 A 级。

## 校验输出

JSON Schema 位于 `references/schemas/`。完成报告后运行：

```powershell
python scripts/validate_reports.py path\to\project
```

校验失败时先修复字段和类型，再输出最终结论。不得为了通过校验而编造缺失事实；未知内容使用 schema 允许的 `null`、空数组或 `data_gaps`。

## 视觉与合规边界

- 合规与宣称规则见 [references/compliance-rules.md](references/compliance-rules.md)。
- 10 张国际站图片的结构和真实性规则见 [references/visual-rules.md](references/visual-rules.md)。
- 产品统一使用 `NOYEON` 标签，仅在用户授权且素材真实时使用。
- 不展示第三方 Logo、仿制包装、虚构证书、虚构测试数据或未经确认的工厂能力。

## 最终汇报

用简洁中文说明：

- 最终等级与总分
- 是否建议推进
- 三个核心理由
- 最大风险与数据缺口
- 建议的下一步动作
- 已生成文件的绝对路径
