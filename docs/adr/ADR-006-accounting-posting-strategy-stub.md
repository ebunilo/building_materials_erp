# ADR-006: Accounting Posting Strategy (Stub)

**Status:** Proposed (stub)  
**Date:** 2026-07-21

## Context

All GL postings must flow through centralized Accounting Posting Services with debit=credit, immutability, and idempotency.

## Decision (intent)

- Other modules call posting services only (never write journal tables directly)
- Idempotency key: `(source_type, source_id, posting_type)`
- Posted journals immutable; corrections via reversal / notes / adjusting journals
- Finalize when implementing accounting foundation stories

## References

- `docs/ACCOUNTING_RULES.md`
