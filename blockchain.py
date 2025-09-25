import json
import hashlib
import time
from datetime import datetime

class Blockchain:
    def __init__(self, difficulty=4, block_size_limit=1000000):
        self.chain = [self.create_genesis_block()]
        self.difficulty = difficulty
        self.block_size_limit = block_size_limit
        self.pending_transactions = []
        self.mining_reward = 50
        self.total_supply = 21000000
        self.block_time_history = []
        self.network_hashrate = 0
    
    def create_genesis_block(self):
        from block import Block
        genesis_block = Block(0, [], time.time(), "0", miner="genesis")
        return genesis_block
    
    def get_latest_block(self):
        return self.chain[-1]
    
    def mine_pending_transactions(self, mining_reward_address):
        if not self.pending_transactions:
            print("No transactions to mine")
            return False
        
        from block import Block
        block = Block(
            len(self.chain),
            self.pending_transactions[:],
            time.time(),
            self.get_latest_block().hash
        )
        
        mining_time = block.mine_block(self.difficulty, mining_reward_address)
        self.block_time_history.append(mining_time)
        
        if len(self.block_time_history) > 1:
            avg_block_time = sum(self.block_time_history) / len(self.block_time_history)
            self.network_hashrate = (2 ** self.difficulty) / avg_block_time if avg_block_time > 0 else 0
        
        from transaction import Transaction
        reward_transaction = Transaction(
            "network",
            mining_reward_address,
            self.get_current_mining_reward(),
            transaction_type="reward"
        )
        reward_transaction.status = "confirmed"
        
        self.pending_transactions = [reward_transaction]
        self.chain.append(block)
        
        print(f"Block {block.index} added to chain")
        print(f"Transactions in block: {len(block.transactions)}")
        print(f"Block size: {block.size} bytes")
        
        return True
    
    def get_current_mining_reward(self):
        """Simulate halving every 4 years (every 4 blocks for demo)"""
        halvings = len(self.chain) // 4
        reward = self.mining_reward / (2 ** halvings)
        return max(reward, 0)
    
    def add_transaction(self, transaction):
        """Add a new transaction to pending transactions with validation"""
        if not transaction.sender or not transaction.receiver:
            print("Invalid transaction: missing sender or receiver")
            return False
        
        if transaction.amount <= 0:
            print("Invalid transaction: amount must be positive")
            return False
        
        if transaction.sender != "network":  # Don't check balance for mining rewards
            sender_balance = self.get_balance(transaction.sender)
            if sender_balance < transaction.amount:
                print(f"Insufficient balance: {sender_balance} < {transaction.amount}")
                return False
        
        # Check if transaction already exists in pending
        for pending_tx in self.pending_transactions:
            if pending_tx.transaction_id == transaction.transaction_id:
                print("Transaction already in pending pool")
                return False
        
        # Check if transaction is already in blockchain
        for block in self.chain:
            for existing_tx in block.transactions:
                if existing_tx.transaction_id == transaction.transaction_id:
                    print("Transaction already in blockchain")
                    return False
        
        self.pending_transactions.append(transaction)
        print(f"Transaction added to pending pool: {transaction.transaction_id[:10]}...")
        return True
    
    def get_balance(self, address):
        """Get balance of an address"""
        balance = 0
        
        for block in self.chain:
            for transaction in block.transactions:
                if transaction.sender == address:
                    balance -= transaction.amount
                if transaction.receiver == address:
                    balance += transaction.amount
        
        # Check pending transactions (only subtract, as they're not confirmed yet)
        for transaction in self.pending_transactions:
            if transaction.sender == address and transaction.transaction_type != "reward":
                balance -= transaction.amount
        
        return balance
    
    def get_transaction_history(self, address):
        """Get all transactions for an address"""
        transactions = []
        
        for block in self.chain:
            for transaction in block.transactions:
                if transaction.sender == address or transaction.receiver == address:
                    transactions.append(transaction)
        
        return transactions
    
    def is_chain_valid(self):
        """Validate the integrity of the blockchain"""
        # Check genesis block
        genesis = self.chain[0]
        if genesis.index != 0 or genesis.previous_hash != "0":
            return False
        
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i-1]
            
            # Check if current block hash is valid
            if current_block.hash != current_block.calculate_hash():
                print(f"Invalid block hash at index {current_block.index}")
                return False
            
            # Check if previous hash matches
            if current_block.previous_hash != previous_block.hash:
                print(f"Invalid previous hash at index {current_block.index}")
                return False
            
            # Check if block is mined properly
            if current_block.hash[:self.difficulty] != "0" * self.difficulty:
                print(f"Block not mined properly at index {current_block.index}")
                return False
        
        return True
    
    def get_stats(self):
        """Get blockchain statistics"""
        total_transactions = sum(len(block.transactions) for block in self.chain)
        total_size = sum(block.size for block in self.chain) if self.chain else 0
        
        return {
            "blocks": len(self.chain),
            "transactions": total_transactions,
            "difficulty": self.difficulty,
            "pending_transactions": len(self.pending_transactions),
            "total_size": total_size,
            "avg_block_time": sum(self.block_time_history) / len(self.block_time_history) if self.block_time_history else 0,
            "network_hashrate": self.network_hashrate,
            "current_reward": self.get_current_mining_reward(),
            "total_supply": self.total_supply
        }
    
    def to_dict(self):
        return {
            "chain": [block.to_dict() for block in self.chain],
            "difficulty": self.difficulty,
            "pending_transactions": [tx.to_dict() for tx in self.pending_transactions],
            "mining_reward": self.mining_reward,
            "stats": self.get_stats()
        }
    
    def __str__(self):
        stats = self.get_stats()
        return f"Blockchain: {stats['blocks']} blocks, {stats['transactions']} transactions, {stats['pending_transactions']} pending"