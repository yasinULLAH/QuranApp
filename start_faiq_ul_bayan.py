#!/usr/bin/env python3
"""
Faiq-ul-Bayan Quran Studio — 1-Click Local Static Server
Run this script inside your Faiq-ul-Bayan folder to auto-load all chunked JSON packs
(data/) and cropped WebP Mushaf pages (pages/) with zero manual file uploads.
"""
import http.server
import os
import socketserver
import threading
import webbrowser

PORT = 8765
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'public, max-age=86400')
        self.send_header('Access-Control-Allow-Origin', '*')
        super().end_headers()

    def log_message(self, format, *args):
        pass

def open_browser():
    webbrowser.open(f"http://127.0.0.1:{PORT}/faiq_ul_bayan_quran_app.html")

if __name__ == '__main__':
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(('127.0.0.1', PORT), QuietHandler) as httpd:
        print(f"Faiq-ul-Bayan Quran Studio running at http://127.0.0.1:{PORT}/faiq_ul_bayan_quran_app.html")
        print("Press Ctrl+C to stop.")
        threading.Timer(0.6, open_browser).start()
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")
