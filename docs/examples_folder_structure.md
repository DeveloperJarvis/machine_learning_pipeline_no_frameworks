# 📁 `examples/` Folder Structure (`.py` only)

```
examples/
│
├── README.md
│
├── regression/
│   ├── __init__.py
│   ├── simple_linear_regression.py
│   ├── polynomial_regression.py
│   ├── multivariate_regression.py
│   └── regularized_regression.py
│
├── classification/
│   ├── __init__.py
│   ├── binary_logistic_regression.py
│   ├── multiclass_softmax.py
│   ├── decision_boundary_demo.py
│   └── class_imbalance_example.py
│
├── optimization/
│   ├── __init__.py
│   ├── gradient_descent_demo.py
│   ├── sgd_vs_batch_gd.py
│   ├── learning_rate_effect.py
│   └── convergence_behavior.py
│
├── preprocessing/
│   ├── __init__.py
│   ├── scaling_effect.py
│   ├── feature_normalization.py
│   └── missing_value_handling.py
│
├── evaluation/
│   ├── __init__.py
│   ├── regression_metrics_demo.py
│   ├── classification_metrics_demo.py
│   └── confusion_matrix_demo.py
│
├── numerical_stability/
│   ├── __init__.py
│   ├── softmax_overflow_demo.py
│   ├── log_zero_demo.py
│   └── epsilon_effect.py
│
├── end_to_end/
│   ├── __init__.py
│   ├── regression_pipeline.py
│   └── classification_pipeline.py
│
└── utils/
    ├── __init__.py
    ├── data_loader_example.py
    └── config_usage_example.py
```

---

## 🧠 Design Principles

### 1⃣ Examples ≠ library code

- No core logic implemented here
- Only _composition_ of existing modules
- Safe to delete without breaking the library

---

### 2⃣ One concept per file

Each example demonstrates **exactly one idea**:

- One model
- One optimizer
- One pitfall
- One metric

---

### 3⃣ Runnable, isolated scripts

Every `.py` file:

- Can be run directly
- Produces console output
- Has minimal dependencies

---

## 📌 What Each Section Demonstrates

### `regression/`

- Linear vs polynomial regression
- Effect of dimensionality
- Overfitting intuition

### `classification/`

- Probability outputs
- Class boundaries
- Multi-class behavior

### `optimization/`

- Why learning rate matters
- Convergence vs divergence
- Batch vs stochastic updates

### `preprocessing/`

- Feature scaling impact
- Data cleanliness importance

### `numerical_stability/`

- Softmax overflow
- log(0) errors
- Why epsilon exists

### `end_to_end/`

- Realistic pipeline usage
- Mirrors how users consume the library

---

## 📘 `examples/README.md` Should Explain

- How to run examples
- Expected outputs
- What each folder demonstrates
- Required datasets

---

## 🎯 Interview Signal

You can confidently say:

> “Examples are isolated scripts that demonstrate concepts, not implementation details, so users learn _how_ to use the system without touching internals.”

That’s a _very_ strong design signal.
