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

PORTS = [8765, 8766, 8767, 8768]
os.chdir(os.path.dirname(os.path.abspath(__file__)))


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        path = self.path.split('?', 1)[0]
        no_cache = (
            path in ('', '/', '/index.html')
            or path.endswith('.html')
            or path.endswith('/sw.js')
            or path.endswith('/version.json')
            or path.endswith('/pwa-register.js')
            or path.endswith('/manifest.json')
        )
        self.send_header('Cache-Control', 'no-cache' if no_cache else 'public, max-age=86400')
        super().end_headers()

    def log_message(self, format, *args):
        pass


def open_browser(port):
    webbrowser.open(f"http://127.0.0.1:{port}/index.html")


def main():
    httpd = None
    port = None
    for candidate in PORTS:
        try:
            httpd = socketserver.TCPServer(('127.0.0.1', candidate), QuietHandler)
            port = candidate
            break
        except OSError:
            httpd = None
    if httpd is None:
        print(f"Could not start the server on any port: {PORTS}")
        return
    print(f"Faiq-ul-Bayan Quran Studio running at http://127.0.0.1:{port}/index.html")
    print("Press Ctrl+C to stop.")
    threading.Timer(0.6, open_browser, args=(port,)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")


if __name__ == '__main__':
    main()