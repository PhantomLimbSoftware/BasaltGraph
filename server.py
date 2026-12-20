#!/usr/bin/env python3
"""Basalt EQ server — serves the EQ page and proxies Basalt /metrics + /slots.

Basalt sends no CORS headers, so the page must be same-origin with the
metrics endpoint; this tiny stdlib server provides both.
"""
import json
import os
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

BASALT = 'http://127.0.0.1:11436'
PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'index.html')
PORT = 8452


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split('?')[0]
        if path in ('/metrics', '/slots'):
            try:
                with urllib.request.urlopen(BASALT + path, timeout=5) as r:
                    body = r.read()
                self._send(200, 'application/json', body)
            except Exception as e:
                msg = json.dumps({'error': str(e)}).encode()
                self._send(502, 'application/json', msg)
        elif path in ('/', '/index.html'):
            try:
                with open(PAGE, 'rb') as f:
                    body = f.read()
                self._send(200, 'text/html; charset=utf-8', body)
            except FileNotFoundError:
                self.send_error(404)
        else:
            self.send_error(404)

    def _send(self, code, ctype, body):
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == '__main__':
    srv = ThreadingHTTPServer(('127.0.0.1', PORT), Handler)
    print('Basalt EQ on http://localhost:%d/' % PORT)
    srv.serve_forever()