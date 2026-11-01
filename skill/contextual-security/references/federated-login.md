# Federated login ("Sign in with Google/GitHub/...", app as OAuth/OIDC client)

## N1
- **CS-IDP-01** · Certified OIDC client or provider SDK; authorization code + PKCE; per-login `state` and `nonce` bound to the session and verified. [V10.1.2, V10.2.1, V10.5.1]
- **CS-IDP-02** · Verify ID-token signature, exact `iss`, `aud` = client_id; identify users by (`iss`, `sub`), never by email alone; with several providers, namespace by provider and check the returned `iss`. [V6.8.1, V6.8.2, V10.2.2, V10.3.3, V10.5.2, V10.5.3, V10.5.4]

## N2
- **CS-IDP-03** · Provider tokens stay on the server (backend-for-frontend); the browser gets only an HttpOnly session cookie. [V10.1.1]
- **CS-IDP-04** · APIs receiving tokens check audience, decide on `sub`/`scope`, and check `acr`/`amr`/`auth_time` where strong auth is needed (assume the weakest if absent). [V6.8.4, V10.3.1, V10.3.2, V10.3.4]
- **CS-IDP-05** · Sessions only after an explicit user action; re-authenticate at the provider's max age; validate back-channel logout tokens (`logout+jwt`, `events`, no `nonce`); SAML assertions used once. [V6.8.3, V7.6.1, V7.6.2, V10.5.5]
