# Day 25 — Witness Epoch Bridges and Audit Continuity

[English](notes.md) · [Türkçe](notes.tr.md) · [Offline Python](lab.py)

## From Day 24
Day 24 verified membership transitions using two independently identified, currently trusted witnesses. Day 25 joins a change of **witness membership epoch** with a claimed **audit-log checkpoint continuation**.

## Synthetic bridge
The initial controller trusts members `a,b,c` at epoch 1 and a checkpoint `(height=4, digest=A)`. A transition to epoch 2 with members `b,c` requires two **distinct authenticated current members** to approve exactly the proposed policy update.

The proposed new checkpoint must name the previously trusted checkpoint as its **predecessor**, and its height must advance. A mismatch yields `BROKEN_BRIDGE`; a proposal from the wrong epoch yields `INVALID_EPOCH`. Only after these checks does this toy update epoch, members and anchor in memory.

## Reproduce
```bash
python3 labs/25-witness-epoch-bridges-and-audit-continuity/lab.py
python3 test_all.py
```

## Important distinction
A new checkpoint **claiming** an old predecessor is *not* mathematical proof of append-only log consistency. Real systems require authenticated membership governance, cryptographic inclusion/consistency proofs or equivalent verifiable chaining, durable anchors, replay protection and independent witnesses.

## Questions
Why must the transition authenticate both the new membership and old anchor? Why can a forwarded vote not create a second witness? What would establish that new events truly extend an old history? Why is in-memory updating insufficient after a crash?
