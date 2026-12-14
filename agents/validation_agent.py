import json
from pathlib import Path

from research.registry import normalize_source
from schemas.errors import ValidationFailure
from schemas.models import TaskSpec
from validators.citation import validate_citations_and_claims
from validators.rubric import validate_chapter, validate_set
from .base import BaseAgent


def _check_contradictions(chapters: list, planned_chapters: list) -> list[str]:
    contradictions: list[str] = []
    plan_by_id = {c["id"]: c for c in planned_chapters}
    for ch in chapters:
        cid = ch.get("id", "?")
        seen_conditions: dict[str, set[str]] = {}
        for row in ch.get("decision_table", []):
            cond = str(row.get("condition", "")).strip().lower()
            risk = str(row.get("risk_level", "")).strip().lower()
            if cond:
                seen_conditions.setdefault(cond, set()).add(risk)
            if risk in ("low", "moderate") and "emergency" in str(row.get("action", "")).lower() and not row.get("human_decision_required"):
                contradictions.append(f"[{cid}] emergency action assigned without human_decision_required")
        for cond, risks in seen_conditions.items():
            if len(risks) > 1:
                contradictions.append(f"[{cid}] contradictory risk levels {sorted(risks)} for condition '{cond}'")
        planned = plan_by_id.get(cid, {})
        if planned.get("roles") and not ch.get("steps"):
            contradictions.append(f"[{cid}] planned roles exist but chapter has no procedure steps")
    return contradictions


class ValidationAgent(BaseAgent):
    agent_id = "validation"
    role = "Validation Agent"
    responsibilities = [
        "Validate each chapter against the rubric",
        "Verify citation traceability and claim support",
        "Flag unverified citations, missing provisions, and unsupported claims",
        "Check completeness and contradictions",
        "Return actionable feedback for failed sections",
    ]
    output_schema = {
        "passed": "bool",
        "chapter_results": "list[dict]",
        "citation_trace": "dict",
        "unverified_sources": "list[str]",
    }

    def execute(self, task: TaskSpec, deps: dict):
        chapters = deps["generation"]["chapters"]
        planned_chapters = deps["architect"]["chapters"]
        plan_ids = [c["id"] for c in planned_chapters]
        raw_registry = task.input_context.get("persisted_sources") or deps["research"]["sources"]
        registry = [normalize_source(s) for s in raw_registry]
        reg_ids = {s["source_id"] for s in registry}

        results, feedback = [], []
        rubric_checks = 0
        rubric_passed = 0
        for ch in chapters:
            errs = validate_chapter(ch, reg_ids)
            rubric_checks += 1
            if not errs:
                rubric_passed += 1
            results.append({"chapter_id": ch["id"], "errors": errs, "passed": not errs})
            feedback += [f"[{ch['id']}] {e}" for e in errs]

        set_errs = validate_set(chapters, plan_ids)
        feedback += set_errs

        cit_res = validate_citations_and_claims(chapters, registry)
        cit_errs = cit_res["errors"]
        cit_warnings = cit_res["warnings"]
        trace = cit_res["trace"]
        claim_trace = cit_res["claim_trace"]
        feedback += cit_errs

        contradictions = _check_contradictions(chapters, planned_chapters)
        feedback += contradictions

        safety = deps["safety"]
        safety_flags = list(safety.get("findings", []))
        if safety["critical_count"] > 0:
            for f in safety_flags:
                if f["severity"] == "critical":
                    feedback.append(f"[{f.get('chapter_id', '?')}] SAFETY {f['rule']}: {f['detail']}")

        total_weight = max(1, rubric_checks + 3)
        penalty = (
            (rubric_checks - rubric_passed)
            + len(set_errs)
            + len(cit_errs)
            + len(contradictions)
            + (2 * safety["critical_count"])
            + (0.5 * safety.get("major_count", 0))
        )
        score = round(max(0.0, 100.0 * (1.0 - min(penalty, total_weight) / total_weight)), 1)
        if not feedback and safety.get("major_count", 0) == 0:
            score = 100.0

        unverified = sorted(s["source_id"] for s in registry if s["status"] != "verified")
        report = {
            "validation_score": score,
            "passed": not bool(feedback),
            "rubric_results": results,
            "missing_requirements": set_errs,
            "citation_problems": cit_errs,
            "citation_warnings": cit_warnings,
            "claim_traceability": claim_trace,
            "safety_flags": safety_flags,
            "contradictions": contradictions,
            "feedback": feedback,
            "unverified_sources": unverified,
            "disclaimer": "AI-generated SOP content is not legal advice or clinical approval.",
        }

        self.output_dir.mkdir(parents=True, exist_ok=True)
        (self.output_dir / "validation_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
        structured_dir = task.input_context.get("structured_dir")
        if structured_dir:
            val_dir = Path(structured_dir) / "validation"
            val_dir.mkdir(parents=True, exist_ok=True)
            (val_dir / "validation_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")

        if feedback:
            raise ValidationFailure("Validation failed; fix and regenerate. Feedback: " + " | ".join(feedback))

        out = {
            "passed": True,
            "validation_score": score,
            "chapter_results": results,
            "citation_trace": trace,
            "unverified_sources": unverified,
            "rubric_results": results,
            "missing_requirements": set_errs,
            "citation_problems": cit_errs,
            "citation_warnings": cit_warnings,
            "claim_traceability": claim_trace,
            "safety_flags": safety_flags,
            "contradictions": contradictions,
            "feedback": feedback,
        }
        return out, [], {
            "chapters_checked": len(chapters),
            "feedback_items": 0,
            "citation_warnings": len(cit_warnings),
            "validation_score": score,
        }
