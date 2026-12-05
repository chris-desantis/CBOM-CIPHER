"""Synthetic cryptographic discovery fixture. Never use legacy hashes for security."""
import hashlib
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa, ec, padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

def main():
    data = b"Project CIPHER synthetic test data"
    # Deliberately legacy, non-security test cases.
    hashlib.md5(data, usedforsecurity=False).digest()
    hashlib.sha1(data, usedforsecurity=False).digest()
    hashlib.sha256(data).digest()

    key = AESGCM.generate_key(bit_length=256)
    aes = AESGCM(key)
    nonce = os.urandom(12)
    ciphertext = aes.encrypt(nonce, data, None)
    assert aes.decrypt(nonce, ciphertext, None) == data

    rsa_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    scheme = padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH)
    signature = rsa_key.sign(data, scheme, hashes.SHA256())
    rsa_key.public_key().verify(signature, data, scheme, hashes.SHA256())

    ec_key = ec.generate_private_key(ec.SECP256R1())
    signature = ec_key.sign(data, ec.ECDSA(hashes.SHA256()))
    ec_key.public_key().verify(signature, data, ec.ECDSA(hashes.SHA256()))
    print("CIPHER fixture passed: six algorithm families exercised.")

if __name__ == "__main__":
    main()
