"""Jinja2-based SOP rendering and structured Markdown/JSON/PDF export."""
from __future__ import annotations

import json
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined

from .pdf_export import export_sop_pdf

_env = Environment(
    loader=FileSystemLoader(str(Path(__file__).parent / "templates")),
    undefined=StrictUndefined,
    trim_blocks=True,
    lstrip_blocks=True,
    keep_trailing_newline=True,
    autoescape=False,
)


def render_chapter(ch: dict, number: int, sources_by_id: dict) -> str:
    return _env.get_template("chapter.md.j2").render(ch=ch, number=number, sources=sources_by_id)


def render_sop(scenario: dict, chapters: list, sources_list: list) -> str:
    by_id = {s["source_id"]: s for s in sources_list}
    rendered = [render_chapter(c, i, by_id) for i, c in enumerate(chapters, 1)]
    title = scenario.get("sop_title") or f"Mental Wellness Crisis Response SOP: {scenario['name']}"
    return _env.get_template("sop.md.j2").render(
        title=title,
        scenario=scenario,
        chapters=chapters,
        rendered_chapters=rendered,
        sources_list=sources_list,
    )


def build_sop_json(
    scenario: dict,
    chapters: list,
    sources_list: list,
    validation_status: str = "PENDING",
    version: str = "1.0-DRAFT",
) -> dict:
    title = scenario.get("sop_title") or f"Mental Wellness Crisis Response SOP: {scenario['name']}"
    return {
        "title": title,
        "version": version,
        "validation_status": validation_status,
        "safety_notice": (
            "DRAFT OPERATIONAL GUIDANCE. REQUIRES QUALIFIED HUMAN REVIEW. "
            "Synthetic scenario only. Not an emergency response service."
        ),
        "scenario": {
            "scenario_id": scenario.get("scenario_id", ""),
            "name": scenario.get("name", ""),
            "organisation_type": scenario.get("organisation_type", ""),
            "target_audience": scenario.get("target_audience", ""),
            "jurisdiction": scenario.get("jurisdiction", "UNSPECIFIED"),
            "sop_scope": scenario.get("sop_scope", scenario.get("description", "")),
            "roles": scenario.get("roles", []),
            "synthetic": True,
        },
        "chapters": chapters,
        "sources_list": sources_list,
    }


def export_sop_bundle(
    sop_dir: Path,
    scenario: dict,
    chapters: list,
    sources_list: list,
    validation_status: str = "PENDING",
    version: str = "1.0-DRAFT",
) -> dict[str, Path]:
    """Write final_sop.md, final_sop.json, and final_sop.pdf into sop_dir."""
    sop_dir = Path(sop_dir)
    sop_dir.mkdir(parents=True, exist_ok=True)
    md_text = render_sop(scenario, chapters, sources_list)
    payload = build_sop_json(scenario, chapters, sources_list, validation_status=validation_status, version=version)

    md_path = sop_dir / "final_sop.md"
    json_path = sop_dir / "final_sop.json"
    pdf_path = sop_dir / "final_sop.pdf"

    md_path.write_text(md_text, encoding="utf-8")
    json_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    export_sop_pdf(payload, pdf_path)
    return {"markdown": md_path, "json": json_path, "pdf": pdf_path}
