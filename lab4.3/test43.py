import unittest
from lab43 import is_prime


class TestIsPrime(unittest.TestCase):
    def test_edge_cases(self) -> None:
        self.assertFalse(is_prime(-100))
        self.assertFalse(is_prime(-7))
        self.assertFalse(is_prime(-1))
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(1))

    def test_small_primes(self) -> None:
        self.assertTrue(is_prime(17))
        self.assertTrue(is_prime(19))
        self.assertTrue(is_prime(23))
        self.assertTrue(is_prime(29))


    def test_composite_numbers(self) -> None:
        self.assertFalse(is_prime(64))
        self.assertFalse(is_prime(5040))
        self.assertFalse(is_prime(24))
        self.assertFalse(is_prime(1000))

    def test_large_primes(self) -> None:
        self.assertTrue(is_prime(104_729))
        self.assertTrue(is_prime(1_000_000_007))
        self.assertTrue(is_prime(2_147_483_647))
        self.assertTrue(is_prime(999_999_999_989))


if __name__ == "__main__":
    unittest.main()
