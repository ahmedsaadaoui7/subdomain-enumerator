import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from enumerator import enumerate_subdomains
from dns_lookup import subdomain_exists


def test_known_subdomain_exists():
    assert subdomain_exists("www.google.com") is True


def test_fake_subdomain_does_not_exist():
    assert subdomain_exists("notarealsubdomain123456.google.com") is False


def test_enumerator_returns_list():
    result = enumerate_subdomains("google.com")

    assert isinstance(result, list)
