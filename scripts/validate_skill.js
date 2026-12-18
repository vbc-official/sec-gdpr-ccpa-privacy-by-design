#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
