---
name: noyeon-alibaba-ops-dashboard
description: "Use when the user asks for 阿里国际站运营看板, 近7天运营看板, 店铺流量分析, 产品负责人运营复盘, 关键词看板, or a Chinese management dashboard based on Alibaba International Station backend data. This version is optimized for accounts without full P4P report permission. Read Alibaba backend pages only. Default to the last 7 days or the nearest available weekly view. Focus on store overview, employee analysis, store traffic, product performance, keyword traffic, and breakdown by product owner. Do not modify backend settings, bids, budgets, or listings."
---

# 阿里国际站运营看板

## 目标

为“没有完整 P4P 报表权限”的阿里国际站账号，输出一份可执行的近 7 天运营看板。

默认重点：

- 店铺整体表现
- 店铺流量结构
- 产品表现
- 引流关键词
- 按产品负责人拆解
- 本周动作建议

## 当前模式

默认使用 `No-P4P-Permission Dashboard`。

这意味着：

- 不依赖直通车报告页作为必需前提
- 优先使用已验证可读的后台页面
- 如某些营销字段只能在产品页或关键词页看到，则按“代理指标”输出

## 默认流程

1. 打开阿里国际站后台并引导登录。
2. 进入近 7 天或后台最接近的周口径。
3. 依次读取员工分析、店铺分析、产品参谋、选词参谋、商品管理。
4. 统一按“产品负责人”归属产品数据。
5. 输出表格加结论型管理看板。

执行细则见：

- `references/execution-playbook.md`
- `references/page-checklist.md`
- `references/normalization-rules.md`

## 已验证可读页面

优先读取以下页面：

- 员工分析：`https://data.alibaba.com/account/account`
- 店铺分析：`https://data.alibaba.com/traffic/overview`
- 产品参谋：`https://data.alibaba.com/product/overview`
- 选词参谋：`https://data.alibaba.com/traffic/keyword`
- 商品管理：`https://hz-productposting.alibaba.com/product/products_manage.htm#/product/online`

当前账号下，P4P 相关页面若提示无权限：

- 不中断整份看板
- 自动降级为无 P4P 权限版
- 在待人工确认事项中记录权限限制

## 统一口径

- 默认时间范围：近 7 天
- 若后台页面只提供周视图，则使用“最近一周 / 当前周”作为替代口径
- 默认拆解维度：产品负责人
- 默认语言：中文
- 默认输出：管理看板，不贴长原始表
- 默认只读：不修改后台设置

如页面口径不是自然日近 7 天，必须明确标注：

`当前页面为周口径，非自然日近7天。`

如负责人字段缺失，标记：

`当前信息不足，不能直接确认。`

## 可执行读取顺序

每次执行都按下面顺序：

1. 登录后台
2. 统一时间范围
3. 读取员工分析
4. 读取店铺分析
5. 读取产品参谋
6. 读取选词参谋
7. 读取商品管理
8. 做产品与负责人归属合并
9. 输出管理看板

如果 P4P 页面可访问，可追加读取：

10. P4P 总览
11. P4P 商品 / 关键词 / 计划

如果 P4P 页面不可访问，继续执行，不报错中断。

## 必抓数据

### 店铺层

- 店铺访客数
- 店铺浏览量
- 人均浏览量
- 人均访问时长
- 店铺 TM 咨询人数
- 店铺询盘人数
- 页面类型分布

### 员工层

- 账号
- 产品数
- 有效产品数
- 产品搜索曝光
- 产品搜索点击
- 询盘
- TM 咨询客户数
- 极速回复率
- 及时回复率
- 平均回复时间

员工排序规则固定为：

1. 点击到询盘转化率
2. 曝光到询盘转化率

如果两者都相同，再按询盘数排序。

### 产品层

- Product ID
- 产品名
- 产品负责人
- 搜索曝光次数
- 搜索点击次数
- 访问人数
- 询盘人数
- 询盘个数
- 近90天商机人数
- 月曝光量

### 关键词层

- 关键词
- 搜索曝光次数
- 点击量
- 点击率
- 外贸直通车曝光
- 外贸直通车点击次数
- Top10 平均曝光
- Top10 平均点击
- 关键词指数
- 卖家规模指数

详细定义见 `references/metric-definition.md`。

## 必做分析

必须识别：

- 高曝光低点击产品
- 高点击低询盘产品
- 高曝光零询盘产品
- 高流量负责人但转化弱
- 低流量高询盘产品
- 高潜引流关键词
- 有自然流量但商品承接弱
- 数据有值但负责人不清

如果看到了关键词页里的“外贸直通车曝光 / 点击次数”，可补充写：

- 有投放痕迹关键词
- 有投放但点击弱关键词

但不要伪装成完整 P4P 报表。

## 输出结构

默认按以下结构输出：

1. 店铺总览
2. 员工表现总览
3. 店铺流量总览
4. 产品榜单
5. 引流关键词重点
6. 产品负责人拆解
7. 本周动作建议
8. 待人工确认事项

格式参考 `assets/output-template.md`。

## 强制输出规则

- 所有产品表格都必须体现 `Product ID`
- 如果页面可见产品链接或产品 ID，则优先输出稳定产品 ID
- 如果某产品暂时抓不到 ID，必须标记：`Product ID 待人工确认`

## 输出限制

- 默认只输出核心表格和结论
- 榜单默认 Top 5
- 每位负责人默认只写 3 条判断
- 不粘贴整页原始表
- 不展开冗长方法论

## 页面读取原则

- 只读取与本次看板相关的核心字段
- 同一字段优先采用后台原始口径
- 不自己臆造缺失值
- 表格可直接复制时，优先复制表格文本
- 页面可导出时，优先导出当前筛选结果
- 如表格行数过大，优先抓 Top 行和异常行

## 负责人拆解规则

统一按产品负责人拆解，不按子账号操作人拆解。

优先级：

1. 产品参谋中的负责人字段
2. 商品管理页中的负责人字段
3. 人工确认待补

如果一个产品出现多人协作，默认只算主负责人；如果主负责人无法确认，放入待确认事项。

## 推荐标签

可为产品自动打以下标签：

- 引流款
- 转化款
- 高曝光低点击款
- 高点击低询盘款
- 待优化承接款

## 输出风格

默认用中文输出。

优先写：

- 结论
- 风险
- 可执行动作

少写：

- 术语解释
- 冗长背景
- 与动作无关的描述

## 资源文件

- 指标定义：`references/metric-definition.md`
- 页面检查清单：`references/page-checklist.md`
- 执行流程：`references/execution-playbook.md`
- 清洗归属规则：`references/normalization-rules.md`
- 页面路径记录：`references/page-route-notes.md`
- 输入模板：`assets/input-template.md`
- 输出模板：`assets/output-template.md`

## 安全规则

- 不修改阿里后台
- 不自动调整出价、预算、计划或商品
- 不虚构缺失数据
- 不代替人工做商业承诺

始终提醒：

`请在外部发布或团队汇报前进行人工审核，尤其是负责人归属、询盘归因、预算判断和优化决策相关内容。`
