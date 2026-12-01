"""Write the function pages and the counts in the README from index.json.

    python tools/render_sea.py
"""
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_sea import FUNCTIONS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def short(s, n):
    s = re.sub(r"\s+", " ", s or "").strip().replace("|", "/")
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "..."


def main():
    rows = json.loads((ROOT / "index.json").read_text())
    by_fn = defaultdict(list)
    for r in rows:
        by_fn[r["function"]].append(r)
    for fn, items in by_fn.items():
        name, about, lens = FUNCTIONS[fn]
        subs = defaultdict(list)
        for r in items:
            subs[r["subfunction"]].append(r)
        out = [f"# {name}", "", about, "", f"{len(items)} entries. Lens: {lens}. Back to the [map](../../README.md).", ""]
        out += ["| Area | Entries |", "|---|---|"] + [f"| [{s.replace('-', ' ')}](#{s}) | {len(v)} |" for s, v in sorted(subs.items())] + [""]
        for s, v in sorted(subs.items()):
            out += [f"## {s.replace('-', ' ').capitalize()}", "", "| Workflow | What it does | Tool | Apps | Checked |", "|---|---|---|---|---|"]
            for r in sorted(v, key=lambda r: r["title"].lower()):
                link = f"[{short(r['title'], 70)}]({Path(r['path']).relative_to('functions/' + fn)}/README.md)" if r["path"] else f"[{short(r['title'], 70)}]({r['original_url']}) (linked)"
                out.append(f"| {link} | {short(r['description'], 150)} | {r['tool']} | {short(r['apps'] or r['ai'], 60)} | {r['checked']} |")
            out.append("")
        (ROOT / "functions" / fn / "README.md").write_text("\n".join(out), encoding="utf-8")

    c = Counter(r["function"] for r in rows)
    n8n = sum(1 for r in rows if r["tool"] == "n8n" and r["path"])
    lang = sum(1 for r in rows if r["tool"] == "langdock")
    linked = sum(1 for r in rows if not r["path"])
    table = ["| Lens | Function | Entries | What is in it |", "|---|---|---|---|"]
    for fn, (name, about, lens) in FUNCTIONS.items():
        if c[fn]:
            table.append(f"| {lens} | [{name}](functions/{fn}/README.md) | {c[fn]} | {about} |")
    stats = {"n8n": n8n, "langdock": lang, "linked": linked, "total": len(rows), "table": "\n".join(table)}
    readme = (ROOT / "tools" / "README.template.md").read_text()
    for k, v in stats.items():
        readme = readme.replace("{{" + k + "}}", str(v))
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    print(stats["total"], "entries;", n8n, "n8n;", lang, "langdock;", linked, "linked")


if __name__ == "__main__":
    main()
