from datetime import datetime


def generate_markdown_report(domain: str, found_subdomains: list[str]) -> None:
    filename = "reports/subdomain_report.md"

    with open(filename, "w") as report:
        report.write("# Subdomain Enumeration Report\n\n")
        report.write(f"**Target Domain:** {domain}\n\n")
        report.write(f"**Scan Date:** {datetime.now()}\n\n")

        report.write("## Found Subdomains\n\n")

        if found_subdomains:
            for subdomain in found_subdomains:
                report.write(f"- {subdomain}\n")
        else:
            report.write("No subdomains found.\n")

        report.write("\n## Summary\n\n")
        report.write(f"- Total Found: {len(found_subdomains)}\n")

    print(f"Markdown report saved to: {filename}")
