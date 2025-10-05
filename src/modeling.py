import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

def scale_and_cluster(rfm, n_clusters=4):
    rfm = rfm.copy()
    rfm['Monetary_log'] = np.log1p(rfm['Monetary'])
    X = rfm[['Recency','Frequency','Monetary_log']]
    scaler = StandardScaler()
    Xs = scaler.fit_transform(X)
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    rfm['Cluster'] = kmeans.fit_predict(Xs)
    return rfm, kmeans, scaler
