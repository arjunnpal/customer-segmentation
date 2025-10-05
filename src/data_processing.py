import pandas as pd

def load_transactions(path):
    df = pd.read_csv(path, parse_dates=['Date'])
    return df


def create_rfm(df, ref_date=None):
    if ref_date is None:
        ref_date = df['Date'].max() + pd.Timedelta(days=1)
    rfm = df.groupby('CustomerID').agg({
        'Date': lambda x: (ref_date - x.max()).days,
        'OrderID': 'nunique',
        'Revenue': 'sum'
    }).reset_index()
    rfm.columns = ['CustomerID','Recency','Frequency','Monetary']
    return rfm
