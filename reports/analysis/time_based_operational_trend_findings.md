
# Time-Based and Operational Trend Analysis

## 1. Objective

Analyze ticket demand and support performance over time, including monthly and quarterly trends, weekday and weekend activity, hourly demand, SLA breaches, escalations, customer satisfaction, resolution time and automatic resolution.

## 2. Key Findings

### Monthly Ticket Volume

- January 2022: 27,968 tickets.
- December 2022: 36,890 tickets.
- January 2023: 40,291 tickets.
- December 2023: 45,354 tickets.
- January 2024: 52,504 tickets.
- May 2024: 56,968 tickets.
- December 2024: 55,047 tickets.

May 2024 recorded the highest monthly ticket volume.

### Quarterly Ticket Volume

- Highest quarter: Q2 2024, with 162,634 tickets.
- Q1 2024: 160,354 tickets.
- Q4 2024: 155,931 tickets.
- Q3 2024: 142,761 tickets.

Ticket volume increased substantially across the three-year period.

### Month-over-Month Growth

- March 2022: +18.72%.
- March 2023: +17.92%.
- September 2023: +19.34%.
- January 2024: +15.76%.
- October 2024: +12.77%.

September 2023 recorded the highest month-over-month percentage growth among the observed months.

### Weekday and Weekend Distribution

- Weekday tickets: 1,339,141 (89.28%).
- Weekend tickets: 160,859 (10.72%).

Average tickets per active day:
- Weekday: 1,712.46.
- Weekend: 512.29.

Weekday ticket demand is substantially higher than weekend demand.

### Hourly Ticket Distribution

- 17:00: 140,265 tickets (9.35%).
- 18:00: 136,887 tickets (9.13%).
- 16:00: 134,616 tickets (8.97%).
- 19:00: 132,101 tickets (8.81%).
- 20:00: 123,990 tickets (8.27%).

The highest ticket creation volume occurs at 17:00.

### Monthly Recorded SLA Breach Trend

- August 2022: 9.88%.
- March 2023: 9.61%.
- April 2024: 9.58%.
- October 2024: 9.06%.
- November 2024: 8.49%.
- December 2024: 7.48%.

Recorded SLA breach percentage declined considerably towards the end of 2024.

### Monthly Escalation Trend

- March 2022: 28.16%.
- August 2022: 28.42%.
- September 2023: 28.03%.
- March 2024: 27.98%.
- October 2024: 26.14%.
- November 2024: 24.77%.
- December 2024: 22.01%.

Recorded escalation percentage declined towards the end of 2024.

### Monthly Customer Satisfaction Trend

Average monthly CSAT remained relatively stable between 3.63 and 3.64 throughout the observed period.

The median monthly CSAT remained 4.00.

### Monthly Resolution Time Trend

Average resolution time fluctuated across the observation period.

Examples:
- June 2022: 13.89 hours.
- May 2023: 12.28 hours.
- October 2023: 13.13 hours.
- October 2024: 13.24 hours.
- December 2024: 13.32 hours.

There is no consistent downward resolution-time trend.

### Monthly Automatic Resolution Trend

- October 2023: 44.03%.
- January 2024: 43.30%.
- June 2024: 43.70%.
- September 2024: 41.96%.
- October 2024: 41.36%.
- November 2024: 38.48%.
- December 2024: 34.47%.

Recorded automatic resolution percentage declined substantially during the final months of 2024.

## 3. Business Recommendations

1. Investigate the substantial ticket volume increase between 2022 and 2024 to understand workload implications.
2. Review staffing and support coverage around the highest ticket creation hours.
3. Evaluate weekend support coverage against weekday demand.
4. Investigate the sharp late-2024 decline in recorded SLA breaches and escalation.
5. Investigate the simultaneous decline in recorded automatic resolution percentage.
6. Monitor resolution time alongside ticket volume, priority and complexity.
7. Continue monitoring customer satisfaction because it remained relatively stable despite changes in other metrics.

## 4. Data Limitations

- The dataset is synthetic and represents the selected with_ai configuration.
- Monthly ticket volume does not establish actual business growth.
- Hourly analysis uses stored timestamp values; the time zone interpretation must be verified.
- SLA, escalation and automation percentages use all tickets as the denominator, including records with missing status values.
- Missing statuses must not be interpreted as negative outcomes.
- Changes in recorded metrics do not establish real operational improvements or deterioration.
- The observed monthly trends do not establish causation.

## 5. Conclusion

Ticket demand increased across the three-year observation period, with May 2024 recording the highest monthly volume. Most tickets were created on weekdays, and 17:00 was the busiest recorded hour. Customer satisfaction remained stable, while recorded SLA breaches and escalations declined towards the end of 2024. Automatic resolution also declined during this period, making it important to investigate the underlying data patterns before drawing operational conclusions.
