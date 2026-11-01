# Sessions

Cookie flags: CS-WEB-03. JWT validation: `tokens.md`.

## N1
- **CS-SES-01** · Framework sessions: CSPRNG IDs of 128+ bits, verified server-side, new ID at login and re-authentication. [V7.2.1, V7.2.2, V7.2.3, V7.2.4]
- **CS-SES-02** · Logout deletes the server-side session; self-contained tokens are short-lived and revocable (denylist, per-user valid-after or refresh rotation); disabling an account ends its sessions. [V7.4.1, V7.4.2]

## N2
- **CS-SES-03** · Idle and absolute timeouts (e.g. 30 min / 12 h with personal data), recorded in SECURITY.md. [V7.3.1, V7.3.2]
- **CS-SES-04** · Visible logout on authenticated pages; full re-authentication before changing email, phone or MFA. [V7.4.4, V7.5.1]

## Optional — N2
- **CS-SES-05** · Session management screens: offer to end other sessions after a password change, let users view/end their sessions, let admins end a user's sessions. [V7.4.3, V7.4.5, V7.5.2]
