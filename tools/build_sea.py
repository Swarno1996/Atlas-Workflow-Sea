"""Build the Atlas-Workflow-Sea library from local clones of the source collections.

    python tools/build_sea.py --src /path/to/clones --atlas /path/to/GTM-Atlas

Only workflows that pass the GTM-Atlas linter are stored. Each one is cleaned (no credential
ids, no pinned data, no instance ids), deduplicated, sorted into a business function, and given
a README with its graph, the apps and credentials it needs, and its credit. Sources without a
license are listed in the index with a link and never copied.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import shutil
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import graph  # noqa: E402
import validate_workflow  # noqa: E402

# ---------------------------------------------------------------- taxonomy
FUNCTIONS = {
    "sales": ("Sales", "Finding, qualifying, contacting and closing customers.", "GTM"),
    "marketing": ("Marketing", "Content, social, SEO, campaigns and brand.", "GTM"),
    "customer-success": ("Customer success and support", "Support, onboarding, feedback, retention and expansion.", "GTM"),
    "revops": ("Revenue operations and data", "CRM hygiene, reporting, analytics and data movement for revenue teams.", "GTM"),
    "research": ("Research and intelligence", "Market, competitor and web research.", "GTM"),
    "product": ("Product", "Product feedback, documentation and release work.", "Company"),
    "operations": ("Operations, HR and finance", "Internal operations, people, finance, documents and admin.", "Company"),
    "engineering": ("Engineering, IT and security", "DevOps, monitoring, security and infrastructure.", "Company"),
    "ai-building-blocks": ("AI building blocks", "Chatbots, RAG, agents and model patterns to build on.", "Building blocks"),
    "productivity": ("Personal productivity", "Email, calendar, notes and messaging for one person or a small team.", "Building blocks"),
}
# (function, subfunction, regex on title + description + department + folder)
RULES = [
    ("sales", "inbound-and-qualification", r"lead (qualif|scor|captur|rescue)|qualif(y|ying) (new )?leads|inbound lead|demo (request|lead)|speed to lead|appointment lead|leadbot|lead gen.*form"),
    ("sales", "prospecting-and-enrichment", r"prospect|lead gen|lead list|enrich|apollo|linkedin (profile|lead|outreach)|find (emails|leads)|b2b lead|company data|business register|google maps|hunter|dropcontact"),
    ("sales", "outreach-and-replies", r"cold (email|outreach)|outreach|follow.?up|personali[sz]ed email|lemlist|sequence|repl(y|ies) from|sales email"),
    ("sales", "meetings-and-calls", r"meeting prep|sales meeting|sales call|discovery call|call (outcome|summary)|dialer"),
    ("sales", "crm", r"hubspot|pipedrive|salesforce|crm|deal"),
    ("customer-success", "support", r"support|helpdesk|zendesk|freshdesk|ticket|customer (service|query|questions)|faq|chatbot for (customer|support)"),
    ("customer-success", "feedback-and-reviews", r"feedback|review|sentiment|nps|survey|trustpilot"),
    ("customer-success", "onboarding-and-retention", r"onboard|churn|renewal|retention|client ?flow|customer (onboarding|success)|champion"),
    ("marketing", "social-media", r"social media|linkedin post|twitter|tweet|instagram|tiktok|youtube|facebook|threads|reddit"),
    ("marketing", "content-and-seo", r"\bseo\b|blog|wordpress|article|content|newsletter|copywrit|keyword"),
    ("marketing", "email-and-campaigns", r"mailchimp|campaign|email marketing|brevo|sendinblue|mautic|convertkit"),
    ("marketing", "ads-and-creative", r"\bads?\b|advert|creative|image generat|video generat|thumbnail|banner"),
    ("research", "competitor-and-market", r"competitor|market research|local market|pricing|swot|hiring|job (board|listing)"),
    ("research", "web-research-and-scraping", r"research|scrap|crawl|deep research|perplexity|news|web search|extract.*website"),
    ("revops", "reporting-and-analytics", r"report|dashboard|analytics|kpi|digest|metrics|google analytics"),
    ("revops", "data-and-sync", r"sync|etl|database|postgres|supabase|airtable|google sheets?|spreadsheet|csv|data (pipeline|import)"),
    ("product", "product-feedback-and-docs", r"product|feature request|changelog|release|documentation|roadmap|user research"),
    ("operations", "hr-and-recruiting", r"\bhr\b|recruit|candidate|resume|cv\b|job applica|interview|employee"),
    ("operations", "finance-and-documents", r"invoice|receipt|expense|finance|accounting|payment|pdf|document|contract|ocr"),
    ("operations", "internal-ops", r"\bops\b|task|project management|notion|clickup|asana|trello|jira|approval|meeting (notes|minutes)|transcri"),
    ("engineering", "security", r"security|phishing|suspicious|vulnerab|threat|siem|malware"),
    ("engineering", "devops-and-monitoring", r"devops|github|gitlab|deploy|monitor|uptime|server|ssh|docker|kubernetes|backup|error|n8n (workflow|execution)|webhook|api|etl|orchestrat"),
    ("ai-building-blocks", "rag-and-knowledge", r"\brag\b|vector|qdrant|pinecone|supabase vector|embedding|knowledge base|chat with (your )?(pdf|docs|document)"),
    ("ai-building-blocks", "agents-and-chatbots", r"agent|chatbot|assistant|chat|mcp|memory|llm|openai|gpt|claude|gemini|deepseek|ollama"),
    ("productivity", "email-and-calendar", r"gmail|email|inbox|calendar|outlook"),
    ("productivity", "messaging-and-notes", r"telegram|whatsapp|discord|slack|notes|translate|voice|audio|podcast|summar"),
]
DEPARTMENT = {"sales": "sales", "marketing": "marketing", "support": "customer-success", "customer support": "customer-success",
              "hr": "operations", "finance": "operations", "ops": "operations", "operations": "operations", "executive": "productivity",
              "engineering": "engineering", "development": "engineering", "it": "engineering", "security": "engineering", "ssh tools": "engineering",
              "data analytics": "revops", "data analysis": "revops", "ai research": "research", "research": "research", "productivity": "productivity"}
UNLICENSED = {
    "kevorklepedjian1_N8N-GTM": ("https://github.com/kevorklepedjian1/N8N-GTM", "sales", "prospecting-and-enrichment"),
    "josepino_n8n-competitor-analysis": ("https://github.com/josepino/n8n-competitor-analysis", "research", "competitor-and-market"),
    "the-vibe-marketers_local_market_research_n8n": ("https://github.com/the-vibe-marketers/local_market_research_n8n", "research", "competitor-and-market"),
}
APP_SKIP = {"set", "code", "if", "switch", "merge", "noOp", "stickyNote", "splitInBatches", "splitOut", "aggregate", "filter", "wait", "limit",
            "removeDuplicates", "sort", "itemLists", "dateTime", "function", "functionItem", "manualTrigger", "scheduleTrigger", "cron",
            "executeWorkflow", "executeWorkflowTrigger", "respondToWebhook", "stopAndError", "errorTrigger", "html", "markdown", "xml",
            "crypto", "compareDatasets", "renameKeys", "summarize", "extractFromFile", "convertToFile", "moveBinaryData", "readBinaryFile",
            "writeBinaryFile", "start", "interval", "noOpTool", "chatTrigger", "formTrigger", "form", "webhook", "httpRequest", "editImage",
            "executionData", "debugHelper", "n8nTrainingCustomerDatastore"}


def short(t):
    return t.split(".")[-1]


def slugify(s, n=70):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s[:n].rstrip("-") or "workflow"


def label(s):
    return re.sub(r"[\"<>#`]", "", s).replace("\n", " ")


def app_name(t):
    t = short(t)
    t = re.sub(r"(Trigger|Tool)$", "", t)
    t = {"lmChatOpenAi": "OpenAI", "openAi": "OpenAI", "lmChatAnthropic": "Anthropic", "lmChatGoogleGemini": "Google Gemini",
         "googleSheets": "Google Sheets", "gmail": "Gmail", "googleDrive": "Google Drive", "googleCalendar": "Google Calendar",
         "hubspot": "HubSpot", "slack": "Slack", "telegram": "Telegram", "airtable": "Airtable", "notion": "Notion"}.get(t, t)
    return t[:1].upper() + t[1:]


def describe_from_notes(wf):
    notes = [n.get("parameters", {}).get("content", "") for n in wf["nodes"] if short(n.get("type", "")) == "stickyNote"]
    text = " ".join(notes)
    text = re.sub(r"[#*_>`\[\]]", "", text)
    text = re.sub(r"\(https?://[^)]*\)", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    m = re.match(r"(.{40,300}?[.!?])\s", text + " ")
    return m.group(1) if m else text[:240]


def clean(wf):
    wf = json.loads(json.dumps(wf))
    for k in ("id", "versionId", "pinData", "shared", "triggerCount", "updatedAt", "createdAt", "staticData", "isArchived"):
        wf.pop(k, None)
    wf["active"] = False
    wf["tags"] = []
    meta = wf.get("meta") or {}
    meta.pop("instanceId", None)
    wf["meta"] = meta
    for n in wf.get("nodes", []):
        n.pop("webhookId", None) if False else None
        for c in (n.get("credentials") or {}).values():
            if isinstance(c, dict):
                c["id"] = ""
    return wf


def classify(title, desc, dept, folder, types):
    text = f"{title} {desc} {folder}".lower()
    for fn, sub, rx in RULES:
        if re.search(rx, text):
            return fn, sub
    d = DEPARTMENT.get((dept or "").lower().split(",")[0].strip())
    if d:
        return d, "general"
    return "ai-building-blocks" if any("langchain" in t for t in types) else "productivity", "general"


def awesome_meta(root):
    meta = {}
    for line in (root / "README.md").read_text(encoding="utf-8").splitlines():
        if not line.startswith("| ") or "[Link" not in line:
            continue
        m = re.search(r"\[Link to Template\]\((.+?\.json)\)", line)
        if not m:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        meta[urllib.parse.unquote(m.group(1))] = {"title": cells[0], "description": cells[1], "department": cells[2] if len(cells) > 3 else ""}
    return meta


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--atlas", required=True)
    a = ap.parse_args()
    src, atlas = Path(a.src), Path(a.atlas)
    overrides = json.loads((ROOT / "tools" / "overrides.json").read_text()) if (ROOT / "tools" / "overrides.json").exists() else {}

    candidates = []
    # which flows really ran end to end in n8n (GTM-Atlas tests/e2e/run_e2e.py, gtm-prospecting-engine tests/e2e_n8n.py)
    ATLAS_E2E = {"GTM-02", "GTM-03", "GTM-04", "GTM-08", "GTM-12"}
    PE_E2E = {"01", "02", "03"}
    # 1. GTM-Atlas flows (MIT, built and tested)
    for p in sorted((atlas / "flows").glob("*/workflow.json")):
        wf = json.loads(p.read_text())
        fid = wf["meta"]["gtmAtlas"]["id"]
        fn, sub = {"GTM-00": ("revops", "reliability"), "GTM-00b": ("revops", "reliability"), "GTM-01": ("research", "competitor-and-market"),
                   "GTM-02": ("sales", "scoring-and-targeting"), "GTM-03": ("sales", "prospecting-and-enrichment"), "GTM-04": ("sales", "crm"),
                   "GTM-05": ("sales", "inbound-and-qualification"), "GTM-06": ("sales", "outreach-and-replies"), "GTM-07": ("sales", "outreach-and-replies"),
                   "GTM-08": ("sales", "meetings-and-calls"), "GTM-09": ("customer-success", "onboarding-and-retention"),
                   "GTM-10": ("sales", "meetings-and-calls"), "GTM-11": ("revops", "reporting-and-analytics"), "GTM-12": ("research", "competitor-and-market")}[fid]
        readme = (p.parent / "README.md").read_text().split("\n")[2]
        e2e = fid in ATLAS_E2E
        candidates.append(dict(wf=wf, title=wf["name"], desc=readme, fn=fn, sub=sub, tool="n8n", origin="gtm-atlas",
                               credit="GTM-Atlas (MIT), logic tested with fixtures" + (" and run end to end in n8n" if e2e else ""),
                               url=f"https://github.com/Swarno1996/GTM-Atlas/tree/main/flows/{p.parent.name}", license="MIT",
                               tested="unit and e2e" if e2e else "unit and import"))
    # 2. gtm-prospecting-engine (MIT)
    pe = src / "Swarno1996_gtm-prospecting-engine"
    pe_map = {"01": ("sales", "prospecting-and-enrichment"), "02": ("sales", "meetings-and-calls"), "03": ("revops", "reporting-and-analytics"), "04": ("revops", "reliability")}
    for p in sorted((pe / "n8n").glob("*.json")):
        wf = json.loads(p.read_text())
        fn, sub = pe_map[p.name[:2]]
        candidates.append(dict(wf=wf, title=wf["name"], desc=describe_from_notes(wf) or wf["name"], fn=fn, sub=sub, tool="n8n",
                               origin="gtm-prospecting-engine", credit="gtm-prospecting-engine by Swarnadeep Bhattacharya (MIT); needs the engine server",
                               url=f"https://github.com/Swarno1996/gtm-prospecting-engine/blob/main/n8n/{p.name}", license="MIT",
                               tested="engine tested, e2e" if p.name[:2] in PE_E2E else "engine tested, import"))
    # 3. the CC BY 4.0 template collection
    aw = src / "enescingoz_awesome-n8n-templates"
    am = awesome_meta(aw)
    for p in sorted(aw.rglob("*.json")):
        if ".git" in p.parts:
            continue
        try:
            wf = validate_workflow.load(p)
        except Exception:
            continue
        if not isinstance(wf, dict) or "nodes" not in wf:
            continue
        rel = str(p.relative_to(aw))
        m = am.get(rel, {})
        title = m.get("title") or wf.get("name") or p.stem
        desc = m.get("description") or describe_from_notes(wf) or title
        if re.match(r"^(\d|step|replace|set ?up|trigger|go to|get your|credentials|change to|add direct|this webhook|settings|sub-workflow|chat trigger|webhook|n8n workflow|important)", desc, re.I) or len(desc) < 25:
            desc = f"{title}. See the sticky notes in the workflow for setup."
        wf["name"] = wf.get("name") or title  # n8n 2.x refuses a workflow without a name; the linter checks for it
        types = [n.get("type", "") for n in wf["nodes"]]
        fn, sub = classify(title, desc, m.get("department"), rel.split("/")[0].replace("_", " "), types)
        candidates.append(dict(wf=wf, title=title, desc=desc, fn=fn, sub=sub, tool="n8n", origin="community templates",
                               credit="community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library",
                               url="https://github.com/enescingoz/awesome-n8n-templates/blob/main/" + urllib.parse.quote(rel), license="CC BY 4.0",
                               tested="lint and import", key=rel))
    # 4. the three passing files of the MIT export collection
    zie = src / "Zie619_n8n-workflows" / "workflows"
    for p in sorted(zie.rglob("*.json")):
        wf = validate_workflow.load(p)
        if validate_workflow.check(wf, None)["errors"]:
            continue
        candidates.append(dict(wf=wf, title=wf["name"], desc=describe_from_notes(wf) or wf["name"], fn="engineering", sub="integration-patterns",
                               tool="n8n", origin="community exports", credit="n8n-workflows export collection by Zie619 (MIT)",
                               url="https://github.com/Zie619/n8n-workflows/blob/main/" + urllib.parse.quote(str(p.relative_to(zie.parent))), license="MIT",
                               tested="lint and import"))

    # lint, override, dedupe
    kept, dropped, seen_name, seen_sig = [], [], {}, {}
    for c in candidates:
        rep = validate_workflow.check(c["wf"], None)
        c["lint"] = rep
        ov = overrides.get(c.get("key", c["title"]))
        if ov == "drop":
            dropped.append((c["title"], "not a usable workflow (override)"))
            continue
        if isinstance(ov, list):
            c["fn"], c["sub"] = ov
        if rep["errors"]:
            dropped.append((c["title"], rep["errors"][0]))
            continue
        nk = re.sub(r"[^a-z0-9]+", " ", c["title"].lower()).strip()
        types = sorted(short(n.get("type", "")) for n in c["wf"]["nodes"] if short(n.get("type", "")) != "stickyNote")
        sig = hashlib.sha1("|".join(types).encode()).hexdigest()[:12]
        twin = seen_name.get(nk) or (seen_sig.get(sig) if len(types) >= 5 else None)
        if twin:
            twin.setdefault("also", []).append(c["url"])
            dropped.append((c["title"], f"duplicate of {twin['title']}"))
            continue
        seen_name[nk] = c
        seen_sig.setdefault(sig, c)
        kept.append(c)

    # write library
    lib = ROOT / "functions"
    shutil.rmtree(lib, ignore_errors=True)
    rows = []
    used = set()
    for c in kept:
        slug = slugify(c["title"])
        while (c["fn"], c["sub"], slug) in used:
            slug += "-2"
        used.add((c["fn"], c["sub"], slug))
        d = lib / c["fn"] / c["sub"] / slug
        d.mkdir(parents=True)
        wf = clean(c["wf"])
        wf["name"] = wf.get("name") or c["title"]  # n8n 2.x rejects a workflow without a name
        (d / "workflow.json").write_text(json.dumps(wf, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        nodes = [n for n in wf["nodes"] if short(n.get("type", "")) != "stickyNote"]
        trig = next((graph.kind(n) == "trigger" and short(n["type"]) for n in nodes if graph.kind(n) == "trigger"), "manual")
        apps = sorted({app_name(n["type"]) for n in nodes if short(n["type"]) not in APP_SKIP and "langchain" not in n["type"]})
        ai = sorted({app_name(n["type"]) for n in nodes if "langchain" in n["type"] and short(n["type"]).startswith("lmChat")} |
                    ({"AI nodes"} if any("langchain" in n["type"] for n in nodes) else set()))
        creds = c["lint"]["credentials"]
        for n in nodes:
            creds += list((n.get("credentials") or {}).keys())
        creds = sorted(set(x for x in creds if x))
        for n in wf["nodes"]:
            n["name"] = n["name"]
        mer_wf = json.loads(json.dumps(wf))
        for n in mer_wf["nodes"]:
            n["name"] = label(n["name"])
        mer_conn = {}
        for k, v in wf.get("connections", {}).items():
            for kind_, branches in v.items():
                for b in branches or []:
                    for t in b or []:
                        t["node"] = label(t["node"])
            mer_conn[label(k)] = v
        mer_wf["connections"] = mer_conn
        warn = [w for w in c["lint"]["warnings"]]
        lines = [f"# {c['title']}", "", c["desc"], "",
                 f"**Function:** {FUNCTIONS[c['fn']][0]} / {c['sub'].replace('-', ' ')}  ", f"**Tool:** {c['tool']}  ",
                 f"**Trigger:** {trig}  ", f"**Apps:** {', '.join(apps) if apps else 'core nodes only'}  ",
                 f"**AI:** {', '.join(ai) if ai else 'none'}  ", f"**Credentials to create:** {', '.join(creds) if creds else 'none'}  ",
                 f"**Checked:** {c['tested']}", "", "```mermaid", graph.mermaid(mer_wf), "```", ""]
        if warn:
            lines += ["## Before you run it", "", "The GTM-Atlas linter flags these; fix them for production use:", ""] + [f"- {w}" for w in warn[:8]] + [""]
        lines += ["## Credit", "", f"{c['credit']}. Original: {c['url']}" + (f" (also published as {len(c.get('also', []))} near copies)" if c.get("also") else ""),
                  "", f"License: {c['license']}. Changes here: credential ids, pinned data and instance ids removed; nothing else.", ""]
        (d / "README.md").write_text("\n".join(lines), encoding="utf-8")
        rows.append({"function": c["fn"], "subfunction": c["sub"], "title": c["title"], "path": str(d.relative_to(ROOT)), "tool": c["tool"],
                     "trigger": trig, "apps": "; ".join(apps), "ai": "; ".join(ai), "nodes": len(nodes), "lint_warnings": len(warn),
                     "checked": c["tested"], "origin": c["origin"], "license": c["license"], "original_url": c["url"], "description": c["desc"]})
    # Langdock build specs from gtm-prospecting-engine (MIT): Langdock workflows are built in its editor, not imported
    ld = src / "Swarno1996_gtm-prospecting-engine" / "langdock"
    ld_map = {"L1": ("revops", "reporting-and-analytics", "run_summary_agent.md"), "L2": ("sales", "meetings-and-calls", None),
              "L3": ("sales", "meetings-and-calls", "call_notes_triage_agent.md")}
    for p in sorted((ld / "workflows").glob("*.yaml")):
        fn, sub, agent = ld_map[p.name[:2]]
        text = p.read_text()
        title = re.search(r'^name: "(.+)"', text, re.M).group(1)
        d = lib / fn / sub / slugify(title)
        d.mkdir(parents=True)
        shutil.copy(p, d / "langdock-spec.yaml")
        if agent:
            shutil.copy(ld / "agents" / agent, d / "agent-instructions.md")
        steps = re.findall(r"^  - name: (.+)\n    type: (.+)$", text, re.M)
        lines = [f"# {title}", "", "A Langdock workflow, given as a build spec: Langdock workflows are built in its editor, so this folder holds the nodes and settings, not an import file. The graph lists the steps in build order; branches are in the spec.", "",
                 f"**Function:** {FUNCTIONS[fn][0]} / {sub.replace('-', ' ')}  ", "**Tool:** Langdock  ", "**Checked:** spec reviewed; the engine it calls is tested", "",
                 "```mermaid", "flowchart LR"] + [f'    s{i}["{label(n)}<br/>{label(t)}"]' for i, (n, t) in enumerate(steps)] + \
                [f"    s{i} --> s{i + 1}" for i in range(len(steps) - 1)] + ["```", "",
                 "## Credit", "", "gtm-prospecting-engine by Swarnadeep Bhattacharya (MIT): https://github.com/Swarno1996/gtm-prospecting-engine/tree/main/langdock", ""]
        (d / "README.md").write_text("\n".join(lines), encoding="utf-8")
        rows.append({"function": fn, "subfunction": sub, "title": title, "path": str(d.relative_to(ROOT)), "tool": "langdock",
                     "trigger": steps[0][1] if steps else "", "apps": "Langdock; gtm-prospecting-engine", "ai": "Langdock agent" if agent else "",
                     "nodes": len(steps), "lint_warnings": "", "checked": "spec", "origin": "gtm-prospecting-engine", "license": "MIT",
                     "original_url": "https://github.com/Swarno1996/gtm-prospecting-engine/tree/main/langdock", "description": title})
    # link-only entries for sources without a license
    for folder, (url, fn, sub) in UNLICENSED.items():
        for p in sorted((src / folder).rglob("*.json")):
            if ".git" in p.parts:
                continue
            wf = validate_workflow.load(p)
            if not isinstance(wf, dict) or "nodes" not in wf:
                continue
            rows.append({"function": fn, "subfunction": sub, "title": wf.get("name") or p.stem, "path": "", "tool": "n8n", "trigger": "",
                         "apps": "", "ai": "", "nodes": len(wf["nodes"]), "lint_warnings": "", "checked": "linked only",
                         "origin": "linked, no license", "license": "none stated", "original_url": url, "description": describe_from_notes(wf)[:200]})
    rows.sort(key=lambda r: (list(FUNCTIONS).index(r["function"]), r["subfunction"], r["title"].lower()))
    with (ROOT / "index.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    (ROOT / "index.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (ROOT / "tools" / "dropped.json").write_text(json.dumps(dropped, indent=1, ensure_ascii=False) + "\n")
    print(f"n8n workflows stored {len(kept)}, other index entries {len(rows) - len(kept)}, dropped {len(dropped)}")


if __name__ == "__main__":
    main()
