# Design Decisions

This document explains **why** the system is structured the way it is, not just _how_ it works.

---

## 1. No External ML Frameworks

**Decision**

- Do not use `scikit-learn`, `torch`, `tensorflow`, or `numpy`.

**Rationale**

- Forces explicit implementation of:
  - gradients
  - optimization steps
  - numerical stability
- Improves debuggability and learning value
- Makes assumptions and trade-offs visible

---

## 2. Explicit Mathematical Flow

**Decision**

- Every model exposes:
  - forward pass
  - loss computation
  - gradient computation

**Rationale**

- Mirrors how ML frameworks work internally
- Enables:
  - gradient checking
  - numerical stability testing
  - closed-form verification

---

## 3. Layered Architecture

**Layers**

1. Preprocessing
2. Feature Engineering
3. Model
4. Loss
5. Optimizer
6. Training Loop
7. Evaluation

**Rationale**

- Separation of concerns
- Easy extensibility
- Unit-testable components

---

## 4. Bias Term as Explicit Feature

**Decision**

- Bias is added via `features.bias.add_bias`

**Rationale**

- Keeps models mathematically pure
- Avoids hidden intercepts
- Makes design explicit and testable

---

## 5. Deterministic Behavior

**Decision**

- No randomness unless explicitly introduced

**Rationale**

- Reproducible results
- Stable tests
- Easier debugging

---

## 6. Gradient Descent as First-Class Citizen

**Decision**

- Optimizers are independent objects

**Rationale**

- Allows:
  - SGD
  - Mini-batch GD
  - Future optimizers (Momentum, Adam)

---

## 7. Numerical Stability as a Core Concern

**Handled Cases**

- log(0)
- exp overflow
- softmax instability

**Rationale**

- Real-world ML fails silently without safeguards
- Stability is tested explicitly

---

## 8. Testing Philosophy

**Test Types**

- Unit tests → correctness
- Gradient checks → mathematical validity
- Integration tests → pipeline safety
- Performance tests → convergence guarantees

---

## Summary

This design prioritizes:

- correctness over convenience
- transparency over abstraction
- learning value over speed

It intentionally mirrors how production ML systems behave internally.
