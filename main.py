import argparse
from utils.banner import show_banner
from utils.output import print_section, print_dict, run_with_spinner
from utils.report_generator import ReportGenerator

from core.http_fingerprint import HTTPFingerprint
from core.tech_detector import TechDetector
from core.port_scanner import PortScanner
from core.ssl_analyzer import SSLAnalyzer
from core.waf_detector import WAFDetector
from core.dns_enum import DNSEnum
from core.db_detector import DBDetector
from core.db_detector_advanced import DBDetectorAdvanced

def main():
    parser = argparse.ArgumentParser(description="ReconForge - Pentest Recon Tool")
    parser.add_argument("target", help="Target domain or IP")
    parser.add_argument("--http", action="store_true", help="Run HTTP fingerprint")
    parser.add_argument("--tech", action="store_true", help="Run Technology detection")
    parser.add_argument("--ports", action="store_true", help="Run Port scan")
    parser.add_argument("--ssl", action="store_true", help="Run SSL analysis")
    parser.add_argument("--waf", action="store_true", help="Run WAF detection")
    parser.add_argument("--dns", action="store_true", help="Run DNS enumeration")
    parser.add_argument("--db", action="store_true", help="Detect database type and version")
    parser.add_argument("--dbadv", action="store_true", help="Advanced Database Detection (SQL fingerprint + admin paths)")
    parser.add_argument("--report", action="store_true", help="Generate HTML report after scanning")

    args = parser.parse_args()
    show_banner()

    report = ReportGenerator(args.target)

    # HTTP
    if args.http:
        print_section("HTTP Fingerprint")
        result = run_with_spinner("Running HTTP Fingerprint...", HTTPFingerprint(args.target).analyze)
        print_dict(result)
        if args.report: report.add_section("HTTP Fingerprint", result)

    # Tech
    if args.tech:
        print_section("Technology Detection")
        result = run_with_spinner("Running Tech Detection...", TechDetector(args.target).detect)
        print_dict(result)
        if args.report: report.add_section("Technology Detection", result)

    # Port
    if args.ports:
        print_section("Port Scanning")
        result = run_with_spinner("Scanning Ports...", PortScanner(args.target).run)
        if result:
            for p in result:
                print_dict(p)
            if args.report:
                # Combine ports into dict
                port_dict = {f"Port {p['port']}": p['banner'] for p in result}
                report.add_section("Port Scanning", port_dict)
        else:
            print("No open ports detected.")

    # SSL
    if args.ssl:
        print_section("SSL/TLS Analysis")
        result = run_with_spinner("Analyzing SSL/TLS...", SSLAnalyzer(args.target).analyze)
        print_dict(result)
        if args.report: report.add_section("SSL/TLS Analysis", result)

    # WAF
    if args.waf:
        print_section("WAF Detection")
        result = run_with_spinner("Detecting WAF...", WAFDetector(args.target).detect)
        print_dict(result)
        if args.report: report.add_section("WAF Detection", result)

    # DNS
    if args.dns:
        print_section("DNS Enumeration")
        result = run_with_spinner("Enumerating DNS...", DNSEnum(args.target).enumerate)
        print_dict(result)
        if args.report: report.add_section("DNS Enumeration", result)

    # DB Basic
    if args.db:
        print_section("Database Detection")
        result = run_with_spinner("Detecting Database...", DBDetector(args.target).detect)
        print_dict(result)
        if args.report: report.add_section("Database Detection", result)

    # DB Advanced
    if args.dbadv:
        print_section("Advanced Database Detection")
        result = run_with_spinner("Running Advanced DB Detection...", DBDetectorAdvanced(args.target).detect)
        print_dict(result)
        if args.report: report.add_section("Advanced Database Detection", result)

    # Generate report
    if args.report:
        filename = report.generate_html()
        print_section("Report Generated")
        print(f"[bold green]HTML report saved as:[/bold green] {filename}")

if __name__ == "__main__":
    main()