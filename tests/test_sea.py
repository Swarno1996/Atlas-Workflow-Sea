"""The library keeps its promises: every stored workflow lints clean, carries a README and a credit, and is indexed."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import validate_workflow  # noqa: E402

INDEX = json.loads((ROOT / "index.json").read_text())
FILES = sorted((ROOT / "functions").rglob("workflow.json"))


def test_index_and_files_agree():
    indexed = {r["path"] for r in INDEX if r["path"] and r["tool"] == "n8n"}
    on_disk = {str(p.parent.relative_to(ROOT)) for p in FILES}
    assert indexed == on_disk
    assert len(FILES) >= 300


@pytest.mark.parametrize("path", FILES, ids=lambda p: p.parent.name[:40])
def test_workflow_lints_and_is_clean(path):
    wf = json.loads(path.read_text())
    assert wf.get("name"), "n8n 2.x rejects a workflow without a name"
    assert not validate_workflow.check(wf, None)["errors"]
    for n in wf["nodes"]:
        for c in (n.get("credentials") or {}).values():
            assert not (isinstance(c, dict) and c.get("id")), "credential id left in"
    assert "pinData" not in wf and "instanceId" not in (wf.get("meta") or {})


def test_every_entry_has_readme_and_credit():
    for r in INDEX:
        if not r["path"]:
            assert r["original_url"].startswith("https://")
            continue
        readme = (ROOT / r["path"] / "README.md").read_text()
        assert "## Credit" in readme and r["license"] in readme or r["tool"] == "langdock"


def test_function_pages_exist():
    for fn in {r["function"] for r in INDEX}:
        assert (ROOT / "functions" / fn / "README.md").exists()
