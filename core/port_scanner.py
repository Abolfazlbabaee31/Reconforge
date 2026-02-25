import socket
from concurrent.futures import ThreadPoolExecutor

COMMON_PORTS = [
    21, 22, 25, 53,
    80, 110, 143,
    443, 445,
    3306, 3389,
    8080
]

class PortScanner:

    def __init__(self, target, ports=None):
        self.target = target
        self.ports = ports if ports else COMMON_PORTS
        self.open_ports = []

    def scan_port(self, port):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex((self.target, port))

            if result == 0:
                banner = self.grab_banner(sock)
                self.open_ports.append({
                    "port": port,
                    "banner": banner
                })

            sock.close()
        except:
            pass

    def grab_banner(self, sock):
        try:
            sock.send(b"HEAD / HTTP/1.1\r\n\r\n")
            banner = sock.recv(1024)
            return banner.decode(errors="ignore").strip()
        except:
            return "No banner"

    def run(self):
        with ThreadPoolExecutor(max_workers=50) as executor:
            executor.map(self.scan_port, self.ports)

        return self.open_ports
