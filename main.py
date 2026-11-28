import os
from email import message
from http.server import HTTPServer, BaseHTTPRequestHandler

app_name = os.getenv("APP_NAME", "default name")

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain; charset=utf-8")
        self.end_headers()
        message = f"Hello from Docker! App: {app_name}!"
        self.wfile.write(bytes(message, "utf-8"))

server = HTTPServer(("0.0.0.0", 8080), SimpleHandler)
print("Server started on port 8080")
server.serve_forever()