def print_report(domain: str, found_subdomains: list[str]) -> None:
    print("\n========== Subdomain Enumeration Report ==========\n")
    print(f"Target Domain: {domain}\n")

    if found_subdomains:
        print("Found Subdomains:")

        for subdomain in found_subdomains:
            print(f"- {subdomain}")
    else:
        print("No subdomains found.")

    print("\n========== Summary ==========\n")
    print(f"Total Found: {len(found_subdomains)}")
