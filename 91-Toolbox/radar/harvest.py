# -*- coding: utf-8 -*-
"""GitHub 宝库 · 候选仓库采集（数据全部来自 GitHub GraphQL API，绝不手填）。
用法：uv run --python 3.12 python 91-Toolbox/radar/harvest.py [--seeds-only]
输出：91-Toolbox/radar/data/candidates.json
"""
import json, os, subprocess, sys, tempfile, time, datetime, pathlib

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from directions import DIRECTIONS, CUTOFF  # noqa: E402

DATA = HERE / "data"; DATA.mkdir(exist_ok=True)
OUT = DATA / "candidates.json"
GH = os.environ.get("GH_CMD", "gh.cmd")

FIELDS = """
nameWithOwner url description homepageUrl stargazerCount forkCount
watchers { totalCount } pushedAt createdAt isArchived isFork
licenseInfo { spdxId } primaryLanguage { name }
repositoryTopics(first: 12) { nodes { topic { name } } }
"""


def gql(query: str, retries: int = 4):
    with tempfile.NamedTemporaryFile("w", suffix=".graphql", delete=False, encoding="utf-8") as f:
        f.write(query); path = f.name
    try:
        for i in range(retries):
            p = subprocess.run([GH, "api", "graphql", "-F", f"query=@{path}"], capture_output=True, text=True, encoding="utf-8")
            stdout = (p.stdout or "").strip()
            if stdout.startswith("{"):
                try:
                    parsed = json.loads(stdout)
                    if isinstance(parsed, dict) and parsed.get("data"):
                        return parsed
                except json.JSONDecodeError:
                    pass
            if p.returncode == 0 and stdout:
                return json.loads(stdout)
            err = (p.stderr or stdout)[:300]
            print(f"  ! retry {i+1}: {err}", flush=True)
            time.sleep(20 * (i + 1))
        return None
    finally:
        os.unlink(path)


def norm(node):
    return {
        "full_name": node["nameWithOwner"], "url": node["url"],
        "description": (node.get("description") or "").strip(),
        "homepage": node.get("homepageUrl") or "",
        "stars": node["stargazerCount"], "forks": node["forkCount"],
        "watchers": node["watchers"]["totalCount"], "pushed_at": node["pushedAt"],
        "created_at": node["createdAt"], "archived": node["isArchived"], "is_fork": node["isFork"],
        "license": (node.get("licenseInfo") or {}).get("spdxId") or "",
        "language": (node.get("primaryLanguage") or {}).get("name") or "",
        "topics": [t["topic"]["name"] for t in node["repositoryTopics"]["nodes"]],
    }


def esc(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"')


def main():
    db = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {"repos": {}, "queries_done": []}
    done = set(db["queries_done"])
    seeds_only = "--seeds-only" in sys.argv
    if not seeds_only:
        for d in DIRECTIONS:
            for q in d["queries"]:
                key = f'{d["id"]}|{q}'
                if key in done:
                    continue
                s = f"{q} pushed:>={CUTOFF} archived:false stars:>=100 sort:stars-desc"
                res = gql(f'query {{ search(query: "{esc(s)}", type: REPOSITORY, first: 30) {{ repositoryCount nodes {{ ... on Repository {{ {FIELDS} }} }} }} }}')
                if not res or "data" not in res:
                    print(f"[FAIL] {key}", flush=True); continue
                nodes = [n for n in res["data"]["search"]["nodes"] if n]
                for n in nodes:
                    r = norm(n)
                    e = db["repos"].setdefault(r["full_name"], {**r, "directions": [], "hits": []})
                    e.update(r)
                    if d["id"] not in e["directions"]:
                        e["directions"].append(d["id"])
                    e["hits"].append(q)
                db["queries_done"].append(key)
                print(f'[{d["id"]}] {q!r}: total={res["data"]["search"]["repositoryCount"]} got={len(nodes)}', flush=True)
                OUT.write_text(json.dumps(db, ensure_ascii=False, indent=1), encoding="utf-8")
                time.sleep(2.2)
    # seeds（必查仓库，可能不在搜索前 30）
    seed_file = HERE / "seeds.txt"
    if seed_file.exists():
        seeds = []
        for line in seed_file.read_text(encoding="utf-8").splitlines():
            line = line.split("#")[0].strip()
            if line and "|" in line:
                did, full = [x.strip() for x in line.split("|", 1)]
                seeds.append((did, full))
        for i in range(0, len(seeds), 25):
            chunk = seeds[i:i + 25]
            parts = []
            for j, (_, full) in enumerate(chunk):
                o, n = full.split("/", 1)
                parts.append(f'r{j}: repository(owner: "{esc(o)}", name: "{esc(n)}") {{ {FIELDS} }}')
            res = gql("query { " + " ".join(parts) + " }")
            data = (res or {}).get("data") or {}
            for j, (did, full) in enumerate(chunk):
                node = data.get(f"r{j}")
                if not node:
                    print(f"[SEED MISSING] {full}", flush=True)
                    ms = db.setdefault("missing_seeds", [])
                    if full not in ms:
                        ms.append(full)
                    continue
                r = norm(node)
                e = db["repos"].setdefault(r["full_name"], {**r, "directions": [], "hits": []})
                e.update(r)
                if did not in e["directions"]:
                    e["directions"].append(did)
                e["hits"].append("seed")
                e["seed"] = True
            time.sleep(1)
    db["collected_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    OUT.write_text(json.dumps(db, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"DONE repos={len(db['repos'])}", flush=True)


if __name__ == "__main__":
    main()
