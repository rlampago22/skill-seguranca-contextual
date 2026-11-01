# SECURITY.md (N2)

## N2
- **CS-DOC-01** · Write a short `SECURITY.md` at the project root, in the user's language, with the template below; update it when routes, data or integrations change. [V2.1.1, V2.1.2, V2.1.3, V5.1.1, V6.1.1, V6.1.2, V6.1.3, V7.1.1, V7.1.2, V7.1.3, V8.1.1, V8.1.2, V11.1.1, V11.1.2, V13.1.1, V14.1.1, V14.1.2, V15.1.1, V15.1.2, V15.1.3, V16.1.1]

## Template

```markdown
# Security decisions
Profile: <surface · data · exposure · roles · regulation> → level N2 because <reason>

## Data
| Field | Class | Purpose | Retention | Protection |

## Routes
| Method + route | Who may call | Ownership check |

## Decisions
- Login paths and brute-force limits: …
- Sessions (idle / absolute timeout, concurrent sessions): …
- Validation and business limits; upload types and max size: …
- Secrets (where they live) and crypto keys (where used, how rotated): …
- External services the app calls: …
- Logging (events, destination, retention): …
- Dependencies (lockfile, update policy): …
- Deviations (optional controls not built, e.g. MFA) and why: …

## Open items
- …
```
