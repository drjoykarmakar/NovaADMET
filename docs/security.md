# Security and tenant isolation

## Baseline controls

- Encrypt all traffic and stored customer data.
- Tenant-scope every database row, object key and cache entry.
- Use short-lived credentials and managed secrets.
- Keep immutable audit events for uploads, predictions, exports and administrative actions.
- Never use customer data to train shared models without an explicit written agreement.
- Support deletion and retention policies by tenant and project.
- Scan uploaded files, cap file size and parse in sandboxed workers.
- Separate model artifacts from executable application images.

## Threats considered

Cross-tenant data leakage, malicious file uploads, model artifact substitution, prompt injection through imported documents, excessive prediction requests, dependency compromise, insider access and inadvertent training-data reuse.
