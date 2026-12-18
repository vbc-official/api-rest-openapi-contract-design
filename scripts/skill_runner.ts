import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
