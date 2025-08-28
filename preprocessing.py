# preprocessing.py
import pandas as pd
import numpy as np

def load_and_window(file_path, window_size=6):
    df = pd.read_csv(file_path)
    data = df['glucose'].values
    X, y = [], []
    for i in range(len(data) - window_size):
        X.append(data[i:i+window_size])
        y.append(data[i+window_size])
    return np.array(X), np.array(y)

# Load data
X1, y1 = load_and_window('data/cgm_P001.csv')
X2, y2 = load_and_window('data/cgm_P002.csv')

# Save to .npy files so other scripts can load them
np.save('data/X1.npy', X1)
np.save('data/y1.npy', y1)
np.save('data/X2.npy', X2)
np.save('data/y2.npy', y2)

print(f"✅ Preprocessed and saved data: X1={X1.shape}, X2={X2.shape}")