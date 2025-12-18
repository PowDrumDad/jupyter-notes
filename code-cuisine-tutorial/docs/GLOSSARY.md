# Data Science Glossary - Code & Cuisine Tutorial Series

A comprehensive glossary of technical terms used throughout the tutorial series.

---

## A

### Accuracy
The proportion of correct predictions made by a machine learning model. Calculated as: (True Positives + True Negatives) / Total Predictions. Note: Can be misleading with imbalanced datasets.

### Achievement
In gamification, a badge or reward earned by completing specific tasks or reaching milestones.

### A/B Testing
A statistical method to compare two versions (A and B) of something to determine which performs better. Uses hypothesis testing.

### Algorithm
A step-by-step procedure or formula for solving a problem. In data science, often refers to methods for analyzing data or training models.

### Anomaly Detection
The process of identifying unusual patterns or outliers in data that don't conform to expected behavior.

---

## C

### Classification
A type of supervised machine learning where the goal is to predict which category (class) an observation belongs to.

### Clustering
An unsupervised machine learning technique that groups similar observations together without predefined labels.

### Cohen's d
A measure of effect size that indicates the standardized difference between two means. Values: small (0.2), medium (0.5), large (0.8).

### Confidence Interval
A range of values that likely contains the true population parameter with a specified level of confidence (e.g., 95%).

### Correlation
A statistical measure of the relationship between two variables. Ranges from -1 (perfect negative) to +1 (perfect positive).

---

## D

### Data Leakage
When information from outside the training dataset is used to create the model, leading to overly optimistic performance estimates.

### DataFrame
A two-dimensional labeled data structure in pandas, similar to a spreadsheet or SQL table.

### Descriptive Statistics
Statistics that summarize and describe the features of a dataset (e.g., mean, median, standard deviation).

---

## E

### Effect Size
A quantitative measure of the magnitude of a phenomenon or difference. Unlike p-values, effect size indicates practical significance.

### ETL (Extract, Transform, Load)
A data integration process: Extract data from sources, Transform it into usable format, Load it into destination system.

---

## F

### F1-Score
The harmonic mean of precision and recall. Provides a single score that balances both metrics. Range: 0 to 1, higher is better.

### Feature
An individual measurable property or characteristic used as input for a model. Also called variable, attribute, or column.

### Feature Engineering
The process of creating new features or transforming existing ones to improve model performance.

---

## H

### Holt-Winters Method
A time series forecasting method that accounts for trend and seasonality using exponential smoothing. The 'additive' model assumes constant seasonal variations, while 'multiplicative' assumes proportional variations.

### Hypothesis Testing
A statistical method for making decisions using data. Tests whether there's enough evidence to **support or reject** a hypothesis (not "prove").

---

## I

### Isolation Forest
An algorithm for anomaly detection that isolates anomalies instead of profiling normal data points. The **contamination** parameter (e.g., 0.05) specifies the expected proportion of outliers in the dataset.

---

## K

### K-Means
A clustering algorithm that partitions data into K distinct clusters based on similarity.

---

## L

### Logistic Regression
Despite its name, a classification algorithm (not regression!) that predicts the probability of binary outcomes (yes/no, true/false).

---

## M

### Mean
The average of a set of numbers. Calculated by summing all values and dividing by the count.

### Median
The middle value in a sorted dataset. Less affected by outliers than the mean.

---

## O

### Overfitting
When a model learns the training data too well, including noise and outliers, resulting in poor performance on new data.

---

## P

### Pandas
A powerful data manipulation and analysis library for Python, providing DataFrames and Series data structures.

### P-Value
The probability of obtaining results at least as extreme as observed, assuming the null hypothesis is true. **Lower p-values provide stronger evidence against the null hypothesis**, but don't "prove" anything.

### Precision
In classification, the proportion of positive predictions that are actually correct. Formula: TP / (TP + FP). Answers: "Of all items predicted as positive, how many were actually positive?"

---

## R

### R² (R-Squared)
A statistical measure of how well predictions approximate actual values. Range: 0 to 1, higher is better. 0.8 means the model explains 80% of the variance.

### Recall (Sensitivity)
In classification, the proportion of actual positives that are correctly identified. Formula: TP / (TP + FN). Answers: "Of all actual positive items, how many did we find?"

### Residuals
The differences between observed values and predicted values from a model. Used in time series decomposition to identify patterns the model didn't capture.

---

## S

### Seasonality
Patterns in time series data that repeat at regular intervals (daily, weekly, monthly, yearly).

### Standard Deviation
A measure of how spread out values are from the mean. Square root of variance.

### StandardScaler
A preprocessing method that standardizes features by removing the mean and scaling to unit variance. **Important**: Fit on training data only, then transform both training and test data to prevent data leakage.

### Statistical Significance
When a result is unlikely to have occurred by chance alone, typically indicated by p-value < 0.05. **Note**: Statistical significance ≠ practical importance!

---

## T

### Test Set
A portion of data held back from training, used to evaluate model performance on unseen data.

### Train/Test Split
Dividing data into separate sets for training and testing. Common split: 80% train, 20% test.

### Training Set
The portion of data used to train a machine learning model.

### Trend
The long-term direction of a time series (upward, downward, or stable).

---

## Quick Reference: Common Confusions

### "Prove" vs "Evidence"
**Wrong**: "The p-value proves there's a difference"  
**Right**: "The p-value provides evidence for a difference"  
*Statistical tests provide evidence, they don't prove anything!*

### Accuracy vs Precision vs Recall
- **Accuracy**: Overall correctness (all predictions)
- **Precision**: Of predicted positives, how many are correct?
- **Recall**: Of actual positives, how many did we find?

### Logistic vs Linear Regression
- **Linear Regression**: Predicts continuous numbers (price, temperature)
- **Logistic Regression**: Predicts categories/classes (yes/no, spam/not spam)

### Parameters Explained

#### Holt-Winters `model='additive'`
- **'additive'**: Seasonal variations are constant (e.g., sales increase by 100 units every December)
- **'multiplicative'**: Seasonal variations are proportional (e.g., sales increase by 20% every December)

#### Isolation Forest `contamination=0.05`
- Tells the algorithm that ~5% of your data are expected to be outliers
- Adjust based on your domain knowledge
- Too high = normal points labeled as anomalies
- Too low = miss actual anomalies

#### Train/Test `test_size=0.2`
- 20% of data reserved for testing
- Common values: 0.2 (80/20 split) or 0.3 (70/30 split)
- Larger test sets give better performance estimates but less training data

#### Random State `random_state=42`
- Ensures reproducible results
- The number (42, 123, etc.) doesn't matter
- Use the same seed to get identical results across runs

---

**Last Updated:** December 18, 2025  
**Version:** 1.0 - Phase 2  
**For:** Code & Cuisine Tutorial Series
