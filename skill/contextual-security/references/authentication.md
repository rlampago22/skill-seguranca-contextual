# Authentication (own accounts with passwords)

A maintained auth provider or the framework's auth system covers most of this; the rules then become configuration checks.

## N1
- **CS-AUTH-01** · Hashing, sessions and reset tokens come from the framework's auth or a maintained library, not hand-written code. [—]
- **CS-AUTH-02** · Passwords hashed with Argon2id (or scrypt/bcrypt) at library defaults. bcrypt silently ignores everything after 72 bytes: with bcrypt, reject passwords over 72 bytes or prefer Argon2id. [V11.4.2]
- **CS-AUTH-03** · Length 8+ (suggest 15), allow 64+, any characters; no composition rules or forced rotation; block a bundled top-3,000 list and app-specific words (N2: also breached passwords via the Pwned Passwords k-anonymity API); `type=password`, paste allowed, compared exactly as typed. [V6.2.1, V6.2.4, V6.2.5, V6.2.6, V6.2.7, V6.2.8, V6.2.9, V6.2.10, V6.2.11, V6.2.12]
- **CS-AUTH-04** · Password change requires the current password. [V6.2.2, V6.2.3]
- **CS-AUTH-05** · Throttle login, sign-up and reset by IP (trusted IP; IPv6 grouped by /64) **and** by account+IP (IP-only limits miss distributed guessing), with growing delays or CAPTCHA, never a per-account hard lockout an attacker can trigger. Login gives one message and equal timing for unknown user and wrong password. Sign-up and reset never reveal whether an email or document is registered: same response ("check your email") either way. [V6.3.1]
- **CS-AUTH-06** · No default accounts; the first admin comes from a setup command reading the environment. [V6.3.2]
- **CS-AUTH-07** · If there is password reset: CSPRNG, single-use, short-lived, stored-hashed tokens; no security questions or hints; reset never bypasses MFA. [V6.4.1, V6.4.2, V6.4.3, V6.4.4]

## N2
- **CS-AUTH-09** · Every login path (API, magic link, admin) enforces the same controls; list them. [V6.3.4]

## Optional — N2
- **CS-AUTH-08** · MFA (TOTP or passkeys via a library): single-use CSPRNG codes, TOTP 30 s, out-of-band ≤10 min, bound to the attempt, rate-limited, stored hashed; SMS only for verified numbers alongside a stronger option. Not building it is a documented deviation from ASVS L2: say so. [V6.3.3, V6.5.1, V6.5.2, V6.5.3, V6.5.4, V6.5.5, V6.6.1, V6.6.2, V6.6.3]
