#!/usr/bin/env python3
"""
Simple HTTP server for serving the dashboard locally.
Run with: python serve.py
Then open: http://localhost:8000/src/dashboard.html
"""

import http.server
import socketserver
import webbrowser
import os

PORT = 8000

os.chdir(os.path.dirname(os.path.abspath(__file__)))

Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    url = f"http://localhost:{PORT}/src/dashboard.html"
    print(f"Servidor iniciado en {url}")
    print("Presiona Ctrl+C para detener")

    # Open browser automatically
    webbrowser.open(url)

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido")