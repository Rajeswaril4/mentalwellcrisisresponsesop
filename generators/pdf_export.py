"""PDF export for generated SOP documents using fpdf2."""
from __future__ import annotations

from pathlib import Path
from fpdf import FPDF


def _ascii_safe(text: str) -> str:
    """Normalise common Unicode punctuation so built-in PDF fonts never fail."""
    replacements = {
        "\u2014": "--",
        "\u2013": "-",
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2022": "*",
        "\u2192": "->",
        "\u00a0": " ",
    }
    out = str(text or "")
    for src, dst in replacements.items():
        out = out.replace(src, dst)
    return out.encode("latin-1", "replace").decode("latin-1")


class _SOPPdf(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font("Helvetica", "I", 8)
            self.set_text_color(100, 116, 139)
            self.cell(0, 6, "DRAFT OPERATIONAL GUIDANCE - REQUIRES QUALIFIED HUMAN REVIEW", align="R", new_x="LMARGIN", new_y="NEXT")
            self.ln(2)

    def footer(self):
        self.set_y(-12)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(100, 116, 139)
        self.cell(0, 8, f"Page {self.page_no()} | Synthetic Scenarios Only | Not an Emergency Service", align="C")

    def mcell(self, h: float, text: str, border: int = 0, fill: bool = False):
        self.set_x(self.l_margin)
        self.multi_cell(self.epw, h, text, border=border, fill=fill, new_x="LMARGIN", new_y="NEXT")


def export_sop_pdf(sop_payload: dict, out_path: Path) -> Path:
    """Render structured SOP payload to a readable multi-page PDF."""
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    pdf = _SOPPdf()
    pdf.set_auto_page_break(auto=True, margin=16)
    pdf.add_page()

    title = _ascii_safe(sop_payload.get("title", "Mental Wellness Crisis Response SOP"))
    version = _ascii_safe(sop_payload.get("version", "1.0-DRAFT"))
    val_status = _ascii_safe(sop_payload.get("validation_status", "PENDING"))
    scenario = sop_payload.get("scenario", {})

    # Title Banner
    pdf.set_fill_color(15, 23, 42)
    pdf.set_text_color(248, 250, 252)
    pdf.set_font("Helvetica", "B", 16)
    pdf.mcell(10, f"  {title}", fill=True)
    pdf.ln(3)

    # Safety Notice Box
    pdf.set_fill_color(254, 243, 199)
    pdf.set_text_color(120, 53, 15)
    pdf.set_font("Helvetica", "B", 9)
    pdf.mcell(
        5,
        "SAFETY NOTICE: DRAFT OPERATIONAL GUIDANCE - REQUIRES QUALIFIED HUMAN REVIEW. "
        "Generated for a synthetic scenario only. Not an emergency response service; contains no diagnostic "
        "or treatment instructions; never asserts jurisdiction-specific legal obligations.",
        border=1,
        fill=True,
    )
    pdf.ln(4)

    # Metadata
    pdf.set_text_color(30, 41, 59)
    pdf.set_font("Helvetica", "", 10)
    meta_lines = [
        f"Version: {version}   |   Validation Status: {val_status}",
        f"Organisation (Synthetic): {_ascii_safe(scenario.get('name', 'N/A'))}",
        f"Organisation Type: {_ascii_safe(scenario.get('organisation_type', 'N/A'))}",
        f"Jurisdiction: {_ascii_safe(scenario.get('jurisdiction', 'UNSPECIFIED'))}",
        f"Roles: {_ascii_safe(', '.join(scenario.get('roles', [])))}",
    ]
    for line in meta_lines:
        pdf.mcell(6, line)
    pdf.ln(4)

    # Chapters
    for idx, ch in enumerate(sop_payload.get("chapters", []), 1):
        pdf.set_font("Helvetica", "B", 13)
        pdf.set_text_color(91, 33, 182)
        pdf.mcell(7, _ascii_safe(f"{idx}. {ch.get('title', ch.get('id', ''))}"))
        pdf.set_text_color(30, 41, 59)
        pdf.set_font("Helvetica", "I", 9)
        pdf.mcell(5, "Operational guidance. Requires qualified human review before use.")
        pdf.set_font("Helvetica", "", 10)
        pdf.mcell(5, _ascii_safe(f"Purpose: {ch.get('purpose', '')}"))
        pdf.ln(2)

        pdf.set_font("Helvetica", "B", 10)
        pdf.mcell(6, "Procedure Steps:")
        pdf.set_font("Helvetica", "", 9)
        for s_idx, step in enumerate(ch.get("steps", []), 1):
            req = "Human approval required" if step.get("human_approval_required") else "Standard step"
            pdf.mcell(
                5,
                _ascii_safe(f"  {s_idx}. [{step.get('owner', 'Staff')}] {step.get('step', '')} ({req})"),
            )
        pdf.ln(2)

        pdf.set_font("Helvetica", "B", 10)
        pdf.mcell(6, "Decision Table:")
        pdf.set_font("Helvetica", "", 9)
        for row in ch.get("decision_table", []):
            req = "Human decision required" if row.get("human_decision_required") else "Standard"
            pdf.mcell(
                5,
                _ascii_safe(
                    f"  - If {row.get('condition', '')} [Risk: {row.get('risk_level', 'unknown')}] -> "
                    f"{row.get('action', '')} (Escalate to: {row.get('escalate_to', 'None')}; {req})"
                ),
            )
        pdf.ln(2)

        pdf.set_font("Helvetica", "B", 10)
        pdf.mcell(6, "Checklist:")
        pdf.set_font("Helvetica", "", 9)
        for item in ch.get("checklist", []):
            pdf.mcell(5, _ascii_safe(f"  [ ] {item}"))

        refs = ", ".join(ch.get("references", []))
        pdf.set_font("Helvetica", "I", 8)
        pdf.mcell(5, _ascii_safe(f"Sources: {refs}"))
        pdf.ln(4)

    # Source Register
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(91, 33, 182)
    pdf.mcell(7, "Source Register")
    pdf.set_text_color(30, 41, 59)
    pdf.set_font("Helvetica", "", 8)
    for src in sop_payload.get("sources_list", []):
        pdf.mcell(
            4.5,
            _ascii_safe(
                f"* {src.get('source_id')}: {src.get('title')} ({src.get('organization')}, "
                f"{src.get('publication_date')}) | Provision: {src.get('provision')} | "
                f"Status: {src.get('status')} | URL: {src.get('url')}"
            ),
        )

    pdf.output(str(out_path))
    return out_path
