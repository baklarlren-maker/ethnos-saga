# -*- coding: utf-8 -*-
"""多平台一键发布流水线：校验 → 生成各平台分发包(06-Publish/<ch>/) → 公众号草稿(可选) → 飞书同步(可选) → GitHub Release(显式确认)。
用法：
  uv run --python 3.12 --with pyyaml --with markdown python scripts/publish.py --chapter ch-0001
  uv run --python 3.12 --with pyyaml --with markdown python scripts/publish.py --chapter ch-0001 --targets packs,wechat,feishu --allow-draft
  uv run --python 3.12 --with pyyaml --with markdown --with requests python scripts/publish.py --chapter ch-0001 --push-wechat-draft
  uv run --python 3.12 --with pyyaml --with markdown python scripts/publish.py --chapter ch-0001 --targets packs,github --push-github
"""
from __future__ import annotations
import argparse, datetime, hashlib, html, json, os, re, subprocess, sys, pathlib
import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import ROOT, split_fm, read, load_names, flat_names, LINK_RE, cjk_count  # noqa

try:
    import markdown as md_lib
except ImportError:
    md_lib = None


def load_env(path: pathlib.Path) -> dict:
    env = dict(os.environ)
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                env.setdefault(k.strip(), v.strip().strip('"').strip("'"))
    return env


def resolve_links(text: str, names: dict, en: bool = False) -> str:
    def repl(m):
        target, alias = m.group(1).strip(), m.group(2)
        if alias:
            return alias
        n = names.get(target)
        if n:
            return n.get("en") if en else n.get("zh") or target
        return target
    return LINK_RE.sub(repl, text)


def strip_md(text: str) -> str:
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"^#{1,6}\s+", "", text, flags=re.M)
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"\*(.+?)\*", r"\1", text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return text.strip()


def find_chapter(lang: str, ch_id: str) -> pathlib.Path | None:
    base = ROOT / "02-Manuscript" / lang
    if not base.exists():
        return None
    matches = sorted(base.rglob(f"{ch_id}.md"))
    return matches[0] if matches else None


def chapter_num(ch_id: str) -> int:
    m = re.search(r"(\d+)", ch_id)
    return int(m.group(1)) if m else 1


def scan_sensitive(text: str, cfg: dict) -> list[str]:
    sf = ROOT / cfg.get("sensitive_words_file", "90-System/sensitive-words.txt")
    if not sf.exists():
        return []
    words = [l.strip() for l in sf.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    return [w for w in words if w in text]


def to_cn_novel_txt(title: str, n: int, body: str, work_zh: str, indent: str = "　　") -> str:
    plain = strip_md(body)
    lines = [l.strip() for l in plain.splitlines()]
    # 去掉首行重复标题
    if lines and (lines[0].startswith("第") or lines[0] == title):
        lines = lines[1:]
    out = [f"第{n}章 {title}", ""]
    for l in lines:
        if not l or l == "---":
            continue
        if l.startswith("◆"):
            out.append("")
            out.append(l)
            out.append("")
        else:
            out.append(f"{indent}{l}")
    out += ["", "———", f"《{work_zh}》全球共创科幻长篇 · 每周六更新 · GitHub 设定总览同步开放。"]
    return "\n".join(out).strip() + "\n"


def to_wechat_html(title: str, n: int, body: str, work_zh: str, fm: dict) -> str:
    """生成 100% inline CSS 的公众号排版 HTML（公众号编辑器会剥离 <style> 块）。"""
    plain_md = re.sub(r"<!--.*?-->", "", body, flags=re.S).strip()
    paras = [p.strip() for p in re.split(r"\n\s*\n", plain_md) if p.strip()]
    if paras and paras[0].startswith("# "):
        paras = paras[1:]
    blocks = []
    for p in paras:
        if p == "---":
            blocks.append('<hr style="border:none;border-top:1px solid #d0d7de;margin:24px 0;"/>')
        elif p.startswith("◆"):
            blocks.append(
                f'<p style="text-align:center;color:#1b365d;font-weight:700;letter-spacing:2px;'
                f'margin:28px 0 16px;font-size:15px;">{html.escape(p)}</p>'
            )
        elif p.startswith("> "):
            q = html.escape(p[2:].strip())
            blocks.append(
                f'<blockquote style="margin:18px 0;padding:12px 16px;background:#f4f7fb;'
                f'border-left:4px solid #1b365d;color:#2c3e50;font-size:15px;line-height:1.8;">{q}</blockquote>'
            )
        elif p.startswith("## "):
            h2 = html.escape(p[3:].strip())
            blocks.append(
                f'<h2 style="font-size:17px;font-weight:700;color:#1b365d;margin:24px 0 12px;'
                f'padding-left:10px;border-left:3px solid #2b6cb0;">{h2}</h2>'
            )
        else:
            t = html.escape(p).replace("\n", "<br/>")
            t = re.sub(r"\*\*(.+?)\*\*", r'<strong style="color:#111827;">\1</strong>', t)
            t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
            blocks.append(
                f'<p style="margin:0 0 16px;font-size:16px;line-height:1.9;color:#1f2937;'
                f'letter-spacing:0.6px;text-align:justify;">{t}</p>'
            )
    words = cjk_count(plain_md)
    body_html = "\n".join(blocks)
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head><meta charset="utf-8"/><title>第{n}章 · {html.escape(title)} | 《{html.escape(work_zh)}》</title></head>
<body style="margin:0;padding:24px 16px;background:#f8fafc;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;">
<section style="max-width:680px;margin:0 auto;background:#ffffff;padding:28px 24px;border-radius:10px;box-shadow:0 2px 12px rgba(15,23,42,0.06);">
  <section style="border-bottom:2px solid #1b365d;padding-bottom:14px;margin-bottom:22px;">
    <p style="margin:0 0 6px;font-size:12px;color:#64748b;letter-spacing:1.5px;">《{html.escape(work_zh)}》· 全球共创科幻长篇 · 第 {n} 章</p>
    <h1 style="margin:0;font-size:22px;color:#0f172a;line-height:1.4;">{html.escape(title)}</h1>
    <p style="margin:8px 0 0;font-size:12px;color:#94a3b8;">全文字数约 {words} 字 · 建议阅读 {max(1, words // 450)} 分钟 · 中英双语同步连载</p>
  </section>
  {body_html}
  <section style="margin-top:32px;padding:16px;background:#f1f5f9;border-radius:8px;border:1px solid #e2e8f0;">
    <p style="margin:0 0 6px;font-size:14px;font-weight:700;color:#1b365d;">🌐 参与《{html.escape(work_zh)}》全球共创</p>
    <p style="margin:0;font-size:13px;line-height:1.7;color:#475569;">本作设定库、人物关系网、英文版与前沿科技灵感全量开源于 GitHub（baklarlren-maker/ethnos-saga），欢迎在留言区或 GitHub 提交设定提案与外传。</p>
  </section>
</section>
</body>
</html>
"""


def to_xhs_cards(title: str, n: int, body: str, work_zh: str, fm: dict) -> tuple[str, str]:
    """生成小红书视觉卡 Markdown 文案 + 6 张 3:4 独立视觉卡 HTML 模板。"""
    plain = strip_md(body)
    paras = [p.strip() for p in re.split(r"\n+", plain) if len(p.strip()) >= 12 and not p.strip().startswith("◆")]
    if paras and (paras[0].startswith("第") or paras[0] == title):
        paras = paras[1:]
    hook = paras[0][:75] if paras else title
    quotes = [p[:90] for p in paras[1:4]] or [hook]
    ending = paras[-1][:85] if len(paras) > 1 else hook
    entities = ", ".join(fm.get("entities") or ["待定存在"])
    md_out = f"""# 小红书视觉卡文案 · 第{n}章《{title}》

## 笔记标题（3 选 1）
1. 在一个不叫地球的世界里，第 {n} 章：{title}
2. 把前沿科技写进科幻长篇｜《{work_zh}》第 {n} 章高能摘录
3. 9 类存在同台，我开源了一部全球共创科幻小说（第 {n} 章）

## 6 张图卡内容
- **卡 1（封面悬念）**：《{work_zh}》第 {n} 章 · {title}｜“{hook}”
- **卡 2（世界设定）**：涉及实体 `{entities}`｜非地球投影世界 × 硬核前沿科技
- **卡 3（高能片段 1）**：{quotes[0]}
- **卡 4（高能片段 2）**：{quotes[1] if len(quotes) > 1 else quotes[0]}
- **卡 5（章末钩子）**：{ending}
- **卡 6（共创引流）**：每周六中英双语更新 · GitHub 搜 `ethnos-saga` 查看实时设定图谱

## 推荐标签
#科幻小说 #硬核科幻 #全球共创 #脑洞大开 #前沿科技 #AI与人类 #长篇连载
"""
    cards_data = [
        ("01 / COVER", f"第 {n} 章 · {title}", hook, "#0f172a", "#38bdf8"),
        ("02 / CANON", "世界设定坐标", f"登场实体：{entities}。一个不叫地球的世界，9 类存在如何共存？", "#1e1b4b", "#a78bfa"),
        ("03 / EXCERPT", "高能片段 I", quotes[0], "#111827", "#34d399"),
        ("04 / EXCERPT", "高能片段 II", quotes[1] if len(quotes) > 1 else quotes[0], "#172554", "#60a5fa"),
        ("05 / HOOK", "章末悬念", ending, "#1c1917", "#fbbf24"),
        ("06 / CO-CREATE", f"加入《{work_zh}》全球共创", "每周六中英双语同步更新 · GitHub: baklarlren-maker/ethnos-saga", "#0b132b", "#f472b6"),
    ]
    card_html = []
    for badge, heading, text, bg, accent in cards_data:
        card_html.append(f"""  <div style="width:360px;height:480px;background:{bg};color:#f8fafc;border-radius:16px;padding:32px 28px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between;border:1px solid {accent}44;">
    <div style="font-size:12px;letter-spacing:2px;color:{accent};font-weight:700;">{html.escape(badge)} · 《{html.escape(work_zh)}》</div>
    <div>
      <h2 style="font-size:24px;line-height:1.35;margin:0 0 18px;color:#ffffff;">{html.escape(heading)}</h2>
      <p style="font-size:16px;line-height:1.8;margin:0;color:#cbd5e1;">{html.escape(text)}</p>
    </div>
    <div style="font-size:12px;color:#94a3b8;border-top:1px solid #334155;padding-top:12px;">github.com/baklarlren-maker/ethnos-saga</div>
  </div>""")
    cards_page = f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"/><title>小红书 6 联视觉卡 · 第{n}章</title></head>
<body style="margin:0;padding:32px;background:#020617;font-family:'Microsoft YaHei',sans-serif;display:flex;flex-wrap:wrap;gap:24px;justify-content:center;">
{"".join(card_html)}
</body></html>"""
    return md_out, cards_page


def to_video_script(title: str, n: int, body: str, work_zh: str) -> str:
    plain = strip_md(body)
    paras = [p.strip() for p in re.split(r"\n+", plain) if len(p.strip()) >= 12 and not p.strip().startswith("◆")]
    if paras and (paras[0].startswith("第") or paras[0] == title):
        paras = paras[1:]
    p1 = paras[0][:65] if paras else title
    p2 = paras[len(paras) // 2][:65] if len(paras) > 2 else p1
    p3 = paras[-1][:65] if len(paras) > 1 else p1
    return f"""# 60 秒章节预告短视频脚本 · 《{work_zh}》第 {n} 章《{title}》

- **目标平台**：抖音 / 视频号 / B 站 / YouTube Shorts（9:16 竖屏）
- **总时长**：55–60 秒 · **口播字数**：约 180–210 字
- **BGM 建议**：低频科幻氛围电子乐（75 BPM），第 45 秒升调转折

## 分镜表（7 镜）

| 镜号 | 时长 | 画面与运镜 | Seedance / 可灵参考 Prompt | 口播台词 |
|---|---|---|---|---|
| 01 | 0-5s | 宏大近轨道航拍非地球主世界夜景，冷蓝数据流穿透云层，缓慢推镜 | Cinematic aerial shot of an alien-yet-familiar megacity at night, glowing quantum filaments in clouds, slow push-in, 9:16, anamorphic, 8k | 在一个不叫地球的世界里，第 {n} 章拉开了帷幕。 |
| 02 | 5-14s | 核心场景中景，光影切过人物面部，细节特写 | Medium tracking shot, dramatic chiaroscuro lighting across protagonist's face in minimalist sci-fi corridor, shallow depth of field | {p1} |
| 03 | 14-24s | 视角切换至虚拟网络与实体交界处，微粒与光纤重构空间 | Surreal transition from physical room to translucent neural lattice network, floating luminous particles, dolly zoom | 当九类存在被迫共用同一套规则，真正的裂痕才刚刚显现。 |
| 04 | 24-35s | 关键冲突镜头，快切两个对立视角 | Fast cut between human eye reflecting holographic telemetry and cold metallic optical lens, tension lighting | {p2} |
| 05 | 35-45s | 静默留白空镜，声音骤降，只留心跳与电流声 | Still atmospheric wide shot of rain hitting glowing glass facade, moody teal and amber contrast | 每一次选择，都改写着整个文明的边界。 |
| 06 | 45-53s | 章末悬念特写，画面定格微颤 | Extreme close-up, abrupt light flicker revealing hidden symbol, suspenseful freeze frame | {p3} |
| 07 | 53-60s | 极简深空字幕卡：《{work_zh}》第 {n} 章上线 | Minimalist sci-fi title card on deep navy starfield, crisp white typography | 《{work_zh}》第 {n} 章中英双语已同步上线，搜索 ethnos-saga 参与全球共创。 |
"""


def md_to_html_simple(text: str) -> str:
    if md_lib:
        return md_lib.markdown(text, extensions=["extra"])
    return "\n".join(f"<p>{html.escape(p)}</p>" for p in re.split(r"\n\s*\n", text.strip()) if p.strip())


def push_wechat_draft(title: str, html_content: str, env: dict):
    appid, secret = env.get("WECHAT_APP_ID"), env.get("WECHAT_APP_SECRET")
    if not appid or not secret:
        print("[wechat] 未配置 WECHAT_APP_ID / WECHAT_APP_SECRET，跳过草稿箱 API（已生成本地 HTML）。")
        return False
    import requests
    tok = requests.get(
        "https://api.weixin.qq.com/cgi-bin/token",
        params={"grant_type": "client_credential", "appid": appid, "secret": secret},
        timeout=15,
    ).json()
    if "access_token" not in tok:
        print(f"[wechat] 获取 token 失败：{tok}")
        return False
    print("[wechat] token 获取成功；草稿箱新增接口需 thumb_media_id（永久封面素材），请先上传封面或直接粘贴本地 wechat_微信公众号.html。")
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chapter", required=True, help="章节 ID，如 ch-0001")
    ap.add_argument("--targets", default="packs,wechat", help="逗号分隔：packs,wechat,feishu,github")
    ap.add_argument("--allow-draft", action="store_true", help="允许对 draft 状态章节生成预览分发包")
    ap.add_argument("--push-wechat-draft", action="store_true")
    ap.add_argument("--push-github", action="store_true", help="显式确认后执行 git tag 与 GitHub Release")
    a = ap.parse_args()

    cfg = yaml.safe_load((ROOT / "90-System" / "publish.yml").read_text(encoding="utf-8"))
    data_names, _ = load_names()
    names = flat_names(data_names)
    work_zh = data_names.get("work", {}).get("WORK_NAME", {}).get("zh", "族群")
    work_en = data_names.get("work", {}).get("WORK_NAME", {}).get("en", "Ethnos")

    zh_path = find_chapter("zh", a.chapter)
    if not zh_path:
        sys.exit(f"[ERR] 未找到中文章节：{a.chapter}（位于 02-Manuscript/zh/）")
    en_path = find_chapter("en", a.chapter)

    fm_zh, body_zh, _ = split_fm(read(zh_path))
    status = fm_zh.get("status", "draft")
    if status not in ("final", "published") and not a.allow_draft:
        sys.exit(f"[ERR] 章节 {a.chapter} 当前状态为 {status}，非 final/published。如需预览生成包请加 --allow-draft。")

    # 前置校验
    for script in ("build.py", "check.py", "lint_style.py"):
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / script)], capture_output=True, text=True, encoding="utf-8")
        print(f"[{script}] rc={r.returncode} {r.stdout.strip().splitlines()[-1] if r.stdout.strip() else ''}")
        if script == "check.py" and r.returncode != 0 and not a.allow_draft:
            sys.exit(f"[ERR] 一致性校验未通过：\n{r.stdout}\n{r.stderr}")

    title_zh = fm_zh.get("title") or a.chapter
    n = chapter_num(a.chapter)
    resolved_zh = resolve_links(body_zh, names, en=False)
    hits = scan_sensitive(resolved_zh, cfg)
    if hits:
        print(f"[WARN] 敏感词初筛命中（仅提示，未修改正文）：{hits}")

    targets = {t.strip() for t in a.targets.split(",") if t.strip()}
    out_dir = ROOT / "06-Publish" / a.chapter
    out_dir.mkdir(parents=True, exist_ok=True)
    generated = []

    def emit(fname: str, content: str):
        p = out_dir / fname
        p.write_text(content, encoding="utf-8", newline="\n")
        generated.append(fname)

    if "packs" in targets or "wechat" in targets:
        # 国内网文纯文本包
        cn_txt = to_cn_novel_txt(title_zh, n, resolved_zh, work_zh)
        emit("qidian_起点中文网.txt", cn_txt)
        emit("fanqie_番茄小说.txt", cn_txt)
        emit("jjwxc_晋江文学城.txt", cn_txt)
        # 国内图文平台
        emit("zhihu_知乎专栏.md", f"# 《{work_zh}》第 {n} 章：{title_zh}\n\n> 全球共创硬核科幻长篇 · 每周六更新\n\n{resolved_zh}\n\n---\n完整设定与英文版见 GitHub：`baklarlren-maker/ethnos-saga`\n")
        emit("jianshu_简书.md", f"# 第 {n} 章 · {title_zh}\n\n{resolved_zh}\n")
        # 微信公众号 inline CSS
        wc_html = to_wechat_html(title_zh, n, resolved_zh, work_zh, fm_zh)
        emit("wechat_微信公众号.html", wc_html)
        if a.push_wechat_draft:
            push_wechat_draft(f"第{n}章 · {title_zh}", wc_html, load_env(ROOT / ".env"))
        # 小红书视觉卡 & 60s 短视频分镜脚本
        xhs_md, xhs_html = to_xhs_cards(title_zh, n, resolved_zh, work_zh, fm_zh)
        emit("xiaohongshu_小红书视觉卡.md", xhs_md)
        emit("xiaohongshu_cards.html", xhs_html)
        emit("video_60s_短视频分镜脚本.md", to_video_script(title_zh, n, resolved_zh, work_zh))

        # 海外英文包
        if en_path:
            fm_en, body_en, _ = split_fm(read(en_path))
            title_en = fm_en.get("title") or title_zh
            res_en = resolve_links(body_en, names, en=True)
            en_plain = strip_md(res_en)
            en_html = md_to_html_simple(res_en)
            emit("royalroad.html", f"<h1>Chapter {n}: {html.escape(title_en)}</h1>\n{en_html}\n<hr/><p><em>Co-create with us on GitHub: baklarlren-maker/ethnos-saga</em></p>\n")
            emit("substack.html", f"<h1>Chapter {n}: {html.escape(title_en)}</h1>\n{en_html}\n")
            emit("medium.md", f"# {work_en} — Chapter {n}: {title_en}\n\n{res_en}\n")
            emit("wattpad.txt", f"Chapter {n}: {title_en}\n\n{en_plain}\n")
            emit("webnovel.txt", f"Chapter {n}: {title_en}\n\n{en_plain}\n")

        delay = int(cfg.get("github_delay_weeks", 0) or 0)
        if delay > 0:
            emit("DELAY_NOTICE.txt", f"当前已启用签约独家延迟模式（github_delay_weeks={delay}）。请先发国内签约平台，{delay} 周后再推送 GitHub。\n")

        manifest = {
            "chapter": a.chapter, "title_zh": title_zh, "status": status,
            "cjk_words": cjk_count(resolved_zh), "has_en": bool(en_path),
            "generated_at": datetime.datetime.now().isoformat(timespec="seconds"),
            "github_delay_weeks": delay, "files": generated,
            "sha256_zh": hashlib.sha256(resolved_zh.encode("utf-8")).hexdigest()[:16],
        }
        emit("MANIFEST.json", json.dumps(manifest, ensure_ascii=False, indent=2))
        print(f"[packs] 已生成 {len(generated)} 个文件到 {out_dir.relative_to(ROOT).as_posix()}")

    if "feishu" in targets:
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "feishu_sync.py"), "push", str(zh_path.relative_to(ROOT).as_posix())], check=False)
        if r.returncode != 0:
            print("[feishu] 同步未完成（请确认已完成 lark-cli 登录与 feishu_sync.py init）")

    if "github" in targets:
        delay = int(cfg.get("github_delay_weeks", 0) or 0)
        if delay > 0:
            print(f"[github] 签约独家延迟模式开启（{delay} 周），已跳过立即推送。")
        elif not a.push_github:
            print("[github] 预览模式：加 --push-github 参数确认后才会执行 tag 与 Release。")
        else:
            iso = datetime.date.today().isocalendar()
            tag = f"{iso.year}-W{iso.week:02d}-{a.chapter}"
            subprocess.run(["git", "tag", "-a", tag, "-m", f"Release {a.chapter}: {title_zh}"], cwd=ROOT, check=False)
            print(f"[github] 已打本地标签 {tag}；请执行 git push origin main --tags 与 gh release create。")


if __name__ == "__main__":
    main()
