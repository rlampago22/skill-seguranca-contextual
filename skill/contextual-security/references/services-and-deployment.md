# Services and deployment (databases, backend services, going public)

Databases are covered by CS-ALW-01 (injection), the rules below, and `sensitive-data.md`. For engine-specific hardening, point the user to the OWASP Database Security Cheat Sheet.

## N1
- **CS-SVC-01** · The app connects with a dedicated least-privilege database user, never a superuser or default credentials; with Supabase/Firebase, no service/admin key in the client and RLS/security rules on. [V13.2.2, V13.2.3]
- **CS-PUB-01** · HTTPS only with the host's managed certificate, TLS 1.2+; plain HTTP only redirects browsers. [V12.1.1, V12.2.1, V12.2.2]

## N2
- **CS-SVC-04** · TLS to the database and services with certificate verification (e.g. `sslmode=verify-full`); never disable verification to fix an error. [V12.3.1, V12.3.2, V12.3.3, V12.3.4]
- **CS-PUB-02** · Rate-limit costly endpoints (sign-up, reset, contact, search, export, anything that sends email/SMS or calls paid APIs); per-account quotas. [V2.4.1]

## Optional — N2
- **CS-SVC-02** · Per-service credentials, preferring short-lived tokens or managed identities. [V13.2.1]
- **CS-SVC-03** · Outbound host allowlist in the HTTP helper and in egress rules. [V13.2.4, V13.2.5]

## Declare to the user (not code)
- **Deferred ASVS:** V12.1.2 — cipher suites are set by the hosting platform or proxy.
- **Deferred ASVS:** V12.1.3 — mutual TLS is outside this version.
