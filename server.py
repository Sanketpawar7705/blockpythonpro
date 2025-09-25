#!/usr/bin/env python3
"""
Simple HTTP server for blockchain without Flask - ENGLISH VERSION
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import time

class BlockchainHandler(BaseHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        # Initialize blockchain in do_GET to avoid circular issues during init
        self.blockchain_initialized = False
        self.blockchain = None
        self.wallets = {}
        super().__init__(*args, **kwargs)
    
    def initialize_blockchain(self):
        """Initialize blockchain on first request"""
        if not self.blockchain_initialized:
            from blockchain import Blockchain
            from wallet import Wallet
            
            self.blockchain = Blockchain(difficulty=3)
            self.wallets = {
                "miner": Wallet("Miner"),
                "alice": Wallet("Alice"),
                "bob": Wallet("Bob")
            }
            
            # Add demo transactions
            self.add_demo_data()
            self.blockchain_initialized = True
    
    def add_demo_data(self):
        from transaction import Transaction
        demo_transactions = [
            Transaction(self.wallets['alice'].address, self.wallets['bob'].address, 25),
            Transaction(self.wallets['bob'].address, self.wallets['alice'].address, 15)
        ]
        for tx in demo_transactions:
            self.blockchain.add_transaction(tx)
    
    def do_GET(self):
        self.initialize_blockchain()
        
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            
            stats = self.blockchain.get_stats()
            html = self.generate_html(stats)
            self.wfile.write(html.encode())
        
        elif self.path == '/api/stats':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            
            stats = self.blockchain.get_stats()
            self.wfile.write(json.dumps(stats).encode())
        
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_POST(self):
        self.initialize_blockchain()
        
        if self.path == '/api/mine':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data)
            
            miner_address = data.get('miner', self.wallets['miner'].address)
            if self.blockchain.mine_pending_transactions(miner_address):
                response = {
                    'message': 'Block mined successfully',
                    'block': self.blockchain.get_latest_block().to_dict()
                }
                self.send_response(200)
            else:
                response = {'message': 'No transactions to mine'}
                self.send_response(400)
            
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(response).encode())
        
        else:
            self.send_response(404)
            self.end_headers()
    
    def generate_html(self, stats):
        # Update wallet balances
        for wallet in self.wallets.values():
            wallet.balance = self.blockchain.get_balance(wallet.address)
        
        return f"""
<!DOCTYPE html>
<html>
<head>
    <title>Blockchain Server</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }}
        .container {{ max-width: 1200px; margin: 0 auto; }}
        .card {{ background: white; padding: 20px; margin: 20px 0; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }}
        .stats-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px; }}
        .stat-item {{ background: #e8f5e8; padding: 15px; border-radius: 8px; text-align: center; }}
        .wallet-item {{ background: #fff3cd; padding: 15px; border-radius: 8px; border-left: 4px solid #ffc107; margin: 10px 0; }}
        .btn {{ background: #007bff; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; margin: 5px; }}
        .btn:hover {{ background: #0056b3; }}
        h1 {{ color: #2c3e50; }}
        h2 {{ color: #34495e; border-bottom: 2px solid #ecf0f1; padding-bottom: 10px; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>⛓️ Blockchain Server</h1>
        
        <div class="card">
            <h2>📊 Blockchain Statistics</h2>
            <div class="stats-grid">
                <div class="stat-item"><strong>Blocks:</strong> {stats['blocks']}</div>
                <div class="stat-item"><strong>Transactions:</strong> {stats['transactions']}</div>
                <div class="stat-item"><strong>Pending TXs:</strong> {stats['pending_transactions']}</div>
                <div class="stat-item"><strong>Difficulty:</strong> {stats['difficulty']}</div>
                <div class="stat-item"><strong>Hashrate:</strong> {stats['network_hashrate']:.2f} H/s</div>
                <div class="stat-item"><strong>Total Size:</strong> {stats['total_size']} bytes</div>
            </div>
        </div>
        
        <div class="card">
            <h2>👛 Wallets</h2>
            {"".join(f'<div class="wallet-item"><strong>{name.capitalize()}:</strong> {wallet.address}<br>Balance: {wallet.balance} coins</div>' 
                    for name, wallet in self.wallets.items())}
        </div>
        
        <div class="card">
            <h2>⚡ Actions</h2>
            <button class="btn" onclick="mineBlock()">⛏️ Mine Block</button>
            <button class="btn" onclick="createTransaction()">💸 Create Transaction</button>
            <button class="btn" onclick="location.reload()">🔄 Refresh</button>
        </div>

        <div class="card">
            <h2>📝 Recent Transactions</h2>
            <div id="transactions">
                <p>No recent transactions. Mine a block to see transactions.</p>
            </div>
        </div>
    </div>
    
    <script>
        async function mineBlock() {{
            const response = await fetch('/api/mine', {{
                method: 'POST',
                headers: {{ 'Content-Type': 'application/json' }},
                body: JSON.stringify({{ miner: "{self.wallets['miner'].address}" }})
            }});
            const result = await response.json();
            alert(result.message);
            location.reload();
        }}

        async function createTransaction() {{
            // Create a simple demo transaction
            const response = await fetch('/api/transactions/new', {{
                method: 'POST',
                headers: {{ 'Content-Type': 'application/json' }},
                body: JSON.stringify({{
                    sender: "{self.wallets['alice'].address}",
                    receiver: "{self.wallets['bob'].address}",
                    amount: Math.floor(Math.random() * 20) + 1
                }})
            }});
            
            if (response.ok) {{
                alert('Transaction created successfully!');
                location.reload();
            }} else {{
                alert('Failed to create transaction');
            }}
        }}

        // Load recent transactions
        async function loadTransactions() {{
            // This would normally fetch from an API endpoint
            const transactions = document.getElementById('transactions');
            transactions.innerHTML = '<p>Loading transactions...</p>';
            
            // Simulate loading
            setTimeout(() => {{
                transactions.innerHTML = `
                    <div style="border: 1px solid #ddd; padding: 10px; margin: 5px; border-radius: 5px;">
                        <strong>From:</strong> {self.wallets['alice'].address.substring(0, 10)}...<br>
                        <strong>To:</strong> {self.wallets['bob'].address.substring(0, 10)}...<br>
                        <strong>Amount:</strong> 25 coins<br>
                        <strong>Status:</strong> Pending
                    </div>
                    <div style="border: 1px solid #ddd; padding: 10px; margin: 5px; border-radius: 5px;">
                        <strong>From:</strong> {self.wallets['bob'].address.substring(0, 10)}...<br>
                        <strong>To:</strong> {self.wallets['alice'].address.substring(0, 10)}...<br>
                        <strong>Amount:</strong> 15 coins<br>
                        <strong>Status:</strong> Pending
                    </div>
                `;
            }}, 1000);
        }}

        // Load transactions when page loads
        window.onload = loadTransactions;
    </script>
</body>
</html>
"""

def run_server():
    server_address = ('', 5000)
    httpd = HTTPServer(server_address, BlockchainHandler)
    print('🌐 Starting Blockchain HTTP server on http://localhost:5000')
    print('⛏️  Available at http://localhost:5000')
    print('🛑 Press Ctrl+C to stop the server')
    httpd.serve_forever()

if __name__ == '__main__':
    run_server()