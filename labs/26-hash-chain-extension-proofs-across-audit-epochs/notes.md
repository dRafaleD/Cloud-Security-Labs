# Day 26 — Hash-Chain Extension Proofs Across Audit Epochs

[English](notes.md) · [Türkçe](notes.tr.md) · [Offline Python](lab.py)

## After Day 25
The previous lab bound a membership-epoch transition to a **claimed checkpoint predecessor**. A mere claim that a new checkpoint extends an old one is weak. Day 26 shows a small **hash-chain extension check** starting from a previously trusted digest.

## Model
The examiner retains a trusted `(height, final_digest)` independently of the event stream. A proposed extension must provide the ordered new events, their consecutive sequence numbers and an expected final digest. Starting from the existing anchor, the verifier recomputes SHA-256 on each synthetic event and only advances its stored anchor if the resulting digest and final height match.

Changed digests, sequence gaps, incorrect end heights and old-replayed proofs are rejected. A correct extension increments the trusted height from 2 to 4 and then 5.

## Run
```bash
python3 labs/26-hash-chain-extension-proofs-across-audit-epochs/lab.py
python3 test_all.py
```

## Critical distinction
This demonstrates **consistency of a disclosed suffix with the held anchor**, not the authenticity or factual truth of events. A malicious source could fabricate an internally consistent extension. Actual audit transparency requires reliable anchoring, authenticated producers, independent witnesses and crash-safe state.

## Questions
Why must the old digest be independently trusted? Why do event ordering and sequence numbers matter? What if the attacker also rewrites the old trusted anchor? Does a hash chain prove that the events really happened?
