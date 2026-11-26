# Day 29 — Policy Change Impact and Permission Diffs

[English](notes.md) · [Türkçe](notes.tr.md) · [Code](lab.py)

Day 28 evaluated exact-match fictional IAM rules. Day 29 reviews proposed policy changes before deployment by enumerating a small role/action/resource matrix. Compare effective permissions after explicit denies, not merely the number of rule entries. The proposal adds an intended reader audit permission, an unexpected operator deletion permission, and an allow that remains blocked by an explicit deny.

**Practice:** predict the effective additions and removals, remove the unexpected permission, and review the clean candidate. Create a contraction by removing operator write access. Discuss why an expected addition still requires authorization and why removed permissions deserve review too.

Eight assertions. This finite model cannot represent wildcard expansion, conditional grants, inheritance, or actual cloud IAM semantics. No cloud accounts, API calls or resource changes.

## Run
```bash
python3 labs/29-policy-change-impact-and-permission-diffs/lab.py
python3 test_all.py
```
