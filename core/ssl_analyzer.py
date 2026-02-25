import socket
import ssl
from datetime import datetime

class SSLAnalyzer:

    def __init__(self, target):
        self.target = target.replace("http://", "").replace("https://", "").split("/")[0]

    def analyze(self):
        result = {}

        try:
            context = ssl.create_default_context()
            with socket.create_connection((self.target, 443), timeout=5) as sock:
                with context.wrap_socket(sock, server_hostname=self.target) as ssock:

                    cert = ssock.getpeercert()
                    tls_version = ssock.version()

                    result["TLS Version"] = tls_version
                    result["Issuer"] = dict(x[0] for x in cert["issuer"])
                    result["Subject"] = dict(x[0] for x in cert["subject"])

                    not_before = datetime.strptime(cert["notBefore"], "%b %d %H:%M:%S %Y %Z")
                    not_after = datetime.strptime(cert["notAfter"], "%b %d %H:%M:%S %Y %Z")

                    result["Valid From"] = not_before
                    result["Expiration Date"] = not_after
                    result["Expired"] = datetime.utcnow() > not_after
                    result["Days Remaining"] = (not_after - datetime.utcnow()).days

                    # Self-signed detection
                    result["Self Signed"] = result["Issuer"] == result["Subject"]

        except Exception as e:
            result["Error"] = str(e)

        return result
