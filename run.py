# run.py
import subprocess
import threading
import time
import webbrowser
import os
import sys

def open_browser():
    time.sleep(2)  # wait for server to start
    webbrowser.open('http://localhost:8000')

# Open browser automatically after 2 seconds
t = threading.Thread(target=open_browser)
t.daemon = True
t.start()

# Start daphne server
os.system('python -m daphne -b 0.0.0.0 -p 8000 connecthub.asgi:application')