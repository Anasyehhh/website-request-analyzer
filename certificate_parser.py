import ssl

from datetime import datetime, timezone, timedelta


def parse_certificate(certificate,current_time=None):

    subject = {
        key: value
        for group in certificate["subject"]
        for key, value in group
    }

    issuer = {
        key: value
        for group in certificate["issuer"]
        for key, value in group
    }

    valid_from = datetime.fromtimestamp(
        ssl.cert_time_to_seconds(certificate["notBefore"]),
        tz=timezone.utc
    )

    expiry_date = datetime.fromtimestamp(
        ssl.cert_time_to_seconds(certificate["notAfter"]),
        tz=timezone.utc
    )

    if current_time is None:
        current_time = datetime.now(timezone.utc)

    remaining_time = expiry_date - current_time

    days_remaining = remaining_time.days

    if current_time < valid_from:
        status = "Not Yet Valid"

    elif remaining_time.total_seconds() < 0:
        status = "Expired"

    elif remaining_time <= timedelta(days=7):
        status = "Critical"

    elif remaining_time <= timedelta(days=15):
        status = "Warning"

    else:
        status = "Valid"

    san_list = [
        value
        for name_type, value
        in certificate.get("subjectAltName", ())
    ]

    return {
        "Common Name": subject.get("commonName", "N/A"),
        "Organization": subject.get("organizationName", "N/A"),
        "Country": subject.get("countryName", "N/A"),
        "State": subject.get("stateOrProvinceName", "N/A"),
        "Locality": subject.get("localityName", "N/A"),
        "Issuer": issuer.get("commonName", "N/A"),
        "Version": certificate.get("version"),
        "Serial Number": certificate.get("serialNumber"),
        "Valid From": valid_from.isoformat(),
        "Valid Until": expiry_date.isoformat(),
        "Days Remaining": days_remaining,
        "Expiry Status": status,
        "SAN": san_list
    }