#!/usr/bin/env python3
"""Python runner and input validator for sec-gdpr-ccpa-privacy-by-design."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "166",
  "slug": "sec-gdpr-ccpa-privacy-by-design",
  "title": "Engineering GDPR and CCPA Data Minimization, Consent, and Deletion",
  "description": "Translates GDPR and CCPA/CPRA privacy requirements into concrete engineering controls for data minimization, granular consent enforcement, Data Subject Access Requests (DSAR), and verifiable erasure.",
  "category": "Cybersecurity & AppSec",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Data Inventory / ROPA",
      "detail": "List of PII tables, fields, third-party processors (analytics, CRM, email), and storage locations."
    },
    {
      "field": "Legal Basis & Jurisdictions",
      "detail": "Applicable regimes (GDPR, UK GDPR, CCPA/CPRA) and lawful bases (contract, consent, legal obligation)."
    },
    {
      "field": "Retention Schedule",
      "detail": "Required retention windows for active accounts, financial/tax records, and security logs."
    },
    {
      "field": "Identity Verification Flow",
      "detail": "How DSAR export and deletion requests authenticate the requester."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Map PII Flows and Enforce Data Minimization",
      "actions": [
        "Tag all PII columns in the schema (email, phone, IP, device ID, location) and remove unused or nice-to-have fields.",
        "Pseudonymize or truncate IP addresses and user identifiers in product analytics pipelines."
      ]
    },
    {
      "stepTitle": "Implement Granular Consent Management",
      "actions": [
        "Block non-essential analytics/marketing scripts until explicit affirmative consent is recorded with timestamp, policy version, and scope.",
        "Honor browser Global Privacy Control (GPC) and `Do Not Sell or Share` signals automatically for CCPA."
      ]
    },
    {
      "stepTitle": "Build Automated DSAR Export (Portability)",
      "actions": [
        "Create an asynchronous export job collecting user profile, activity, and uploaded records into machine-readable JSON/CSV.",
        "Deliver exports via short-lived, authenticated download links rather than unencrypted email attachments."
      ]
    },
    {
      "stepTitle": "Engineer Cascading Erasure and Anonymization",
      "actions": [
        "Implement a deletion state machine that removes or cryptographically anonymizes PII across primary DBs, Redis, Elasticsearch, S3, and webhooked SaaS tools.",
        "Where legal retention applies (e.g., invoices), decouple and retain only the legally mandated fields while erasing profile PII."
      ]
    },
    {
      "stepTitle": "Automate Retention TTLs and Audit Trails",
      "actions": [
        "Schedule automated purge jobs for expired sessions, old audit logs, and soft-deleted accounts beyond the grace period.",
        "Maintain an immutable DSAR completion log containing request ID and timestamp without retaining the deleted PII."
      ]
    }
  ],
  "rules": [
    "GDPR Response SLA: Fulfill verified DSAR access or erasure requests within 30 calendar days (CCPA: 45 calendar days).",
    "Consent Default: Non-essential tracking = FALSE until explicit user opt-in in GDPR regions.",
    "Backup Deletion Rule: Exclude deleted users from restoration via a cryptographic tombstones/re-deletion replay log."
  ],
  "pitfalls": [
    "Implementing 'soft delete' (`deleted_at = NOW()`) as GDPR erasure while keeping all PII intact indefinitely.",
    "Firing Google Analytics, Meta Pixel, or Segment before the user interacts with the cookie banner.",
    "Forgetting PII replicated into data warehouses (Snowflake/BigQuery), error trackers (Sentry), or S3 exports."
  ],
  "checklist": [
    "PII Data Map covering primary DBs, caches, warehouses, logs, and third-party processors.",
    "Consent-gated script loader honoring GDPR opt-in and CCPA GPC signals.",
    "Automated DSAR JSON/CSV export and cascading erasure pipeline.",
    "Scheduled data-retention purge jobs and DSAR audit log."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
