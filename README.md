# RESTful API Design and OpenAPI 3.1 Contract-First Specs (Thiết kế RESTful API và Đặc tả OpenAPI 3.1 Contract-First)

> **Category / Danh mục:** Backend & API Architecture | **Repository:** `vbc-official/api-rest-openapi-contract-design` | **License:** MIT

- **EN:** Designs resource-oriented RESTful APIs and authors OpenAPI 3.1 contract-first specifications with strict schema validation, versioning, and backward-compatibility guarantees.
- **VI:** **Thiết kế RESTful API và Đặc tả OpenAPI 3.1 Contract-First** - Thiết kế RESTful API hướng tài nguyên và viết đặc tả OpenAPI 3.1 theo hướng contract-first với kiểm tra schema chặt chẽ, quản lý phiên bản và đảm bảo tương thích ngược.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **RESTful API Design and OpenAPI 3.1 Contract-First Specs** (**Thiết kế RESTful API và Đặc tả OpenAPI 3.1 Contract-First**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Starting a new HTTP service or public developer API where frontend, mobile, and backend teams need an agreed contract before implementation.
- Standardizing inconsistent legacy endpoints into predictable resource hierarchies with uniform status codes and pagination.
- Generating typed SDKs, mock servers, or request/response validation middleware directly from a single source of truth.

**Sample Prompts (EN / VI):**
- *"Use `api-rest-openapi-contract-design` to execute RESTful API Design and OpenAPI 3.1 Contract-First Specs for my current project."*
- *"Áp dụng skill `api-rest-openapi-contract-design` (Thiết kế RESTful API và Đặc tả OpenAPI 3.1 Contract-First) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for RESTful API Design and OpenAPI 3.1 Contract-First Specs."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Contract-first development: finalize and lint the OpenAPI 3.1 YAML/JSON specification before writing controller or handler code.
- Resource-oriented modeling: use plural nouns for collections (/orders, /invoices), HTTP methods for semantics, and avoid RPC-style verb paths except for explicit state transitions.
- Strict schema typing: define explicit formats, bounds, enums, and additionalProperties policies to prevent silent payload drift.
- Additive evolution: maintain backward compatibility within a major version by adding optional fields rather than renaming or removing existing properties.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Domain Entities** | Core business nouns, relationships, lifecycle states, and ownership boundaries. |
| **Consumer Profiles** | Target clients (web SPA, mobile apps, third-party webhooks, internal services) and latency budgets. |
| **Versioning Strategy** | URI path (/v1/), header-based, or date-based versioning policy and deprecation window. |
| **Auth & Security Scheme** | Bearer JWT, OAuth2 scopes, or API key requirements per endpoint. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Domain Entities": "<Core business nouns, relationships, lifecycle st>",
  "Consumer Profiles": "<Target clients (web SPA, mobile apps, third-part>",
  "Versioning Strategy": "<URI path (/v1/), header-based, or date-based ver>",
  "Auth & Security Scheme": "<Bearer JWT, OAuth2 scopes, or API key requiremen>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Model Resources and URI Hierarchy
  - Map domain aggregates to plural resource paths and limit nesting to two levels (for example, /orgs/{orgId}/members).
  - Identify non-CRUD state transitions (for example, POST /orders/{id}/cancel) and document idempotency expectations.

### Step 2: Define OpenAPI 3.1 Components and Schemas
  - Create reusable schemas in components/schemas using JSON Schema 2020-12 features such as type arrays, const, and explicit examples.
  - Standardize common response envelopes, RFC 9457 error objects, and cursor pagination metadata in shared components.

### Step 3: Specify Security, Headers, and Status Codes
  - Bind securitySchemes (bearerAuth, oauth2) globally or per operation with explicit scope lists.
  - Map exact HTTP status codes (200, 201 with Location header, 202, 204, 400, 401, 403, 404, 409, 422, 429, 503) to concrete response schemas.

### Step 4: Lint and Validate Contract Quality
  - Run Spectral or Redocly CLI linting rules to enforce naming conventions, operationId uniqueness, and description completeness.
  - Execute breaking-change diffs (such as oasdiff) against the main branch specification in CI.

### Step 5: Generate Tooling and Contract Tests
  - Generate TypeScript/Python/Go client types and server request validators from the bundled OpenAPI spec.
  - Spin up Prism or Schemathesis contract tests against the implemented server to verify zero schema drift.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- GET, HEAD, PUT, and DELETE must be idempotent; GET and HEAD must be safe (no state mutation).
- POST returning 201 Created must include a Location header pointing to the newly created resource URI.
- Every collection endpoint must enforce a bounded page limit (for example, default 25, max 100) to prevent unbounded memory scans.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Exposing internal database primary keys or table structures directly in public API schemas, locking the schema to storage internals.
- [!] Returning 200 OK with an { error: ... } body instead of proper 4xx/5xx HTTP status codes, breaking HTTP caches and client retries.
- [!] Using nullable/optional inconsistently across OpenAPI 3.0 vs 3.1 (in 3.1 use type: ['string', 'null'] instead of nullable: true).

### Verification Checklist
- [ ] Valid, linted openapi.yaml (OpenAPI 3.1.0) with zero Spectral errors.
- [ ] Shared error, pagination, and timestamp (ISO 8601 UTC) component definitions.
- [ ] CI breaking-change check configured using oasdiff or equivalent.
- [ ] Generated client types or server validation middleware verified by contract tests.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/api-rest-openapi-contract-design.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\api-rest-openapi-contract-design` (Windows) or `~/.gemini/config/plugins/api-rest-openapi-contract-design` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/api-rest-openapi-contract-design/` into `.agents/skills/api-rest-openapi-contract-design` or `.claude/skills/api-rest-openapi-contract-design`.

### Repository Layout / Cấu trúc tệp
```text
api-rest-openapi-contract-design/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/api-rest-openapi-contract-design/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
