# ReconForge 🔥

**ReconForge** is a **professional Pentest Recon Tool** designed to gather information and perform security analysis on websites.  
It is suitable for **Pentesters and cybersecurity professionals** and provides **rich terminal output** and **HTML reports**.

---

## ⚡ Features

- **HTTP Fingerprint** – Analyze headers, X-Powered-By, and status codes  
- **Technology Detection** – Detect CMS, Backend, and Frontend technologies  
- **Port Scanning** – Multi-threaded port scan with banner grabbing  
- **SSL/TLS Analysis** – Check TLS versions, expiration, issuer, and self-signed certificates  
- **WAF Detection** – Detect Web Application Firewalls and their types  
- **DNS Enumeration** – Gather A, AAAA, MX, NS, TXT, CNAME, and reverse lookup records  
- **Database Detection (Basic & Advanced)**  
  - Detect DB type (MySQL, PostgreSQL, MongoDB)  
  - Guess DB version  
  - Check common admin paths  
  - Safe SQL injection fingerprinting for DB detection  
- **HTML Report Generator** – Save professional reports in the `reports/` folder  
- **Rich Terminal Output** – Spinner and colorful tables for better readability  

---

## ⚙️ Requirements

- Python 3.10+  
- Required packages:

```bash
pip install -r requirements.txt

python main.py example.com --http --tech --ports --ssl --waf --dns --db --dbadv --report
