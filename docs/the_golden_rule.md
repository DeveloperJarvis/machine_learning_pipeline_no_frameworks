## The Golden Rule

## which test folder structure files should be _.md and _.py

> **Tests that execute logic must be `.py`**
> **Tests that describe guarantees, math, or contracts should be `.md`**

In other words:

- **Executable truth → `.py`**
- **Human-readable truth → `.md`**

---

## What `.md` tests are actually for

Markdown “tests” are **not tests** in the CI sense. They are:

- Mathematical contracts
- Expected behaviors
- Proofs / derivations
- Edge-case explanations
- Assumptions the code must satisfy

They exist so:

- A human can reason about correctness
- A reviewer can audit the system
- A future you understands _why_ something exists

---

## What `.py` tests are for

Python tests are:

- Executable
- Deterministic
- CI-enforced
- Regression-catching

If it can fail silently without CI catching it → **it must be `.py`**

---

## Your List — Correct Classification

### ✅ **These SHOULD be `.md`**

These describe **contracts, math, or conceptual guarantees**:

```
tests/test_contracts.md
```

```
tests/fixtures/linear_seperate_data.md
tests/fixtures/non_linear_data.md
tests/fixtures/toy_datasets.md
```

```
tests/regression/test_known_closed_from_solution.md
```

These answer:

- “What should be true?”
- “Why is this correct?”
- “What assumptions exist?”

Perfect use of Markdown.

---

### ❌ **These MUST be `.py`**

Everything below **executes logic or verifies numbers** — Markdown is wrong here.

#### Classification & Decision Boundaries

```
tests/classification/test_decision_boundary.md  → .py
```

#### Gradient checks (ABSOLUTELY `.py`)

```
tests/gradient_checks/test_logistic_gradients.md  → .py
tests/gradient_checks/test_regression_gradients.md → .py
tests/gradient_checks/test_softmax_gradients.md → .py
```

If gradients are not executable tests, your math can rot silently.

---

#### Integration tests

```
tests/integration/test_classification_pipeline.md → .py
tests/integration/test_end_to_end_training.md → .py
tests/integration/test_regression_pipeline.md → .py
```

CI must fail if these break.

---

#### Numerical stability (CRITICAL `.py`)

```
tests/numerical_stability/test_log_zero.md → .py
tests/numerical_stability/test_overflow.md → .py
tests/numerical_stability/test_underflow.md → .py
```

These are _runtime failures_, not documentation.

---

#### Performance & convergence

```
tests/performance/test_convergence.md → .py
tests/performance/test_iteration_bounds.md → .py
```

---

#### Unit tests (ALL `.py`)

```
tests/unit/data/test_dataset_integrity.md → .py
```

```
tests/unit/features/test_bias_term.md → .py
tests/unit/features/test_feature_shapes.md → .py
tests/unit/features/test_polynomial_features.md → .py
```

```
tests/unit/losses/test_binary_cross_entropy.md → .py
tests/unit/losses/test_categorical_cross_entropy.md → .py
tests/unit/losses/test_mse.md → .py
```

```
tests/unit/math/test_linear_algebra_ops.md → .py
tests/unit/math/test_sigmoid.md → .py
tests/unit/math/test_softmax_stability.md → .py
```

```
tests/unit/models/classification/test_logistics_forward.md → .py
tests/unit/models/classification/test_softmax_forward.md → .py
```

```
tests/unit/models/regression/test_linear_regression_forward.md → .py
tests/unit/models/regression/test_polynomial_regression_forward.md → .py
```

```
tests/unit/optimizers/test_grandient_decent_update.md → .py
tests/unit/optimizers/test_learning_rate_effect.md → .py
tests/unit/optimizers/test_sgd_behaviour.md → .py
```

```
tests/unit/preprocessing/test_missing_values.md → .py
tests/unit/preprocessing/test_normailzation.md → .py
tests/unit/preprocessing/test_scaling.md → .py
```

---

## The **Correct Hybrid Pattern** (Best Practice)

For important math-heavy areas, do **both**:

```
test_logistic_gradients.md   ← derivation, equations, explanation
test_logistic_gradients.py   ← numerical gradient check
```

Same name, same folder.

This is **research-grade engineering**.

---

## Final Recommendation (Authoritative)

- **~90% of your list should be `.py`**
- **Only contracts, dataset descriptions, and proofs should be `.md`**
- Never rely on Markdown to “test” numerical correctness
