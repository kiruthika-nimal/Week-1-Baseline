"""Unit tests for Day 4 conditional and loop exercises."""

from __future__ import annotations

import unittest

from exercises import (
    classify_score,
    count_vowels_and_consonants,
    find_primes,
    fizzbuzz,
    is_prime,
    sum_until_threshold,
)


class TestClassifyScore(unittest.TestCase):
    def test_grade_boundaries(self) -> None:
        self.assertEqual(classify_score(100), "A")
        self.assertEqual(classify_score(90), "A")
        self.assertEqual(classify_score(89.9), "B")
        self.assertEqual(classify_score(80), "B")
        self.assertEqual(classify_score(70), "C")
        self.assertEqual(classify_score(60), "D")
        self.assertEqual(classify_score(59.5), "F")
        self.assertEqual(classify_score(0), "F")

    def test_out_of_range_raises(self) -> None:
        with self.assertRaises(ValueError):
            classify_score(-1)
        with self.assertRaises(ValueError):
            classify_score(101)

    def test_invalid_type_raises(self) -> None:
        with self.assertRaises(TypeError):
            classify_score(True)  # type: ignore[arg-type]


class TestFizzBuzz(unittest.TestCase):
    def test_sequence_to_15(self) -> None:
        expected = [
            "1", "2", "Fizz", "4", "Buzz",
            "Fizz", "7", "8", "Fizz", "Buzz",
            "11", "Fizz", "13", "14", "FizzBuzz",
        ]
        self.assertEqual(fizzbuzz(15), expected)

    def test_sequence_of_1(self) -> None:
        self.assertEqual(fizzbuzz(1), ["1"])

    def test_invalid_n_raises(self) -> None:
        with self.assertRaises(ValueError):
            fizzbuzz(0)
        with self.assertRaises(ValueError):
            fizzbuzz(-5)


class TestCountVowelsAndConsonants(unittest.TestCase):
    def test_mixed_text_with_symbols(self) -> None:
        self.assertEqual(count_vowels_and_consonants("NVIDIA AI 2026!"), (5, 3))

    def test_empty_and_non_alpha(self) -> None:
        self.assertEqual(count_vowels_and_consonants(""), (0, 0))
        self.assertEqual(count_vowels_and_consonants("12345 !@#"), (0, 0))

    def test_case_insensitivity(self) -> None:
        self.assertEqual(count_vowels_and_consonants("Python"), (1, 5))
        self.assertEqual(count_vowels_and_consonants("AEIOU"), (5, 0))


class TestSumUntilThreshold(unittest.TestCase):
    def test_stops_when_threshold_reached(self) -> None:
        self.assertEqual(sum_until_threshold([4, 7, 5, 10], 15), (16, 3, True))

    def test_exact_match(self) -> None:
        self.assertEqual(sum_until_threshold([5, 5, 5], 10), (10, 2, True))

    def test_threshold_not_reached(self) -> None:
        self.assertEqual(sum_until_threshold([2, 3, 4], 20), (9, 3, False))

    def test_zero_threshold_uses_no_items(self) -> None:
        self.assertEqual(sum_until_threshold([5, 6], 0), (0, 0, True))

    def test_empty_list(self) -> None:
        self.assertEqual(sum_until_threshold([], 10), (0, 0, False))

    def test_negative_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            sum_until_threshold([1, -2, 3], 5)
        with self.assertRaises(ValueError):
            sum_until_threshold([1, 2], -1)


class TestPrimes(unittest.TestCase):
    def test_is_prime_small_values(self) -> None:
        self.assertFalse(is_prime(-3))
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(1))
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(3))
        self.assertFalse(is_prime(4))
        self.assertTrue(is_prime(29))
        self.assertFalse(is_prime(49))

    def test_find_primes_up_to_30(self) -> None:
        self.assertEqual(find_primes(30), [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])

    def test_find_primes_below_2(self) -> None:
        self.assertEqual(find_primes(1), [])
        self.assertEqual(find_primes(0), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
