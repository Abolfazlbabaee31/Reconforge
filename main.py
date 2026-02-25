import argparse
from utils.banner import show_banner
from utils.output import print_section, print_dict
from core.http_fingerprint import HTTPFingerprint
from core.tech_detector import TechDetector
from core.port_scanner import PortScanner

def main():
    parser = argparse.ArgumentParser(description="ReconForge - Pentest Recon Tool")

    parser.add_argument("target", help="Target domain or IP")
    parser.add_argument("--http", action="store_true", help="Run HTTP fingerprint")
    parser.add_argument("--tech", action="store_true", help="Run Technology detection")
    parser.add_argument("--ports", action="store_true", help="Run Port scan")

    args = parser.parse_args()

    show_banner()

    if args.http:
        print_section("HTTP Fingerprint")
        http = HTTPFingerprint(args.target)
        result = http.analyze()
        print_dict(result)

    if args.tech:
        print_section("Technology Detection")
        tech = TechDetector(args.target)
        result = tech.detect()
        print_dict(result)

    if args.ports:
        print_section("Port Scanning")
        scanner = PortScanner(args.target)
        ports = scanner.run()

        if ports:
            for p in ports:
                print_dict(p)
        else:
            print("No open ports detected.")

if __name__ == "__main__":
    main()
