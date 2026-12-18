#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="166"
SKILL_SLUG="sec-gdpr-ccpa-privacy-by-design"
REPO_URL="https://github.com/vbc-official/sec-gdpr-ccpa-privacy-by-design.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Data Inventory / ROPA" "List of PII tables, fields, third-party processors (analytics, CRM, email), and storage locations."
  printf '  - %s: %s\n' "Legal Basis & Jurisdictions" "Applicable regimes (GDPR, UK GDPR, CCPA/CPRA) and lawful bases (contract, consent, legal obligation)."
  printf '  - %s: %s\n' "Retention Schedule" "Required retention windows for active accounts, financial/tax records, and security logs."
  printf '  - %s: %s\n' "Identity Verification Flow" "How DSAR export and deletion requests authenticate the requester."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] PII Data Map covering primary DBs, caches, warehouses, logs, and third-party processors."
  printf '%s\n' "2. [ ] Consent-gated script loader honoring GDPR opt-in and CCPA GPC signals."
  printf '%s\n' "3. [ ] Automated DSAR JSON/CSV export and cascading erasure pipeline."
  printf '%s\n' "4. [ ] Scheduled data-retention purge jobs and DSAR audit log."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
