"""APK Signature Scheme v2 with a locally retained, per-user RSA certificate."""
import datetime
import hashlib
import struct
from pathlib import Path
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.x509.oid import NameOID

def lp(value):
    return struct.pack('<I', len(value)) + value

def content_digest(sections):
    chunks = []
    for section in sections:
        for pos in range(0, len(section), 1048576):
            chunk = section[pos:pos + 1048576]
            chunks.append(hashlib.sha256(b'\xa5' + struct.pack('<I', len(chunk)) + chunk).digest())
    return hashlib.sha256(b'\x5a' + struct.pack('<I', len(chunks)) + b''.join(chunks)).digest()

def sign_apk(raw: bytes, key_path: Path) -> bytes:
    key_path.parent.mkdir(parents=True, exist_ok=True)
    cert_path = key_path.with_suffix('.der')
    if key_path.exists():
        key = serialization.load_pem_private_key(key_path.read_bytes(), password=None)
    else:
        if cert_path.exists():
            raise ValueError('Certificate exists without its private key; restore that key before updating')
        key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        with key_path.open('xb') as f:
            f.write(key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()))
        key_path.chmod(0o600)
    if cert_path.exists():
        cert = x509.load_der_x509_certificate(cert_path.read_bytes())
    else:
        subject = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, 'Local ARK Compatibility Build')])
        now = datetime.datetime.now(datetime.timezone.utc)
        cert = (x509.CertificateBuilder().subject_name(subject).issuer_name(subject)
                .public_key(key.public_key()).serial_number(x509.random_serial_number())
                .not_valid_before(now - datetime.timedelta(days=1))
                .not_valid_after(now + datetime.timedelta(days=3650)).sign(key, hashes.SHA256()))
        with cert_path.open('xb') as f:
            f.write(cert.public_bytes(serialization.Encoding.DER))
    pub = key.public_key().public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
    if cert.public_key().public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo) != pub:
        raise ValueError('Signing key/certificate mismatch; restore the correct pair')
    end = raw.rfind(b'PK\x05\x06')
    if end < 0 or end + 22 > len(raw):
        raise ValueError('Missing ZIP end record')
    directory = struct.unpack_from('<I', raw, end + 16)[0]
    digest = content_digest([raw[:directory], raw[directory:end], raw[end:]])
    alg = struct.pack('<I', 0x0103)
    signed_data = lp(lp(alg + lp(digest))) + lp(lp(cert.public_bytes(serialization.Encoding.DER))) + lp(b'')
    signature = key.sign(signed_data, padding.PKCS1v15(), hashes.SHA256())
    signer = lp(signed_data) + lp(lp(alg + lp(signature))) + lp(pub)
    value = lp(lp(signer))
    pair = struct.pack('<Q', len(value) + 4) + struct.pack('<I', 0x7109871a) + value
    size = len(pair) + 24
    block = struct.pack('<Q', size) + pair + struct.pack('<Q', size) + b'APK Sig Block 42'
    eocd = bytearray(raw[end:])
    struct.pack_into('<I', eocd, 16, directory + len(block))
    return raw[:directory] + block + raw[directory:end] + eocd
