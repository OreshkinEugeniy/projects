from http.server import BaseHTTPRequestHandler, HTTPServer

MESSAGE = "Hello from Effective Mobile!"

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            body = MESSAGE.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        return

if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8080), Handler)
    server.serve_forever()
