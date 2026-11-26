# Day 30 — Policy Review and Required Access Regressions

[English](notes.md) · [Türkçe](notes.tr.md) · [Code](lab.py)

Day 29 compared permissions before and after a policy change. Today review candidate effective grants against two separate sets: required business access and approved maximum access. A change can be unacceptable because it grants too much OR removes a required capability. The seven scenarios include an allowed addition, excess grants, broken read access and an empty policy. Practice: add a required operator read grant to both policy contracts, then rerun the original cases and explain the changed decisions. CANDIDATE is not automatic approval. This exact-set fixture assumes effective permissions are supplied by a separate trustworthy evaluator; real IAM conditions, deny precedence and provider semantics are not modeled. No cloud APIs.

## Run
```bash
python3 labs/30-policy-review-and-required-access-regressions/lab.py
python3 test_all.py
```
