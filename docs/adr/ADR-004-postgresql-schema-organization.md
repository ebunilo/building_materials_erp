# ADR-004: PostgreSQL Schema Organization

**Status:** Accepted  
**Date:** 2026-07-21

## Context

Architecture allows optional logical PostgreSQL schemas per domain. For v1 we need the simplest operable layout without losing module ownership.

## Decision

- Use a **single `public` schema**
- Module ownership via table naming and code layout (`backend/app/modules/<domain>/models`)
- All schema changes via **Alembic** migrations only
- UUID primary keys for business entities; `TIMESTAMPTZ` (UTC); money `NUMERIC(19,4)`; quantities `NUMERIC(19,6)`

## Consequences

- No cross-schema grants complexity in v1
- May introduce logical schemas later via a new ADR if needed

## References

- `docs/ERD_AND_DATA_MODEL.md`
- `docs/SYSTEM_ARCHITECTURE.md`
