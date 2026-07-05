import sys

from enumerator import enumerate_subdomains
from reporter import print_report
from report_generator import generate_markdown_report
from json_exporter import export_json_report


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 src/main.py <domain>")
        print("Example: python3 src/main.py google.com")
        return

    domain = sys.argv[1]

    found = enumerate_subdomains(domain)

    print_report(domain, found)

    generate_markdown_report(domain, found)
    export_json_report(domain, found)

if __name__ == "__main__":
    main()
