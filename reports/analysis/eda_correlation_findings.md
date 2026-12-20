
# Correlation Analysis — Findings

## 1. Objective

The objective of this analysis was to investigate relationships between numerical variables in the Customer Support Intelligence dataset.

Two correlation techniques were applied:

- Pearson correlation: measures linear association.
- Spearman correlation: measures monotonic association using ranks.

The analysis used the cleaned dataset containing 1,500,000 ticket records.

Negative resolution-time observations were excluded from the correlation analysis. Missing values were handled pairwise.

## 2. Key Findings

### 2.1 Issue Complexity and Resolution Time

Spearman correlation between issue complexity and resolution time was 0.6864.

This indicates a strong positive monotonic association. More complex tickets tend to be associated with longer resolution times.

### 2.2 Response Time and Resolution Time

Pearson correlation: 0.3557.

Spearman correlation: 0.9368.

The large difference suggests that the relationship is much stronger in terms of ranking than linear association. Skewed distributions and extreme observations may influence the Pearson result.

### 2.3 Customer Satisfaction and Response Time

Pearson correlation: -0.3658.

Spearman correlation: -0.5083.

Longer first response times are associated with lower customer satisfaction scores.

### 2.4 Customer Satisfaction and Resolution Time

Pearson correlation: -0.1825.

Spearman correlation: -0.5331.

The negative association is stronger using Spearman correlation, suggesting that tickets with longer resolution times generally tend to have lower satisfaction scores.

### 2.5 Paused Hours and Wall-Clock Resolution

Pearson correlation: 0.6944.

Spearman correlation: 0.3329.

Paused hours have a substantial positive linear association with wall-clock resolution time. The metric definitions should be verified before interpreting this as a direct operational relationship.

### 2.6 Reopened Tickets and Resolution Duration

Pearson correlation between wall-clock resolution time and reopen count: 0.4247.

Spearman correlation: 0.4572.

Tickets with more reopenings tend to be associated with longer wall-clock resolution durations.

### 2.7 Customer Demographics

Customer age and customer tenure have correlations close to zero with most operational variables.

Within this dataset, these variables show little overall numerical association with the operational measures examined.

## 3. Business Implications

1. Investigate complex tickets to understand whether additional specialist support or process improvements could reduce resolution duration.
2. Monitor first response time alongside customer satisfaction.
3. Investigate reopened tickets to identify possible resolution-quality issues.
4. Examine paused-time patterns and clarify how paused hours relate to wall-clock duration.
5. Avoid relying exclusively on average resolution time because the distribution is highly skewed.

## 4. Data and Interpretation Limitations

- Correlation does not establish causation.
- The dataset is synthetic and should not be presented as actual company performance.
- Missing values were excluded pairwise, so sample sizes can differ between variable pairs.
- Pearson correlation can be sensitive to extreme values.
- Spearman correlation measures monotonic association, not causality.
- Some variables may be mathematically or operationally related by their definitions.
- The analysis does not include significance testing or confidence intervals.
- Near-zero correlations do not rule out nonlinear relationships or subgroup-specific patterns.

## 5. Output Files

### Visualizations

- `reports/figures/pearson_correlation_heatmap.png`
- `reports/figures/spearman_correlation_heatmap.png`

### Numerical Report

- `reports/analysis/eda_correlation_analysis.txt`

## 6. Conclusion

The correlation analysis identified meaningful associations between issue complexity, response time, resolution duration, customer satisfaction and ticket reopening.

These relationships provide useful directions for further investigation and dashboard development. They should be treated as exploratory findings rather than causal conclusions.
