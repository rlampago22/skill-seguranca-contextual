# Always (every app)

Untrusted input = request data, headers, cookies, uploads, third-party API data, and stored data users wrote. Prefer the stack's built-in mechanism for each rule.

## N1
- **CS-ALW-01** · Parameterize every DB query (placeholders/ORM); dynamic identifiers only from an allowlist. Check: no query built by concatenation, f-strings or template literals. [V1.2.4]
- **CS-ALW-02** · No shell strings from input: prefer a library, else argument lists; never `shell=True`/`os.system` with input. [V1.2.5]
- **CS-ALW-03** · Template auto-escaping on; URLs built with the URL API, user links only http/https; data embedded in pages via the JSON helper. [V1.2.1, V1.2.2, V1.2.3]
- **CS-ALW-05** · Rich HTML through a maintained sanitizer; no eval/new Function/exec on input. [V1.3.1, V1.3.2]
- **CS-ALW-09** · XML parsers without external entities; no native deserializers (pickle, yaml.load, Java/BinaryFormatter) on untrusted data. [V1.5.1, V1.5.2]
- **CS-ALW-10** · Validate every request on the server with a schema (types, lengths, ranges, formats, combinations). [V2.2.1, V2.2.2, V2.2.3]
- **CS-ALW-11** · Multi-step flow state on the server; reject steps out of order. [V2.3.1]
- **CS-ALW-13** · Secrets only from env vars/secret manager; `.env` in `.gitignore`, `.env.example` with placeholders; no server secrets in frontend variables; least privilege; a secret ever committed must be rotated. [V13.3.1, V13.3.2]
- **CS-ALW-14** · Production is the default config: debug, directory listing and TRACE off; no `.git`, tests or samples deployed; API docs/monitoring not public unless intended. [V13.4.1, V13.4.2, V13.4.3, V13.4.4, V13.4.5, V15.2.3]
- **CS-ALW-15** · Well-known maintained packages (confirm each exists); commit the lockfile; run the audit tool if available. [V15.2.1]
- **CS-ALW-16** · Explicit response shapes and writable-field lists; never return raw models or save raw request bodies. [V15.3.1, V15.3.3]
- **CS-ALW-19** · Generic errors to clients, details only in server logs; a check that throws denies; degrade safely when a dependency fails. [V16.5.1, V16.5.2, V16.5.3]

## N2
- **CS-ALW-04** · Decode input once before validation; encode at the sink. [V1.1.1, V1.1.2]
- **CS-ALW-06** · Other interpreters through safe APIs: escape regex input, LaTeX without shell-escape, no CR/LF in mail headers, no input as format string, parameterized LDAP/XPath/JNDI, sanitize what goes to caches. [V1.2.6, V1.2.7, V1.2.8, V1.2.9, V1.3.3, V1.3.8, V1.3.9, V1.3.10, V1.3.11]
- **CS-ALW-07** · No templates built from input; Markdown with raw HTML off, then sanitized; SVG sanitized or rasterized. [V1.3.4, V1.3.5, V1.3.7]
- **CS-ALW-08** · Outbound requests to user-influenced URLs go through one helper: scheme/host/port allowlist, block private/loopback/link-local IPs, no redirect following. [V1.3.6, V15.3.2]
- **CS-ALW-12** · Transactions for multi-write operations; locks or conditional updates for limited resources; per-user and global limits. [V2.3.2, V2.3.3, V2.3.4]
- **CS-ALW-17** · Strict types and equality; never merge untrusted objects (reject `__proto__`); one source per parameter; client IP only via the configured trusted proxy. [V15.3.4, V15.3.5, V15.3.6, V15.3.7]
- **CS-ALW-18** · Paginate lists; timeouts and size limits; long work in background jobs. [V15.2.2]
- **CS-ALW-20** · Structured UTC logs for logins (success/fail), authorization failures, validation/rate-limit rejections and errors; never log secrets or tokens; mask personal data. [V16.2.1, V16.2.2, V16.2.3, V16.2.4, V16.2.5, V16.3.1, V16.3.2, V16.3.3, V16.3.4, V16.4.1]

## Declare to the user (not code)
- **Deferred ASVS:** V16.4.2 — log tamper protection depends on the log platform.
- **Deferred ASVS:** V16.4.3 — shipping logs to a separate system (mention at N2).
