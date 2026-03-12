import pandas as pd
from sklearn.ensemble import IsolationForest

def detect_anomalies(file_path="data/network_logs.csv"):
    data = pd.read_csv(file_path)
    model = IsolationForest(n_estimators=100, contamination=0.05, random_state=42)
    model.fit(data)
    data['anomaly'] = model.predict(data)
    return data[data['anomaly'] == -1]