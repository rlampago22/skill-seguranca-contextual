---
name: contextual-security
description: Context-aware, secure-by-default guidance for building software with an AI agent. Use this skill whenever you are about to create, extend or deploy an application that other people will use — web apps, APIs, backends, sites with login or user accounts, anything with a database, file uploads, payments, personal data, admin panels, or requests to "publish", "deploy" or "put it online" — even if the user never mentions security. It profiles the app, picks an assurance level, loads only the security requirements that apply (grounded in OWASP ASVS 5.0), builds the essential ones in and runs a quick pre-delivery gate. Also use it when changing authentication, permissions, routes or data handling in an existing app. Skip it for algorithm exercises, data-analysis notebooks and one-off local scripts that never handle untrusted input.
---

# Contextual Security

AI-built apps usually work and usually ship with vulnerabilities, mostly from security requirements nobody stated. This skill states them for the app at hand, at the depth its risk calls for, without inflating the work.

Talk to the user in their language, in plain words, briefly.

## 1. Profile and level

Infer from the request and repository; ask at most three questions, only if the answer changes the level or the files to read.

| Level | When |
|---|---|
| **N1** | Local or prototype, no sensitive data, no external users |
| **N2** | Public internet, user accounts or personal data |
| **N3** | Financial/health data, multi-tenant with other organizations' data, or stated as critical → apply N2 and say a professional review is needed before launch |

Re-profile when the user asks to deploy: exposure changes the level.

## 2. Read only what applies

Always read `references/always.md`. Add only the files whose trigger is present:

| Trigger | File |
|---|---|
| Browser frontend | `web-frontend.md` |
| HTTP API, GraphQL, WebSocket | `api.md` |
| File upload/download | `files.md` |
| Own accounts with passwords | `authentication.md` |
| Login via Google/GitHub/OIDC | `federated-login.md` |
| User sessions | `sessions.md` |
| JWT or self-contained tokens | `tokens.md` |
| Several users, roles or owned data | `authorization.md` |
| Code that encrypts, signs or generates secrets | `crypto.md` |
| Database, backend services, public deploy | `services-and-deployment.md` |
| Personal or sensitive data | `sensitive-data.md` |
| Level N2 | `security-decisions.md` |

Each file has `## N1`, `## N2` and sometimes `## Optional — N2` sections. **At N1, read only the N1 section of each file.** Each rule is one line: ID, what to do, and the ASVS requirements it covers in brackets.

## 3. Essential by default, optional by choice

Build the rules of the chosen level, and no more: security work should be proportional to the app, and every extra feature costs the user time and money. **Optional** rules (MFA, session-management screens, field encryption, data export, egress allowlists) are not built unless the user asks or the data is financial/health; instead, list them under "Recommended next" in the summary, one line each. Do not add features the user did not ask for (email verification, tests, deploy configs) in the name of security.

## 4. Plan, build, guard

Before coding, state in at most four lines: profile, level, main protections.

While building, these matter at every level because they are where AI-built apps fail most:
- Apply a control everywhere it belongs, not only where you are looking; keep the route table current.
- No demo shortcuts: hard-coded secrets, base64 as encryption, default admin, "disable the check for now".
- Never weaken a check to make an error go away; fix the flow or ask.
- Act on risks you notice, or tell the user; no security TODOs left silently.

## 5. Gate (before saying it is done)

If Python is available, run `python <skill-dir>/scripts/gate_check.py <project-dir>`. It is read-only and offline; it flags hard-coded secrets, debug on, shell/eval/SQL built from strings, a missing `.env` ignore and a missing lockfile. Review only the lines it flags. Without Python, search for the same patterns. Then confirm the route table has a decision for every route. Fix what fails, or list it under "Not done"; never call the app secure while an item is open.

## 6. Summary

```
Security — level N2 (public API with accounts and personal data)
Applied: <3–5 bullets with rule IDs>
You need to: <actions only the user can take, with exact steps>
Recommended next: <optional rules not built, one line each>
Not covered: <open items and out-of-scope parts>
```

At N2, also write `SECURITY.md` (template in `security-decisions.md`).

## Out of scope in this version

Mobile apps (OWASP MASVS), apps calling LLMs or running agents (OWASP Top 10 for LLM Applications), being an OAuth/OIDC provider, WebRTC, C/C++ memory safety, N3 assurance. Apply what does apply and name the rest under "Not covered".
