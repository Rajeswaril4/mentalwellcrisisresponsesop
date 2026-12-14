import json
from pathlib import Path

from config import resolve_path
from research.registry import load_registry, flags_for
from schemas.errors import MalformedOutputError
from schemas.models import TaskSpec
from .base import BaseAgent


class ResearchAgent(BaseAgent):
    agent_id = "research_evidence"
    role = "Research and Evidence Agent"
    responsibilities = [
        "Load authoritative sources from the curated registry (never invents citations)",
        "Record title, organisation, date, provision, URL",
        "Distinguish verified facts from recommendations/assumptions",
        "Flag unverified, incomplete or conflicting sources",
    ]
    output_schema = {"sources": "list[dict]", "classification": "dict", "flags": "list[dict]", "verified_count": "int"}

    def execute(self, task: TaskSpec, deps: dict):
        path = resolve_path(task.input_context.get("registry_path") or self.config["paths"]["registry"])
        sources = load_registry(path)
        llm = self.ask_json(
            "research_summary",
            "Classify each source as verified_fact, recommendation_pending_verification or assumption. "
            "Do not add sources. Sources: "
            + "; ".join(f"{s['source_id']}: {s['title']}" for s in sources)
            + ". JSON key: classification (object mapping source_id to label).",
            {"classification": "dict"},
            {"source_ids": [s["source_id"] for s in sources]},
        )
        flags, evidence = [], []
        for s in sources:
            for f in flags_for(s):
                flags.append({"source_id": s["source_id"], "flag": f})
            evidence.append(
                {
                    "source_id": s["source_id"],
                    "title": s["title"],
                    "organization": s["organization"],
                    "publication_date": s["publication_date"],
                    "url": s["url"],
                    "provision": s["provision"],
                    "status": s["status"],
                    "evidence_type": s.get("source_type", "guidance"),
                }
            )
        unknown = set(llm["classification"]) - {s["source_id"] for s in sources}
        if unknown:  # the LLM must not introduce sources
            raise MalformedOutputError(f"LLM introduced unknown sources: {sorted(unknown)}")
        verified = sum(1 for s in sources if s["status"] == "verified")
        payload = {
            "sources": sources,
            "classification": llm["classification"],
            "flags": flags,
            "verified_count": verified,
        }
        structured_dir = task.input_context.get("structured_dir")
        if structured_dir:
            res_dir = Path(structured_dir) / "research"
            res_dir.mkdir(parents=True, exist_ok=True)
            (res_dir / "source_registry.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
        return payload, evidence, {"source_count": len(sources), "flag_count": len(flags)}
