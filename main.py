# main.py
print("Starting Secure Federated Health Monitoring System\n")

# Step 1: Simulate CGM data
print("Step 1: Generating CGM data...")
with open('cgm_simulator.py', 'r', encoding='utf-8') as f:
    exec(f.read())

# Step 2: Preprocess data
print("Step 2: Preprocessing data...")
with open('preprocessing.py', 'r', encoding='utf-8') as f:
    exec(f.read())

# Step 3: Train local models
print("Step 3: Training local models...")
with open('local_training.py', 'r', encoding='utf-8') as f:
    exec(f.read())

# Step 4: Federated averaging
print("Step 4: Performing federated averaging...")
with open('federated_averaging.py', 'r', encoding='utf-8') as f:
    exec(f.read())

# Step 5: Blockchain update
print("Step 5: Updating blockchain...")
with open('blockchain.py', 'r', encoding='utf-8') as f:
    exec(f.read())

# Step 6: Evaluate models
print("Step 6: Evaluating models...")
with open('evaluation.py', 'r', encoding='utf-8') as f:
    exec(f.read())

# Step 7: Run alert system
print("Step 7: Running alert system...")
with open('alert_system.py', 'r', encoding='utf-8') as f:
    exec(f.read())

# Step 8: Visualize results
print("Step 8: Generating visualization...")
with open('visualization.py', 'r', encoding='utf-8') as f:
    exec(f.read())

print("\nSUCCESS: System completed successfully.")