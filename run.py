import subprocess
import sys
import os
import time

def run():
    print("Starting FastAPI Backend...")
    # Using python -m uvicorn ensures it uses the same environment
    backend = subprocess.Popen([sys.executable, "-m", "uvicorn", "backend.main:app", "--host", "127.0.0.1", "--port", "8000"])
    
    time.sleep(3) # Wait for backend to be ready
    
    print("Starting Streamlit Frontend...")
    frontend = subprocess.Popen([sys.executable, "-m", "streamlit", "run", "frontend/app.py"])
    
    try:
        backend.wait()
        frontend.wait()
    except KeyboardInterrupt:
        print("\nShutting down processes...")
        backend.terminate()
        frontend.terminate()
        backend.wait()
        frontend.wait()
        print("Shutdown complete.")

if __name__ == "__main__":
    run()
