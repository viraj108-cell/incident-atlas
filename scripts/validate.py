#!/usr/bin/env python3
"""Validate every record in data/incidents/. Category values come from TAXONOMY.md."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
FIELDS = {
    "id": str, "organization": str, "title": str, "incident_date": str,
    "published_date": (str, type(None)), "source_url": str,
    "duration_minutes": (int, type(None)), "impact": str, "services": list,
    "trigger": str, "root_cause": str, "contributing_factors": list,
    "detection": str, "time_to_detect_minutes": (int, type(None)),
    "mitigation": list, "lessons": list, "tags": list, "added": str,
}


def load_taxonomy():
    text = (ROOT / "TAXONOMY.md").read_text(encoding="utf-8")
    sections = re.split(r"^## ", text, flags=re.M)
    tax = {}
    for sec in sections:
        name = sec.split(":", 1)[0].split()[0] if sec.strip() else ""
        if name in ("trigger", "root_cause", "detection"):
            tax[name] = set(re.findall(r"^\|\s*([a-z_]+)\s*\|", sec, flags=re.M)) - {"value"}
        elif name in ("contributing_factors", "mitigation"):
            tax[name] = set(re.findall(r"`([a-z_]+)`", sec))
    return tax


def check(path, rec, tax, errors):
    w = str(path.relative_to(ROOT))
    for k, t in FIELDS.items():
        if k not in rec:
            errors.append(f"{w}: missing {k}")
        elif not isinstance(rec[k], t) or (t is int and isinstance(rec[k], bool)):
            errors.append(f"{w}: {k} has wrong type")
    extra = set(rec) - set(FIELDS)
    if extra:
        errors.append(f"{w}: unknown fields {sorted(extra)}")
    if errors and errors[-1].startswith(w + ": missing"):
        return
    if rec.get("id") != path.stem:
        errors.append(f"{w}: id doesn't match filename")
    for k in ("incident_date", "added"):
        if not DATE.fullmatch(str(rec.get(k, ""))):
            errors.append(f"{w}: {k} must be YYYY-MM-DD")
    if rec.get("published_date") and not DATE.fullmatch(rec["published_date"]):
        errors.append(f"{w}: published_date must be YYYY-MM-DD or null")
    if DATE.fullmatch(str(rec.get("incident_date", ""))) and path.parent.name != rec["incident_date"][:4]:
        errors.append(f"{w}: file should be in data/incidents/{rec['incident_date'][:4]}/")
    if not str(rec.get("source_url", "")).startswith("https://"):
        errors.append(f"{w}: source_url must be https")
    if len(rec.get("title", "")) > 90:
        errors.append(f"{w}: title over 90 characters")
    if len(rec.get("lessons", [])) > 3:
        errors.append(f"{w}: more than 3 lessons")
    for k in ("trigger", "root_cause", "detection"):
        if rec.get(k) not in tax[k]:
            errors.append(f"{w}: {k} '{rec.get(k)}' not in TAXONOMY.md")
    for k in ("contributing_factors", "mitigation"):
        bad = [v for v in rec.get(k, []) if v not in tax[k]]
        if bad:
            errors.append(f"{w}: {k} values not in TAXONOMY.md: {bad}")


def main():
    tax = load_taxonomy()
    errors, urls, n = [], {}, 0
    for path in sorted((ROOT / "data" / "incidents").rglob("*.json")):
        n += 1
        try:
            rec = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            errors.append(f"{path}: bad JSON ({e})")
            continue
        check(path, rec, tax, errors)
        key = (rec.get("source_url", "").split("#")[0], rec.get("incident_date"))
        if key in urls:
            errors.append(f"{path.name}: same source and date as {urls[key]}")
        urls[key] = path.name
    for e in errors:
        print("ERROR", e)
    print(f"{n} records checked, {len(errors)} errors")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
