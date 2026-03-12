from models.anomaly_detection import detect_anomalies
from models.phishing_detection import train_phishing_model, predict_email

# Run anomaly detection
anomalies = detect_anomalies()
print("Detected anomalies:", anomalies)

# Train phishing model
model, vectorizer = train_phishing_model()
test_email = "Urgent! Your account will be suspended. Click here."
result = predict_email(model, vectorizer, test_email)
print("Phishing detected!" if result == 1 else "Safe email.")