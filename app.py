import os
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

HOLA_URL = os.environ.get("HOLA_URL", "http://ms-hola:8000")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status = 200
        if self.path == "/live":
            body = "OK\n"
        elif self.path == "/saludo":
            try:
                with urllib.request.urlopen(HOLA_URL + "/", timeout=3) as resp:
                    hola = resp.read().decode("utf-8").strip()
                body = f"{hola} desde ms-hola + Chao desde ms-chao\n"
            except Exception as e:
                status = 502
                body = f"Error llamando a ms-hola ({HOLA_URL}): {e}\n"
        else:
            body = "Chao\n"
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def main():
    port = int(os.environ.get("PORT", "8000"))
    server = HTTPServer(("0.0.0.0", port), Handler)
    print(f"ms-chao escuchando en el puerto {port}, HOLA_URL={HOLA_URL}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()