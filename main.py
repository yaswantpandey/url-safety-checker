"""Inspect the structure of an HTTP(S) URL without visiting it."""
import argparse
import ipaddress
import json
import re
from urllib.parse import urlsplit


def inspect(url):
    if any(c.isspace() or not c.isprintable() or c == "\\" for c in url):
        raise ValueError("Whitespace, control characters or backslashes in URL.")
    parts = urlsplit(url)
    if parts.scheme not in ("http", "https") or not parts.hostname:
        raise ValueError("Expected a full HTTP or HTTPS URL.")
    host = parts.hostname.rstrip(".").encode("idna").decode("ascii").lower()
    flags = []
    if parts.scheme != "https":
        flags.append("Unencrypted HTTP")
    if parts.username is not None:
        flags.append("User information before the hostname")
    if parts.port not in (None, 443 if parts.scheme == "https" else 80):
        flags.append("Nonstandard port")
    try:
        ipaddress.ip_address(host)
    except ValueError:
        if len(host) > 253 or not all(re.fullmatch(r"(?!-)[a-z0-9-]{1,63}(?<!-)", label)
                                      for label in host.split(".")):
            raise ValueError("Malformed hostname.") from None
        if any(label.startswith("xn--") for label in host.split(".")):
            flags.append("Internationalized domain, verify spelling")
        if host.count(".") >= 4:
            flags.append("Many subdomains")
        if re.fullmatch(r"[0-9.]+|0x[0-9a-f]+", host):
            flags.append("Numeric hostname")
    else:
        flags.append("IP address instead of domain")
    if len(url) > 200 or url.count("%") > 6:
        flags.append("Long or heavily encoded address")
    return dict(host=host, scheme=parts.scheme, port=parts.port, indicators=flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", nargs="?", default="http://login.example@192.0.2.4/verify")
    print(json.dumps(inspect(parser.parse_args().url), indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        raise SystemExit(f"Error: {error}") from None
    except (EOFError, KeyboardInterrupt):
        raise SystemExit("Cancelled.") from None
