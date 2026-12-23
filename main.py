from http.server import SimpleHTTPRequestHandler, HTTPServer
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
HTTPServer(('0.0.0.0', 10000), SimpleHTTPRequestHandler).serve_forever()
