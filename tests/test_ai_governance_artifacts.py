"""Structural tests for the AI governance additions (Improvement Plan implementation)."""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _read(p):
    return (ROOT / p).read_text(encoding="utf-8")


def test_new_contracts_parse_and_require_key_fields():
    required = {
        "ai_pair_covenant.schema.json": {"human_owner", "autonomy_level", "ceiling_level", "task_id", "tenant_id"},
        "pair_task_ledger_entry.schema.json": {"actor_type", "actor_id", "task_id", "trace_id"},
        "audit_response.schema.json": {"item_id", "assessor_id", "cycle_id"},
        "readiness_score.schema.json": {"final_level", "cap_level", "criteria_level", "confidence"},
        "maturity_finding.schema.json": {"owner", "due_date", "severity"},
        "improvement_change.schema.json": {"source_finding_ids", "decision_record_ref", "status"},
    }
    for name, keys in required.items():
        schema = json.loads(_read(f"contracts/{name}"))
        assert keys <= set(schema["required"]), name


def test_improvement_change_requires_generator_judge_separation_fields():
    schema = json.loads(_read("contracts/improvement_change.schema.json"))
    sep = schema["properties"]["separation"]
    assert set(sep["required"]) == {"generator_model_id", "judge_model_ids"}


def test_agent_registry_catalogue_and_files_agree():
    registry = json.loads(_read("agents/agent_registry.json"))
    ids = [a["id"] for a in registry]
    assert ids == [f"A{n:02d}" for n in range(1, 54)]
    catalogue = _read("agents/AGENT_CATALOGUE.md")
    for aid in ids:
        assert f"| {aid} |" in catalogue, aid
        assert list((ROOT / "agents").glob(f"{aid.lower()}-*.md")), aid


def test_new_skills_have_column_zero_frontmatter():
    for name in ("ea-trl-maturity-assessment", "ai-pair-covenant-review", "framework-improvement-cycle"):
        text = _read(f"skills/{name}/SKILL.md")
        assert text.startswith("---\n"), name
        assert f"name: {name}\n" in text


def test_ai_pair_yaml_matches_machine_overlay():
    overlay = json.loads(_read("maturity/policy/ai_pair_finance_overlay.json"))
    text = _read("policies/ai_pair.yaml")
    for action, level in overlay["finance_max_autonomy_by_action_class"].items():
        assert re.search(rf"^\s+{action}: {level}$", text, re.M), (action, level)
    assert "A5: prohibited" in text


def test_improvement_loop_keeps_phase_2_disabled_and_forbids_self_approval():
    text = _read("policies/improvement_loop.yaml")
    assert "phase_2_disabled_until_gate_live: [D22_DRM_dreaming, D23_SIM_simulation]" in text
    assert "judge_model_must_differ_from_generator: true" in text
    assert "self_approval: prohibited" in text


def test_sod_separates_generator_judge_and_assessor():
    text = _read("policies/segregation_of_duties.yaml")
    assert "[improvement_candidate_generator, improvement_judge]" in text
    assert "[maturity_assessor, assessed_process_owner]" in text


def test_seed_inventory_matches_register_template():
    with (ROOT / "templates/registers/ai-pair-covenant-register.csv").open(encoding="utf-8") as f:
        header = next(csv.reader(f))
    with (ROOT / "maturity/seed/finance_agent_task_inventory.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert list(rows[0].keys()) == header
    ids = [r["task_id"] for r in rows]
    assert len(ids) == len(set(ids))
    # Owners must be named by the customer; the seed must not invent people.
    assert all(r["human_owner"] == "" for r in rows)


def test_workflow_catalogue_and_sops_are_linked():
    wf = _read("processes/WF_CATALOGUE.md")
    for ref in ("WF41", "WF42", "SOP_EA_TRL_ASSESSMENT.md", "SOP_FRAMEWORK_IMPROVEMENT.md"):
        assert ref in wf
    for sop in ("processes/SOP_EA_TRL_ASSESSMENT.md", "processes/SOP_FRAMEWORK_IMPROVEMENT.md"):
        assert (ROOT / sop).is_file()


def test_improvement_index_links_resolve():
    index = _read("Improvement Suggestion/00_INDEX.md")
    for link in re.findall(r"\]\(([^)]+)\)", index):
        assert (ROOT / "Improvement Suggestion" / link).is_file(), link


def test_canvases_page_is_self_contained():
    html = _read("Improvement Suggestion/06_Canvases.html")
    assert "<script src=" not in html and "<link rel=\"stylesheet\"" not in html
    for marker in ("Scope Canvas", "Rational Decision Canvas", "Evidence &amp; Delivery Canvas", "id=\"utility\""):
        assert marker in html, marker


def test_risk_declarations_cover_every_task():
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    import build_risk_declarations as risk
    assert risk.OUT.read_text(encoding="utf-8") == risk.build()


def test_register_canvas_in_sync_and_covers_every_register():
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    import build_register_canvas as canvas
    assert canvas.main(["--check"]) == 0
    on_disk = {p.relative_to(ROOT).as_posix() for p in (ROOT / "templates/registers").glob("*.csv")}
    assert on_disk <= set(canvas.REGISTERS)
    assert all((ROOT / d).is_file() for d in canvas.INFO_DOCS)


def test_working_documents_are_specific_and_complete():
    for folder, pattern, sections in (
            ("agents", "a[0-9][0-9]-*.md", ("## Inputs", "## Outputs", "## Prohibited actions")),
            ("orchestrators", "*.md", ("## Mission", "## Agents it uses", "## Escalate at once when"))):
        bodies = {}
        for p in (ROOT / folder).glob(pattern):
            text = p.read_text(encoding="utf-8")
            assert all(s in text for s in sections), p.name
            body = text.split("\n", 4)[-1]
            assert body not in bodies, f"{p.name} repeats {bodies.get(body)}"
            bodies[body] = p.name
    for p in (ROOT / "skills").glob("*/SKILL.md"):
        assert p.read_text(encoding="utf-8").startswith(f"---\nname: {p.parent.name}\n"), p


def test_document_references_resolve():
    for p in [*ROOT.glob("agents/*.md"), *ROOT.glob("orchestrators/*.md"), *ROOT.glob("processes/*.md"),
              *ROOT.glob("integrations/*/README.md"), ROOT / "docs/USER_GUIDE.md", ROOT / "docs/DOCUMENTATION_REVIEW.md"]:
        for ref in re.findall(r"`([\w./-]+/[\w.-]+\.(?:md|py|csv|json|yaml|html))`", p.read_text(encoding="utf-8")):
            if not ref.startswith("customer-data/"):
                assert (ROOT / ref).is_file(), f"{p.name}: {ref}"


def test_workflow_catalogue_has_every_workflow_once():
    ids = re.findall(r"^\| (WF\d\d) \| [A-Z]", _read("processes/WF_CATALOGUE.md"), re.M)
    assert ids == [f"WF{n:02d}" for n in range(1, 43)]


def test_specifications_use_the_framework_agent_numbers():
    import zipfile
    names = {a["id"]: a["name"] for a in json.loads(_read("agents/agent_registry.json"))}
    spec = re.findall(r"^\| (A\d\d) \| ([^|]+?) \|", _read("Corporate Finance and Accounting Boost.txt"), re.M)
    assert dict(spec) == names and len(spec) == len(names)
    for doc, count in (("Finance Boost.txt", 18), ("Finance Boost 3.txt", 18)):
        rows = re.findall(r"^\| (A\d\d) ([^|]+?) +\|", _read(doc), re.M)
        assert len(rows) == count and all(names[i] == n for i, n in rows), doc
    word = zipfile.ZipFile(ROOT / "Agentic AI Framework for Corporate Finance.docx")
    assert word.testzip() is None
    ids = set(re.findall(r"\bA\d\d\b", re.sub(r"<[^>]+>", " ", word.read("word/document.xml").decode("utf-8"))))
    assert ids and ids <= set(names)
