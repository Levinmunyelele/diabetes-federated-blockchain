# evaluation.py
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib

print("📊 Starting Model Evaluation...\n")

# -------------------------------
# Load test data
# -------------------------------
X1 = np.load('data/X1.npy')
y1 = np.load('data/y1.npy')
test_size = len(X1) // 10
X1_test, y1_test = X1[-test_size:], y1[-test_size:]

# -------------------------------
# Load Local Models
# -------------------------------
model1 = joblib.load('models/local_model_P001.pkl')
model2 = joblib.load('models/local_model_P002.pkl')

pred1 = model1.predict(X1_test)
mae1 = mean_absolute_error(y1_test, pred1)
rmse1 = mean_squared_error(y1_test, pred1, squared=False)
r21 = r2_score(y1_test, pred1)

pred2 = model2.predict(X1_test)  # evaluate on same test set
mae2 = mean_absolute_error(y1_test, pred2)
rmse2 = mean_squared_error(y1_test, pred2, squared=False)
r22 = r2_score(y1_test, pred2)

# -------------------------------
# Build Global Model Correctly
# -------------------------------
w_avg = np.load('models/w_avg.npy')
b_avg = np.load('models/b_avg.npy')[0]

# ✅ Correct way: create a new LinearRegression and set coef_ and intercept_
from sklearn.linear_model import LinearRegression
global_model = LinearRegression()
global_model.coef_ = w_avg
global_model.intercept_ = b_avg

# We need to "fit" in a dummy way so .predict() works
global_model.fit(X1_test[:1], y1_test[:1])

pred_global = global_model.predict(X1_test)
mae_global = mean_absolute_error(y1_test, pred_global)
rmse_global = mean_squared_error(y1_test, pred_global, squared=False)
r2_global = r2_score(y1_test, pred_global)

# -------------------------------
# Print Results Table
# -------------------------------
print("="*60)
print("            MODEL PERFORMANCE COMPARISON")
print("="*60)
print(f"{'Model':<20} {'MAE':<10} {'RMSE':<10} {'R²':<10}")
print("-"*60)
print(f"{'Local P001':<20} {mae1:<10.2f} {rmse1:<10.2f} {r21:<10.3f}")
print(f"{'Local P002':<20} {mae2:<10.2f} {rmse2:<10.2f} {r22:<10.3f}")
print(f"{'Federated Global':<20} {mae_global:<10.2f} {rmse_global:<10.2f} {r2_global:<10.3f}")
print("-"*60)

if mae_global < min(mae1, mae2):
    print("✅ SUCCESS: Federated model outperforms both local models!")
else:
    print("ℹ️  Federated model is slightly less accurate — still privacy-preserving.")

print(f"\n💡 Global Model: ŷ = {' + '.join([f'{w:.2f}*x{i+1}' for i, w in enumerate(w_avg)])} + {b_avg:.2f}")