from cryptography import x509

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

from cryptography.x509.oid import NameOID

from datetime import datetime, timedelta, timezone
from pathlib import Path

import ipaddress

cert_dir = Path(__file__).resolve().parent / "certificates"

cert_dir.mkdir(exist_ok=True)
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)
public_key = private_key.public_key()
subject = issuer = x509.Name([
    x509.NameAttribute(
        NameOID.COUNTRY_NAME, "IN"
    ),

    x509.NameAttribute(
        NameOID.STATE_OR_PROVINCE_NAME, "Kerala"
    ),

    x509.NameAttribute(
        NameOID.LOCALITY_NAME, "Kollam"
    ),

    x509.NameAttribute(
        NameOID.ORGANIZATION_NAME, "Cybersecurity Lab"
    ),

    x509.NameAttribute(
        NameOID.COMMON_NAME, "localhost"
    ),
])
now = datetime.now(timezone.utc)
certificate = (
    x509.CertificateBuilder()

    .subject_name(subject)

    .issuer_name(issuer)

    .public_key(public_key)

    .serial_number(x509.random_serial_number())

    .not_valid_before(now - timedelta(minutes=1))

    .not_valid_after(now + timedelta(days=30))

    .add_extension(
        x509.SubjectAlternativeName([
            x509.DNSName("localhost"),
            x509.IPAddress(
                ipaddress.ip_address("127.0.0.1")
            )
        ]),
        critical=False
    )

    .sign(private_key, hashes.SHA256())
)
with open(cert_dir / "server.key", "wb") as file:

    file.write(
        private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )
    )
with open(cert_dir / "server.crt", "wb") as file:

    file.write(
        certificate.public_bytes(
            serialization.Encoding.PEM
        )
    )

print("Certificate generated successfully!")

print("Certificate:", cert_dir / "server.crt")
print("Private Key:", cert_dir / "server.key")    
print("\nCertificate Information")

print("Subject:", certificate.subject)
print("Issuer:", certificate.issuer)
print("Serial Number:", certificate.serial_number)
print("Valid From:", certificate.not_valid_before_utc)
print("Valid Until:", certificate.not_valid_after_utc)
print("Version:", certificate.version)
print("Algorithm:", certificate.signature_hash_algorithm.name)