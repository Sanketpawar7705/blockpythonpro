#!/usr/bin/env python3
"""
Simple test script to verify the blockchain works without Flask
"""

from blockchain import Blockchain
from transaction import Transaction
from wallet import Wallet

def test_blockchain():
    print("🧪 Testing Blockchain Implementation...")
    
    # Create blockchain
    blockchain = Blockchain(difficulty=3)
    
    # Create wallets
    wallets = {
        "miner": Wallet("Miner"),
        "alice": Wallet("Alice"),
        "bob": Wallet("Bob")
    }
    
    print("👛 Wallet Addresses:")
    for name, wallet in wallets.items():
        print(f"  {name}: {wallet.address}")
    
    # Create some transactions
    print("\n💸 Creating transactions...")
    transactions = [
        Transaction(wallets['alice'].address, wallets['bob'].address, 25),
        Transaction(wallets['bob'].address, wallets['alice'].address, 10),
        Transaction(wallets['alice'].address, wallets['bob'].address, 5)
    ]
    
    for tx in transactions:
        if blockchain.add_transaction(tx):
            print(f"  ✓ Added transaction: {tx.amount} from {tx.sender[:8]}... to {tx.receiver[:8]}...")
        else:
            print(f"  ✗ Failed to add transaction")
    
    # Mine block
    print(f"\n⛏️  Mining block with {len(blockchain.pending_transactions)} transactions...")
    if blockchain.mine_pending_transactions(wallets['miner'].address):
        print("  ✓ Block mined successfully!")
    else:
        print("  ✗ Failed to mine block")
    
    # Check balances
    print("\n💰 Balances after mining:")
    for name, wallet in wallets.items():
        balance = blockchain.get_balance(wallet.address)
        print(f"  {name}: {balance} coins")
    
    # Validate blockchain
    print(f"\n🔍 Blockchain valid: {blockchain.is_chain_valid()}")
    
    # Show blockchain stats
    stats = blockchain.get_stats()
    print(f"\n📊 Blockchain Statistics:")
    for key, value in stats.items():
        print(f"  {key}: {value}")
    
    print("\n✅ Test completed successfully!")

if __name__ == "__main__":
    test_blockchain()