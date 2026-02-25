import requests
import re

class TechDetector:

    def __init__(self, target):
        if not target.startswith("http"):
            target = "http://" + target
        self.target = target

    def detect(self):
        result = {
            "CMS": [],
            "Backend": [],
            "Frontend": []
        }

        try:
            response = requests.get(self.target, timeout=5)
            headers = response.headers
            html = response.text.lower()

            # --- Backend detection ---
            if "php" in headers.get("X-Powered-By", "").lower():
                result["Backend"].append("PHP")

            if "asp.net" in headers.get("X-Powered-By", "").lower():
                result["Backend"].append("ASP.NET")

            if "django" in html:
                result["Backend"].append("Django")

            if "laravel" in html:
                result["Backend"].append("Laravel")

            # --- CMS detection ---
            if "wp-content" in html or "wordpress" in html:
                result["CMS"].append("WordPress")

            if "joomla" in html:
                result["CMS"].append("Joomla")

            if "drupal" in html:
                result["CMS"].append("Drupal")

            # --- Frontend detection ---
            if "react" in html:
                result["Frontend"].append("React")

            if "vue" in html:
                result["Frontend"].append("Vue")

            if "angular" in html:
                result["Frontend"].append("Angular")

        except Exception as e:
            return {"Error": str(e)}

        return result
