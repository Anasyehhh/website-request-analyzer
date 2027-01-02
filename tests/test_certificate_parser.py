import pytest

from datetime import datetime, timedelta, timezone

from certificate_parser import parse_certificate


FIXED_TIME = datetime(
    2027, 1, 2, 12, 0, 0,
    tzinfo=timezone.utc
)


def create_certificate(days_remaining):

    start_date = FIXED_TIME - timedelta(days=30)

    expiry_date = FIXED_TIME + timedelta(
        days=days_remaining
    )

    return {
        "subject": (
            (("commonName", "localhost"),),
            (("organizationName", "Cybersecurity Lab"),),
            (("countryName", "IN"),)
        ),

        "issuer": (
            (("commonName", "localhost"),),
        ),

        "version": 3,

        "serialNumber": "123456789",

        "notBefore": start_date.strftime(
            "%b %d %H:%M:%S %Y GMT"
        ),

        "notAfter": expiry_date.strftime(
            "%b %d %H:%M:%S %Y GMT"
        ),

        "subjectAltName": (
            ("DNS", "localhost"),
            ("IP Address", "127.0.0.1")
        )
    }
def test_valid_certificate():

    certificate = create_certificate(30)

    result = parse_certificate(
        certificate,
        current_time=FIXED_TIME
    )

    assert result["Expiry Status"] == "Valid"

    assert result["Days Remaining"] == 30    
