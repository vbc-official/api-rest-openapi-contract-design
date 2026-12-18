---
name: api-rest-openapi-contract-design
description: >-
  Use when: Starting a new HTTP service or public developer API where frontend, mobile, and backend teams need an agreed contract before implementation. Designs resource-oriented RESTful APIs and authors OpenAPI 3.1 contract-first specifications with strict schema validation, versioning, and backward-compatibility guarantees. Produces: Valid, linted openapi.yaml (OpenAPI 3.1.0) with zero Spectral errors. | Kích hoạt khi cần: Thiết kế RESTful API và Đặc tả OpenAPI 3.1 Contract-First - Thiết kế RESTful API hướng tài nguyên và viết đặc tả OpenAPI 3.1 theo hướng contract-first với kiểm tra schema chặt chẽ, quản lý phiên bản và đảm bảo tương thích ngược..
---

# RESTful API Design and OpenAPI 3.1 Contract-First Specs (Thiết kế RESTful API và Đặc tả OpenAPI 3.1 Contract-First)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Backend & API Architecture | **Repository:** `vbc-official/api-rest-openapi-contract-design`
> **VI Summary:** Thiết kế RESTful API hướng tài nguyên và viết đặc tả OpenAPI 3.1 theo hướng contract-first với kiểm tra schema chặt chẽ, quản lý phiên bản và đảm bảo tương thích ngược.

## 1. When to Use / Khi nào kích hoạt
- Starting a new HTTP service or public developer API where frontend, mobile, and backend teams need an agreed contract before implementation.
- Standardizing inconsistent legacy endpoints into predictable resource hierarchies with uniform status codes and pagination.
- Generating typed SDKs, mock servers, or request/response validation middleware directly from a single source of truth.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Contract-first development: finalize and lint the OpenAPI 3.1 YAML/JSON specification before writing controller or handler code.
- Resource-oriented modeling: use plural nouns for collections (/orders, /invoices), HTTP methods for semantics, and avoid RPC-style verb paths except for explicit state transitions.
- Strict schema typing: define explicit formats, bounds, enums, and additionalProperties policies to prevent silent payload drift.
- Additive evolution: maintain backward compatibility within a major version by adding optional fields rather than renaming or removing existing properties.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Domain Entities** | Core business nouns, relationships, lifecycle states, and ownership boundaries. |
| **Consumer Profiles** | Target clients (web SPA, mobile apps, third-party webhooks, internal services) and latency budgets. |
| **Versioning Strategy** | URI path (/v1/), header-based, or date-based versioning policy and deprecation window. |
| **Auth & Security Scheme** | Bearer JWT, OAuth2 scopes, or API key requirements per endpoint. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- GET, HEAD, PUT, and DELETE must be idempotent; GET and HEAD must be safe (no state mutation).
- POST returning 201 Created must include a Location header pointing to the newly created resource URI.
- Every collection endpoint must enforce a bounded page limit (for example, default 25, max 100) to prevent unbounded memory scans.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Exposing internal database primary keys or table structures directly in public API schemas, locking the schema to storage internals.
- [!] Returning 200 OK with an { error: ... } body instead of proper 4xx/5xx HTTP status codes, breaking HTTP caches and client retries.
- [!] Using nullable/optional inconsistently across OpenAPI 3.0 vs 3.1 (in 3.1 use type: ['string', 'null'] instead of nullable: true).

### Verification Checklist
- [ ] Valid, linted openapi.yaml (OpenAPI 3.1.0) with zero Spectral errors.
- [ ] Shared error, pagination, and timestamp (ISO 8601 UTC) component definitions.
- [ ] CI breaking-change check configured using oasdiff or equivalent.
- [ ] Generated client types or server validation middleware verified by contract tests.
