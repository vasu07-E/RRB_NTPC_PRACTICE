#!/usr/bin/env python3
"""Start the ExamForge static practice site on http://127.0.0.1:8000."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import os
import threading
import webbrowser

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
address = ("127.0.0.1", 8000)
url = f"http://{address[0]}:{address[1]}"
server = ThreadingHTTPServer(address, SimpleHTTPRequestHandler)
print(f"ExamForge is running at {url}")
print("Keep this window open while practising. Press Ctrl+C to stop.")
threading.Timer(0.8, lambda: webbrowser.open(url)).start()
try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nServer stopped.")
finally:
    server.server_close()
