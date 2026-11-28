# Day 32 — Environment-Scoped Permission Review

[English](notes.md) · [Türkçe](notes.tr.md) · [Code](lab.py)

Day 31 reviewed resource scope. Today include an explicit environment field in each fictional effective grant. Permission to write reports in development does not imply production permission. Required business access and approved maximum access remain distinct. Eight scenarios plus two checks cover allowed development actions, unexpected production grants, missing required reads and unknown environments. Practice: create a new read-only staging requirement and update both contracts. Explain why a CANDIDATE decision is not a real deployment approval. The input represents effective grants from a hypothetical separate evaluator; real IAM condition and inheritance semantics are not implemented. No credentials or cloud APIs.

## Run
```bash
python3 labs/32-environment-scoped-permission-review/lab.py
python3 test_all.py
```
