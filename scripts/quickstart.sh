#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="026"
SKILL_SLUG="api-rest-openapi-contract-design"
REPO_URL="https://github.com/vbc-official/api-rest-openapi-contract-design.git"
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
  printf '  - %s: %s\n' "Domain Entities" "Core business nouns, relationships, lifecycle states, and ownership boundaries."
  printf '  - %s: %s\n' "Consumer Profiles" "Target clients (web SPA, mobile apps, third-party webhooks, internal services) and latency budgets."
  printf '  - %s: %s\n' "Versioning Strategy" "URI path (/v1/), header-based, or date-based versioning policy and deprecation window."
  printf '  - %s: %s\n' "Auth & Security Scheme" "Bearer JWT, OAuth2 scopes, or API key requirements per endpoint."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Valid, linted openapi.yaml (OpenAPI 3.1.0) with zero Spectral errors."
  printf '%s\n' "2. [ ] Shared error, pagination, and timestamp (ISO 8601 UTC) component definitions."
  printf '%s\n' "3. [ ] CI breaking-change check configured using oasdiff or equivalent."
  printf '%s\n' "4. [ ] Generated client types or server validation middleware verified by contract tests."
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
