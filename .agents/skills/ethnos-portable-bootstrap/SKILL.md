---
name: ethnos-portable-bootstrap
description: 《族群》（ethnos-saga）跨电脑迁移、新机器开箱一键体检与 3 大定时自动化任务恢复技能。当用户在新电脑（如台式机）首次用 Antigravity 打开本文件夹、发送“换机器/新电脑接管初始化”提示词、要求检查本机写作工程环境是否就绪或要求在新电脑恢复《族群》定时任务时激活。
---

# ethnos-portable-bootstrap · 跨机零衰减接管与一键初始化技能

> **设计目标**：只要把本专项文件夹拷贝到任意新电脑并用 Antigravity 打开，执行本技能的 4 步标准化自检与挂载，即可让新电脑窗口在**规则约束、5 大专项技能、固定归档目录、GitHub/飞书联动与 3 大后台定时任务**上与原电脑达到 100% 一致水准。

---

## 第一步：运行全链路环境与仓库完整性一键体检（必跑）

在工作区根目录执行内置体检脚本（自动检测当前新电脑真实文件夹路径、`uv` + Python 3.12、5 大仓内技能、`git`、`gh` 登录态、`lark-cli` 登录态、`_private/feishu_map.json` 映射与 6 项内容门禁）：

```powershell
uv run --python 3.12 --with pyyaml python scripts/bootstrap_check.py
```

若新电脑尚未安装 `uv` 导致命令无法启动，先用 PowerShell 官方一键安装 `uv`：
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

---

## 第二步：执行首次构建与 6 项门禁 + 沙盒单测验证

确保当前机器下全库双链、设定总览与单元测试 100% 零误差通过：

```powershell
uv run --python 3.12 --with pyyaml python scripts/build.py
uv run --python 3.12 --with pyyaml python scripts/check.py
uv run --python 3.12 --with pyyaml --with pytest --with markdown python -m pytest scripts/tests -q
```

---

## 第三步：按需补齐外部账号登录（仅当第一步体检提示未登录时）

| 外部联动项 | 未就绪时的处理方式（凭据存系统钥匙串，不落公开盘） |
|---|---|
| **GitHub CLI (`gh`)** | 若需推送 GitHub 或刷新 265 库宝库星标：安装 GitHub CLI 后运行 `gh auth login` 登录 `baklarlren-maker` 账号 |
| **飞书 CLI (`lark-cli`)** | 若需同步飞书新版知识库与多维表格：`npm i -g @larksuite/cli`，随后运行 `lark-cli config init --new` 与 `lark-cli auth login --recommend`（只要整夹拷贝保留了 `_private/feishu_map.json`，**切勿重新运行 `feishu_sync.py init`**，直接 `feishu_sync.py status` / `push` 即可无缝续接原 41+ 篇文档与多维表！） |

---

## 第四步：在新电脑部署/恢复 3 大定时自动化任务（双机防重提醒！）

本工程包含 3 个后台定时任务蓝图，随仓保存在 `.agents/automations/` 目录中（使用 `{{WORKSPACE_ROOT}}` 动态占位符，自动适配新电脑的实际存放路径）：
1. **`ethnos-daily-wonder`**：每天 `07:30`（Asia/Shanghai）自动生成「每日震撼」文章并同步；
2. **`ethnos-frontier-radar`**：每天 `08:30`（Asia/Shanghai）自动巡航 12 大前沿科技生成灵感卡（每周一自动生成周候选钩子汇总）；
3. **`ethnos-weekly-frontier`**：每周日 `08:00`（Asia/Shanghai）自动调难生成「每周认知边界」深度文并同步。

### 部署操作规范（严守 Antigravity Automation 安全准则）
1. **询问或确认双机分工**：提醒用户——**同一时刻建议只在主力常开的那台电脑（如台式机）上点击 Enable 启用这 3 个定时任务**，手提电脑端可关闭对应定时开关，避免两台电脑同一时间各自写一篇推送产生 Git 冲突。
2. **一键按新电脑真实路径写入定时任务配置（默认安全 DISABLED 状态）**：
   ```powershell
   # 先预览即将写入本机 ~/.gemini/config/sidecars/ 的真实路径配置
   uv run --python 3.12 python scripts/install_automations.py --dry-run

   # 正式生成 3 个定时任务配置到本机 ~/.gemini/config/sidecars/（不会篡改 config.json，默认保持 DISABLED）
   uv run --python 3.12 python scripts/install_automations.py --install
   ```
3. **向用户展示一键开启卡片**：安装后**严禁由 Agent 私自修改 `config.json` 强行开启**！必须在回复中明确告知“3 个定时任务已按当前电脑路径配置完毕，当前为 **DISABLED（未启用）** 状态，请点击下方卡片上的 **Enable** 按钮（或在 Automations 面板开启）”，并逐行输出以下 3 张原生卡片标签（单独成行，勿加反引号）：

   `<automation-card sidecar-id="ethnos-daily-wonder"></automation-card>`
   `<automation-card sidecar-id="ethnos-frontier-radar"></automation-card>`
   `<automation-card sidecar-id="ethnos-weekly-frontier"></automation-card>`

---

## 第五步：向用户输出标准接管就绪报告

完成以上检查后，以简洁高信息密度表格向用户汇报：
1. **当前绑定工作区绝对路径**与 **5 大专项技能加载状态**；
2. **构建与 6 项门禁校验结果**（实体数、关系边数、`0 error(s)`、单测通过数）；
3. **Git / GitHub / 飞书知识库连通状态**；
4. **3 大定时任务配置状态**（附上开关卡片）；
5. **立即可直接开干的常用指令速查**（如“投喂链接转灵感卡”、“共创第 1 章章纲”、“写一篇每日震撼”、“同步飞书知识库”）。
