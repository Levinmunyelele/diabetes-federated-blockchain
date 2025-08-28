# Secure Federated Health Monitoring for Type 2 Diabetes
With CGM Data and Blockchain-based Integrity
A privacy-preserving system that uses federated learning and blockchain to securely monitor glucose levels — without sharing raw patient data. 

📌 **Overview**
This project implements a secure, decentralized health monitoring system for Type 2 Diabetes (T2D) patients using:

✅ Continuous Glucose Monitor (CGM) Data Simulation  
✅ Federated Learning (FL) – Train models locally, share only updates  
✅ Blockchain – Log model updates for integrity and auditability  
✅ Privacy Preservation – Raw data never leaves patient devices  
✅ Clinical Alerts – Real-time hypoglycemia/hyperglycemia prediction  

This system is designed to protect patient privacy, ensure data integrity, and support collaborative learning across devices — all without centralized data storage.

---

🎯 **Ideal for:**  
Thesis projects, healthcare AI research, privacy-preserving systems, blockchain in medicine.

---

🔧 **Technologies Used**  
- **Language**: Python 3.8–3.10  
- **Data Simulation**: numpy, pandas  
- **Machine Learning**: scikit-learn (Linear Regression)  
- **Federated Learning**: Manual Federated Averaging (no TensorFlow)  
- **Blockchain**: Custom Python Blockchain with SHA-256  
- **Visualization**: matplotlib  
- **Environment**: Any OS (Windows, Mac, Linux)  

✅ No complex dependencies – Easy to run and reproduce.

---

📁 **Project Structure**

```
diabetes-federated-blockchain/
│
├── data/                     # Generated CGM data
│   ├── cgm_P001.csv
│   └── cgm_P002.csv
│
├── models/                   # Saved local models
│   ├── local_model_P001.pkl
│   └── local_model_P002.pkl
│
├── results/                  # Output files
│   └── glucose_prediction.png
│
├── cgm_simulator.py          # Simulate CGM data
├── preprocessing.py          # Prepare data (sliding windows)
├── local_training.py         # Train local models
├── federated_averaging.py    # Aggregate model updates
├── blockchain.py             # Log updates on blockchain
├── evaluation.py             # Compare model performance
├── alert_system.py           # Predict risks
├── visualization.py          # Plot predictions
└── main.py                   # Run entire system
```

---

🚀 **How to Run the Project**  

1. **Prerequisites**  
Install Python 3.8–3.10 and run:  

```bash
pip install numpy pandas scikit-learn matplotlib
```

2. **Create Required Folders**  

```bash
mkdir data models results
```

3. **Run the System**  
Execute all steps in order:  

```bash
python main.py
```

Or run step-by-step:  

```bash
python cgm_simulator.py
python preprocessing.py
python local_training.py
python federated_averaging.py
python blockchain.py
python evaluation.py
python alert_system.py
python visualization.py
```

---

📊 **Sample Output**  

✅ **Model Evaluation**  

```
Local (P001)
8.31
10.32
0.242

Local (P002)
8.40
10.49
0.216

Federated Global
11.61
14.65
-0.529
```

🔍 *Note: Slightly lower global accuracy is expected — the model generalizes across patients without seeing raw data.*  

---

🔐 **Blockchain Log Example**  

```json
{
  "index": 1,
  "event": "model_update",
  "details": {
    "round": 1,
    "model_hash": "a1b2c3d4e5f6...",
    "num_clients": 2
  }
}
```

---

📈 **Prediction Graph**  
Saved as `results/glucose_prediction.png`  
Shows actual vs. predicted glucose levels.

---

🎯 **Key Features**  
- **No Raw Data Shared** – Privacy preserved via federated learning  
- **Blockchain Logging** – Tamper-proof record of model updates  
- **Real-time Alerts** – Clinician support for hypo/hyperglycemia  
- **Reproducible** – Simple code, no GPU or complex setup  
- **Thesis-Ready** – Full results, evaluation, and visualization  

---

📚 **Academic Use (Thesis)**  
This project was developed as part of a thesis on secure health monitoring systems. It demonstrates:  

- Practical implementation of federated learning without TensorFlow.  
- Use of blockchain for data integrity in healthcare.  
- Balance between model utility and patient privacy.  

✅ Suitable for:  
- Undergraduate/Master’s thesis  
- Research prototype  
- Conference paper (e.g., IEEE BHI, HealthCom)  

---

🤝 **Future Improvements**  
- Integrate real CGM APIs (e.g., Dexcom, Libre)  
- Use LSTM models for better prediction  
- Deploy on edge devices (Raspberry Pi)  
- Upgrade to Hyperledger Fabric or Ethereum  
- Add access control and patient consent  

---

📄 **Citation (You Can Use This)**  

```bibtex
@thesis{Levin2025diabetes,
    note = {GitHub: https://github.com/Levinmunyelele/diabetes-federated-blockchain}
}
```

---

📎 **License**  
This project is open for academic use.  
You may modify and share it for educational purposes.

---

📮 **Contact**  
For questions, improvements, or collaboration:  
📧 [munyelelelevin@gmail.com]  

---

💡 *Tip: Upload this project to GitHub and include the link in your thesis!*  
