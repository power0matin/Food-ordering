import hashlib
import hmac
import secrets


_PREFIX = "scrypt$"
_N = 2**14
_R = 8
_P = 1
_DKLEN = 64


def is_password_hash(value: str) -> bool:
    if not value.startswith(_PREFIX):
        return False
    try:
        prefix, salt_hex, digest_hex = value.split("$", 2)
        return (
            prefix == "scrypt"
            and len(bytes.fromhex(salt_hex)) == 16
            and len(bytes.fromhex(digest_hex)) == _DKLEN
        )
    except (ValueError, TypeError):
        return False


def hash_password(password: str) -> str:
    salt = secrets.token_bytes(16)
    digest = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=_N,
        r=_R,
        p=_P,
        dklen=_DKLEN,
    )
    return f"{_PREFIX}{salt.hex()}${digest.hex()}"


def verify_password(password: str, stored: str) -> bool:
    if not is_password_hash(stored):
        # Compatibility path for legacy plaintext rows; callers should rehash
        # a successful legacy match immediately.
        return hmac.compare_digest(password, stored)

    try:
        _, salt_hex, digest_hex = stored.split("$", 2)
        salt = bytes.fromhex(salt_hex)
        expected = bytes.fromhex(digest_hex)
    except (ValueError, TypeError):
        return False

    actual = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=_N,
        r=_R,
        p=_P,
        dklen=len(expected),
    )
    return hmac.compare_digest(actual, expected)
