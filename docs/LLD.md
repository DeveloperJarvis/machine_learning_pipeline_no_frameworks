# Low-Level Design: Machine Learning Pipeline (From Scratch)

## Design goals

- No ML frameworks (no sklearn, torch, tensorflow)
- Explicit math-driven flow
- Supports **Regression** and **Classification**
- Modular, testable, extensible
- Deterministic and debuggable

---

## 1. High-Level Architecture

```
┌────────────┐
│ DataSource │
└─────┬──────┘
      ↓
┌────────────┐
│ Preprocess │
└─────┬──────┘
      ↓
┌────────────┐
│ FeatureEng │
└─────┬──────┘
      ↓
┌────────────┐
│ Model      │◄──────┐
└─────┬──────┘       │
      ↓              │
┌────────────┐       │
│ LossFn     │       │
└─────┬──────┘       │
      ↓              │
┌────────────┐       │
│ Optimizer  │───────┘
└─────┬──────┘
      ↓
┌────────────┐
│ Evaluator  │
└────────────┘
```

---

## 2. Core Data Structures

### 2.1 Dataset

**Responsibility**

- Hold feature matrix `X`
- Hold target vector `y`
- Handle train/test splits

**Data shape**

- Regression:
  - `X ∈ ℝ^{n × d}`
  - `y ∈ ℝ^{n}`

- Classification:
  - `y ∈ {0,1}` (binary)
  - or `y ∈ {0,…,k−1}` (multi-class)

---

## 3. Preprocessing Layer

### 3.1 Normalization / Scaling

**Why**

- Gradient descent convergence
- Numerical stability

**Techniques**

- Min-Max Scaling
- Standardization
  [
  x' = \frac{x - \mu}{\sigma}
  ]

### 3.2 Missing Values

- Mean / median imputation
- Drop rows (configurable)

---

## 4. Feature Engineering Layer

### Responsibilities

- Feature transformation
- Polynomial expansion
- Bias term injection

### Examples

- Add bias column: `x₀ = 1`
- Polynomial features:
  [
  x → [x, x^2, x^3]
  ]

**Design note**

> Feature engineering must be deterministic and reversible.

---

## 5. Model Layer (Core ML Logic)

### Abstract Model Interface

**Responsibilities**

- Store parameters
- Compute predictions
- Expose gradients

---

## 6. Regression Models

### 6.1 Linear Regression

#### Hypothesis

[
\hat{y} = Xw
]

#### Parameters

- Weight vector `w ∈ ℝ^d`

---

### 6.2 Logistic Regression (Classification)

#### Hypothesis

[
\hat{y} = \sigma(Xw)
]

Where:
[
\sigma(z) = \frac{1}{1 + e^{-z}}
]

---

### 6.3 Softmax Classifier (Multi-Class)

[
P(y=j|x) = \frac{e^{z_j}}{\sum_k e^{z_k}}
]

---

## 7. Loss Functions

### 7.1 Mean Squared Error (Regression)

[
L = \frac{1}{n}\sum (y - \hat{y})^2
]

### 7.2 Binary Cross-Entropy

[
L = -\frac{1}{n} \sum [y \log(\hat{y}) + (1-y)\log(1-\hat{y})]
]

### 7.3 Categorical Cross-Entropy

[
L = -\sum y_i \log(\hat{y}_i)
]

---

## 8. Gradient Computation

### Responsibility

- Compute ∂Loss / ∂Parameters

### Examples

#### Linear Regression

[
\nabla_w = \frac{2}{n} X^T(Xw - y)
]

#### Logistic Regression

[
\nabla_w = \frac{1}{n} X^T(\hat{y} - y)
]

---

## 9. Optimization Layer

### 9.1 Gradient Descent

[
w := w - \alpha \nabla_w
]

### Variants

- Batch Gradient Descent
- Stochastic Gradient Descent (SGD)
- Mini-Batch GD

### Optimizer State

- Learning rate
- Iteration count
- Convergence threshold

---

## 10. Training Loop (Algorithmic View)

```
initialize parameters
repeat until convergence:
    predictions = model.forward(X)
    loss = loss_fn(predictions, y)
    gradients = model.backward(X, y)
    optimizer.update(parameters, gradients)
```

---

## 11. Evaluation Layer

### Regression Metrics

- Mean Squared Error
- Mean Absolute Error
- R² Score

### Classification Metrics

- Accuracy
- Precision / Recall
- F1 Score
- Confusion Matrix

---

## 12. Inference Pipeline

```
raw input
 → preprocessing
 → feature transform
 → model forward pass
 → output probabilities / values
```

---

## 13. Error Handling & Stability

### Numerical Stability

- Log-sum-exp trick (softmax)
- Epsilon in log() to avoid NaNs

### Validation

- Shape checks
- Gradient explosion detection

---

## 14. Extensibility Hooks

- Plug new loss functions
- Swap optimizers
- Add regularization:
  - L1: `λ|w|`
  - L2: `λ||w||²`

---

## 15. Testing Strategy

### Unit Tests

- Loss correctness (closed-form)
- Gradient checking (finite differences)

### Integration Tests

- Small synthetic datasets
- Known analytical solutions

---

## Summary (Interview-Ready)

**This design cleanly separates:**

- Data handling
- Mathematical modeling
- Optimization
- Evaluation

**It mirrors real ML frameworks internally**, but:

- Every gradient
- Every update
- Every assumption
  is explicit, inspectable, and mathematically grounded.
