# Authorization (several users, roles or owned data)

The most common flaw in AI-built apps: a check present on one route and missing on its siblings.

## N1
- **CS-AZ-01** · Authentication required globally, public routes marked explicitly; role checks in server middleware/policies, never only in the UI. [V8.2.1, V8.3.1]
- **CS-AZ-02** · Every read/update/delete scoped to its owner in the query (`WHERE id = ? AND owner_id = ?`) or checked before use; with Supabase/Postgres, row-level security. [V8.2.2]
- **CS-AZ-04** · Multi-tenant: tenant ID only from the session, applied in a shared query layer or RLS, and included in unique keys and caches. [V8.4.1]
- **CS-AZ-05** · Keep a route table (method, who may call, how ownership is enforced) and re-check it after every route change. [V8.2.1, V8.2.2]

## N2
- **CS-AZ-03** · Readable and writable fields per role in serializers/DTOs. [V8.2.3]
