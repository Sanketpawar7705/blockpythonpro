from flask import Flask, render_template, request, jsonify
import json
import time
from blockchain import Blockchain
from transaction import Transaction
from wallet import Wallet

app = Flask(__name__)
blockchain = Blockchain(difficulty=3)

# Create demo wallets
wallets = {
    "miner": Wallet("Miner"),
    "alice": Wallet("Alice"),
    "bob": Wallet("Bob"),
    "charlie": Wallet("Charlie")
}

@app.route('/')
def index():
    stats = blockchain.get_stats()
    # Update wallet balances
    for wallet in wallets.values():
        wallet.balance = blockchain.get_balance(wallet.address)
    return render_template('index.html', 
                         stats=stats,
                         wallets=wallets,
                         pending_txs=blockchain.pending_transactions)

@app.route('/blocks')
def blocks():
    return render_template('blocks.html', 
                         blocks=blockchain.chain,
                         blockchain=blockchain)

@app.route('/transactions')
def transactions():
    all_transactions = []
    for block in blockchain.chain:
        all_transactions.extend(block.transactions)
    all_transactions.extend(blockchain.pending_transactions)
    return render_template('transactions.html', 
                         transactions=all_transactions)

@app.route('/wallet/<address>')
def wallet(address):
    wallet = next((w for w in wallets.values() if w.address == address), None)
    if wallet:
        balance = blockchain.get_balance(address)
        history = blockchain.get_transaction_history(address)
        return render_template('wallet.html', 
                             wallet=wallet, 
                             balance=balance, 
                             history=history)
    return "Wallet not found", 404

@app.route('/api/transactions/new', methods=['POST'])
def new_transaction():
    data = request.get_json()
    
    required = ['sender', 'receiver', 'amount']
    if not all(k in data for k in required):
        return 'Missing values', 400
    
    transaction = Transaction(
        data['sender'],
        data['receiver'],
        float(data['amount']),
        transaction_type=data.get('type', 'transfer'),
        data=data.get('data', {})
    )
    
    if blockchain.add_transaction(transaction):
        return jsonify(transaction.to_dict()), 201
    else:
        return 'Invalid transaction', 400

@app.route('/api/mine', methods=['POST'])
def mine_block():
    data = request.get_json()
    miner_address = data.get('miner', wallets['miner'].address)
    
    if blockchain.mine_pending_transactions(miner_address):
        return jsonify({
            'message': 'New block mined',
            'block': blockchain.get_latest_block().to_dict(),
            'stats': blockchain.get_stats()
        }), 200
    else:
        return 'No transactions to mine', 400

@app.route('/api/chain', methods=['GET'])
def get_chain():
    return jsonify(blockchain.to_dict()), 200

@app.route('/api/wallets', methods=['GET'])
def get_wallets():
    wallets_data = {name: wallet.to_dict() for name, wallet in wallets.items()}
    for wallet in wallets.values():
        wallet.balance = blockchain.get_balance(wallet.address)
        wallets_data[wallet.name.lower()]['balance'] = wallet.balance
    return jsonify(wallets_data), 200

@app.route('/api/stats', methods=['GET'])
def get_stats():
    return jsonify(blockchain.get_stats()), 200

@app.route('/api/transaction/<tx_id>', methods=['GET'])
def get_transaction(tx_id):
    for tx in blockchain.pending_transactions:
        if tx.transaction_id == tx_id:
            return jsonify(tx.to_dict()), 200
    
    for block in blockchain.chain:
        for tx in block.transactions:
            if tx.transaction_id == tx_id:
                return jsonify(tx.to_dict()), 200
    
    return 'Transaction not found', 404

# Add demo data
def add_demo_data():
    demo_transactions = [
        Transaction(wallets['alice'].address, wallets['bob'].address, 25),
        Transaction(wallets['bob'].address, wallets['charlie'].address, 15),
        Transaction(wallets['charlie'].address, wallets['alice'].address, 10)
    ]
    
    for tx in demo_transactions:
        blockchain.add_transaction(tx)

if __name__ == '__main__':
    add_demo_data()
    
    print("Starting Blockchain Web Server on http://localhost:5000")
    print("Available wallets:")
    for name, wallet in wallets.items():
        print(f"  {name}: {wallet.address}")
        print(f"  Balance: {blockchain.get_balance(wallet.address)}")
    
    app.run(host='0.0.0.0', port=5000, debug=True)