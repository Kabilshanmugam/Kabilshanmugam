import json
from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        routes = {'/health': {'status': 'ok'}, '/products': [{'id': 1, 'name': 'Notebook', 'price': 99}]}
        body = routes.get(self.path, {'error': 'not found'})
        self.send_response(200 if self.path in routes else 404)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())

if __name__ == '__main__':
    HTTPServer(('0.0.0.0', 8080), Handler).serve_forever()
