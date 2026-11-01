# Tokens (JWT and other self-contained tokens)

## N1
- **CS-TOK-01** · Verify with a maintained JWT library and an explicit algorithm allowlist (one family, never `none`); keys from config, ignore `jku`/`x5u`/`jwk`; HMAC secret of 256+ random bits from the environment. [V9.1.1, V9.1.2, V9.1.3, V13.3.1]
- **CS-TOK-02** · Set and verify `exp` (and `nbf`); short-lived access tokens; verify token type and `aud`. [V9.2.1, V9.2.2, V9.2.3, V9.2.4]
- **CS-TOK-03** · Tokens used as login sessions must be revocable: logout and password change invalidate them (per-user "valid after" timestamp checked on each request, a denylist, or short access tokens with rotated, server-stored refresh tokens). [V7.4.1, V7.4.2]
