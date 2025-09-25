import socket
import threading
import json
import time

class NetworkNode:
    def __init__(self, host='localhost', port=5000, peers=None):
        self.host = host
        self.port = port
        self.peers = peers or []
        self.blockchain = None
        self.running = False
        self.server_socket = None
    
    def start_server(self):
        """
        Start the network server
        """
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server_socket.bind((self.host, self.port))
        self.server_socket.listen(5)
        
        self.running = True
        print(f"Node started on {self.host}:{self.port}")
        
        while self.running:
            try:
                client_socket, address = self.server_socket.accept()
                threading.Thread(target=self.handle_client, args=(client_socket,)).start()
            except:
                break
    
    def handle_client(self, client_socket):
        """
        Handle incoming client connections
        """
        try:
            data = client_socket.recv(4096).decode()
            if data:
                message = json.loads(data)
                self.process_message(message, client_socket)
        except:
            pass
        finally:
            client_socket.close()
    
    def process_message(self, message, client_socket):
        """
        Process incoming messages
        """
        message_type = message.get('type')
        
        if message_type == 'new_block':
            block_data = message.get('block')
            # Process new block
            pass
        
        elif message_type == 'new_transaction':
            transaction_data = message.get('transaction')
            # Process new transaction
            pass
        
        elif message_type == 'request_chain':
            # Send entire blockchain
            chain_data = self.blockchain.to_dict()
            response = {
                'type': 'chain_response',
                'chain': chain_data
            }
            client_socket.send(json.dumps(response).encode())
    
    def connect_to_peer(self, peer_host, peer_port):
        """
        Connect to another peer
        """
        try:
            client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client_socket.connect((peer_host, peer_port))
            self.peers.append((peer_host, peer_port))
            return True
        except:
            return False
    
    def broadcast_message(self, message):
        """
        Broadcast message to all peers
        """
        for peer_host, peer_port in self.peers:
            try:
                client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                client_socket.connect((peer_host, peer_port))
                client_socket.send(json.dumps(message).encode())
                client_socket.close()
            except:
                continue
    
    def stop(self):
        """
        Stop the network node
        """
        self.running = False
        if self.server_socket:
            self.server_socket.close()