# 🧪 `tests/` Folder – Low-Level Design

## 📁 Recommended Structure

```
tests/
│
├── unit/
│   ├── data/
│   │   └── test_dataset_integrity.md
│   │
│   ├── preprocessing/
│   │   ├── test_scaling.md
│   │   ├── test_normalization.md
│   │   └── test_missing_values.md
│   │
│   ├── features/
│   │   ├── test_bias_term.md
│   │   ├── test_polynomial_features.md
│   │   └── test_feature_shapes.md
│   │
│   ├── models/
│   │   ├── regression/
│   │   │   ├── test_linear_regression_forward.md
│   │   │   └── test_polynomial_regression_forward.md
│   │   └── classification/
│   │       ├── test_logistic_forward.md
│   │       └── test_softmax_forward.md
│   │
│   ├── losses/
│   │   ├── test_mse.md
│   │   ├── test_binary_cross_entropy.md
│   │   └── test_categorical_cross_entropy.md
│   │
│   ├── optimizers/
│   │   ├── test_gradient_descent_update.md
│   │   ├── test_sgd_behavior.md
│   │   └── test_learning_rate_effect.md
│   │
│   └── math/
│       ├── test_linear_algebra_ops.md
│       ├── test_sigmoid.md
│       └── test_softmax_stability.md
│
├── gradient_checks/
│   ├── test_regression_gradients.md
│   ├── test_logistic_gradients.md
│   └── test_softmax_gradients.md
│
├── integration/
│   ├── test_regression_pipeline.md
│   ├── test_classification_pipeline.md
│   └── test_end_to_end_training.md
│
├── numerical_stability/
│   ├── test_overflow.md
│   ├── test_underflow.md
│   └── test_log_zero.md
│
├── performance/
│   ├── test_convergence.md
│   └── test_iteration_bounds.md
│
├── fixtures/
│   ├── toy_datasets.md
│   ├── linear_separable_data.md
│   └── non_linear_data.md
│
├── regression/
│   └── test_known_closed_form_solution.md
│
├── classification/
│   └── test_decision_boundary.md
│
├── test_contracts.md
└── README.md
```

---

## 🧠 Test Layer Responsibilities

### 1⃣ Unit Tests

**Purpose**

- Validate correctness of individual components
- No training loops
- No randomness

**Examples**

- MSE returns zero when predictions == targets
- Sigmoid output ∈ (0,1)
- Feature expansion preserves row count

---

### 2⃣ Gradient Checks (Critical)

**Purpose**

- Verify analytical gradients vs numerical gradients

**Method**
[
\frac{\partial L}{\partial w_i} \approx
\frac{L(w_i + \epsilon) - L(w_i - \epsilon)}{2\epsilon}
]

**Why this matters**

> This is the strongest proof your ML math is correct.

---

### 3⃣ Integration Tests

**Purpose**

- Validate the full pipeline
- Catch interface mismatches

**Examples**

- Linear regression converges on linear data
- Logistic regression separates classes
- Training loss decreases monotonically

---

### 4⃣ Numerical Stability Tests

**Purpose**

- Ensure robustness against floating-point issues

**Cases**

- Large logits in softmax
- log(0) protection
- Overflow in exp()

---

### 5⃣ Performance & Convergence Tests

**Purpose**

- Ensure optimizer behaves correctly

**Assertions**

- Loss decreases after N steps
- Convergence within bounded iterations
- Learning rate sensitivity

---

### 6⃣ Fixtures (Synthetic Data)

**Purpose**

- Deterministic datasets
- Known expected outcomes

**Examples**

- Perfect linear data
- Linearly separable classes
- XOR-style non-linear sets

---

## 📌 Test Contracts (`test_contracts.md`)

Defines **non-negotiable invariants**, such as:

- Loss ≥ 0
- Gradients shape == parameters shape
- Prediction shape == target shape
- Training never mutates input data

---

## 📘 `tests/README.md` (What it explains)

- How tests are categorized
- Why gradient checking exists
- How to add new model tests
- Expected runtime and precision tolerances

---

## 💡 Interview Gold Points

You can confidently say:

> “I verify every gradient numerically, test numerical stability explicitly, and validate convergence behavior on synthetic datasets with known solutions.”

That’s **senior-level ML thinking**.
