import requests

class WAFDetector:

    def __init__(self, target):
        if not target.startswith("http"):
            target = "http://" + target
        self.target = target

    def detect(self):
        result = {
            "Detected": False,
            "WAF Type": "Unknown"
        }

        try:
            response = requests.get(self.target, timeout=5)
            headers = response.headers

            # Cloudflare
            if "cloudflare" in headers.get("Server", "").lower():
                result["Detected"] = True
                result["WAF Type"] = "Cloudflare"

            if "cf-ray" in headers:
                result["Detected"] = True
                result["WAF Type"] = "Cloudflare"

            # Sucuri
            if "sucuri" in headers.get("Server", "").lower():
                result["Detected"] = True
                result["WAF Type"] = "Sucuri"

            # Akamai
            if "akamai" in headers.get("Server", "").lower():
                result["Detected"] = True
                result["WAF Type"] = "Akamai"

            # ModSecurity
            test_url = self.target + "/?id=' OR 1=1 --"
            test_response = requests.get(test_url, timeout=5)

            if test_response.status_code == 403:
                result["Detected"] = True
                if result["WAF Type"] == "Unknown":
                    result["WAF Type"] = "Generic WAF (403 behavior)"

        except Exception as e:
            result["Error"] = str(e)

        return result
