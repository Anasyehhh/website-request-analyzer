import socket
import time


def measure_tcp_connection(ip, port=8000):

    client = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    try:
        client.settimeout(5)

        start = time.perf_counter()

        client.connect((ip, port))

        end = time.perf_counter()

        tcp_time = (end - start) * 1000

        source = client.getsockname()
        destination = client.getpeername()

        return {
            "Status": "Connected",
            "Source IP": source[0],
            "Source Port": source[1],
            "Destination IP": destination[0],
            "Destination Port": destination[1],
            "TCP Time (ms)": round(tcp_time, 3)
        }

    except ConnectionRefusedError:
        return {"Error": "Connection refused"}

    except socket.timeout:
        return {"Error": "Connection timed out"}

    except OSError as error:
        return {"Error": str(error)}

    finally:
        client.close()


result = measure_tcp_connection("127.0.0.1")

for key, value in result.items():
    print(f"{key} : {value}")