# 📁 `data/` Folder Structure (LLD)

```
data/
│
├── raw/
│   ├── README.md
│   ├── external/
│   │   └── source_metadata.md
│   │
│   ├── regression/
│   │   ├── dataset_01.csv
│   │   └── dataset_02.csv
│   │
│   └── classification/
│       ├── binary/
│       │   └── dataset_01.csv
│       └── multiclass/
│           └── dataset_01.csv
│
├── interim/
│   ├── README.md
│   └── cleaned/
│       ├── regression/
│       └── classification/
│
├── processed/
│   ├── README.md
│   ├── features/
│   │   ├── regression/
│   │   └── classification/
│   │
│   └── labels/
│       ├── regression/
│       └── classification/
│
├── splits/
│   ├── README.md
│   ├── train/
│   ├── validation/
│   └── test/
│
├── fixtures/
│   ├── README.md
│   ├── toy_linear.csv
│   ├── toy_logistic.csv
│   └── toy_multiclass.csv
│
├── metadata/
│   ├── dataset_cards/
│   │   └── dataset_01.md
│   ├── schemas/
│   │   └── dataset_schema.json
│   └── statistics/
│       └── dataset_stats.md
│
└── versioning/
    ├── checksums.md
    └── changelog.md
```

---

## 🧠 Design Intent by Layer

### 1⃣ `raw/`

**Immutable source data**

- Never modified
- Stored exactly as received
- Serves as the _ground truth_

**Why it matters**

> Enables reproducibility and auditability

---

### 2⃣ `interim/`

**Cleaned but not transformed**

- Missing values handled
- Outliers addressed
- Types normalized

No feature engineering yet.

---

### 3⃣ `processed/`

**Model-ready data**

- Normalized / scaled
- Encoded
- Feature matrices and label vectors separated

This is what the training loop consumes.

---

### 4⃣ `splits/`

**Deterministic dataset splits**

- Train / validation / test stored explicitly
- No random splitting during training

**Why**

> Ensures experiment repeatability.

---

### 5⃣ `fixtures/`

**Synthetic deterministic datasets**

Used exclusively for:

- Unit tests
- Gradient checks
- Numerical stability tests

---

### 6⃣ `metadata/`

**Everything needed to understand the data**

Includes:

- Feature definitions
- Units
- Label semantics
- Dataset assumptions

This replaces “tribal knowledge”.

---

### 7⃣ `versioning/`

**Lightweight data governance**

- Dataset checksums
- Change logs
- Backward compatibility tracking

---

## 🔁 Typical Data Flow

```
raw
 → interim (cleaning)
 → processed (features)
 → splits (train/val/test)
 → training / evaluation
```

---

## 📌 Best Practices Embedded

- Raw data is read-only
- Processing stages are irreversible
- Synthetic ≠ real data
- Metadata is first-class
- Reproducibility over convenience

---

## ⚖ Minimal vs Full Version

### Minimal (learning / interviews)

```
data/
├── raw/
├── processed/
├── splits/
└── fixtures/
```

### Full (research-grade)

Use the full structure above.

---

## 🎯 Interview One-Liner

> “I treat data as a versioned artifact, separate immutable raw data from processed features, and make splits deterministic to ensure reproducibility.”

That line alone scores points.
