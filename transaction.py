import hashlib
import json
import time
from datetime import datetime

class Transaction:
    def __init__(self, sender, receiver, amount, timestamp=None, signature=None, transaction_type="transfer", data=None):
        self.sender = sender
        self.receiver = receiver
        self.amount = amount
        self.timestamp = timestamp or time.time()
        self.signature = signature
        self.transaction_type = transaction_type
        self.data = data or {}
        self.transaction_id = self.calculate_hash()
        self.status = "pending"
    
    def calculate_hash(self):
        transaction_string = json.dumps({
            "sender": self.sender,
            "receiver": self.receiver,
            "amount": self.amount,
            "timestamp": self.timestamp,
            "type": self.transaction_type,
            "data": self.data
        }, sort_keys=True)
        
        return hashlib.sha256(transaction_string.encode()).hexdigest()
    
    def to_dict(self):
        return {
            "transaction_id": self.transaction_id,
            "sender": self.sender,
            "receiver": self.receiver,
            "amount": self.amount,
            "timestamp": self.timestamp,
            "type": self.transaction_type,
            "data": self.data,
            "signature": self.signature,
            "status": self.status
        }
    
    @classmethod
    def from_dict(cls, data):
        transaction = cls(
            data['sender'],
            data['receiver'],
            data['amount'],
            data['timestamp'],
            data.get('signature'),
            data.get('type', 'transfer'),
            data.get('data', {})
        )
        transaction.transaction_id = data['transaction_id']
        transaction.status = data.get('status', 'pending')
        return transaction
    
    def get_formatted_time(self):
        return datetime.fromtimestamp(self.timestamp).strftime('%Y-%m-%d %H:%M:%S')
    
    def __str__(self):
        return f"Transaction {self.transaction_id[:10]}...: {self.sender[:10]}... -> {self.receiver[:10]}... ({self.amount})"