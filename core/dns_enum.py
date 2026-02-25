import dns.resolver
import socket

class DNSEnum:

    def __init__(self, target):
        self.target = target.replace("http://", "").replace("https://", "").split("/")[0]

    def resolve_record(self, record_type):
        try:
            answers = dns.resolver.resolve(self.target, record_type)
            return [r.to_text() for r in answers]
        except:
            return []

    def reverse_lookup(self, ip):
        try:
            return socket.gethostbyaddr(ip)[0]
        except:
            return None

    def enumerate(self):
        result = {}

        result["A"] = self.resolve_record("A")
        result["AAAA"] = self.resolve_record("AAAA")
        result["MX"] = self.resolve_record("MX")
        result["NS"] = self.resolve_record("NS")
        result["TXT"] = self.resolve_record("TXT")
        result["CNAME"] = self.resolve_record("CNAME")

        if result["A"]:
            result["Reverse Lookup"] = self.reverse_lookup(result["A"][0])

        return result
