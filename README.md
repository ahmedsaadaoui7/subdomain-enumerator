# Subdomain Enumerator

A Python reconnaissance tool that discovers valid subdomains for a target domain using DNS lookups and a built-in wordlist.

This project is part of my cybersecurity learning roadmap. It focuses on reconnaissance, DNS lookups, automation, reporting, and clean Python project structure.

---

## Features

- Enumerate subdomains from a wordlist
- Check if subdomains resolve through DNS
- Clean terminal report
- Markdown report generation
- JSON report generation
- Unit tests with pytest
- Modular Python architecture

---

## Technologies Used

- Python 3
- socket
- JSON
- Markdown
- Pytest
- Git

---

## Usage

```bash
python3 src/main.py <domain>
```

Example:

```bash
python3 src/main.py github.com
```

---

## Example Output

```text
========== Subdomain Enumeration Report ==========

Target Domain: github.com

Found Subdomains:
- www.github.com
- api.github.com
- blog.github.com
- test.github.com
- docs.github.com

========== Summary ==========

Total Found: 5
```

---

## Reports

The tool generates:

```text
reports/subdomain_report.md
reports/subdomain_report.json
```

---

## Run Tests

```bash
pytest
```

---

## Future Improvements

- Load wordlists from external files
- Add larger subdomain wordlists
- Add multithreading
- Resolve and display IP addresses
- Export CSV reports
- Add wildcard DNS detection
- Add HTTP status checks for discovered subdomains

---

## Author

Ahmed Saadaoui

Cybersecurity Student  
Python Automation  
Future SOC Analyst / Penetration Tester
