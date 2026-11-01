# Cryptography (code that encrypts, signs, hashes or generates secrets)

Password storage: CS-AUTH-02. JWT: `tokens.md`.

## N1
- **CS-CRY-01** · Vetted libraries only (platform crypto, libsodium, `cryptography`, Web Crypto); never base64, XOR or custom ciphers as protection. [V11.2.1]
- **CS-CRY-02** · Authenticated encryption (AES-GCM, ChaCha20-Poly1305) with a fresh nonce; no ECB, no RSA PKCS#1 v1.5. [V11.3.1, V11.3.2, V11.3.3]
- **CS-CRY-03** · SHA-256+ and HMAC-SHA-256; no MD5/SHA-1 in security roles; Argon2id/scrypt/PBKDF2 to derive keys from passwords. [V11.4.1, V11.4.3, V11.4.4]
- **CS-CRY-04** · Secrets and tokens from a CSPRNG (`secrets`, `crypto.randomBytes`, `SecureRandom`), 128+ bits; UUIDs are not secrets. [V11.5.1]

## N2
- **CS-CRY-05** · 128-bit security or more (AES-128+, P-256/Ed25519, RSA ≥3072) with library key generators; algorithm and key IDs kept in config so keys can rotate. [V11.2.2, V11.2.3, V11.6.1]
