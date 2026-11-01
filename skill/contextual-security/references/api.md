# APIs (HTTP, GraphQL, WebSocket)

Also read `authorization.md` when the API has users.

## N1
- **CS-API-01** · JSON responses as `application/json; charset=utf-8` via the framework helper. [V4.1.1]
- **CS-API-05** · CORS with a fixed origin allowlist read from config; never `origin: true`, reflected Origin or `*` together with credentials; with no browser client, send no CORS headers at all. [V3.4.2]
- **CS-API-04** · WebSocket: `wss://` only, Origin allowlist at handshake, authenticate with the existing session or a short-lived token, authorize every message. [V4.4.1, V4.4.2, V4.4.3, V4.4.4]

## N2
- **CS-API-02** · Trust forwarding headers only from the configured proxy; never take identity from client-settable headers; API endpoints reject plain HTTP instead of redirecting. [V4.1.2, V4.1.3]
- **CS-API-03** · GraphQL depth/complexity limits; introspection off in production unless public. [V4.3.1, V4.3.2]

## Declare to the user (not code)
- **Deferred ASVS:** V4.2.1 — request smuggling is a proxy/hosting configuration concern.
