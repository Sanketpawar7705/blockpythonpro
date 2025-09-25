import hashlib
import json
import secrets
import base64

class Wallet:
    def __init__(self, name="Anonymous"):
        self.name = name
        self.private_key = self.generate_private_key()
        self.public_key = self.generate_public_key()
        self.address = self.generate_address()
        self.balance = 0
    
    def generate_private_key(self):
        return secrets.token_hex(64)
    
    def generate_public_key(self):
        return hashlib.sha256(self.private_key.encode()).hexdigest()
    
    def generate_address(self):
        sha256_hash = hashlib.sha256(self.public_key.encode()).hexdigest()
        ripemd160_hash = hashlib.new('ripemd160', sha256_hash.encode()).hexdigest()
        return f"BC_{ripemd160_hash[:38]}"
    
    def sign_transaction(self, transaction):
        transaction_hash = transaction.calculate_hash()
        first_hash = hashlib.sha256(f"{self.private_key}{transaction_hash}".encode()).hexdigest()
        signature = hashlib.sha256(first_hash.encode()).hexdigest()
        return signature
    
    def verify_signature(self, transaction, signature):
        transaction_hash = transaction.calculate_hash()
        expected_first_hash = hashlib.sha256(f"{self.private_key}{transaction_hash}".encode()).hexdigest()
        expected_signature = hashlib.sha256(expected_first_hash.encode()).hexdigest()
        return signature == expected_signature
    
    def to_dict(self):
        return {
            "name": self.name,
            "address": self.address,
            "public_key": self.public_key,
            "private_key": self.private_key,
            "balance": self.balance
        }
    
    @classmethod
    def from_dict(cls, data):
        wallet = cls(data.get('name', 'Anonymous'))
        wallet.private_key = data['private_key']
        wallet.public_key = data['public_key']
        wallet.address = data['address']
        wallet.balance = data.get('balance', 0)
        return wallet
    
    def get_short_address(self):
        return f"{self.address[:8]}...{self.address[-6:]}"
    
    def __str__(self):
        return f"Wallet {self.name} [Address: {self.get_short_address()}, Balance: {self.balance}]"