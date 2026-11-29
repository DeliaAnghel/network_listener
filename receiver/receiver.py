#Simple HTTP server that prints every message sent to it with POST

import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# Listening port can be changed through the PORT environment variable

PORT = int(os.environ.get("PORT", "8080"))


class Handler(BaseHTTPRequestHandler):


    def do_POST(self):
        # Read exactly as many bytes as the client announced to be sending
        length = int(self.headers.get("Content-Length", 0))
        message = self.rfile.read(length).decode(errors="replace")
        print(f"Received: {message}", flush=True)

        # Send back a short confirmation.
        reply = b"OK\n"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(reply)))
        self.end_headers()
        self.wfile.write(reply)


if __name__ == "__main__":
    # 0.0.0.0 makes the server reachable from other containers
    server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    print(f"Listening on port {PORT}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopping")
    finally:
        server.server_close()
