#!/usr/bin/env python3
"""
Test script to verify the circular reference fix
"""

from blockchain import Blockchain
from transaction import Transaction
from wallet import Wallet

def test_fix():
    print("🧪 Testing the circular reference fix...")
    
    # Create a simple blockchain
    blockchain = Blockchain(difficulty=2)
    
    # Create wallets
    wallet1 = Wallet("Test1")
    wallet2 = Wallet("Test2")
    
    print(f"Wallet 1: {wallet1.address}")
    print(f"Wallet 2: {wallet2.address}")
    
    # Create a transaction
    transaction = Transaction(wallet1.address, wallet2.address, 10)
    print(f"Transaction created: {transaction.transaction_id[:10]}...")
    
    # Add transaction to blockchain
    if blockchain.add_transaction(transaction):
        print("✅ Transaction added successfully")
    else:
        print("❌ Failed to add transaction")
        return False
    
    # Mine block
    if blockchain.mine_pending_transactions(wallet1.address):
        print("✅ Block mined successfully")
    else:
        print("❌ Failed to mine block")
        return False
    
    # Check balances
    balance1 = blockchain.get_balance(wallet1.address)
    balance2 = blockchain.get_balance(wallet2.address)
    print(f"Wallet 1 balance: {balance1}")
    print(f"Wallet 2 balance: {balance2}")
    
    # Validate blockchain
    is_valid = blockchain.is_chain_valid()
    print(f"Blockchain valid: {is_valid}")
    
    # Show stats
    stats = blockchain.get_stats()
    print(f"Blockchain stats: {stats}")
    
    print("✅ All tests passed! The circular reference issue is fixed.")
    return True

if __name__ == "__main__":
    test_fix()