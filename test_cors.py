#!/usr/bin/env python3
"""
A simple script to test CORS by making requests to the API
"""
import requests
import sys
from http.server import HTTPServer, SimpleHTTPRequestHandler
import threading
import webbrowser
import time
import os

def test_direct_api_connection():
    """Test direct connection to the API"""
    try:
        response = requests.get('http://localhost:8000/health')
        print("\n--- Direct API Connection Test ---")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error connecting directly to API: {e}")
        return False

def start_http_server():
    """Start a simple HTTP server to serve the CORS test HTML file"""
    os.chdir('/Users/pranavikasanvi/code/nexa-api')
    server_address = ('', 3000)
    httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)
    
    def serve_forever():
        print("\n--- Starting test HTTP server on http://localhost:3000 ---")
        print("Access the CORS test page at: http://localhost:3000/cors_test.html")
        httpd.serve_forever()
    
    thread = threading.Thread(target=serve_forever)
    thread.daemon = True
    thread.start()
    
    # Open the browser
    time.sleep(1)
    webbrowser.open('http://localhost:3000/cors_test.html')
    
    return httpd

if __name__ == "__main__":
    if not test_direct_api_connection():
        print("Failed to connect to the API. Make sure it's running on http://localhost:8000")
        sys.exit(1)
    
    print("\nAPI is accessible. Now testing CORS...")
    httpd = start_http_server()
    
    try:
        # Keep the script running
        print("\nPress Ctrl+C to stop the test server")
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopping test server...")
        httpd.shutdown()
