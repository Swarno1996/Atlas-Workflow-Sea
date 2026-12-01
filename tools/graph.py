"""Draw a Mermaid flowchart from an n8n workflow's own connections."""
import validate_workflow

SHAPES = {  # node type -> mermaid shape template
    "trigger": '{id}(["{label}"])', "decision": '{id}{{"{label}"}}', "code": '{id}[["{label}"]]',
    "table": '{id}[("{label}")]', "call": '{id}[/"{label}"/]', "ai": '{id}>"{label}"]', "default": '{id}["{label}"]',
}
CLASS = {"trigger": "trig", "decision": "dec", "code": "code", "table": "store", "call": "sub", "ai": "ai", "default": "act"}
def kind(n):
    t = n["type"].split(".")[-1]
    if t in validate_workflow.TRIGGER_TYPES or t.lower().endswith("trigger") or t == "webhook":
        return "trigger"
    if t in ("if", "switch"):
        return "decision"
    if t == "code":
        return "code"
    if t == "dataTable":
        return "table"
    if t == "executeWorkflow":
        return "call"
    if "langchain" in n["type"]:
        return "ai"
    return "default"


def mermaid(wf: dict) -> str:
    nodes = [n for n in wf["nodes"] if not n["type"].endswith("stickyNote")]
    ids = {n["name"]: f"n{i}" for i, n in enumerate(nodes)}
    lines = ["flowchart LR"]
    for n in nodes:
        k = kind(n)
        label = n["name"].replace('"', "'")
        lines.append("    " + SHAPES[k].format(id=ids[n["name"]], label=label) + f":::{CLASS[k]}")
    for src, outs in (wf.get("connections") or {}).items():
        if src not in ids:
            continue
        for ktype, branches in (outs or {}).items():
            sw = next((n for n in nodes if n["name"] == src), None)
            for i, branch in enumerate(branches or []):
                for c in branch or []:
                    if c.get("node") not in ids:
                        continue
                    if ktype != "main":
                        lines.append(f"    {ids[src]} -.-> {ids[c['node']]}")
                        continue
                    lab = ""
                    if sw and sw["type"].endswith(".if"):
                        lab = "yes" if i == 0 else "no"
                    elif sw and sw["type"].endswith(".switch"):
                        rules = (sw["parameters"].get("rules") or {}).get("values") or []
                        lab = (rules[i].get("outputKey") or "") if i < len(rules) else "other"
                    lines.append(f"    {ids[src]} -->{('|' + lab + '|') if lab else ''} {ids[c['node']]}")
    lines += ["    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018",
              "    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018",
              "    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c",
              "    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240",
              "    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247",
              "    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12",
              "    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018"]
    return "\n".join(lines)


