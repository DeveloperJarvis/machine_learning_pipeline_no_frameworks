# Test Contracts

This document defines behavioral guarantees enforced by tests.

---

## General Contracts

- All models must:
  - accept list-based inputs
  - return deterministic outputs
  - not mutate inputs

---

## Model Contracts

### Regression Models

- `predict(X)` returns floats
- Shape: `len(predictions) == len(X)`

### Classification Models

- Binary → outputs ∈ {0,1}
- Multi-class → outputs ∈ {0,…,K−1}

---

## Loss Contracts

- Loss ≥ 0
- Loss = 0 when predictions == targets (where applicable)

---

## Optimizer Contracts

- Must update parameters in-place
- Learning rate controls step magnitude

---

## Numerical Stability Contracts

- No NaNs
- No infinities
- No crashes on extreme values

---

## Training Contracts

- Training loop must terminate
- Loss should not increase catastrophically

---

## Summary

Breaking any contract indicates:

- mathematical error
- architectural violation
- or numerical instability
