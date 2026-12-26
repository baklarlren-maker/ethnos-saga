---
name: ethnos-omnipublish
description: 《族群》（ethnos-saga）四端同源同步与周六多平台一键发布工作流。当用户要求同步飞书新版知识库或必读星级多维表格、拉取飞书评论回流 GitHub Issue、生成章节多平台分发包（起点/番茄/晋江/微信公众号 HTML/小红书视觉卡/短视频分镜脚本/Royal Road 海外站）或发布 GitHub Release 时激活。
---

# ethnos-omnipublish · 四端同源同步与多平台分发技能

> **核心原则**：本地工作区（= GitHub `baklarlren-maker/ethnos-saga`）为唯一上游真源；飞书知识库、微信公众号与海内外小说站均为下游单向构建产物，**绝不在下游手工改稿造成双源分裂**。

---

## 一、飞书新版知识库 + 必读星级多维表格同步（`scripts/feishu_sync.py`）

### 1.1 前置状态检查
```powershell
# 查看当前飞书空间映射、已同步文档数、多维表格链接与 lark-cli 路径
uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py status
```
- 映射文件固定位于 `_private/feishu_map.json`（已被 `.gitignore` 保护，整夹拷贝迁移新电脑时自动随夹携带，无需重新 `init` 建库！）。
- 若在新电脑首次运行提示未登录飞书 CLI：
  1. 确认已安装飞书官方 CLI：`npm i -g @larksuite/cli`（或检查 `lark-cli --version`）；
  2. 执行 `lark-cli auth login --recommend` 扫码授权（凭据存入本机系统钥匙串，不落明文盘）。

### 1.2 增量同步与自动降级机制
```powershell
# 先预览将要新建或更新的文档（不写远端）
uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py push --dry-run

# 正式增量同步全部变更文档 + 自动同步《📊 必读星级与每日更新总表》多维表格
uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py push

# 仅同步指定文件（如刚写完的每日震撼或灵感卡）
uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py push 04-Insight/daily-wonder/YYYY-MM-DD-xxx.md
```
> **内置严格降级保障**：`feishu_sync.py` 会自动剥离飞书不支持的 `<picture>` 头图、`.svg` 分隔条、`img.shields.io` 外链徽章及页内 `#锚点`，并将 `01-Canon/_dashboard.md` 的 Mermaid 关系图转换为飞书原生 Markdown 关系速查表，同时在覆盖更新文档前自动备份该篇已有飞书读者评论至 `_private/feishu_comments.json`。

### 1.3 飞书读者评论一键回流 GitHub Issue
```powershell
# 仅拉取查看评论（不创建 GitHub Issue）
uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py comments

# 经作者确认后，将未同步的新评论去重回流为 GitHub Issue（带 feishu-feedback 标签）
uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py comments --to-github
```

---

## 二、周六章节 15+ 平台一键分发包（`scripts/publish.py`）

### 2.1 发布前门禁自检
正式发布某章（如 `ch-0001`）前，确认：
1. `02-Manuscript/zh/vol-XX/ch-XXXX.md` 与 `02-Manuscript/en/vol-XX/ch-XXXX.md` 均已就位，且 frontmatter 中 `status: final`（若仅在草稿期预览排版效果，可加 `--allow-draft`）；
2. `build.py`、`check.py`（0 error）与 `lint_style.py` 全部通过（`publish.py` 内部也会自动执行前置三连检）。

### 2.2 一键生成全平台分发包
```powershell
# 标准发布：生成国内网文 + 公众号 HTML + 小红书 6 联视觉卡 + 60s 视频脚本 + 海外英文包，并同步飞书
uv run --python 3.12 --with pyyaml --with markdown python scripts/publish.py --chapter ch-0001 --targets packs,wechat,feishu

# 草稿期提前预览所有平台排版产物（不阻断 draft 状态）
uv run --python 3.12 --with pyyaml --with markdown python scripts/publish.py --chapter ch-0001 --targets packs,wechat --allow-draft
```

### 2.3 产物清单与下游投放速查（固定输出于 `06-Publish/<ch-XXXX>/`）
| 产物文件 | 对应投放平台与用法 |
|---|---|
| `qidian_起点中文网.txt` / `fanqie_番茄小说.txt` / `jjwxc_晋江文学城.txt` | 已自动解析全部 `[[ID\|显示名]]` 双链为纯文本、统一全角首行缩进与场景分隔符 `◆`，全选粘贴至作家后台 |
| `wechat_微信公众号.html` | **100% inline CSS 排版**（防微信编辑器剥离样式）：浏览器打开该 HTML → `Ctrl+A` 全选复制 → 粘贴进公众号后台即可零走样发布；若 `.env` 已配置企业认证号 `WECHAT_APP_ID` / `WECHAT_APP_SECRET`，可加 `--push-wechat-draft` |
| `xiaohongshu_小红书视觉卡.md` + `xiaohongshu_cards.html` | 浏览器打开 `xiaohongshu_cards.html` 直接截取 6 张 `360×480`（3:4）深色高质感图卡，配 `.md` 中的标题与标签发布 |
| `video_60s_短视频分镜脚本.md` | 7 镜 60 秒竖屏预告口播词 + Seedance / 可灵英文运镜 Prompt，可直接送入视频生成工作流 |
| `zhihu_知乎专栏.md` / `jianshu_简书.md` | 国内长图文社区同步稿 |
| `royalroad.html` / `substack.html` / `medium.md` / `wattpad.txt` / `webnovel.txt` | 海外英文连载五端分发包（双链已自动解析为 `names.yml` 英文正式名） |
| `MANIFEST.json` | 本次构建字数、SHA-256 指纹、延迟周数与产物清单审计记录 |

---

## 三、国内签约独家保护开关与 GitHub / Quartz 公开规范

1. **签约独家延迟开关（`90-System/publish.yml`）**：
   - 默认 `github_delay_weeks: 0`（周六全球同步开源）；
   - 若后续与起点/番茄等签首发独家协议，只需将 `github_delay_weeks` 改为协议要求的延迟周数（如 `4`），`publish.py` 会自动生成 `DELAY_NOTICE.txt` 并拦截 GitHub 立即推送，待满周后再公开至 GitHub 与 Quartz 阅读站（`https://baklarlren-maker.github.io/ethnos-saga/`）。
2. **GitHub 推送与打标确认铁律**：
   - 推送正文、打版本标签（`--push-github`）或创建 GitHub Release 前，**必须先向作者汇报 `git status` 与待推送文件清单，获得明确同意后再执行 `git push`**。
