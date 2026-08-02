#!/usr/bin/env python3
"""Bounded public-safety and consistency checks; not a guarantee of secret absence."""
from __future__ import annotations
import ipaddress, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ["README.md","VERSION","CHANGELOG.md","docs/OPERATING-MODEL.md","docs/COMPLETION-SPEC.md","docs/EVALUATION-RUBRIC.md","docs/PUBLIC-CLAIMS.md","templates/README.md","examples/synthetic-operations-report/README.md","assets/lifecycle.svg","assets/risk-boundaries.svg","assets/artifact-approval-flow.svg","preview/index.html","preview/styles.css","evidence/PUBLIC-SAFE-EVIDENCE-MANIFEST.md"]
TEMPLATE_SECTIONS = ["## Purpose","## When to use","## Required fields","## Completion guidance","## Approval owner","## Completion state"]
BAD_PLACEHOLDERS = re.compile(r"\b(?:TBD|TODO|FIXME)\b|add details here|fill this in later", re.I)
SECRET = re.compile(r"(?:api[_-]?key|secret|password|token)\s*[:=]\s*[\"']?[A-Za-z0-9_\-]{12,}", re.I)
LINK = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")

def public_files(root: Path):
    scan_roots = [root / name for name in ("README.md", "CHANGELOG.md", "docs", "templates", "examples", "assets", "preview", "evidence")]
    files=[]
    for item in scan_roots:
        files.extend([item] if item.is_file() else [p for p in item.rglob("*") if p.is_file()] if item.exists() else [])
    return files

def private_ip(text: str) -> bool:
    for raw in re.findall(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])", text):
        try:
            ip = ipaddress.ip_address(raw)
            if ip.is_private and not ip.is_loopback: return True
        except ValueError: pass
    return False

def validate(root: Path = ROOT) -> list[str]:
    errors=[]
    for rel in REQUIRED:
        if not (root/rel).is_file(): errors.append(f"missing required file: {rel}")
    templates=sorted((root/"templates").glob("[0-9][0-9]-*.md")) if (root/"templates").exists() else []
    if len(templates)!=21: errors.append(f"expected 21 templates, found {len(templates)}")
    for p in templates:
        text=p.read_text(errors="replace")
        for section in TEMPLATE_SECTIONS:
            if section not in text: errors.append(f"{p.relative_to(root)} missing {section}")
    examples=sorted((root/"examples/synthetic-operations-report").glob("[0-9][0-9]-*.md")) if (root/"examples/synthetic-operations-report").exists() else []
    if len(examples)!=19: errors.append(f"expected 19 completed example artifacts, found {len(examples)}")
    if examples and not any("COMPLETE — SYNTHETIC WORKFLOW EXAMPLE" in p.read_text(errors="replace") for p in examples): errors.append("example final classification missing")
    version=(root/"VERSION").read_text().strip() if (root/"VERSION").exists() else ""
    if version and f"## {version}" not in (root/"CHANGELOG.md").read_text(errors="replace"): errors.append("VERSION and changelog disagree")
    for p in public_files(root):
        if p.suffix.lower() not in {".md",".html",".css",".svg",".py",""}: continue
        text=p.read_text(errors="replace")
        rel=p.relative_to(root)
        if "/Users/" in text: errors.append(f"absolute user path in {rel}")
        if private_ip(text): errors.append(f"private IP in {rel}")
        if SECRET.search(text): errors.append(f"possible secret in {rel}")
        if BAD_PLACEHOLDERS.search(text): errors.append(f"unresolved release placeholder in {rel}")
        if p.suffix in {".md",".html"}:
            for target in LINK.findall(text):
                target=target.split("#",1)[0]
                if not target or re.match(r"(?:https?:|mailto:)",target): continue
                if not (p.parent/target).resolve().exists(): errors.append(f"broken link in {rel}: {target}")
    return sorted(set(errors))

if __name__=="__main__":
    failures=validate()
    if failures:
        print("FAIL")
        for item in failures: print(f"- {item}")
        sys.exit(1)
    print("PASS: operating model structure, public-safety patterns, links, version, templates, example, and diagrams")
