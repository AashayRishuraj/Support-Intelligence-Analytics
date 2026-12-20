
# Customer Behaviour and Segmentation Analysis

## 1. Objective

Analyze ticket behaviour across customer segments, tenure groups, age groups and subscription types. Evaluate customer satisfaction, ticket reopening, priority distribution, resolution time and recorded SLA breaches.

## 2. Key Findings

### Customer Segment Distribution
- Individual: 376,038 tickets (25.07%).
- Corporate: 374,995 tickets (25.00%).
- Small Business: 374,879 tickets (24.99%).
- Enterprise: 374,088 tickets (24.94%).

Ticket volume is almost evenly distributed across the four segments.

### Customer Tenure
- 0–5 months: 125,189 tickets.
- 6–11 months: 124,987 tickets.
- 12–23 months: 250,351 tickets.
- 24–35 months: 249,562 tickets.
- 36+ months: 749,911 tickets.

The 36+ month tenure group represents the largest ticket volume.

### Historical Ticket Activity
- No previous tickets: 74,750 records.
- 1 previous ticket: 223,949 records.
- 2–5 previous tickets: 1,075,089 records.
- 6–10 previous tickets: 125,803 records.
- More than 10 previous tickets: 409 records.

The majority of records have between 2 and 5 previous tickets.

### Customer Age
- Under 25: 12.27%.
- 25–34: 17.53%.
- 35–44: 17.57%.
- 45–54: 17.57%.
- 55 and above: 35.06%.

The 55+ age group represents the largest share of ticket records.

### Customer Satisfaction
- Enterprise: 3.64 average CSAT.
- Individual: 3.64 average CSAT.
- Small Business: 3.64 average CSAT.
- Corporate: 3.63 average CSAT.

Satisfaction scores are very similar across customer segments.

### Subscription Analysis
Average CSAT:
- Enterprise: 3.64.
- Free: 3.64.
- Basic: 3.63.
- Premium: 3.63.

Differences between subscription groups are minimal.

### Ticket Reopening
- Corporate: 11.45%.
- Small Business: 11.38%.
- Individual: 11.36%.
- Enterprise: 11.26%.

Corporate tickets have the highest recorded reopening percentage.

### Priority Distribution
Priority composition is similar across all four customer segments. Medium-priority tickets represent approximately one-third of ticket volume, while urgent tickets represent approximately 12%.

### Resolution Time by Tenure
Average resolution time:
- 0–5 months: 12.79 hours.
- 6–11 months: 12.72 hours.
- 12–23 months: 12.82 hours.
- 24–35 months: 12.75 hours.
- 36+ months: 12.87 hours.

Resolution time differences across tenure groups are small.

### Recorded SLA Breaches
- Individual: 9.43%.
- Corporate: 9.32%.
- Enterprise: 9.32%.
- Small Business: 9.29%.

Individual customers have the highest recorded SLA breach percentage, although the difference is relatively small.

## 3. Business Recommendations

1. Investigate why the 55+ age group accounts for a larger share of ticket records and assess whether additional support or accessibility improvements are appropriate.
2. Review reopened tickets in the Corporate segment to identify recurring resolution issues.
3. Monitor SLA breaches across all customer segments rather than focusing only on the highest-rate segment.
4. Review the support needs of long-tenure customers, who account for the largest ticket volume.
5. Avoid making major service differentiation decisions based on the small CSAT differences observed.

## 4. Data Limitations

- The dataset is synthetic and should not be represented as actual company performance.
- Results are based on ticket records, not verified unique customers.
- `previous_tickets` is a source-provided historical attribute, not a distinct-customer identifier.
- CSAT analysis excludes records with missing satisfaction scores.
- Resolution-time analysis excludes negative resolution-time values.
- Recorded SLA breach flags are used as provided; they are not recalculated from SLA margin.
- Observed associations do not establish causation.

## 5. Conclusion

Customer ticket volume is distributed relatively evenly across customer segments. The 36+ month tenure group and the 55+ age group represent the largest ticket-record populations. Customer satisfaction and resolution times show relatively small differences between segments. Corporate tickets have the highest reopening percentage, while Individual tickets have the highest recorded SLA breach percentage.

Further investigation should focus on recurring ticket patterns, reopening causes and operational factors behind SLA breaches.
