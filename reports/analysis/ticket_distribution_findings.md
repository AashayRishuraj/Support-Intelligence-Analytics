
# Ticket Distribution Analysis — Findings

## Project
Customer Support Intelligence & Operations Optimization Platform

## Dataset
- Total tickets analysed: 1,500,000
- Dataset period: January 2022 – December 2024
- Data source: Synthetic customer support ticket dataset

## 1. Category Distribution
- Account Management recorded the highest volume: 144,841 tickets (9.66%).
- Refunds recorded the lowest volume: 122,390 tickets (8.16%).
- Ticket volume is relatively evenly distributed across the 11 categories.

## 2. Priority Distribution
- Medium: 501,607 (33.44%).
- Low: 420,377 (28.03%).
- High: 396,683 (26.45%).
- Urgent: 181,333 (12.09%).

## 3. Support Channel Distribution
- Email: 509,578 tickets.
- Chat: 450,518 tickets.
- Self-Service: 225,301 tickets.
- Phone: 209,717 tickets.
- Social Media: 104,886 tickets.
- Email and chat together account for approximately 64.01% of all tickets.

## 4. Ticket Status Distribution
- Closed: 1,340,913 (89.39%).
- Open: 68,935 (4.60%).
- Cancelled: 56,343 (3.76%).
- Pending: 16,002 (1.07%).
- On-Hold: 10,711 (0.71%).
- Resolved: 6,342 (0.42%).
- New: 754 (0.05%).

Note: Closed status should not automatically be interpreted as successful resolution.

## 5. Product Distribution
- Desktop Client: 250,867.
- API Platform: 250,723.
- Web Portal: 250,259.
- Payment Gateway: 249,725.
- Analytics Suite: 249,561.
- Mobile App: 248,865.

Ticket volumes are remarkably similar across all six products.

## 6. Regional Distribution
- North America: 509,011.
- Europe: 420,929.
- Asia: 269,873.
- South America: 150,448.
- Oceania: 74,973.
- Africa: 74,766.

North America contributes the highest ticket volume.

## 7. Customer Segment Distribution
- Individual: 376,038 (25.07%).
- Corporate: 374,995 (25.00%).
- Small Business: 374,879 (24.99%).
- Enterprise: 374,088 (24.94%).

Ticket volumes are almost equally distributed across customer segments.

## 8. Most Frequent Issue Types
The top issue type is `data_sync_status_check`, with 25,518 tickets.

Other frequently occurring issues include subscription renewals, account authentication, data synchronization and onboarding.

## 9. Category and Priority Observations
- Bugs & Errors has the highest high-priority ticket count: 46,823.
- Onboarding & How-To has the highest low-priority ticket count: 78,680.
- Priority distribution varies across support categories.

## 10. Potential Business Recommendations
1. Review email and chat support capacity because these channels account for approximately 64.01% of tickets.
2. Investigate recurring data synchronization and subscription-related issues.
3. Review high-priority demand within Bugs & Errors.
4. Evaluate self-service opportunities for common onboarding and account-management issues.
5. Investigate regional differences before making staffing or resource allocation decisions.

## Limitations
- The dataset is synthetic and findings do not represent verified real-world business performance.
- Ticket volume alone does not establish operational efficiency, customer dissatisfaction or staffing requirements.
- Status distribution does not independently establish successful resolution.
- Further analysis is required before making causal claims or operational recommendations.

## SQL Validation
- All 10 distribution queries executed successfully.
- Total ticket count: 1,500,000.
- No SQL execution errors.
