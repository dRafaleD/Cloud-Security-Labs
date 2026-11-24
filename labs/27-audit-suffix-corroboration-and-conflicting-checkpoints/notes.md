# Day 27 — Audit Suffix Corroboration and Conflicting Checkpoints

[English](notes.md) · [Türkçe](notes.tr.md) · [Code](lab.py)

Day 26 recomputed a disclosed audit suffix from a trusted anchor. Day 27 separates **internal hash consistency** from independent checkpoint observation. A correct suffix can remain uncorroborated. Duplicate endorsements from one origin do not add evidence, and disagreement is retained instead of choosing a convenient checkpoint.

**Questions:** Why can a fabricated suffix still be internally consistent? Why must independent origins be established outside this calculation? What would authentic witness signatures and durable anchors add?

This is a read-only local model. Origins and observations are assumed to come from an already verified collector; it does not implement authentication, event-sequence validation or consensus. No actual cloud services.

## Run
```bash
python3 labs/27-audit-suffix-corroboration-and-conflicting-checkpoints/lab.py
python3 test_all.py
```
