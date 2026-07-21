# ADR-009: GitHub Actions Deployment

**Status:** Accepted  
**Date:** 2026-07-21

## Context

CI must gate merges; production deploys must use immutable image references.

## Decision

- PR workflow: install → lint → type check → unit/integration tests → security baseline → build → Alembic validation
- Images tagged by **git SHA**: `erp-backend:<sha>`, `erp-frontend:<sha>`
- Do not use `latest` as the sole production version reference
- Deploy to private cloud only after human merge to `main` (deploy workflow stubbed in foundation; expanded later)
- Agents never merge their own PRs

## References

- `AGENTS.md` §48–49
- `docs/PROMPT.md` §24
