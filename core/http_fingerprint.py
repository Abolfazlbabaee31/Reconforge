import requests

class HTTPFingerprint:

    def __init__(self, target):
        if not target.startswith("http"):
            target = "http://" + target
        self.target = target

    def analyze(self):
        result = {}
        try:
            response = requests.get(self.target, timeout=5)
            headers = response.headers

            result["Status Code"] = response.status_code
            result["Server"] = headers.get("Server", "Unknown")
            result["X-Powered-By"] = headers.get("X-Powered-By", "Unknown")

        except Exception as e:
            result["Error"] = str(e)

        return result
