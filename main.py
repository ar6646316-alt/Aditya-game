import os
from http.server import HTTPServer, SimpleHTTPRequestHandler

port = int(os.environ.get("PORT", 10000))
HTTPServer(('0.0.0.0', port), SimpleHTTPRequestHandler).serve_forever()
