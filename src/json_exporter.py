import json
from datetime import datetime


def export_json_report(domain: str, found_subdomains: list[str]) -> None:
    filename = "reports/subdomain_report.json"

    report = {
        "target_domain": domain,
        "scan_date": str(datetime.now()),
        "total_found": len(found_subdomains),
        "subdomains": found_subdomains,
    }

    with open(filename, "w") as json_file:
        json.dump(report, json_file, indent=4)

    print(f"JSON report saved to: {filename}")
