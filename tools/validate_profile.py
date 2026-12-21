#!/usr/bin/env python3
from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"

REQUIRED_TEXT = (
    "# Arun Kumar Duraipandian",
    "Principal Software & Site Reliability Engineer | Deterministic & Agentic Reliability Systems, Distributed Cloud Platforms (17 years)",
    "Principal Technical Specialist at Persistent Systems Limited",
    "formerly Principal SRE & Technical Lead at IBM",
    "enterprise multi-cloud SaaS offerings on AWS and IBM Cloud",
    "rule-based Python pipelines, async validators",
    "multi-agent MCP incident investigation",
    "Deterministic Vulnerability Triage Engine",
    "19,350 of 19,534 findings (99.1%)",
    "Async Post-Maintenance Health Validator",
    "SRE CortexAI & SREFlow",
    "RCA 45–60 min → ~7 min",
    "Telemetry Forensics & Observability-as-Code",
    "584 alerts and 816 synthetics",
    "CKA (The Linux Foundation)",
    "Claude Certified Architect - Foundations",
    "## Technical stack",
    "## Certifications and recognition",
)

PROHIBITED_PATTERNS = {
    "legacy IBM 16+ years positioning": r"Site Reliability Engineering Professional at IBM with 16\+ years",
    "under-five-minute detection": r"under-five-minute detection",
    "20% MTTR improvement": r"20% MTTR improvement",
    "SLO governance": r"SLO governance",
    "99.9% availability": r"99\.9% availability",
    "$50K/yr": r"\$50K/yr",
    "unbacked Terraform": r"\bTerraform\b",
    "unbacked Ansible": r"\bAnsible\b",
    "unbacked Jaeger": r"\bJaeger\b",
    "unbacked HCL": r"\bHCL\b",
    "unbacked Go": r"\bGo\b",
    "named customer": r"\b(?:Pacific Life|State of Illinois|Kaiser Permanente|BNPP|Prudential|Geico)\b",
    "visa mention": r"\b(?:H-1B|H1B|visa)\b",
    "internal org transition": r"transferred with IBM",
    "IBM internal URL": r"https?://[^\s)]+\.ibm\.com\b",
    "badge wall": r"img\.shields\.io|github-readme-stats",
    "decorative HTML": r"<(?:div|table|img)\b",
    "placeholder": r"\b(?:TBD|TODO|coming soon)\b",
}


def validate(text: str) -> list[str]:
    failures: list[str] = []

    for required in REQUIRED_TEXT:
        if required not in text:
            failures.append(f"missing required text: {required}")

    for label, pattern in PROHIBITED_PATTERNS.items():
        flags = 0 if label == "unbacked Go" else re.IGNORECASE
        if re.search(pattern, text, flags=flags):
            failures.append(f"contains prohibited {label}")

    if len(re.findall(r"^# [^#].*$", text, flags=re.MULTILINE)) != 1:
        failures.append("README must contain exactly one H1 heading")

    links = dict(re.findall(r"\[([^]]+)]\(([^)]+)\)", text))
    expected_links = {
        "LinkedIn": "https://www.linkedin.com/in/arunkduraipandian/",
        "Email": "mailto:arukdpn@gmail.com",
    }
    for label, url in expected_links.items():
        if links.get(label) != url:
            failures.append(f"missing or incorrect {label} link")

    if len(text.splitlines()) > 125:
        failures.append("README exceeds the 125-line profile limit")

    if len(text.split()) > 900:
        failures.append("README exceeds the 900-word profile limit")

    return failures


def main() -> int:
    if not README.exists():
        print(f"Profile validation failed: missing {README}", file=sys.stderr)
        return 1

    text = README.read_text(encoding="utf-8")
    failures = validate(text)
    if failures:
        print("Profile validation failed:", file=sys.stderr)
        for failure in failures:
            print(f"- {failure}", file=sys.stderr)
        return 1

    checks = len(REQUIRED_TEXT) + len(PROHIBITED_PATTERNS) + 5
    print(f"Profile validation passed ({checks} checks).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
