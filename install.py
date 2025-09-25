#!/usr/bin/env python3
"""
Installation script for the blockchain project
"""

import os
import sys
import subprocess

def install_flask():
    """Try to install Flask"""
    try:
        print("📦 Attempting to install Flask...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "flask"])
        print("✅ Flask installed successfully!")
        return True
    except Exception as e:
        print(f"❌ Failed to install Flask: {e}")
        print("ℹ️  Using built-in HTTP server instead (no installation required)")
        return False

def main():
    print("🔧 Blockchain Project Setup")
    print("=" * 50)
    
    # Check if Flask is already installed
    try:
        import flask
        print("✅ Flask is already installed!")
    except ImportError:
        print("❌ Flask not found")
        if input("Do you want to install Flask? (y/n): ").lower() == 'y':
            install_flask()
        else:
            print("ℹ️  Using built-in HTTP server (no Flask required)")
    
    # Test if blockchain modules work
    print("\n🧪 Testing blockchain modules...")
    try:
        from blockchain import Blockchain
        from transaction import Transaction
        from wallet import Wallet
        
        # Quick test
        bc = Blockchain()
        wallet = Wallet()
        tx = Transaction(wallet.address, "recipient", 10)
        bc.add_transaction(tx)
        
        print("✅ All blockchain modules working correctly!")
        
    except Exception as e:
        print(f"❌ Error testing modules: {e}")
        return False
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Run 'python test_blockchain.py' to test the blockchain")
    print("2. Run 'python run.py' to start the web server")
    print("3. Open http://localhost:5000 in your browser")
    
    return True

if __name__ == "__main__":
    main()