# Web frontend (anything rendered in a browser)

CORS lives in `api.md` (CS-API-05).

## N1
- **CS-WEB-01** · Render user data as text (framework rendering, `textContent`); no innerHTML/dangerouslySetInnerHTML/v-html with unsanitized data. [V3.2.2]
- **CS-WEB-02** · Serve uploads as attachment or from a separate origin, with `CSP: sandbox`; APIs never answer `text/html`. [V3.2.1]
- **CS-WEB-03** · Session cookie: Secure, HttpOnly, SameSite=Lax/Strict, `__Host-` prefix; value set only via Set-Cookie. `Secure` is on by default; local development may turn it off explicitly, never the other way round. [V3.3.1, V3.3.2, V3.3.3, V3.3.4]
- **CS-WEB-04** · State changes only via POST/PUT/PATCH/DELETE, protected by the framework's CSRF tokens; where the framework has none (FastAPI, Express, Flask without an extension) add a CSRF middleware or reject requests whose Origin is not the app's own. Local-only apps too (any website can post to localhost), and they also reject Host headers other than localhost/127.0.0.1 (DNS rebinding). [V3.5.1, V3.5.2, V3.5.3]
- **CS-WEB-06** · HSTS (`max-age=31536000; includeSubDomains`) once on HTTPS. [V3.4.1]
- **CS-WEB-08** · No tokens or personal data in localStorage/sessionStorage/IndexedDB; clear client state on logout; `Cache-Control: no-store` on sensitive responses. [V14.3.1, V14.3.2, V14.3.3]
- **CS-WEB-10** · Forbid framing with `Content-Security-Policy: frame-ancestors 'none'` (or `'self'`), one header that stops clickjacking. [V3.4.6]

## N2
- **CS-WEB-07** · Via the framework helper (helmet, SecurityMiddleware): CSP with `object-src 'none'; base-uri 'none'` and script allowlist/nonces, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`. [V3.4.3, V3.4.4, V3.4.5]
- **CS-WEB-09** · Redirect only to relative paths or allowlisted hosts; check `event.origin` in message listeners; separate apps on separate hostnames; no obsolete plugins. [V3.5.4, V3.5.5, V3.7.1, V3.7.2]
