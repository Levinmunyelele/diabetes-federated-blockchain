# federated_averaging.py
import numpy as np
from sklearn.linear_model import LinearRegression

print("🔁 Performing Federated Averaging...\n")

# Load weights from local models
w1 = np.load('models/w1.npy')
b1 = np.load('models/b1.npy')[0]
w2 = np.load('models/w2.npy')
b2 = np.load('models/b2.npy')[0]

print(f"Local Model 1: w1={w1.round(3)}, b1={b1:.2f}")
print(f"Local Model 2: w2={w2.round(3)}, b2={b2:.2f}")

# Check: do weights have correct length?
assert len(w1) == 6, f"w1 has length {len(w1)}, expected 6"
assert len(w2) == 6, f"w2 has length {len(w2)}, expected 6"

# Federated averaging
w_avg = (w1 + w2) / 2
b_avg = (b1 + b2) / 2

print(f"\n🌐 Federated Global Model:")
print(f"Weights: {w_avg.round(3)}")
print(f"Bias: {b_avg:.2f}")

# Save correctly
np.save('models/w_avg.npy', w_avg)
np.save('models/b_avg.npy', np.array([b_avg]))

print("✅ Federated averaging done and saved.")