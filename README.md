# 📦 Machine Learning Pipeline (No Frameworks)

**Machine Learning Pipeline (No Frameworks)** is a low-level, framework-free implementation of core machine-learning pipelines written in **pure Python**, with a strong focus on **mathematical correctness, optimization theory, and algorithmic clarity**.

This project is designed for learning, research, and systems-level understanding—not for production shortcuts.

---

## ✨ Key Features

- 🚫 **No ML frameworks**
  - No NumPy ML abstractions
  - No scikit-learn / PyTorch / TensorFlow

- 🧠 **Math-first design**
  - Explicit loss functions
  - Hand-derived gradients
  - Deterministic optimization loops

- 📐 **Supports**
  - Regression (Linear, Polynomial)
  - Classification (Logistic, Softmax)

- ⚙ **Modular architecture**
  - Data → Features → Model → Loss → Optimizer

- 🧪 **Testable & debuggable**
  - Gradient checking
  - Small synthetic datasets

- 📚 **Educational by design**
  - Clear separation of concerns
  - No hidden magic

---

## 🏗 Project Structure

```
[project-root]/
│
├── data/              # Datasets (raw & processed)
├── preprocessing/     # Scaling, normalization, cleaning
├── features/          # Feature engineering logic
├── models/            # Regression & classification models
├── losses/            # Loss functions (MSE, Cross-Entropy)
├── optimizers/        # Gradient Descent, SGD, etc.
├── evaluation/        # Metrics & validation
├── utils/             # Math helpers & sanity checks
├── tests/             # Unit & integration tests
└── main.py            # Entry point
```

---

## 🧮 Mathematical Foundations

### Regression

- Linear Regression
- Mean Squared Error (MSE)
- Closed-form gradients

[
\hat{y} = Xw
\quad\quad
\nabla_w = \frac{2}{n} X^T(Xw - y)
]

---

### Classification

- Logistic Regression
- Softmax Classifier
- Cross-Entropy Loss

[
\sigma(z) = \frac{1}{1 + e^{-z}}
]

---

## 🔁 Training Pipeline

```
Initialize parameters
↓
Forward pass
↓
Loss computation
↓
Gradient computation
↓
Parameter update
↓
Convergence check
```

All steps are **explicit**, **inspectable**, and **unit-testable**.

---

## 📊 Evaluation Metrics

### Regression

- Mean Squared Error (MSE)
- Mean Absolute Error (MAE)
- R² Score

### Classification

- Accuracy
- Precision / Recall
- F1 Score
- Confusion Matrix

---

## 🧪 Testing Philosophy

- ✔ Unit tests for:
  - Loss correctness
  - Gradient correctness (finite differences)

- ✔ Integration tests:
  - End-to-end training on toy datasets

- ✔ Numerical stability checks

---

## 🎯 Intended Audience

- Students learning ML **from first principles**
- Engineers preparing for **ML / systems interviews**
- Researchers who want **full control over math**
- Anyone curious how ML frameworks work internally

---

## ⚠ Non-Goals

- High-performance GPU training
- Production-ready scaling
- Black-box abstractions

This project values **clarity over convenience**.

---

## 📜 License

This project is licensed under the **GNU General Public License v3.0 or later (GPL-3.0-or-later)**.

You are free to:

- Use
- Study
- Modify
- Redistribute

As long as derivative works remain open under the same license.

See the `LICENSE` file for details.

---

## 👤 Author

**Developer Jarvis** (Pen Name)
🔗 GitHub: [https://github.com/DeveloperJarvis](https://github.com/DeveloperJarvis)

---

## 🚀 Future Extensions

- Regularization (L1 / L2)
- Momentum-based optimizers
- Neural networks (from scratch)
- Automatic differentiation
- Visualization utilities

- Remove broadcasting hack and fix the test instead (cleaner design)
- Add L2 regulation
- Add mini batch training
- Add R\*\*2 metric
- Convert this into a pip-installable package
