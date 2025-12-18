# Parameter Explanations - Code & Cuisine Tutorial

This document explains the "black box" parameters used throughout the tutorial series. Understanding these parameters will help you make informed decisions when building your own models.

---

## Episode 5: Statistical Secrets

### Correlation Analysis

#### `method='pearson'` (default)
```python
df.corr(method='pearson')
```
- **What it is**: Pearson correlation coefficient
- **Measures**: Linear relationship between variables
- **Range**: -1 to +1
- **When to use**: When both variables are continuous and you expect a linear relationship
- **Alternatives**:
  - `method='spearman'`: For monotonic (not necessarily linear) relationships or ordinal data
  - `method='kendall'`: For small datasets or data with many tied ranks

### Hypothesis Testing

#### `equal_var=True` (in t-test)
```python
from scipy.stats import ttest_ind
t_stat, p_value = ttest_ind(group1, group2, equal_var=True)
```
- **What it is**: Assumes both groups have equal variance
- **When True**: Use standard Student's t-test
- **When False**: Use Welch's t-test (doesn't assume equal variance)
- **How to decide**: Run Levene's test first to check if variances are equal
- **Default**: True (but check your data!)

#### `alternative='two-sided'` (in t-test)
```python
t_stat, p_value = ttest_ind(group1, group2, alternative='two-sided')
```
- **What it is**: Type of hypothesis test
- **Options**:
  - `'two-sided'`: Tests if groups are different (default)
  - `'greater'`: Tests if group1 > group2
  - `'less'`: Tests if group1 < group2
- **When to use each**:
  - Two-sided: "Is there a difference?" (most common)
  - Greater/Less: "Is one specifically higher?" (use when you have a directional hypothesis)

---

## Episode 6: Machine Learning Magic

### Train/Test Split

#### `test_size=0.2`
```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
```
- **What it is**: Proportion of data reserved for testing
- **Common values**:
  - 0.2 (80/20 split) - Most common, good balance
  - 0.3 (70/30 split) - When you have lots of data
  - 0.1 (90/10 split) - When you have limited data
- **Why it matters**: Larger test sets → better performance estimates, but less training data
- **Recommendation**: Start with 0.2, adjust based on total data size

#### `random_state=42`
```python
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=42)
```
- **What it is**: Seed for random number generator
- **Why use it**: Ensures reproducible results (same split every time)
- **Value**: Any integer works (42 is a tradition, but 123, 0, 2025 all work)
- **When to omit**: If you want different splits each run (rare)
- **Best practice**: Always set it for debugging and sharing code

#### `stratify=y`
```python
X_train, X_test, y_train, y_test = train_test_split(X, y, stratify=y)
```
- **What it is**: Preserves class distribution in train and test sets
- **Example**: If your data is 70% "yes" and 30% "no", both train and test will be 70/30
- **When to use**: Almost always for classification problems!
- **When to skip**: Regression problems (predicting continuous values)
- **Why it matters**: Prevents imbalanced test sets that give misleading results

### StandardScaler

#### Why fit on train, transform on both?
```python
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)  # Fit + transform
X_test_scaled = scaler.transform(X_test)        # Transform only
```
- **Why not fit on test data**: Would cause data leakage (test data influences scaling)
- **The right way**: Learn scaling parameters from training data only
- **What happens**:
  1. `fit()`: Calculate mean and std from training data
  2. `transform()`: Apply those same parameters to both train and test
- **Real-world analogy**: Learn the "recipe" from training kitchen, apply same recipe to test kitchen

### OneHotEncoder

#### `handle_unknown='ignore'`
```python
encoder = OneHotEncoder(handle_unknown='ignore')
```
- **What it is**: How to handle categories in test data that weren't in training data
- **Options**:
  - `'ignore'`: Create all zeros for unknown category (safe, recommended)
  - `'error'`: Raise error if unknown category found (default, strict)
- **Example**: Trained on ['Cast', 'Crew'], test has 'Director' → 'ignore' creates [0, 0]
- **When to use each**:
  - `'ignore'`: Production systems (unknown data expected)
  - `'error'`: Development (catch data issues early)

### Logistic Regression

#### `random_state=42`
```python
model = LogisticRegression(random_state=42)
```
- **What it is**: Seed for reproducibility (same as train_test_split)
- **Why needed**: Some solvers use randomization during optimization
- **Best practice**: Always set for reproducible experiments

#### `max_iter=100` (default)
```python
model = LogisticRegression(max_iter=100)
```
- **What it is**: Maximum iterations for optimization algorithm
- **When to increase**: If you see "ConvergenceWarning"
- **Typical values**: 100 (default), 1000, 10000
- **Trade-off**: Higher = more accurate but slower

#### `solver='lbfgs'` (default)
```python
model = LogisticRegression(solver='lbfgs')
```
- **What it is**: Optimization algorithm
- **Options**:
  - `'lbfgs'`: Good for small datasets, default, recommended
  - `'liblinear'`: Good for small datasets with L1 penalty
  - `'saga'`: Good for large datasets
- **When to change**: Usually don't need to, but try 'saga' if very large dataset

### K-Means Clustering

#### `n_clusters=3`
```python
kmeans = KMeans(n_clusters=3)
```
- **What it is**: Number of groups to create
- **How to choose**:
  1. Business knowledge (e.g., "I think there are 3 customer types")
  2. Elbow method (plot SSE vs k, look for "elbow")
  3. Silhouette score (higher is better)
- **Try multiple values**: Start with 2-5, see which makes business sense

#### `random_state=42`
```python
kmeans = KMeans(n_clusters=3, random_state=42)
```
- **What it is**: Seed for reproducibility
- **Why needed**: K-means starts with random cluster centers
- **Impact**: Without it, you get different clusters each run

#### `n_init=10` (default in older sklearn)
```python
kmeans = KMeans(n_clusters=3, n_init=10)
```
- **What it is**: Number of times algorithm runs with different initial centers
- **Why**: Chooses best result (K-means can get stuck in local optima)
- **Note**: sklearn >=1.4 uses 'auto' by default (smarter initialization)
- **Typical values**: 10 (default), 20 for critical applications
- **Trade-off**: Higher = better results but slower

---

## Episode 7: Advanced Analytics & Forecasting

### Time Series Decomposition

#### `model='additive'`
```python
from statsmodels.tsa.seasonal import seasonal_decompose
result = seasonal_decompose(sales_data, model='additive', period=7)
```
- **What it is**: How trend, seasonality, and residuals combine
- **Options**:
  - `'additive'`: Components sum up (Y = Trend + Seasonal + Residual)
  - `'multiplicative'`: Components multiply (Y = Trend × Seasonal × Residual)
- **When to use each**:
  - **Additive**: Seasonal variations are roughly constant over time
    - Example: "Sales increase by 100 units every weekend"
  - **Multiplicative**: Seasonal variations change with trend level
    - Example: "Sales increase by 20% every weekend"
- **How to decide**: Plot your data. If seasonal swings grow larger as trend increases, use multiplicative

#### `period=7`
```python
result = seasonal_decompose(sales_data, model='additive', period=7)
```
- **What it is**: Length of seasonal cycle
- **Common values**:
  - 7: Weekly seasonality (daily data)
  - 12: Monthly seasonality (monthly data)
  - 24: Daily seasonality (hourly data)
  - 4: Quarterly seasonality (quarterly data)
- **How to choose**: Domain knowledge + visual inspection of your data
- **Example**: Food truck with weekend rush → period=7

### Holt-Winters Exponential Smoothing

#### `seasonal='add'`
```python
from statsmodels.tsa.holtwinters import ExponentialSmoothing
model = ExponentialSmoothing(sales_data, seasonal='add', seasonal_periods=7)
```
- **What it is**: Same concept as decomposition model parameter
- **Options**:
  - `'add'` (additive): For constant seasonal variations
  - `'mul'` (multiplicative): For proportional seasonal variations
  - `None`: No seasonality
- **Match with decomposition**: Should usually match your decomposition model choice

#### `seasonal_periods=7`
```python
model = ExponentialSmoothing(sales_data, seasonal_periods=7)
```
- **What it is**: Same as `period` in decomposition
- **Must match**: Should be same value you used in decomposition
- **Impact**: Algorithm looks back this many periods to learn seasonal pattern

#### `trend='add'`
```python
model = ExponentialSmoothing(sales_data, trend='add')
```
- **What it is**: Type of trend component
- **Options**:
  - `'add'`: Linear trend
  - `'mul'`: Exponential trend
  - `None`: No trend
- **When to use**:
  - Additive: Trend increases/decreases by constant amount
  - Multiplicative: Trend increases/decreases by constant percentage
  - None: Flat data, no trend

### Isolation Forest (Anomaly Detection)

#### `contamination=0.05`
```python
from sklearn.ensemble import IsolationForest
iso_forest = IsolationForest(contamination=0.05, random_state=42)
```
- **What it is**: Expected proportion of outliers in your data
- **Range**: 0.0 to 0.5 (0% to 50%)
- **Common values**:
  - 0.01 (1%): Very clean data, rare anomalies
  - 0.05 (5%): Typical default, moderate outliers
  - 0.10 (10%): Noisy data, more outliers expected
- **How to choose**:
  1. Domain knowledge: "I expect about 5% of days to be unusual"
  2. Trial and error: Start with 0.05, adjust based on results
  3. Too high: Normal points flagged as anomalies
  4. Too low: Miss actual anomalies
- **Impact**: Directly determines how many points are labeled as anomalies

#### `random_state=42`
```python
iso_forest = IsolationForest(random_state=42)
```
- **What it is**: Reproducibility seed (same as other algorithms)
- **Why needed**: Algorithm uses random trees
- **Best practice**: Always set for consistent results

---

## General Best Practices

### When to Set random_state
**Always** set it for:
- Development and debugging
- Sharing code with others
- Writing tutorials
- Comparing models

**Maybe skip** it for:
- Final production model (retrain with different seeds, average results)
- Stress testing (want to see variation)

### Common Values Guide

| Parameter | Common Values | Impact |
|-----------|---------------|--------|
| test_size | 0.2, 0.3, 0.1 | Larger = better test metrics, less training data |
| random_state | 42, 0, 123, 2025 | No impact, just for reproducibility |
| n_clusters | 2-10 | More = more granular groups, risk of overfitting |
| contamination | 0.01-0.1 | Higher = more strict outlier detection |
| period/seasonal_periods | 7, 12, 24, 4 | Must match your data frequency |
| n_init | 10, 20, 50 | Higher = better but slower |

### The "Why 42?" Question
The number 42 as a random_state is a tradition from "The Hitchhiker's Guide to the Galaxy" (answer to life, universe, everything). It has no mathematical significance - use any integer!

---

## Quick Decision Trees

### Choosing Correlation Method
```
Is relationship linear?
├─ Yes → method='pearson'
└─ No/Unsure → method='spearman'
```

### Choosing Decomposition Model
```
Plot your time series. Do seasonal swings get bigger as trend increases?
├─ Yes → model='multiplicative'
└─ No → model='additive'
```

### Choosing Test Size
```
How much total data?
├─ < 100 samples → test_size=0.2 or 0.1
├─ 100-1000 samples → test_size=0.2
└─ > 1000 samples → test_size=0.2 or 0.3
```

### Choosing Contamination
```
How "dirty" is your data?
├─ Very clean → contamination=0.01
├─ Normal → contamination=0.05
└─ Noisy → contamination=0.10
```

---

## Common Mistakes to Avoid

❌ **Fitting scaler on test data** → Data leakage!
```python
# WRONG
scaler.fit(X_test)
```

❌ **Different random_state values** → Can't reproduce results
```python
# WRONG (if trying to reproduce)
train_test_split(..., random_state=42)
LogisticRegression(random_state=123)  # Different!
```

❌ **Not stratifying classification** → Imbalanced test sets
```python
# WRONG for classification
train_test_split(X, y)  # Missing stratify=y
```

❌ **Wrong seasonal period** → Bad forecasts
```python
# WRONG for daily data with weekly pattern
seasonal_decompose(data, period=12)  # Should be 7!
```

---

**Last Updated:** December 18, 2025  
**Version:** 1.0 - Phase 2  
**For:** Code & Cuisine Tutorial Series
