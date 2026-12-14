"""Citation / source traceability checks."""


def check_citations(chapters: list, registry_ids: set):
    errors, trace = [], {}
    for ch in chapters:
        refs = ch.get("references", [])
        if not refs:
            errors.append(f"[{ch.get('id')}] has no source references")
        for r in refs:
            if r not in registry_ids:
                errors.append(f"[{ch.get('id')}] cites unknown source '{r}' (not in research registry)")
            else:
                trace.setdefault(r, []).append(ch.get("id"))
    return errors, trace
