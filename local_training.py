# local_training.py
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.linear_model import Ridge  # better stability
import joblib
import os

# Create models folder if it doesn't exist
os.makedirs('models', exist_ok=True)

# Load preprocessed data
X1 = np.load('data/X1.npy')
y1 = np.load('data/y1.npy')
X2 = np.load('data/X2.npy')
y2 = np.load('data/y2.npy')

# Train local models
model1 = Ridge(alpha=1.0).fit(X1, y1)
model2 = Ridge(alpha=1.0).fit(X2, y2)
# Save models
joblib.dump(model1, 'models/local_model_P001.pkl')
joblib.dump(model2, 'models/local_model_P002.pkl')

# Extract weights for federation
w1 = model1.coef_.tolist()
b1 = model1.intercept_.item()
w2 = model2.coef_.tolist()
b2 = model2.intercept_.item()

# Save weights so federated_averaging can use them
np.save('models/w1.npy', np.array(w1))
np.save('models/b1.npy', np.array([b1]))
np.save('models/w2.npy', np.array(w2))
np.save('models/b2.npy', np.array([b2]))

print("✅ Local models trained and weights saved.")