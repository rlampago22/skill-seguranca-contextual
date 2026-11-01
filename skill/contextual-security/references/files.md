# Files (upload, storage, download)

## N1
- **CS-FILE-01** · Max size in framework and proxy, enforced while streaming (never read the whole upload into memory first); archives: check uncompressed size and file count first. [V5.2.1, V5.2.3]
- **CS-FILE-02** · Allowlist extensions, verify magic bytes, re-encode images. [V5.2.2]
- **CS-FILE-03** · Store outside the web root or in object storage under random names; never join user input into paths. Personal files (photos, documents) are served only through a route that checks who may see them, never from a public static folder. [V5.3.1, V5.3.2]

## N2
- **CS-FILE-04** · `Content-Disposition` with a sanitized, server-chosen filename. [V5.4.1, V5.4.2]

## Declare to the user (not code)
- **Deferred ASVS:** V5.4.3 — malware scanning needs an external scanner; recommend it when files are shared between users.
