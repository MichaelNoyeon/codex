# 多智能体共享配置状态

更新：2026-12-02，Asia/Shanghai。

## 已验证
- Rulesync 43.17.0项目生成与check通过。
- 82项迁移资料：17项进入分发源、65项待适配；另有project-handoff与noyeon-asset-router，共19项分发Skill。
- WorkBuddy：共享读取、实际写回、原生project-handoff Skill加载、新会话读取及文件更新后重新读取通过。
- Antigravity：读取共享文件并返回最新校验码，通过；读取WorkBuddy交接文件并新建自己的任务记录，Codex核对落盘，通过。
- 豆包工作：本地电脑模式读取5份共享文件并返回最新校验码，通过。
- 核对文件：tasks/workbuddy-smoke-test.md（WB-SHARED-001）、tasks/antigravity-smoke-test.md（AG-SHARED-001）。

## 未验证或限制
- Accio：本地读取测试尚未得到有效返回，不能标记通过。
- 豆包：写回与原生Skill自动发现未验证。
- Antigravity：原生全局Skill目录为既有跨盘Junction，Rulesync跳过写入；使用共享项目入口。
- 第二台Windows、Mac尚未在对应设备安装和实测。
- 65项业务Skill仍需逐项适配，不能理解为82项功能均已通过测试。

## 使用与交接
- 参见根目录“以后这样使用.md”和“测试结果.md”。
- 开工读取START-HERE.md，指定项目；收工按project-handoff写入自己的任务文件。
- 跨电脑需提交/推送/拉取；跨工具需重新读取。发布状态以GitHub实际提交为准。
- 最新读取校验码：WB-RELOAD-20261202-K7M4。

## 本地能力库选择与吸收（2026-12-02）
- 当前扫描范围共登记1,575份Skill副本、709份智能体相关配置/说明文件；另登记10,040条下载参考合集的SKILL.md路径，未全量激活。
- 完整源路径、账号私有来源和敏感模式记录留在.local；不随Git同步。
- 新增noyeon-asset-router、asset-search.mjs、共享能力索引和6份经改写的角色卡，按任务选择使用。
- 2项疑似密钥模式命中资产仅本机保留；不输出疑似值、不复制原文。现有原始Skills、智能体定义和备份未覆盖。
- 检索、无结果、参考合集模式、脚本语法及Rulesync check已验证；不代表原始库完成安全或功能审核。
- Codex/AgentsSkills与WorkBuddy已部署新增路由Skill；Antigravity继续通过共享项目入口读取，原生全局目录的跨盘链接限制仍存在。