# ADR-002: Authentication Session Strategy

**Status:** Accepted  
**Date:** 2026-07-21  
**Deciders:** Foundation scaffolding (identity stories implement behavior)

## Context

In-app authentication is required (Argon2id password hashing). Access must support API clients and the Next.js UI with secure session management.

## Decision

- **Password hashing:** Argon2id
- **Access token:** short-lived JWT (Bearer), validated server-side on protected routes
- **Refresh/session:** opaque refresh token stored hashed in `user_sessions` (or equivalent); rotatable on use
- **Transport:** `Authorization: Bearer <access_token>` for API; frontend stores tokens per secure client guidance (HttpOnly cookie migration allowed later without changing domain modules)
- Login, logout, password change/reset, account lock/deactivation implemented in Identity stories

## Consequences

- Identity module owns users/sessions
- Frontend never authoritative for permissions
- MFA deferred to a later ADR/story

## References

- `docs/SYSTEM_ARCHITECTURE.md`
- `docs/API_SPECIFICATION.md`
- PRD I-001
