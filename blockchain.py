# blockchain.py
import hashlib
import json
import time
import numpy as np

class HealthBlockchain:
    def __init__(self):
        self.chain = []
        self.pending_transactions = []
        self.new_block(previous_hash="0000")

    def new_block(self, previous_hash=None):
        block = {
            "index": len(self.chain),
            "timestamp": time.time(),
            "transactions": self.pending_transactions.copy(),
            "previous_hash": previous_hash or self.hash(self.chain[-1])
        }
        self.pending_transactions = []
        self.chain.append(block)
        return block

    @staticmethod
    def hash(block):
        return hashlib.sha256(json.dumps(block, sort_keys=True).encode()).hexdigest()

    def add_transaction(self, patient_id, event_type, details):
        self.pending_transactions.append({
            "patient_id": patient_id,
            "event": event_type,
            "details": details,
            "timestamp": time.time()
        })

    def print_chain(self):
        for block in self.chain:
            print(f"\n⛓️ Block {block['index']}")
            print(json.dumps(block, indent=2))

# === Load global model weights ===
w_avg = np.load('models/w_avg.npy')
b_avg = np.load('models/b_avg.npy')[0]

# Hash the model
update_hash = hashlib.sha256(json.dumps(w_avg.tolist() + [b_avg], 
                                        separators=(',', ':')).encode()).hexdigest()

# Initialize blockchain
blockchain = HealthBlockchain()

# Add transaction
blockchain.add_transaction(
    patient_id="P001,P002",
    event_type="model_update",
    details={
        "round": 1,
        "model_hash": update_hash,
        "num_clients": 2,
        "avg_bias": b_avg
    }
)

blockchain.new_block()
print("✅ Blockchain updated with federated model hash")

# Optional: print the chain
# blockchain.print_chain()