#!/usr/bin/env python
"""
Development script to run both backend and frontend
"""

import subprocess
import webbrowser
import time
import os
from pathlib import Path

print("🚀 Starting Medical PDF Extraction Bot...")

# Start Flask backend
print("\n📘 Starting Flask backend...")
backend_process = subprocess.Popen(
    ['python', '-m', 'backend.app'],
    cwd=Path(__file__).parent
)

# Wait for backend to start
time.sleep(3)

# Open frontend in browser
print("🌐 Opening frontend...")
frontend_path = Path(__file__).parent / 'frontend' / 'index.html'
webbrowser.open(f'file://{frontend_path.absolute()}')

print("\n✅ System running!")
print("📍 Frontend: opened in browser")
print("📍 Backend: http://localhost:5000")
print("\nPress Ctrl+C to stop")

try:
    backend_process.wait()
except KeyboardInterrupt:
    print("\n\n👋 Shutting down...")
    backend_process.terminate()
