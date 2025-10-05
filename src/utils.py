def profile_segments(rfm):
    profile = rfm.groupby('Cluster').agg({'Recency':'mean','Frequency':'mean','Monetary':'mean','CustomerID':'count'}).rename(columns={'CustomerID':'Count'}).reset_index()
    return profile
