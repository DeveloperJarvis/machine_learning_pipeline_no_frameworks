# Mathematical Derivations

This document contains the mathematical foundations used in the implementation.

---

## 1. Linear Regression

### Hypothesis

\[
\hat{y} = Xw
\]

### Loss (MSE)

\[
L = \frac{1}{n} \sum (y - \hat{y})^2
\]

### Gradient

\[
\nabla_w = \frac{2}{n} X^T(Xw - y)
\]

---

## 2. Logistic Regression

### Hypothesis

\[
\hat{y} = \sigma(Xw)
\]

Where:
\[
\sigma(z) = \frac{1}{1 + e^{-z}}
\]

### Loss (Binary Cross Entropy)

\[
L = -\frac{1}{n} \sum [y \log(\hat{y}) + (1-y)\log(1-\hat{y})]
\]

### Gradient

\[
\nabla_w = \frac{1}{n} X^T(\hat{y} - y)
\]

---

## 3. Softmax Classifier

### Softmax Function

\[
\text{softmax}(z_i) = \frac{e^{z_i}}{\sum_j e^{z_j}}
\]

### Numerical Stability (Log-Sum-Exp)

\[
\text{softmax}(z) = \frac{e^{z - \max(z)}}{\sum e^{z - \max(z)}}
\]

---

## 4. Categorical Cross Entropy

\[
L = -\sum y_i \log(\hat{y}\_i)
\]

---

## 5. Gradient Descent

### Update Rule

\[
w := w - \alpha \nabla_w
\]

Where:

- \(\alpha\) = learning rate

---

## 6. Polynomial Features

For input \(x\) and degree \(d\):

\[
\phi(x) = [x, x^2, \dots, x^d]
\]

---

## 7. Numerical Safeguards

- Epsilon added to logs:
  \[
  \log(x + \epsilon)
  \]

- Prevent division by zero
- Prevent overflow in exp

---

## Summary

All implementations in this repository directly follow these derivations.
No approximations or hidden optimizations are used.
