# Day 36 — Scoped Permission Change Review

## Concept

Represent permissions by principal, environment, resource and action rather than action alone. Compare effective before/after sets and require an explicit approval for every newly granted exact tuple. This simplified model has no wildcards, inheritance or provider-specific semantics; it is a review exercise, not a cloud authorization engine.

## Worked example

Approval for alice/dev/reports/read does not cover alice/prod/reports/read. An explicit deny removes the matching permission before the diff.

## Local practice

Read the [implementation](lab.py) and predict the result.

```sh
python -m unittest -v test_lab.py
```

Change a boundary case in the [tests](test_lab.py) and record the result.

## Mini challenge

Build a synthetic change review with two principals and environments. Separate newly granted, revoked and unapproved tuples. Explain why no new grants does not certify a whole policy as safe.

## Review

- Which assumptions are required?
- Which inputs are rejected?
- What does this result not prove?

Use synthetic local examples only.

[Türkçe](notes.tr.md)
