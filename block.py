import hashlib
import json
import time
from datetime import datetime

class Block:
    def __init__(self, index, transactions, timestamp, previous_hash, nonce=0, miner=None):
        self.index = index
        self.transactions = transactions
        self.timestamp = timestamp
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.miner = miner
        self.hash = self.calculate_hash()
        # Calculate size without causing circular reference
        self.size = self._calculate_size()
    
    def _calculate_size(self):
        """Calculate block size without causing circular reference"""
        block_data = json.dumps({
            "index": self.index,
            "transactions": [tx.to_dict() for tx in self.transactions],
            "timestamp": self.timestamp,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce,
            "miner": self.miner,
            "hash": self.hash
        })
        return len(block_data.encode('utf-8'))
    
    def calculate_hash(self):
        """
        Calculate the hash of the block using SHA-256
        """
        block_string = json.dumps({
            "index": self.index,
            "transactions": [tx.to_dict() for tx in self.transactions],
            "timestamp": self.timestamp,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce,
            "miner": self.miner
        }, sort_keys=True)
        
        return hashlib.sha256(block_string.encode()).hexdigest()
    
    def mine_block(self, difficulty, miner_address):
        self.miner = miner_address
        target = "0" * difficulty
        start_time = time.time()
        
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()
        
        mining_time = time.time() - start_time
        print(f"Block {self.index} mined: {self.hash}")
        print(f"Mining time: {mining_time:.2f} seconds")
        return mining_time
    
    def to_dict(self):
        return {
            "index": self.index,
            "transactions": [tx.to_dict() for tx in self.transactions],
            "timestamp": self.timestamp,
            "previous_hash": self.previous_hash,
            "hash": self.hash,
            "nonce": self.nonce,
            "miner": self.miner,
            "size": self.size
        }
    
    @classmethod
    def from_dict(cls, data):
        # Import here to avoid circular imports
        from transaction import Transaction
        
        block = cls(
            data['index'],
            [Transaction.from_dict(tx) for tx in data['transactions']],
            data['timestamp'],
            data['previous_hash'],
            data['nonce'],
            data.get('miner')
        )
        block.hash = data['hash']
        block.size = data.get('size', 0)
        return block
    
    def get_formatted_time(self):
        return datetime.fromtimestamp(self.timestamp).strftime('%Y-%m-%d %H:%M:%S')
    
    def get_transaction_count(self):
        return len(self.transactions)
    
    def __str__(self):
        return f"Block {self.index} [Hash: {self.hash[:10]}..., Previous: {self.previous_hash[:10]}..., Transactions: {len(self.transactions)}]"