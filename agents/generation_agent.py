import json

from generators.renderer import render_chapter
from schemas.models import TaskSpec
from .base import BaseAgent

CONTENT_SCHEMA = {"purpose": "str", "steps": "list[dict]", "checklist": "list[str]", "decision_table": "list[dict]",
                  "references": "list[str]", "jurisdiction_placeholders": "list[str]", "human_review_required": "bool"}


class GenerationAgent(BaseAgent):
    agent_id = "content_generation"
    role = "Content Generation Agent"
    responsibilities = ["Generate SOP chapters from approved structure and research",
                        "Follow one consistent template", "Attach source references",
                        "Generate checklists and decision tables"]
    output_schema = {"chapters": "list[dict]", "chapter_files": "list[str]"}

    def execute(self, task: TaskSpec, deps: dict):
        scn = task.input_context["scenario"]
        sources = deps["research"]["sources"]
        by_id = {s["source_id"]: s for s in sources}
        plan = deps["architect"]["chapters"]
        chapters, files = [], []
        (self.output_dir / "chapters").mkdir(parents=True, exist_ok=True)
        for n, ch in enumerate(plan, 1):
            prompt = (f"Write the SOP chapter '{ch['title']}' (id {ch['id']}) for '{scn['name']}'. "
                      f"Purpose: {ch['purpose']}. Roles: {ch['roles']}. Allowed source ids: {[s for s in by_id]}. "
                      "JSON keys: purpose, steps[{step,owner,human_approval_required}], checklist[str], "
                      "decision_table[{condition,risk_level(low|moderate|high|unknown),action,escalate_to,human_decision_required}], "
                      "references[source ids], jurisdiction_placeholders[str], human_review_required(true). "
                      "Use placeholders for unknown timeframes, criteria and legal obligations.")
            content = self.ask_json("generate_chapter", prompt, CONTENT_SCHEMA, {"scenario": scn, "chapter": ch})
            full = {"id": ch["id"], "title": ch["title"], **content}
            unknown = [r for r in full["references"] if r not in by_id]
            if unknown:  # keep invented citations out of downstream agents
                from schemas.errors import MalformedOutputError
                raise MalformedOutputError(f"chapter '{ch['id']}' cites unknown sources {unknown}")
            chapters.append(full)
            fname = f"chapters/{n:02d}_{ch['id']}.md"
            (self.output_dir / fname).write_text(render_chapter(full, n, by_id), encoding="utf-8")
            files.append(fname)
        return {"chapters": chapters, "chapter_files": files}, [], {"chapters_generated": len(chapters)}
