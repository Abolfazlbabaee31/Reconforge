from datetime import datetime
import os

class ReportGenerator:
    def __init__(self, target):
        self.target = target
        self.sections = []

        # مطمئن شدن که پوشه reports وجود دارد
        os.makedirs("reports", exist_ok=True)

    def add_section(self, title, data):
        self.sections.append({"title": title, "data": data})

    def generate_html(self):
        now = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")
        html = f"""
        <html>
        <head>
            <title>ReconForge Report - {self.target}</title>
            <style>
                body {{ font-family: Arial, sans-serif; background: #1e1e1e; color: #cfcfcf; }}
                h2 {{ color: #00ffff; }}
                table {{ border-collapse: collapse; width: 80%; margin-bottom: 20px; }}
                th, td {{ border: 1px solid #555; padding: 8px; text-align: left; }}
                th {{ background-color: #333; }}
                tr:nth-child(even) {{ background-color: #2b2b2b; }}
            </style>
        </head>
        <body>
            <h1>ReconForge Report - {self.target}</h1>
            <p>Generated at {now}</p>
        """
        for sec in self.sections:
            html += f"<h2>{sec['title']}</h2><table>"
            for key, value in sec['data'].items():
                html += f"<tr><th>{key}</th><td>{value}</td></tr>"
            html += "</table>"
        html += "</body></html>"

        # ذخیره داخل reports/
        filename = f"reports/report_{self.target.replace('.', '_')}.html"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(html)
        return filename