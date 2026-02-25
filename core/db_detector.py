import requests
import re

class DBDetector:

    def __init__(self, target):
        if not target.startswith("http"):
            target = "http://" + target
        self.target = target

    def detect(self):
        result = {"Database": "Unknown", "Version": "Unknown"}

        try:
            response = requests.get(self.target, timeout=5)
            headers = response.headers
            html = response.text.lower()

            # --- Header based ---
            x_powered = headers.get("X-Powered-By", "").lower()
            if "php" in x_powered:
                result["Database"] = "MySQL / MariaDB"
            if "asp.net" in x_powered:
                result["Database"] = "MS SQL Server"
            if "django" in x_powered:
                result["Database"] = "PostgreSQL or SQLite"
            if "laravel" in x_powered:
                result["Database"] = "MySQL / MariaDB"

            # --- HTML / Error detection ---
            if re.search(r"mysql", html):
                result["Database"] = "MySQL"
                version_match = re.search(r"version\s*[:=]\s*([\d\.]+)", html)
                if version_match:
                    result["Version"] = version_match.group(1)

            if re.search(r"postgresql", html):
                result["Database"] = "PostgreSQL"
                version_match = re.search(r"version\s*[:=]\s*([\d\.]+)", html)
                if version_match:
                    result["Version"] = version_match.group(1)

            if re.search(r"mongodb", html):
                result["Database"] = "MongoDB"
                version_match = re.search(r"version\s*[:=]\s*([\d\.]+)", html)
                if version_match:
                    result["Version"] = version_match.group(1)

            # --- URL / Admin hints ---
            for keyword, db in [("phpmyadmin", "MySQL"), ("adminer", "MySQL"), ("mongo", "MongoDB")]:
                if keyword in html:
                    result["Database"] = db

        except Exception as e:
            result["Error"] = str(e)

        return result
