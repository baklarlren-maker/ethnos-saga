# -*- coding: utf-8 -*-
"""一键无损刷新《GitHub宝库_写作共创全链路.xlsx》全部仓库实时星标/Fork/Watch/推送日期。
保留全部商务样式、DataBar 色块条、色阶、超链接与图表。
用法：uv run --python 3.12 --with openpyxl python 91-Toolbox/refresh_github_radar.py
"""
from __future__ import annotations
import datetime, json, os, pathlib, subprocess, sys, tempfile
import openpyxl

HERE = pathlib.Path(__file__).resolve().parent
XLSX = HERE / "GitHub宝库_写作共创全链路.xlsx"
GH = os.environ.get("GH_CMD", "gh.cmd" if sys.platform == "win32" else "gh")

FIELDS = "nameWithOwner stargazerCount forkCount watchers { totalCount } pushedAt isArchived"


def fetch_batch(full_names: list[str]) -> dict[str, dict]:
    out = {}
    for i in range(0, len(full_names), 25):
        chunk = full_names[i:i + 25]
        parts = []
        for j, fn in enumerate(chunk):
            o, n = fn.split("/", 1)
            parts.append(f'r{j}: repository(owner: "{o}", name: "{n}") {{ {FIELDS} }}')
        q = "query { " + " ".join(parts) + " }"
        with tempfile.NamedTemporaryFile("w", suffix=".graphql", delete=False, encoding="utf-8") as f:
            f.write(q); path = f.name
        try:
            p = subprocess.run([GH, "api", "graphql", "-F", f"query=@{path}"], capture_output=True, text=True, encoding="utf-8")
            stdout = (p.stdout or "").strip()
            if stdout.startswith("{"):
                data = (json.loads(stdout).get("data") or {})
                for j, fn in enumerate(chunk):
                    node = data.get(f"r{j}")
                    if node:
                        out[fn] = node
        finally:
            os.unlink(path)
    return out


def main():
    if not XLSX.exists():
        sys.exit(f"[ERR] 未找到 {XLSX}")
    wb = openpyxl.load_workbook(XLSX)
    ws2 = wb["02_宝库主表"]
    ws7 = wb["07_落选与避坑清单"]
    today = datetime.date.today()
    now_str = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    names = []
    for r in range(2, ws2.max_row + 1):
        fn = ws2.cell(r, 4).value
        if fn and "/" in str(fn):
            names.append(str(fn))
    for r in range(2, ws7.max_row + 1):
        fn = ws7.cell(r, 2).value
        if fn and "/" in str(fn):
            names.append(str(fn))

    print(f"正在通过 GitHub GraphQL API 实时刷新 {len(set(names))} 个仓库...")
    live = fetch_batch(sorted(set(names)))
    upd2 = upd7 = 0
    for r in range(2, ws2.max_row + 1):
        fn = str(ws2.cell(r, 4).value or "")
        node = live.get(fn)
        if not node:
            continue
        pdate = datetime.date.fromisoformat(node["pushedAt"][:10])
        ws2.cell(r, 11, int(node["stargazerCount"]))
        ws2.cell(r, 12, int(node["forkCount"]))
        ws2.cell(r, 13, int(node["watchers"]["totalCount"]))
        ws2.cell(r, 14, pdate)
        ws2.cell(r, 15, f"=DATE({today.year},{today.month},{today.day})-N{r}")
        ws2.cell(r, 28, now_str)
        upd2 += 1

    for r in range(2, ws7.max_row + 1):
        fn = str(ws7.cell(r, 2).value or "")
        node = live.get(fn)
        if not node:
            continue
        ws7.cell(r, 5, int(node["stargazerCount"]))
        ws7.cell(r, 6, int(node["forkCount"]))
        ws7.cell(r, 7, int(node["watchers"]["totalCount"]))
        ws7.cell(r, 8, node["pushedAt"][:10])
        ws7.cell(r, 9, "是" if node["isArchived"] else "否")
        upd7 += 1

    wb.save(XLSX)
    print(f"刷新完成：主表更新 {upd2} 个，落选表更新 {upd7} 个（时间：{now_str}）")


if __name__ == "__main__":
    main()
