"""Validate the explicitly supplied bootstrap firewall address before provisioning."""

import ipaddress
import os
import sys


def validate_client_ip(value):
    try:
        address = ipaddress.IPv4Address(value)
    except ipaddress.AddressValueError:
        raise ValueError("Set SQL_CLIENT_IP to your public IPv4 address") from None
    if not address.is_global:
        raise ValueError("SQL_CLIENT_IP must be one public IPv4 address, not a private or wildcard address")


if __name__ == "__main__":
    try:
        validate_client_ip(os.environ.get("SQL_CLIENT_IP", ""))
    except ValueError as error:
        print(str(error), file=sys.stderr)
        sys.exit(1)
