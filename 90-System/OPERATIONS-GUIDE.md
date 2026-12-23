# 《族群》（暂定名）全链路操作手册与战略建议

> 本手册是你每周运转整套“单一真源 → 全球共创 → 多平台发布”写作工程的速查指南，并附针对**商标布局、平台签约、9 类存在原创叙事与海外冷启动**的系统建议。

---

## 第一部分：日常操作速查（周一 ~ 周六闭环）

所有 Python 脚本统一通过 `uv` 运行（不裸调 `python`），工作目录为 `D:\Antigravity的项目工作存放文件夹\写作`：

### 1. 随时投喂灵感（三通道全自动闭环）
- **通道 ① 对话随手投喂（最省事）**：直接把链接、文章、B 站/YouTube 视频或截图发给 Antigravity，说“转灵感卡”，技能 `ethnos-writer` 会自动核验来源、拆解原理并写入 `00-Inbox/`。
- **通道 ② 每日 08:30 自动巡航采卡（定时自动化 `ethnos-frontier-radar`）**：每天自动扫描 12 大硬核科技领域过去 24–48 小时真实突破，自动核验链接并生成 1–2 张带「3 个小说钩子 + 关联存在实体 + 防撞梗提醒」的灵感卡入库，同时推送 GitHub 与飞书新知识库。
- **通道 ③ 每周一自动汇总候选钩子**：`ethnos-frontier-radar` 每周一自动加跑 `--weekly-digest`，汇总过去一周所有自动采集+手动投喂的灵感卡到 `03-Outline/weekly/YYYY-Www.md`。
- **命令行方式（可选）**：
  ```powershell
  uv run --python 3.12 --with pyyaml python scripts/ingest.py --title "主题" --url "https://..." --domains "AI,脑机接口" --summary "一句话" --hooks "钩子1|钩子2|钩子3" --affects "EXS-02,EXS-03"
  uv run --python 3.12 --with pyyaml python scripts/ingest.py --weekly-digest
  ```

### 2. 新增设定 & 全局改名（改一处，全平台同步）
- **新增实体**：复制 `90-System/templates/<type>.md` → `01-Canon/<dir>/<ID>.md`，在 `90-System/names.yml` 登记中/英名。
- **修改角色名 / 族群名 / 作品正式名**：
  ```powershell
  # 第 1 步：预览受影响文件（不修改）
  uv run --python 3.12 --with pyyaml python scripts/rename.py EXS-03 --zh 新族群名 --en NewName
  # 第 2 步：确认无误后正式执行（同步更新 names.yml、aliases、中英文正文、设定总览页）
  uv run --python 3.12 --with pyyaml python scripts/rename.py EXS-03 --zh 新族群名 --en NewName --apply
  # 修改书名（定名注册商标后）：
  uv run --python 3.12 --with pyyaml python scripts/rename.py WORK_NAME --zh 新正式书名 --en OfficialTitle --apply
  ```
- **每次改完设定/正文后构建与体检**：
  ```powershell
  uv run --python 3.12 --with pyyaml python scripts/build.py
  uv run --python 3.12 --with pyyaml python scripts/check.py
  uv run --python 3.12 --with pyyaml python scripts/lint_style.py
  ```

### 3. 周六多平台一键发布
```powershell
# 生成全平台分发包（起点/番茄/晋江纯文本、公众号 inline HTML、知乎/简书、海外英文包、小红书6联视觉卡、60秒短视频脚本）
uv run --python 3.12 --with pyyaml --with markdown python scripts/publish.py --chapter ch-0001 --targets packs,wechat,feishu
```
产物位于 `06-Publish/ch-0001/`：
- 起点/番茄/晋江：打开对应 `.txt` 全选粘贴到官方作家后台。
- 微信公众号（两阶段无缝衔接）：
  - **阶段 1（当前个人公众号）**：个人号无官方草稿箱 API 写权限，直接浏览器打开 `wechat_微信公众号.html` 全选复制、粘贴进公众号编辑器（100% inline CSS，格式不丢）。
  - **阶段 2（后续个体户开通企业认证号）**：在 `.env` 填入 `WECHAT_APP_ID` / `WECHAT_APP_SECRET` 并在微信公众平台后台加本机公网 IP 白名单，发布时追加 `--push-wechat-draft` 即可切换自动推送草稿箱。
- 小红书/知乎/短视频：浏览器打开 `xiaohongshu_cards.html` 截 6 张 3:4 图卡；按 `video_60s_短视频分镜脚本.md` 中的 Prompt 送入可灵/Seedance 出片。
- **签约独家延迟开关**：若未来签约起点/番茄要求首发独家，只需将 `90-System/publish.yml` 中的 `github_delay_weeks: 0` 改为 `4`（或签约期要求周数），流水线会自动延迟 GitHub 公开，其余平台与本地归档不受影响。

### 4. 飞书新知识库同步与评论回流
```powershell
uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py init       # 仅首次建库
uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py push       # 增量覆盖更新（链接不变）
uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py comments --to-github  # 评论回流 GitHub Issue（自动去重）
```

### 5. GitHub 宝库 Excel 定期一键刷新
```powershell
uv run --python 3.12 --with openpyxl python 91-Toolbox/refresh_github_radar.py
```

---

## 第二部分：达成目标的战略建议与避坑指南

### 建议 1：商标注册“先查后亮牌”，充分利用代号解耦
1. **切勿在商标受理前公开正式书名**：目前用中性代号 `ethnos-saga` + 暂定名《族群》+ `names.yml` 是极佳的商业保护。等你想好 3–5 个备选正式名（中文 + 英文）后，**先查、先递交申请、拿到受理通知书后再用 `rename.py` 一键切换并把 GitHub 仓库 rename**（GitHub 会自动 301 重定向旧链接）。
2. **核心尼斯分类建议**（最终以专业商标代理意见为准）：
   - **核心必保**：第 **41 类**（在线电子出版物、文娱、剧本/影视制作）、第 **16 类**（纸质出版物、书籍、印刷品）、第 **9 类**（可下载电子出版物、软件、AI/虚拟形象相关）。
   - **IP 衍生预留**：第 **28 类**（玩具/手办/游戏器具）、第 **35 类**（品牌推广/在线零售）、第 **42 类**（软件即服务/AI 平台）。
3. **自查渠道**（涉及验证码需你本人操作）：中国商标网（sbj.cnipa.gov.cn）、WIPO Global Brand Database、USPTO TESS；同时顺手核查 `.com` 域名、GitHub 组织名与主流社媒同名账号是否可注册。

### 建议 2：全球共创 vs 国内平台签约的“两阶段策略”
- **第一阶段（前 15–25 章 · 冷启动与口碑期）**：同步开源到 GitHub / Pages / 飞书 / Royal Road / 公众号，积累首批硬核科幻读者与共创提案，验证世界观和文风吸引力。此时不要急于签“全版权买断”合同。
- **第二阶段（起量后 · 商业化期）**：
  - 若走**国内大平台签约（起点/番茄）**：提前与编辑沟通保留“世界观设定库开源与非商业社区外传（Apocrypha）”边界，正文启用 `github_delay_weeks` 延迟策略。
  - 若走**独立 IP + 海外订阅路线**：保留全版权，用 Royal Road 聚流量 → Patreon / Substack 抢先看（提前 5–10 章）→ 实体出版/有声书/影视改编，这套路线在英文硬核科幻圈已高度成熟，且与 GitHub 全球共创完全不冲突。

### 建议 3：9 类存在同台的叙事法则——防“设定百科化”与“似曾相识”
1. **前 10 章只重点出场 2–3 类存在**：9 类存在不要在前 3 章一股脑科普完。用 1–2 个强悬念主角的视角，像剥洋葱一样逐卷揭开更高层级的存在（例如第 1 卷：普通人类 × 觉醒 AI 意识的人类 × 人机共生类人，穿插虚拟原生存在的蛛丝马迹；第 2 卷展开信仰投影体与总 AI 集合体之谜；第 3 卷推向宇宙未知存在）。
2. **每类存在绑定一个“反常识的硬核代价”**：这是彻底避开“似曾相识”的杀手锏。比如：不要写“上传意识就能永生”，而去从真实密码学/热力学/信息论/神经科学中找一个独特约束，让读者记住“只有这部作品是这样运作的”。
3. **坚持“章纲先过黑名单”**：每章写正文前强制对照 `90-System/trope-blacklist.md`，宁可在大纲阶段推倒 30 分钟，也不要写完 5000 字再返工。

### 建议 4：双语全球共创的冷启动节奏
- **中文求质感，英文求地道**：不要用直译腔发布英文版。先用 `names.yml` 锁死术语，再用 AI 意译润色，同时在 GitHub 开 `translation` Issue 邀请海外双语读者做 native proofreading（给他们署名权与共创者徽章，是极强的情感粘性来源）。
- **用前沿专栏反哺小说热度**：每周日公开的「每周认知边界」和每天的「每日震撼」放在 GitHub `04-Insight/` 与知乎/公众号，本身就是高质量科普流量入口，文末自然挂一句“这个科学原理如何被写进了我们的科幻长篇《族群》”，比硬推小说链接转化率高 5–10 倍。

### 建议 5：节奏可持续性（防断更铁律）
- **永远保持 3 章存稿缓冲**：在 2027-01-09 首发第 1 章前，至少写好第 1–3 章，避免某周工作忙导致周六断更。
- **工具为写作服务，不反客为主**：整套自动化已经搭好，接下来 80% 的精力请投入到**世界观核心冲突、人物血肉与每章剧情钩子**上。
