# 贡献指南

欢迎参与《族群》（暂定名）的全球共创。下面是你可以做的事，以及怎么做。

## 一、你可以贡献什么

| 类型 | 去哪里 | 进入正史（Canon）？ |
|---|---|---|
| 勘误（错字、前后矛盾） | Issue「勘误」→ PR | ✅ 审核后直接合并 |
| 设定提案（新存在、新科技、新势力、新地点） | Issue「设定提案」→ 讨论 → PR 到 `05-Community/proposals/` | ⏳ 作者采纳后转入 `01-Canon/` |
| 翻译（英文校对、日/韩/西/法等新语种） | Issue「翻译」→ PR 到 `02-Manuscript/<lang>/` | ✅ 审核后合并 |
| 外传投稿（同一世界里的短篇） | PR 到 `05-Community/apocrypha/` | ❌ 收录为外传，不改变主线 |
| 灵感分享（前沿论文、新闻、视频） | Issue「灵感分享」或 Discussions | 可能被吸收为情节 |
| 插画、视频、音乐 | Discussions「作品展示」 | 精选收录到 `07-Assets/community/` |

## 二、流程

```
Issue（说清楚想法）→ 讨论 → Fork → 新建分支 → 按模板写 → PR（勾选 CLA）→ 自动检查 → 作者审核 → 合并
```

1. **先开 Issue**：设定类改动请先开 Issue 讨论，避免白写。
2. **用模板**：`90-System/templates/` 有人物、存在类别、地点、章节、外传模板。
3. **实体 ID 不能改**：每个设定实体有永久 ID（如 `CHR-0001`），名字可以改，ID 不能改。新实体请在 PR 中申请 ID（取当前最大号 +1）。
4. **名称只登记一处**：所有显示名在 `90-System/names.yml`，不要在正文里随意起新名。
5. **自动检查**：PR 会自动跑名称一致性、断链、中英章节对齐和文风体检，红灯请按提示修改。
6. **CLA**：PR 描述中勾选 “I have read and agree to the CLA”。

## 三、写作红线

- **严格原创**：不得照搬其他作品的设定、桥段、台词；请先查看 `90-System/trope-blacklist.md`。
- 科技设定请尽量附上真实来源链接（论文、新闻），便于核验。
- 尊重不同文化与信仰，见 [行为准则](CODE_OF_CONDUCT.md)。
- 使用 AI 生成的内容须在 PR 中注明。

## 四、本地预览

```bash
# 需要 uv（Python 3.12）
uv run --python 3.12 --with pyyaml python scripts/build.py      # 生成设定总览、反链、关系网
uv run --python 3.12 --with pyyaml python scripts/check.py      # 一致性校验
```

推荐用 [Obsidian](https://obsidian.md) 直接打开仓库根目录，即可获得双链、反链与图谱视图。
