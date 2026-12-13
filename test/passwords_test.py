import unittest

from model.tools.passwords import hash_password, is_password_hash, verify_password


class PasswordHashTests(unittest.TestCase):
    def test_hash_is_salted_and_verifiable(self):
        first = hash_password("StrongPass123")
        second = hash_password("StrongPass123")
        self.assertTrue(is_password_hash(first))
        self.assertNotEqual(first, second)
        self.assertTrue(verify_password("StrongPass123", first))
        self.assertFalse(verify_password("WrongPass123", first))

    def test_legacy_plaintext_can_be_verified_for_upgrade(self):
        self.assertTrue(verify_password("LegacyPass123", "LegacyPass123"))
        self.assertFalse(verify_password("WrongPass123", "LegacyPass123"))

    def test_malformed_hash_fails_closed(self):
        self.assertFalse(is_password_hash("scrypt$broken"))
        self.assertFalse(verify_password("anything", "scrypt$broken"))


if __name__ == "__main__":
    unittest.main()
