# Sensitive data (personal, financial, health)

Personal data identifies someone directly or indirectly (name, email, phone, CPF, address, IP, location, photos). LGPD (Brazil) and GDPR (EU) apply regardless of app size.

## N1
- **CS-DAT-01** · No tokens, keys or personal data in URLs or query strings. [V14.2.1]
- **CS-DAT-04** · When LGPD/GDPR applies: collect only needed fields; mask what each screen doesn't need (e.g. `***.456.789-**`); **build** a way for users to delete their account (a route or button, not just a policy), and make it remove or anonymize their personal data and files; strip EXIF from uploads; state a retention period per data type. [V14.2.6, V14.2.8]

## N2
- **CS-DAT-02** · Scrub personal data from analytics and error trackers; sensitive responses not cacheable by shared caches. [V14.2.2, V14.2.3]
- **CS-DAT-03** · List sensitive fields and their class in SECURITY.md, with who may read them and what is kept out of logs. [V14.2.4]

## Optional — N2
- **CS-DAT-05** · Field-level encryption at rest for the most sensitive fields, an automatic retention-purge job, and self-service data export. [V14.2.4, V14.2.7]
