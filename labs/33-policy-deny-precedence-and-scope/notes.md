# Day 33 — Policy Deny Precedence and Scope

## Learning objectives

In this toy policy model, matching explicit deny overrides matching allow. No match means default deny. Compare exact action, resource and environment before granting access.

## Worked example

A read allow and read deny on the same production resource yields deny; unrelated deny does not affect a matching dev allow.

## Local exercise

Run the companion `lab.py` on the supplied synthetic cases. Predict each result first, then compare with the assertions. No network, credentials or real artifacts are needed.

## Review questions

1. What invariant must hold before returning a positive conclusion?
2. What happens at the boundary in the example?
3. Which conclusions remain unsupported by this model?

## Mini challenge

Add one empty-input case, one exact-boundary case and one conflicting-input case where applicable. Document the expected outcome before running it.

## Limits

This is a teaching model, not a production security control. Keep unknown results distinct from verified negatives.
