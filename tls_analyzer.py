import socket
import ssl
import time

from pathlib import Path
from certificate_parser import parse_certificate


HOST = "127.0.0.1"
PORT = 8443
HOSTNAME = "localhost"

BASE_DIR = Path(__file__).resolve().parent

CERT_FILE = (
    BASE_DIR / "certificate" / "certificates" / "server.crt"
)


def analyze_tls():

    try:
        # Create SSL context
        context = ssl.create_default_context(
            cafile=CERT_FILE
        )

        # Establish TCP connection
        with socket.create_connection(
            (HOST, PORT),
            timeout=5
        ) as tcp_socket:

            print("TCP connection established")

            # Wrap TCP socket with TLS
            with context.wrap_socket(
                tcp_socket,
                server_hostname=HOSTNAME,
                do_handshake_on_connect=False
            ) as tls_socket:

                # Start TLS handshake timer
                start = time.perf_counter()

                tls_socket.do_handshake()

                end = time.perf_counter()

                # Calculate TLS handshake time
                tls_time = (end - start) * 1000

                # Extract cipher information
                cipher = tls_socket.cipher()

                # Extract certificate
                certificate = tls_socket.getpeercert()

                # Parse certificate information
                certificate_info = parse_certificate(certificate)

                # Return analysis results
                return {
                    "TLS Status": "Successful",
                    "TLS Version": tls_socket.version(),
                    "Cipher Suite": cipher[0],
                    "Cipher Bits": cipher[2],
                    "TLS Time (ms)": round(tls_time, 3),
                    "Certificate Verification": "Successful",
                    "Certificate": certificate_info
                }

    except FileNotFoundError as error:
        return {
            "Error": str(error)
        }

    except ssl.SSLCertVerificationError as error:
        return {
            "Certificate Error": str(error)
        }

    except ssl.SSLError as error:
        return {
            "TLS Error": str(error)
        }

    except ConnectionRefusedError:
        return {
            "Error": "Connection refused"
        }

    except socket.timeout:
        return {
            "Error": "Connection timed out"
        }

    except OSError as error:
        return {
            "Error": str(error)
        }


if __name__ == "__main__":

    result = analyze_tls()

    print("\n========== TLS INFORMATION ==========\n")

    for key, value in result.items():

        if key != "Certificate":
            print(f"{key:<25} : {value}")

    if "Certificate" in result:

        print("\n======= CERTIFICATE INFORMATION =======\n")

        for key, value in result["Certificate"].items():

            if isinstance(value, list):
                value = ", ".join(value)

            print(f"{key:<25} : {value}")