# alert_system.py
import numpy as np
from sklearn.linear_model import LinearRegression
from datetime import datetime

print("🏥 Running Clinical Alert System...\n")

# -------------------------------
# Load latest glucose window
# -------------------------------
X1 = np.load('data/X1.npy')
y1 = np.load('data/y1.npy')
recent_glucose = X1[-1]  # last 6 readings
current = y1[-1]

print(f"📊 Current Glucose: {current:.1f} mg/dL")
print(f"🕒 Last 6 readings: {recent_glucose.round(1)}\n")

# -------------------------------
# Rebuild Global Model
# -------------------------------
w_avg = np.load('models/w_avg.npy')
b_avg = np.load('models/b_avg.npy')[0]

global_model = LinearRegression()
global_model.coef_ = w_avg
global_model.intercept_ = b_avg
global_model.fit(X1[:1], y1[:1])  # dummy fit

# -------------------------------
# Predict Next 3 Steps
# -------------------------------
def predict_sequence(model, input_seq, steps=3):
    current = input_seq.copy()
    predictions = []
    for _ in range(steps):
        next_val = model.predict(current.reshape(1, -1))[0]
        predictions.append(next_val)
        current = np.append(current[1:], next_val)  # slide window
    return predictions

forecasts = predict_sequence(global_model, recent_glucose, steps=3)

print("🔮 15-Minute Glucose Forecast:")
for i, pred in enumerate(forecasts):
    minutes = (i + 1) * 5
    print(f"   ⏱️  {minutes} min: {pred:.1f} mg/dL")

# -------------------------------
# Generate Alerts
# -------------------------------
alerts = []
for i, pred in enumerate(forecasts):
    minutes = (i + 1) * 5
    if pred < 70:
        alerts.append(f"⚠️ CRITICAL: Hypoglycemia risk in {minutes} min → {pred:.1f} mg/dL")
    elif pred > 180:
        alerts.append(f"⚠️ HIGH: Hyperglycemia risk in {minutes} min → {pred:.1f} mg/dL")

print("\n🚨 Alerts:")
if alerts:
    for a in alerts:
        print(f"   {a}")
else:
    print("   ✅ No risks detected.")

print(f"\n📋 Report generated at: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
print("💡 Federated model used — no raw data shared.")