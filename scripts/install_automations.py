# -*- coding: utf-8 -*-
"""跨电脑定时任务（Scheduled Automations）路径自适应生成脚本。
将 .agents/automations/*.json 中的 {{WORKSPACE_POSIX}} 与 {{WORKSPACE_FILE_URI}} 替换为当前电脑上的真实工作区路径，
并按需写入当前用户 ~/.gemini/config/sidecars/<id>/sidecar.json。
注意：本脚本绝不修改 ~/.gemini/config/config.json，新建定时任务默认保持 DISABLED，需用户在 Antigravity 界面手动点击 Enable 开启。

用法：
  uv run --python 3.12 python scripts/install_automations.py --dry-run              # 仅预览（默认）
  uv run --python 3.12 python scripts/install_automations.py --install              # 安装缺失的定时任务
  uv run --python 3.12 python scripts/install_automations.py --install --overwrite  # 强制按当前新路径覆盖更新已有 sidecar.json
"""
from __future__ import annotations
import argparse, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
BLUEPRINT_DIR = ROOT / ".agents" / "automations"
SIDECARS_ROOT = pathlib.Path.home() / ".gemini" / "config" / "sidecars"


def workspace_tokens(root: pathlib.Path) -> tuple[str, str]:
    posix = root.resolve().as_posix()
    # Antigravity workspace_uris 在 Windows 下使用小写盘符形式 file:///d:/...
    if len(posix) >= 2 and posix[1] == ":":
        uri_path = posix[0].lower() + posix[1:]
        file_uri = f"file:///{uri_path}"
    else:
        file_uri = f"file://{posix}"
    return posix, file_uri


def render_blueprint(bp_path: pathlib.Path, ws_posix: str, ws_uri: str) -> dict:
    raw = bp_path.read_text(encoding="utf-8")
    rendered = raw.replace("{{WORKSPACE_POSIX}}", ws_posix).replace("{{WORKSPACE_FILE_URI}}", ws_uri)
    return json.loads(rendered)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="仅预览渲染结果，不写磁盘")
    ap.add_argument("--install", action="store_true", help="写入 ~/.gemini/config/sidecars/<id>/sidecar.json")
    ap.add_argument("--overwrite", action="store_true", help="覆盖已存在的同名 sidecar.json（用于换路径修正）")
    a = ap.parse_args()

    if not BLUEPRINT_DIR.exists():
        sys.exit(f"[ERR] 未找到定时任务蓝图目录：{BLUEPRINT_DIR}")

    blueprints = sorted(BLUEPRINT_DIR.glob("*.json"))
    if not blueprints:
        sys.exit(f"[ERR] {BLUEPRINT_DIR} 下无 .json 蓝图文件")

    ws_posix, ws_uri = workspace_tokens(ROOT)
    print(f"当前工作区路径 (POSIX) : {ws_posix}")
    print(f"当前工作区 URI         : {ws_uri}")
    print(f"目标 Sidecar 配置根目录: {SIDECARS_ROOT}")
    print("-" * 68)

    do_write = a.install and not a.dry_run
    for bp in blueprints:
        sid = bp.stem
        payload = render_blueprint(bp, ws_posix, ws_uri)
        target = SIDECARS_ROOT / sid / "sidecar.json"
        exists = target.exists()

        if not do_write:
            state = "已存在" if exists else "待创建"
            print(f"[DRY-RUN] {sid} ({payload.get('display_name')}) -> {target} [{state}]")
            continue

        if exists and not a.overwrite:
            print(f"[SKIP]    {sid} 已存在于 {target}（如需更新为当前文件夹路径请加 --overwrite）")
            continue

        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        action = "OVERWRITE" if exists else "CREATED"
        print(f"[{action}] {sid} -> {target}")

    print("-" * 68)
    if do_write:
        print("已完成配置文件写入。安全提示：新写入的定时任务默认处于 DISABLED（未启用）状态，")
        print("请在 Antigravity 对话卡片点击 Enable 或打开 Automations 面板确认权限并启用。")
    else:
        print("以上为预览结果。确认无误后运行 `--install`（或 `--install --overwrite`）正式写入配置。")


if __name__ == "__main__":
    main()
