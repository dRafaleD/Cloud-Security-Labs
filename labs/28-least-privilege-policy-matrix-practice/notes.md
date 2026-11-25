# Day 28 — Practice Day: Least Privilege and Policy Evaluation

[English](notes.md) · [Türkçe](notes.tr.md) · [Code](lab.py)

Practice a small provider-neutral IAM decision function. Tenant membership and active identity are validated before a list of exact role/action/resource rules is evaluated. No matching allow means denial; an explicit deny takes precedence over a matching allow.

| Scenario | Expected |
|---|---|
| Reader reads report | ALLOW |
| Reader writes report | DEFAULT_DENY |
| Operator writes report | ALLOW |
| Operator writes audit with both rules | EXPLICIT_DENY |
| Auditor reads audit | ALLOW |
| Cross-tenant access | DENY_TENANT |
| Disabled identity | DENY_IDENTITY |

**Exercises:** Draw a role/action/resource matrix; predict all 16 cases; count allows; remove the intentionally conflicting allow rule and confirm the deny remains; add a read-only role for audit summaries and write positive and negative tests. Explain why explicit denial and missing permission are distinct.

Expected summary: 16 policy cases + 1 aggregate check passed. The exact-match policy is not AWS IAM, Azure RBAC or GCP IAM semantics; no real credentials, cloud changes or network calls.

## Run
```bash
python3 labs/28-least-privilege-policy-matrix-practice/lab.py
python3 test_all.py
```
