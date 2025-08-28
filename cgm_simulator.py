# cgm_simulator.py
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

def generate_cgm_data(patient_id, days=7, seed=None):
    np.random.seed(seed)
    start_time = datetime.now() - timedelta(days=days)
    num_points = days * 288  # 288 readings per day (every 5 minutes)
    
    # Base glucose with daily rhythm
    t = np.linspace(0, days * 2 * np.pi, num_points)
    base = 130 + 20 * np.sin(t)  # daily pattern
    noise = np.random.normal(0, 10, num_points)
    
    # Meals cause spikes
    meals = np.zeros(num_points)
    for i in range(days):
        meal_time = i * 288 + np.random.randint(50, 70)   # breakfast
        meals[meal_time:meal_time+6] = np.linspace(0, 40, 6)
        meals[meal_time+6:meal_time+12] = np.linspace(40, 0, 6)
    
    glucose = base + noise + meals
    glucose = np.clip(glucose, 50, 400)  # realistic bounds

    timestamps = pd.date_range(start=start_time, periods=num_points, freq='5T')
    data = pd.DataFrame({
        'timestamp': timestamps,
        'glucose': glucose.round(1),
        'patient_id': patient_id
    })
    return data

# Generate data for two patients
df_p1 = generate_cgm_data('P001', days=5, seed=42)
df_p2 = generate_cgm_data('P002', days=5, seed=100)

# Save to CSV
df_p1.to_csv('data/cgm_P001.csv', index=False)
df_p2.to_csv('data/cgm_P002.csv', index=False)

print("✅ CGM data generated for P001 and P002")