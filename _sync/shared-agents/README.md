第二期更新：请以《完整迁移与共享.md》和 migration/REPORT.md 为当前说明。下文为一期项目接入参考；Skills数量、全局接入状态以第二期报告为准。

# Noyeon 跨电脑共享智能体项目

适用：两台 Windows、一台 Mac。Node.js >=22.22，Git；Rulesync 固定为43.17.0，通过 npm ci 安装锁定依赖。

## 本机

共享目录：D:\CODEX\_sync\shared-agents。把此目录作为 Codex、Antigravity 项目打开。当前项目配置不是所有目录都自动生效的全局配置。

```powershell
Set-Location -LiteralPath 'D:\CODEX\_sync\shared-agents'
npm.cmd ci --no-audit --no-fund
npm.cmd run generate
npm.cmd run check
```

generate 先备份本包已有 AGENTS.md 和 .agents 到 .backups，再生成；不修改 D:\CODEX\AGENTS.md、config.toml 或原有全局 Skills。

## 第二台 Windows

在 GitHub 已有本包对应提交后运行。下面目录不存在时才 clone；已有克隆直接进入该目录，不重复 clone。

```powershell
New-Item -ItemType Directory -Path 'C:\Noyeon' -Force | Out-Null
git clone https://github.com/MichaelNoyeon/codex.git 'C:\Noyeon\codex'
Set-Location -LiteralPath 'C:\Noyeon\codex\_sync\shared-agents'
npm.cmd ci --no-audit --no-fund
npm.cmd run generate
npm.cmd run check
```

## Mac

确认已安装满足版本要求的 Node.js 和 Git。首次克隆：

```bash
mkdir -p "$HOME/Noyeon"
git clone https://github.com/MichaelNoyeon/codex.git "$HOME/Noyeon/codex"
cd "$HOME/Noyeon/codex/_sync/shared-agents"
npm ci --no-audit --no-fund
npm run generate
npm run check
```

也可将交付 ZIP 解压至自选目录后执行 npm ci、npm run generate、npm run check；ZIP 不包含依赖、认证或原始聊天。

## 日常同步

开始工作：先查看 git status，确认当前本地变更已妥善提交，再执行 git pull --ff-only；如果被拒绝，保留现场处理分支或冲突，不使用 reset --hard。之后在本包目录执行 npm ci（依赖发生变化时）、npm run generate、npm run check。

结束工作：更新对应任务文件，人工检查 git diff，只暂存本次文件，再提交、推送。不要 git add . 批量加入整个 D:\CODEX。这里不自动提交、推送或拉取；本机主仓库已有未提交 AGENTS.md/WORKLOG.md，不能直接把整仓库视为干净状态。

三台电脑按 Windows-A、Windows-B、Mac 记录负责人。跨电脑同时编辑同一个任务文件仍可能冲突；任务领取是约定，不是服务器原子锁。

## 其他工具

Accio Work、WorkBuddy、豆包工作：尚未验证原生规则/Skill 加载路径，当前没有替它们写入猜测的配置。复制 START-HERE.md 提示，并选取共享目录供读取；无法读本地目录时手动上传相关 Markdown 和 Skill 资料。每次更新后重新读取/导入。

## 维护

- 规则源：.rulesync/rules/；公司详细规则：shared/company-rules.md。
- Skill 源：.rulesync/skills/；已生成副本由 Rulesync 管理。
- 长期记忆：shared/memory.md；项目进度：projects/。
- 现有 D:\CODEX\skills 尚未全量迁入；先逐项检查硬编码路径、依赖和敏感内容，再复制需要共享的 Skill 到源目录并重新生成。
- 本包公司规则来自2026-12-01现有 AGENTS.md 快照；后续在共享源维护，公司源规则更新时需要明确合并，不能假设与旧文件双向同步。
- 生成文件已放在本包目录；工具未在该目录工作时，不保证自动发现。需要全局接入时应先核对各机器客户端实际版本、路径与已有规则，再备份并部署。

## 验收

1. npm run check 成功只说明生成配置与源一致。
2. 在 Codex、Antigravity 各开一个项目会话，让其读 START-HERE.md；复述公司定位、共享记忆、当前状态。
3. 一个客户端更新任务文件，另一个重新读取后能复述变化。
4. 提交推送并在另一台电脑拉取，重复以上检查，才确认跨电脑共享。
5. Accio Work、WorkBuddy、豆包工作分别验证读文件/导入和交接流程。
