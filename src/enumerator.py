from dns_lookup import subdomain_exists


WORDLIST = [
    "www",
    "mail",
    "api",
    "blog",
    "vpn",
    "dev",
    "test",
    "docs",
]


def enumerate_subdomains(domain: str) -> list[str]:
    found_subdomains = []

    for word in WORDLIST:
        subdomain = f"{word}.{domain}"

        if subdomain_exists(subdomain):
            found_subdomains.append(subdomain)

    return found_subdomains
