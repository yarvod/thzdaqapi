import socket
import time
from datetime import datetime

host = "169.254.190.83"
port = 9876


def run_stream(hostname: str = host, host_port: int = port, iterations: int = 1000) -> int:
    errors = 0
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((hostname, host_port))
        command = "BIAS:DEV4:CURR?".encode()
        sock.settimeout(2)
        for _ in range(1, iterations + 1):
            time.sleep(0.1)
            sock.send(command)
            time.sleep(0.05)
            response = sock.recv(1024).decode("ISO-8859-1").rstrip()
            print(f"[{datetime.now()}]Resp: {response}")
            if "ERROR" in response:
                errors += 1
    return errors


if __name__ == "__main__":
    print(f"Errors: {run_stream()}")


# 0: 3.7%
# 0.05: 2%
# 0.05 + 0.1 cycle: 1.8%
# 0.1: 2.6%
