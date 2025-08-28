# visualization.py
import numpy as np
import matplotlib.pyplot as plt
import joblib

print("📈 Generating Glucose Prediction Visualization...\n")

# -------------------------------
# Load test data (Patient 1)
# -------------------------------
X1 = np.load('data/X1.npy')
y1 = np.load('data/y1.npy')

test_size = len(X1) // 10
X1_test, y1_test = X1[-test_size:], y1[-test_size:]

# -------------------------------
# Load Global Federated Model
# -------------------------------
w_avg = np.load('models/w_avg.npy')
b_avg = np.load('models/b_avg.npy')[0]

# Recreate global model
from sklearn.linear_model import LinearRegression
global_model = LinearRegression()
global_model.coef_ = w_avg
global_model.intercept_ = b_avg
global_model.fit(w_avg.reshape(1, -1), [b_avg])  # dummy fit

# Predict
pred_global = global_model.predict(X1_test)

# -------------------------------
# Create the Plot
# -------------------------------
plt.figure(figsize=(14, 6))

# Plot first 50 points for clarity
n_show = 50
t = range(n_show)

plt.plot(t, y1_test[:n_show], label="Actual Glucose", color='tab:blue', marker='o', linewidth=2, markersize=4)
plt.plot(t, pred_global[:n_show], label="Federated Model Prediction", color='tab:orange', linestyle='--', marker='x', linewidth=2, markersize=4)

plt.title("Type 2 Diabetes Monitoring: Actual vs Federated Model Prediction", fontsize=14, fontweight='bold')
plt.xlabel("Time (Each Step = 5 Minutes)", fontsize=12)
plt.ylabel("Glucose Level (mg/dL)", fontsize=12)
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3)
plt.tight_layout()

# Add safety zones
plt.axhspan(70, 180, color='green', alpha=0.1, label='Normal Range')
plt.axhline(70, color='green', linestyle='-', alpha=0.5)
plt.axhline(180, color='green', linestyle='-', alpha=0.5)

# Save and show
plt.savefig("results/glucose_prediction.png", dpi=200)
plt.savefig("results/glucose_prediction.pdf")  # For thesis
plt.show()

print(f"✅ Visualization saved to 'results/glucose_prediction.png'")