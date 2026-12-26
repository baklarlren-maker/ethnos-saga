# -*- coding: utf-8 -*-
"""《族群》（ethnos-saga）跨电脑新机开箱一键体检脚本。
核验当前工作区路径、uv/Python 3.12、5 大自包含 SKILL.md、3 大定时任务蓝图、飞书/GitHub CLI 状态以及全库 6 项门禁校验。
用法：
  uv run --python 3.12 --with pyyaml python scripts/bootstrap_check.py
"""
from __future__ import annotations
import json, pathlib, shutil, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import ROOT  # noqa
import check as check_mod  # noqa

REQUIRED_SKILLS = [
    "ethnos-writer",
    "ethnos-frontier-insight",
    "ethnos-omnipublish",
    "ethnos-toolbox-radar",
    "ethnos-portable-bootstrap",
]
REQUIRED_BLUEPRINTS = [
    "ethnos-daily-wonder",
    "ethnos-frontier-radar",
    "ethnos-weekly-frontier",
]


def _probe_cmd(cmd: list[str], timeout: int = 8) -> tuple[bool, str]:
    try:
        p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
        out = ((p.stdout or "") + "\n" + (p.stderr or "")).strip()
        first = out.splitlines()[0].strip() if out else ""
        return p.returncode == 0, first[:120]
    except Exception as e:
        return False, str(e)[:120]


def main():
    rows: list[tuple[str, str, str]] = []
    blocking = 0

    # 1. 工作区与核心规则
    ws_posix = ROOT.resolve().as_posix()
    agents_ok = (ROOT / "AGENTS.md").exists()
    if not agents_ok:
        blocking += 1
    rows.append(("工作区根目录 & AGENTS.md", "✅ 就绪" if agents_ok else "❌ 缺失", ws_posix))

    # 2. Python & uv 环境
    py_ver = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    uv_bin = shutil.which("uv")
    py_ok = sys.version_info[:2] >= (3, 11) and bool(uv_bin)
    if not py_ok:
        blocking += 1
    rows.append(("Python & uv 运行时", "✅ 就绪" if py_ok else "❌ 异常", f"Python {py_ver} | uv={'已安装' if uv_bin else '未找到'}"))

    # 3. 仓内 5 大自包含 SKILL.md
    missing_skills = [s for s in REQUIRED_SKILLS if not (ROOT / ".agents" / "skills" / s / "SKILL.md").exists()]
    if missing_skills:
        blocking += 1
        rows.append(("仓内 5 大专项 SKILL.md", "❌ 缺失", f"缺少: {', '.join(missing_skills)}"))
    else:
        rows.append(("仓内 5 大专项 SKILL.md", "✅ 全部就绪", ", ".join(REQUIRED_SKILLS)))

    # 4. 定时任务自适应蓝图与本机挂载比对
    missing_bp = [b for b in REQUIRED_BLUEPRINTS if not (ROOT / ".agents" / "automations" / f"{b}.json").exists()]
    sidecars_dir = pathlib.Path.home() / ".gemini" / "config" / "sidecars"
    installed, path_mismatch = [], []
    for b in REQUIRED_BLUEPRINTS:
        sc = sidecars_dir / b / "sidecar.json"
        if sc.exists():
            installed.append(b)
            txt = sc.read_text(encoding="utf-8", errors="ignore")
            if ws_posix.lower() not in txt.lower():
                path_mismatch.append(b)
    if missing_bp:
        blocking += 1
        rows.append(("3 大定时任务蓝图", "❌ 缺失", f"缺少蓝图: {', '.join(missing_bp)}"))
    elif path_mismatch:
        rows.append(("本机定时任务挂载", "⚠️ 路径待同步", f"已装 {len(installed)}/3，但路径仍指向旧位置: {', '.join(path_mismatch)}（运行 install_automations.py --install --overwrite 修正）"))
    elif len(installed) == len(REQUIRED_BLUEPRINTS):
        rows.append(("本机定时任务挂载", "✅ 已配置", f"3/3 已按当前工作区路径写入 sidecar.json（在 Automations 面板控制开关）"))
    else:
        rows.append(("本机定时任务挂载", "ℹ️ 待按需安装", f"蓝图 3/3 完好，本机已挂载 {len(installed)}/3（主力机可运行 install_automations.py --install）"))

    # 5. Git 与 GitHub CLI 状态
    git_ok, git_msg = _probe_cmd(["git", "status", "-sb"])
    gh_bin = shutil.which("gh.cmd") or shutil.which("gh")
    if gh_bin:
        gh_ok, gh_msg = _probe_cmd([gh_bin, "auth", "status"])
    else:
        gh_ok, gh_msg = False, "未安装 gh CLI（需要推送或刷新 265 库星标时安装并 gh auth login）"
    rows.append(("Git 仓库状态", "✅ 就绪" if git_ok else "⚠️ 未就绪", git_msg))
    rows.append(("GitHub CLI (gh)", "✅ 已认证" if gh_ok else "ℹ️ 未登录/未装", gh_msg))

    # 6. 飞书映射表与 lark-cli
    fmap_path = ROOT / "_private" / "feishu_map.json"
    win_lark = pathlib.Path.home() / "AppData/Roaming/npm/node_modules/@larksuite/cli/bin/lark-cli.exe"
    lark_bin = str(win_lark) if win_lark.exists() else shutil.which("lark-cli")
    if fmap_path.exists():
        fmap = json.loads(fmap_path.read_text(encoding="utf-8"))
        f_summary = f"space_id={fmap.get('space_id')} | 已映射文档 {len(fmap.get('docs', {}))} 篇"
        fmap_ok = bool(fmap.get("space_id"))
    else:
        f_summary = "未检测到 _private/feishu_map.json（请从旧电脑拷入 _private/ 目录以续接飞书知识库）"
        fmap_ok = False
    rows.append(("飞书知识库映射表", "✅ 已随夹携带" if fmap_ok else "ℹ️ 未携带", f"{f_summary} | lark-cli={'已安装' if lark_bin else '未安装'}"))

    # 7. 265 库开源宝库 Excel
    xlsx_ok = (ROOT / "91-Toolbox" / "GitHub宝库_写作共创全链路.xlsx").exists()
    rows.append(("265 库开源宝库 Excel", "✅ 就绪" if xlsx_ok else "⚠️ 缺失", "91-Toolbox/GitHub宝库_写作共创全链路.xlsx"))

    # 8. 全库 6 项写时门禁校验
    errors, warns, total = check_mod.run_checks()
    if errors:
        blocking += 1
        rows.append(("6 项内容治理门禁 (check.py)", "❌ 存在错误", f"{len(errors)} error(s), {len(warns)} warning(s) / {total} files"))
    else:
        rows.append(("6 项内容治理门禁 (check.py)", "✅ 0 ERROR 通过", f"0 error(s), {len(warns)} warning(s) / {total} files"))

    print("\n# 《族群》（ethnos-saga）跨电脑环境与仓库完整性体检报告\n")
    print("| 检查项 | 状态 | 详情 |")
    print("|---|---|---|")
    for name, st, detail in rows:
        safe_detail = str(detail).replace("|", "｜")
        print(f"| **{name}** | {st} | {safe_detail} |")
    if errors:
        print("\n## 门禁错误明细")
        for e in errors:
            print(f"- ERROR: {e}")
    print(f"\n结论：{'✅ 核心写作与构建环境 100% 就绪！' if blocking == 0 else f'❌ 存在 {blocking} 项阻断问题，请按上表修复。'}")
    sys.exit(1 if blocking else 0)


if __name__ == "__main__":
    main()
