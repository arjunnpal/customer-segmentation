# Build the dashboard (Power BI Desktop)
1. Get data > Text/CSV: load `customer_segments.csv` and `transactions.csv`.
2. Model view: drag `customer_id` from one table to the other (one segment row to many transactions).
3. New measure, one at a time:

```
Revenue = SUM(transactions[amount])
Customers = DISTINCTCOUNT(customer_segments[customer_id])
Revenue Share = DIVIDE([Revenue], CALCULATE([Revenue], ALL(customer_segments)))
Avg Recency = AVERAGE(customer_segments[recency])
```
Format Revenue Share as a percentage.

4. Add visuals:
   - Cards: Revenue, Customers
   - Donut: segment + Customers
   - Bar chart: segment + Revenue Share
   - Table: segment, Customers, Revenue, Avg Recency
   - Line chart: transactions date (month) + Revenue
   - Slicer: segment
5. Save as `segmentation.pbix`, take a screenshot as `dashboard.png`, upload both.
6. Add `![Dashboard](dashboard.png)` to the README.

Check: total customers 800; High value revenue share about 68%.
