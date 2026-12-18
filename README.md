# Engineering GDPR and CCPA Data Minimization, Consent, and Deletion (Kỹ thuật bảo vệ dữ liệu GDPR và CCPA: tối thiểu hóa, đồng thuận và xóa)

> **Category / Danh mục:** Cybersecurity & AppSec | **Repository:** `vbc-official/sec-gdpr-ccpa-privacy-by-design` | **License:** MIT

- **EN:** Translates GDPR and CCPA/CPRA privacy requirements into concrete engineering controls for data minimization, granular consent enforcement, Data Subject Access Requests (DSAR), and verifiable erasure.
- **VI:** **Kỹ thuật bảo vệ dữ liệu GDPR và CCPA: tối thiểu hóa, đồng thuận và xóa** - Chuyển hóa yêu cầu quyền riêng tư GDPR và CCPA/CPRA thành kiểm soát kỹ thuật cụ thể về tối thiểu hóa dữ liệu, thực thi đồng thuận chi tiết, DSAR và xóa dữ liệu có kiểm chứng.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Engineering GDPR and CCPA Data Minimization, Consent, and Deletion** (**Kỹ thuật bảo vệ dữ liệu GDPR và CCPA: tối thiểu hóa, đồng thuận và xóa**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Designing user data models, analytics pipelines, or marketing tracking for EU/UK (GDPR) or California (CCPA) users.
- Implementing self-service data export (portability) and account deletion (right to erasure) workflows.
- Auditing third-party SDKs, cookies, and backup retention policies for privacy compliance.

**Sample Prompts (EN / VI):**
- *"Use `sec-gdpr-ccpa-privacy-by-design` to execute Engineering GDPR and CCPA Data Minimization, Consent, and Deletion for my current project."*
- *"Áp dụng skill `sec-gdpr-ccpa-privacy-by-design` (Kỹ thuật bảo vệ dữ liệu GDPR và CCPA: tối thiểu hóa, đồng thuận và xóa) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Engineering GDPR and CCPA Data Minimization, Consent, and Deletion."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Collect and retain only the minimum personal data strictly necessary for the declared purpose, with explicit TTLs.
- Enforce consent before firing non-essential cookies, analytics, or ad pixels; opt-in by default under GDPR.
- Design deletion pipelines that cascade across primary databases, search indexes, caches, object storage, and third-party processors.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Data Inventory / ROPA** | List of PII tables, fields, third-party processors (analytics, CRM, email), and storage locations. |
| **Legal Basis & Jurisdictions** | Applicable regimes (GDPR, UK GDPR, CCPA/CPRA) and lawful bases (contract, consent, legal obligation). |
| **Retention Schedule** | Required retention windows for active accounts, financial/tax records, and security logs. |
| **Identity Verification Flow** | How DSAR export and deletion requests authenticate the requester. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Data Inventory / ROPA": "<List of PII tables, fields, third-party processo>",
  "Legal Basis & Jurisdictions": "<Applicable regimes (GDPR, UK GDPR, CCPA/CPRA) an>",
  "Retention Schedule": "<Required retention windows for active accounts, >",
  "Identity Verification Flow": "<How DSAR export and deletion requests authentica>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Map PII Flows and Enforce Data Minimization
  - Tag all PII columns in the schema (email, phone, IP, device ID, location) and remove unused or nice-to-have fields.
  - Pseudonymize or truncate IP addresses and user identifiers in product analytics pipelines.

### Step 2: Implement Granular Consent Management
  - Block non-essential analytics/marketing scripts until explicit affirmative consent is recorded with timestamp, policy version, and scope.
  - Honor browser Global Privacy Control (GPC) and `Do Not Sell or Share` signals automatically for CCPA.

### Step 3: Build Automated DSAR Export (Portability)
  - Create an asynchronous export job collecting user profile, activity, and uploaded records into machine-readable JSON/CSV.
  - Deliver exports via short-lived, authenticated download links rather than unencrypted email attachments.

### Step 4: Engineer Cascading Erasure and Anonymization
  - Implement a deletion state machine that removes or cryptographically anonymizes PII across primary DBs, Redis, Elasticsearch, S3, and webhooked SaaS tools.
  - Where legal retention applies (e.g., invoices), decouple and retain only the legally mandated fields while erasing profile PII.

### Step 5: Automate Retention TTLs and Audit Trails
  - Schedule automated purge jobs for expired sessions, old audit logs, and soft-deleted accounts beyond the grace period.
  - Maintain an immutable DSAR completion log containing request ID and timestamp without retaining the deleted PII.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- GDPR Response SLA: Fulfill verified DSAR access or erasure requests within 30 calendar days (CCPA: 45 calendar days).
- Consent Default: Non-essential tracking = FALSE until explicit user opt-in in GDPR regions.
- Backup Deletion Rule: Exclude deleted users from restoration via a cryptographic tombstones/re-deletion replay log.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Implementing 'soft delete' (`deleted_at = NOW()`) as GDPR erasure while keeping all PII intact indefinitely.
- [!] Firing Google Analytics, Meta Pixel, or Segment before the user interacts with the cookie banner.
- [!] Forgetting PII replicated into data warehouses (Snowflake/BigQuery), error trackers (Sentry), or S3 exports.

### Verification Checklist
- [ ] PII Data Map covering primary DBs, caches, warehouses, logs, and third-party processors.
- [ ] Consent-gated script loader honoring GDPR opt-in and CCPA GPC signals.
- [ ] Automated DSAR JSON/CSV export and cascading erasure pipeline.
- [ ] Scheduled data-retention purge jobs and DSAR audit log.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/sec-gdpr-ccpa-privacy-by-design.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\sec-gdpr-ccpa-privacy-by-design` (Windows) or `~/.gemini/config/plugins/sec-gdpr-ccpa-privacy-by-design` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/sec-gdpr-ccpa-privacy-by-design/` into `.agents/skills/sec-gdpr-ccpa-privacy-by-design` or `.claude/skills/sec-gdpr-ccpa-privacy-by-design`.

### Repository Layout / Cấu trúc tệp
```text
sec-gdpr-ccpa-privacy-by-design/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/sec-gdpr-ccpa-privacy-by-design/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
