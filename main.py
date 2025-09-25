#!/usr/bin/env python3
"""
Main application to demonstrate the blockchain implementation
"""

import time
from blockchain import Blockchain
from transaction import Transaction
from wallet import Wallet

def main():
    print("=== Blockchain Implementation ===")
    print("Creating blockchain...")
    
    # Create blockchain
    blockchain = Blockchain(difficulty=2)
    
    # Create wallets
    print("Creating wallets...")
    wallet1 = Wallet()
    wallet2 = Wallet()
    
    print(f"Wallet 1 Address: {wallet1.address}")
    print(f"Wallet 2 Address: {wallet2.address}")
    
    # Create some transactions
    print("\nCreating transactions...")
    transaction1 = Transaction(wallet1.address, wallet2.address, 50)
    transaction2 = Transaction(wallet2.address, wallet1.address, 25)
    
    # Add transactions to blockchain
    blockchain.add_transaction(transaction1)
    blockchain.add_transaction(transaction2)
    
    print(f"Pending transactions: {len(blockchain.pending_transactions)}")
    
    # Mine block
    print("\nMining block...")
    blockchain.mine_pending_transactions(wallet1.address)
    
    # Check balances
    print(f"\nWallet 1 balance: {blockchain.get_balance(wallet1.address)}")
    print(f"Wallet 2 balance: {blockchain.get_balance(wallet2.address)}")
    
    # Validate blockchain
    print(f"\nBlockchain valid: {blockchain.is_chain_valid()}")
    
    # Display blockchain
    print("\nBlockchain:")
    for block in blockchain.chain:
        print(f"Block {block.index}: {block.hash[:20]}...")
        print(f"  Previous: {block.previous_hash[:20]}...")
        print(f"  Transactions: {len(block.transactions)}")
        print(f"  Nonce: {block.nonce}")
        print()
    
    # Test adding another block
    print("Adding more transactions...")
    transaction3 = Transaction(wallet1.address, wallet2.address, 10)
    blockchain.add_transaction(transaction3)
    blockchain.mine_pending_transactions(wallet2.address)
    
    print(f"Wallet 1 balance: {blockchain.get_balance(wallet1.address)}")
    print(f"Wallet 2 balance: {blockchain.get_balance(wallet2.address)}")
    print(f"Blockchain valid: {blockchain.is_chain_valid()}")
    
    print("Demo completed successfully!")

if __name__ == "__main__":
    main()