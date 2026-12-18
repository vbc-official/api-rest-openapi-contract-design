#!/usr/bin/env python3
"""Python runner and input validator for api-rest-openapi-contract-design."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "026",
  "slug": "api-rest-openapi-contract-design",
  "title": "RESTful API Design and OpenAPI 3.1 Contract-First Specs",
  "description": "Designs resource-oriented RESTful APIs and authors OpenAPI 3.1 contract-first specifications with strict schema validation, versioning, and backward-compatibility guarantees.",
  "category": "Backend & API Architecture",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Domain Entities",
      "detail": "Core business nouns, relationships, lifecycle states, and ownership boundaries."
    },
    {
      "field": "Consumer Profiles",
      "detail": "Target clients (web SPA, mobile apps, third-party webhooks, internal services) and latency budgets."
    },
    {
      "field": "Versioning Strategy",
      "detail": "URI path (/v1/), header-based, or date-based versioning policy and deprecation window."
    },
    {
      "field": "Auth & Security Scheme",
      "detail": "Bearer JWT, OAuth2 scopes, or API key requirements per endpoint."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Model Resources and URI Hierarchy",
      "actions": [
        "Map domain aggregates to plural resource paths and limit nesting to two levels (for example, /orgs/{orgId}/members).",
        "Identify non-CRUD state transitions (for example, POST /orders/{id}/cancel) and document idempotency expectations."
      ]
    },
    {
      "stepTitle": "Define OpenAPI 3.1 Components and Schemas",
      "actions": [
        "Create reusable schemas in components/schemas using JSON Schema 2020-12 features such as type arrays, const, and explicit examples.",
        "Standardize common response envelopes, RFC 9457 error objects, and cursor pagination metadata in shared components."
      ]
    },
    {
      "stepTitle": "Specify Security, Headers, and Status Codes",
      "actions": [
        "Bind securitySchemes (bearerAuth, oauth2) globally or per operation with explicit scope lists.",
        "Map exact HTTP status codes (200, 201 with Location header, 202, 204, 400, 401, 403, 404, 409, 422, 429, 503) to concrete response schemas."
      ]
    },
    {
      "stepTitle": "Lint and Validate Contract Quality",
      "actions": [
        "Run Spectral or Redocly CLI linting rules to enforce naming conventions, operationId uniqueness, and description completeness.",
        "Execute breaking-change diffs (such as oasdiff) against the main branch specification in CI."
      ]
    },
    {
      "stepTitle": "Generate Tooling and Contract Tests",
      "actions": [
        "Generate TypeScript/Python/Go client types and server request validators from the bundled OpenAPI spec.",
        "Spin up Prism or Schemathesis contract tests against the implemented server to verify zero schema drift."
      ]
    }
  ],
  "rules": [
    "GET, HEAD, PUT, and DELETE must be idempotent; GET and HEAD must be safe (no state mutation).",
    "POST returning 201 Created must include a Location header pointing to the newly created resource URI.",
    "Every collection endpoint must enforce a bounded page limit (for example, default 25, max 100) to prevent unbounded memory scans."
  ],
  "pitfalls": [
    "Exposing internal database primary keys or table structures directly in public API schemas, locking the schema to storage internals.",
    "Returning 200 OK with an { error: ... } body instead of proper 4xx/5xx HTTP status codes, breaking HTTP caches and client retries.",
    "Using nullable/optional inconsistently across OpenAPI 3.0 vs 3.1 (in 3.1 use type: ['string', 'null'] instead of nullable: true)."
  ],
  "checklist": [
    "Valid, linted openapi.yaml (OpenAPI 3.1.0) with zero Spectral errors.",
    "Shared error, pagination, and timestamp (ISO 8601 UTC) component definitions.",
    "CI breaking-change check configured using oasdiff or equivalent.",
    "Generated client types or server validation middleware verified by contract tests."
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
