"""Validasi input IP address, hostname/domain, dan port."""
import ipaddress
import re


def validate_host(value):
    """Validasi IPv4, IPv6, atau hostname/domain."""
    host = value.strip()
    if not host:
        raise ValueError("Masukkan alamat IP atau domain terlebih dahulu.")

    if host.startswith("[") and host.endswith("]"):
        host = host[1:-1]

    try:
        ipaddress.ip_address(host)
        return host
    except ValueError:
        pass

    if len(host) > 253 or any(ch.isspace() for ch in host):
        raise ValueError("Format IP/domain tidak valid.")

    domain = host[:-1] if host.endswith(".") else host
    labels = domain.split(".")
    label_pattern = re.compile(
        r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?$"
    )
    if not labels or any(not label_pattern.fullmatch(label) for label in labels):
        raise ValueError("Format IP/domain tidak valid.")
    return host


def validate_port(value):
    """Port TCP harus berupa bilangan bulat 1-65535."""
    try:
        port = int(value.strip())
    except (ValueError, AttributeError):
        raise ValueError("Port harus berupa angka.")

    if not 1 <= port <= 65535:
        raise ValueError("Port harus berada di antara 1 sampai 65535.")
    return port
