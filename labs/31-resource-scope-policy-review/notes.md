# Day 31 — Resource-Scope Policy Review

[English](notes.md) · [Türkçe](notes.tr.md) · [Code](lab.py)

Day 30 checked required versus approved grants. Today include exact resource identities in the reviewed triples. Permission to read alpha/report is not permission to read beta/report. Unrecognized resources require review rather than implicit expansion; this fixture does not implement wildcard semantics. Eight cases cover excess resource scope, excess actions, missing required grants and unknown resources. Add a fictional inventory item and compare the result before and after explicit approval. CANDIDATE is only a review result, not deployment approval. No real cloud account or API; input represents already evaluated grants.

## Run
```bash
python3 labs/31-resource-scope-policy-review/lab.py
python3 test_all.py
```
