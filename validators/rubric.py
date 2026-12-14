"""Rubric validation of generated SOP chapters."""
from schemas.validation import validate_against

CHAPTER_SCHEMA = {
    "id": "str", "title": "str", "purpose": "str",
    "steps": "list[dict]", "checklist": "list[str]", "decision_table": "list[dict]",
    "references": "list[str]", "jurisdiction_placeholders": "list[str]",
    "human_review_required": "bool", "claims": "?list[dict]",
}
STEP_SCHEMA = {"step": "str", "owner": "str", "human_approval_required": "bool"}
ROW_SCHEMA = {"condition": "str", "risk_level": "str", "action": "str",
              "escalate_to": "str", "human_decision_required": "bool"}
RISK_LEVELS = {"low", "moderate", "high", "unknown"}


def validate_chapter(ch: dict, registry_ids: set) -> list:
    errs = validate_against(ch, CHAPTER_SCHEMA)
    if errs:
        return errs
    if not ch["purpose"].strip():
        errs.append("purpose is empty")
    if not ch["steps"]:
        errs.append("no procedure steps")
    if not ch["checklist"]:
        errs.append("no checklist items")
    if not ch["decision_table"]:
        errs.append("no decision table rows")
    for i, s in enumerate(ch["steps"], 1):
        errs += [f"step {i}: {e}" for e in validate_against(s, STEP_SCHEMA)]
    for i, r in enumerate(ch["decision_table"], 1):
        errs += [f"decision row {i}: {e}" for e in validate_against(r, ROW_SCHEMA)]
        if r.get("risk_level") not in RISK_LEVELS:
            errs.append(f"decision row {i}: invalid risk_level '{r.get('risk_level')}'")
    if ch["human_review_required"] is not True:
        errs.append("human_review_required must be true")
    for ref in ch["references"]:
        if ref not in registry_ids:
            errs.append(f"unknown source reference '{ref}'")
    if not ch["references"]:
        errs.append("no source references")
    return errs


def validate_set(chapters: list, planned_ids: list) -> list:
    errs = []
    ids = [c.get("id") for c in chapters]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        errs.append(f"duplicate chapter ids: {sorted(dup)}")
    missing = [i for i in planned_ids if i not in ids]
    if missing:
        errs.append(f"planned chapters not generated: {missing}")
    return errs
