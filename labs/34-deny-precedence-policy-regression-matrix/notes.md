# Day 34 — Deny Precedence Policy Regression Matrix

## Concept

Compare two policy versions against required and prohibited access. Explicit deny overrides allow in this exact-scope toy model. Both new excessive access and lost required access matter; existing violations remain visible.

## Worked example

Dev read: allow→deny = missing access; prod write: deny→allow = excess access.

## Run locally

```sh
python lab.py
python -m unittest -v test_lab.py
```

Inspect [implementation](lab.py) and [regression tests](test_lab.py). Predict the negative and boundary outcomes before running.

## Mini challenge

Introduce a baseline violation and distinguish it from a new regression.

## Evidence limits

Use only the supplied synthetic data. Document assumptions and unknown outcomes; this is not a production control.
