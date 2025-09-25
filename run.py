#!/usr/bin/env python3
"""
Run script for the blockchain - chooses the best available server
"""

import sys

def try_flask():
    try:
        from flask import Flask
        from app import app
        print("🚀 Starting Flask server...")
        app.run(host='0.0.0.0', port=5000, debug=True)
        return True
    except ImportError:
        print("❌ Flask not installed, using built-in HTTP server")
        return False
    except Exception as e:
        print(f"❌ Flask error: {e}, using built-in HTTP server")
        return False

def use_builtin_server():
    from server import run_server
    run_server()

if __name__ == "__main__":
    print("🤖 Starting Blockchain Server...")
    print("1. Trying Flask server...")
    
    if not try_flask():
        print("2. Falling back to built-in HTTP server...")
        use_builtin_server()