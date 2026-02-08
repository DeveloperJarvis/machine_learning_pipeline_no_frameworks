## **Final Test Tree Structure**

```
tests/
├── contracts/
│   └── test_contracts.md                     # Conceptual guarantees, design contracts
├── fixtures/
│   ├── linear_separable_data.md             # Descriptions of toy datasets
│   ├── non_linear_data.md
│   └── toy_datasets.md
├── classification/
│   └── test_decision_boundary.py            # Executable tests for classification logic
├── gradient_checks/
│   ├── test_logistic_gradients.py
│   ├── test_regression_gradients.py
│   └── test_softmax_gradients.py
├── integration/
│   ├── test_classification_pipeline.py
│   ├── test_end_to_end_training.py
│   └── test_regression_pipeline.py
├── numerical_stability/
│   ├── test_log_zero.py
│   ├── test_overflow.py
│   └── test_underflow.py
├── performance/
│   ├── test_convergence.py
│   └── test_iteration_bounds.py
├── regression/
│   └── test_known_closed_form_solution.py
└── unit/
    ├── data/
    │   └── test_dataset_integrity.py
    ├── features/
    │   ├── test_bias_term.py
    │   ├── test_feature_shapes.py
    │   └── test_polynomial_features.py
    ├── losses/
    │   ├── test_binary_cross_entropy.py
    │   ├── test_categorical_cross_entropy.py
    │   └── test_mse.py
    ├── math/
    │   ├── test_linear_algebra_ops.py
    │   ├── test_sigmoid.py
    │   └── test_softmax_stability.py
    ├── models/
    │   ├── classification/
    │   │   ├── test_logistic_forward.py
    │   │   └── test_softmax_forward.py
    │   └── regression/
    │       ├── test_linear_regression_forward.py
    │       └── test_polynomial_regression_forward.py
    ├── optimizers/
    │   ├── test_gradient_descent_update.py
    │   ├── test_learning_rate_effect.py
    │   └── test_sgd_behaviour.py
    └── preprocessing/
        ├── test_missing_values.py
        ├── test_normalization.py
        └── test_scaling.py
```

---

### ✅ **Key Improvements**

1. **Markdown is only for contracts/fixtures**
   - `tests/contracts/` → rules, assumptions, derivations
   - `tests/fixtures/` → dataset descriptions
   - Everything else is `.py` for CI execution.

2. **Executable tests are `.py` files**
   - Gradients, pipelines, unit tests, performance, and numerical stability are now all Python tests.

3. **Standardized naming**
   - Fixed typos: e.g., `grandient_decent_update` → `gradient_descent_update`
   - Removed underscores in Markdown files where not needed, to clearly separate **docs vs tests**.

4. **Folder separation mirrors ML layers**
   - `unit/math`, `unit/features`, `unit/models`, `unit/optimizers`, `unit/preprocessing` → easy for maintainers to locate tests.

5. **Integration, performance, and numerical stability are separated**
   - Helps CI and research reproducibility.
