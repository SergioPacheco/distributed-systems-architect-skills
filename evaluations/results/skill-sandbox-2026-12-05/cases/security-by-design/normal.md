# Proposed security boundary review
The workflow fits sensitive teacher drafts, hostile model output and proposed custom validators. Authentication is shown by checkLoggedIn(); resource ownership, tenant enforcement and session security are not demonstrated.

| Boundary / threat | Proposed control | Required negative verification |
|---|---|---|
| Browser → request/draft | Server-side principal and tenant ownership checks; validated inputs; CSRF protection for cookie-authenticated writes | Teacher A cannot access or change teacher B's draft; forged tenant IDs rejected |
| Model → parser/view | Constrained schema, length/type checks, safe rendering and no executable output | Malformed response, HTML/script and injected tool instructions rejected or escaped |
| Attachments → model/reporting | Size/type validation, scanning where appropriate, isolated storage and explicit access/retention | Spoofed MIME, oversized content and hostile retrieved instructions cannot gain tool privilege |
| Organization validator → runtime | Prefer declarative rules; if code required, isolated low-privilege sandbox with CPU/memory/time bounds and denied default network/filesystem | Infinite loop, secret read, process launch and network exfiltration attempts contained |
| App → model/mail/database | Scoped rotatable secrets, TLS and least-privilege identities | Rotation and denied permission paths; current credentials/configuration absent |
| User retry → provider cost | Scoped idempotency, admission budgets and durable outcome tracking | Duplicate concurrent calls and crash-after-provider-success reconciliation |

Email before save may disclose a nonexistent draft; do not call its ordering production-verified. Proposed durable outcome/outbox reduces the local inconsistency while external delivery still needs provider-specific reconciliation. Historical JMS and ActiveMQ claims establish no trust boundary or deployment.

Propose audit entries for access denials, rule changes and outcome transitions with identifiers and redaction, avoiding prompts, credentials and student/teacher content unless a justified privacy policy permits them. Encryption, backups, tenant policy and legal obligations need scoped owners and a data inventory; do not equate encryption with password hashing or invent compliance certification.

Prioritize authorization, untrusted output and validator isolation before adding authentication vendors or distributed services. No attack test, dependency scan or secret inspection ran. Handoff: confirm data classification, session/transaction configuration, third-party retention and security acceptance authority, then test each boundary in an authorized environment. Confidence: High for identified gaps; exploitability and deployed controls unknown.
