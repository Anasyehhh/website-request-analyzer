import ssl

from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from functools import partial


HOST = "127.0.0.1"
PORT = 8443

BASE_DIR = Path(__file__).resolve().parent

CERT_FILE = BASE_DIR / "certificate" / "certificates" / "server.crt"

KEY_FILE = BASE_DIR / "certificate" / "certificates" / "server.key"

SITE_DIR = BASE_DIR / "demo_site"


def start_https_server():

    handler = partial(
        SimpleHTTPRequestHandler,
        directory=str(SITE_DIR)
    )

    context = ssl.SSLContext(
        ssl.PROTOCOL_TLS_SERVER
    )

    context.minimum_version = ssl.TLSVersion.TLSv1_2

    context.load_cert_chain(
        certfile=CERT_FILE,
        keyfile=KEY_FILE
    )

    with HTTPServer((HOST, PORT), handler) as server:

        server.socket = context.wrap_socket(
            server.socket,
            server_side=True
        )

        print(f"HTTPS server running at https://{HOST}:{PORT}")
        print("Press Ctrl+C to stop")

        try:
            server.serve_forever()

        except KeyboardInterrupt:
            print("\nHTTPS server stopped")


if __name__ == "__main__":
    start_https_server()