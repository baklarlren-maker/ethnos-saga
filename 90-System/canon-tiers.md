# 正史分层 / Canon Tiers

| 层级 | 位置 | 权威性 | 谁决定 |
|---|---|---|---|
| **Canon 正史** | `01-Canon/`、`02-Manuscript/`、`03-Outline/` | 唯一权威；后续章节必须与之一致 | 作者合并 |
| **Proposal 提案** | `05-Community/proposals/` | 待定；讨论中 | 社区提交，作者裁定 |
| **Apocrypha 外传** | `05-Community/apocrypha/` | 同一世界、非主线；与正史冲突时以正史为准 | 作者精选收录 |
| **Fanon 同人** | 贡献者自己的 Fork / 站点 | 无约束力 | 创作者本人 |

## 设定冲突处理
1. 正文已发布内容 > 设定库条目 > 大纲 > 提案。
2. 发现冲突：开 Issue「勘误」，标注冲突的两处链接。
3. 作者裁定后，在 `90-System/retcon-log.md` 记录（何时、改了什么、为什么）。

## 实体状态字段（frontmatter `status`）
- `draft` 草拟 · `canon` 已入正史 · `revealed` 已在正文揭示 · `secret` 作者保留（不在公开站展示细节）· `deprecated` 废弃（保留 ID 不复用）
