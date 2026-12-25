# Customer segmentation on made-up transaction data (RFM + K-Means)
import numpy as np, pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(5)
rows = []
for cust in range(1, 801):
    kind = rng.choice(3, p=[0.2, 0.5, 0.3])   # frequent, occasional, lapsed
    n = max(1, rng.poisson([12, 4, 2][kind]))
    for _ in range(n):
        days_ago = rng.integers(1, [90, 270, 365][kind])
        if kind == 2:
            days_ago = rng.integers(150, 365)
        date = pd.Timestamp("2025-12-31") - pd.Timedelta(days=int(days_ago))
        amount = round(float(rng.lognormal([7.6, 7.0, 6.6][kind], 0.4)))
        rows.append((cust, date.date(), amount))
tx = pd.DataFrame(rows, columns=["customer_id", "date", "amount"])
tx.to_csv("transactions.csv", index=False)

tx["date"] = pd.to_datetime(tx["date"])
rfm = tx.groupby("customer_id").agg(
    recency=("date", lambda d: (pd.Timestamp("2026-01-01") - d.max()).days),
    frequency=("date", "count"), monetary=("amount", "sum"))
x = StandardScaler().fit_transform(np.log(rfm))
rfm["cluster"] = KMeans(3, n_init=10, random_state=1).fit_predict(x)
order = rfm.groupby("cluster")["monetary"].mean().sort_values(ascending=False).index
rfm["segment"] = rfm["cluster"].map(dict(zip(order, ["High value", "Mid value", "Low value"])))
rfm.drop(columns="cluster").to_csv("customer_segments.csv")

s = rfm.groupby("segment").agg(customers=("monetary", "size"), revenue=("monetary", "sum"),
    recency=("recency", "mean"), frequency=("frequency", "mean"))
s["customer_pct"] = 100 * s.customers / s.customers.sum()
s["revenue_pct"] = 100 * s.revenue / s.revenue.sum()
print(s.round(1).to_string())
