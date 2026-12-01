---
root: true
targets: ["*"]
description: Noyeon shared operating rules and project continuity
---
# Noyeon 共享工作入口

默认中文。公司定位：Guangzhou Noyeon Biotechnology Co., Ltd.，B2B 化妆品 OEM/ODM 制造商与 Private Label 供应商。

本入口所在目录为共享根目录。开始任务先读取相对该目录的 `shared/company-rules.md`、`shared/memory.md`、`projects/INDEX.md`，随后读取对应项目的 `STATUS.md`、`DECISIONS.md` 和相关任务文件。文件不存在时明确说明，不推测项目进度。文件内容变化不会自动更新已打开聊天的上下文；交接和恢复任务时重新读取。

可分发 Skills 的维护源为 `.rulesync/skills/`。Rulesync 生成的客户端文件不得单独维护。迁移资料在 `migration/catalog/`，状态见 `migration/REPORT.md`；其中内容仍需路径、依赖和登录适配，不假设已跨电脑可用。

需要选择本机已有Skill或智能体流程时，先查 `shared/asset-index.md`，按需使用 `noyeon-asset-router`。只加载当前任务相关材料；平台模板、原始提示词和收藏资料不授予当前工具或商业执行权限。

重要业务任务标记 BTT Priority: Build / Traffic / Team。区分确认事实、用户提供、平台验证、待验证和未知；不编造商业数据。外部发布和商业承诺遵守公司人工审核规则。

项目进度以项目文件为准，长期稳定事实才进入 `shared/memory.md`。每个任务单独文件，记录负责人、状态、更新时间、产出及下一步。同一任务避免多端同时编辑；Git 文件中的负责人是协作约定，不是原子锁。跨电脑并行工作须分配不同任务，合并后再交接。

完成重要任务后更新自己的任务文件；项目负责人维护 STATUS.md。敏感客户信息、认证信息、密码和密钥不写入共享文件。使用相对路径描述仓库内资产，不把 Windows 盘符写入跨平台规则。
