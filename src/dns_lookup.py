import socket


def subdomain_exists(subdomain: str) -> bool:
    try:
        socket.gethostbyname(subdomain)
        return True

    except socket.gaierror:
        return False
