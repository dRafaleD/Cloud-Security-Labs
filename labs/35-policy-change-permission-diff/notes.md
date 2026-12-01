# Day 35 — Policy Change Permission Diff

## Concept

Compute effective permissions as allow minus deny in an exact-match toy model. Review newly granted, revoked and retained permissions separately. This is not a full cloud IAM evaluation engine.

## Worked example

Old allow={read,write}, deny={write}; new allow={read,list}: list granted, read retained, write was never effective.

## Local practice

1. Read [the implementation](lab.py); predict the example's outcome.
2. In this directory run:

```sh
python -m unittest -v test_lab.py
```

3. Review [the regression tests](test_lab.py) and identify each boundary condition.
4. Change one synthetic input and record expected versus observed results.

## Mini challenge

Use (principal, resource, action) tuples and compare permissions per environment.

## Review

- Which assumptions are needed for the result?
- Which boundary case changes the decision?
- What does this model not establish about a real system?

Use synthetic local data only; no external service is required.

[🇹🇷 Türkçe](notes.tr.md)
