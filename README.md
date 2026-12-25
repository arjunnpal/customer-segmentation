# Customer Segmentation (Python + Power BI)
Which customers matter most, and what should we do for each group? **All data is made up.**

## Method
RFM (Recency, Frequency, Monetary) for 800 customers, then K-Means with 3 groups.

## Results
| Segment | Customers | Revenue share | Avg days since last order | Avg orders | Action |
|---|---|---|---|---|---|
| High value | 24% | 68.3% | 8 | 11.4 | Loyalty rewards, early access |
| Mid value | 42% | 25.6% | 71 | 4.4 | Cross-sell offers to raise frequency |
| Low value | 34% | 6.1% | 212 | 1.7 | Low-cost win-back email |

The sample data was generated with three customer types, so clear groups are expected. The actions are untested suggestions.

![Dashboard](dashboard.png)

## Files
`segment.py`, `transactions.csv`, `customer_segments.csv`, `POWERBI_GUIDE.md`

Run: `pip install pandas scikit-learn`, then `python segment.py`
