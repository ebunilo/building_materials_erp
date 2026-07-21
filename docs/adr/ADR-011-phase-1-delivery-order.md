# ADR-011: Phase 1 Delivery Order

**Status:** Accepted  
**Date:** 2026-07-21  
**Deciders:** Repository owner (explicit authorization 2026-07-21)

## Context

PRD Part 6 Phase 1 lists Identity and master data (products, units, warehouses).  
PROMPT §28 Phase 1 also includes Audit, Chart of Accounts, Accounting foundation, and Approval foundation.

Phase 2 sales scenarios require credit-release approval and automatic GL posting. Following PRD Part 6 sequencing alone would leave those stories incomplete.

Per `AGENTS.md` §2, conflicts affecting financial/authorization integrity must not be resolved silently.

## Decision

**PROMPT §28 is authoritative for Phase 1 delivery order.**  
PRD remains authoritative for product scope and acceptance criteria of individual features.

### Authoritative order after platform skeleton

1. Identity / Users / Roles / Permissions  
2. Audit foundation  
3. Master data (UoM, warehouses / two dumps, products as required)  
4. Chart of Accounts  
5. Accounting posting foundation  
6. Approval engine foundation  

Credit-release and domain-specific approval *use cases* wire when those domains land (Phase 2+).

## Consequences

- Jira epic labels may still mirror older PRD phase names; **dependency order** follows this ADR
- Agents must not skip Audit / CoA / Approvals foundations before treating sales-to-cash as Done

## References

- `docs/PROMPT.md` §28–29  
- `docs/PRD.md` Part 6  
- `docs/ACCOUNTING_RULES.md`  
- `docs/APPROVAL_MATRIX.md`
