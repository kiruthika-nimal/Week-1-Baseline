"""Day 4: Five conditional and loop exercises (Week 1 Baseline)."""

from __future__ import annotations


def classify_score(score: float) -> str:
    """Exercise 1: Classify a numeric score (0-100) into a letter grade.

    Raises ValueError if score is outside [0, 100].
    """
    if isinstance(score, bool) or not isinstance(score, (int, float)):
        raise TypeError("score must be a number")
    if score < 0 or score > 100:
        raise ValueError(f"score must be between 0 and 100, got {score}")

    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def fizzbuzz(n: int) -> list[str]:
    """Exercise 2: Return the FizzBuzz sequence from 1 to n inclusive.

    Raises ValueError if n < 1.
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 1:
        raise ValueError(f"n must be >= 1, got {n}")

    result: list[str] = []
    for num in range(1, n + 1):
        if num % 15 == 0:
            result.append("FizzBuzz")
        elif num % 3 == 0:
            result.append("Fizz")
        elif num % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(num))
    return result


def count_vowels_and_consonants(text: str) -> tuple[int, int]:
    """Exercise 3: Count ASCII vowels and consonants in text (case-insensitive).

    Digits, whitespace, and punctuation are ignored.
    Returns (vowel_count, consonant_count).
    """
    vowels_set = set("aeiou")
    vowel_count = 0
    consonant_count = 0

    for ch in text.lower():
        if "a" <= ch <= "z":
            if ch in vowels_set:
                vowel_count += 1
            else:
                consonant_count += 1

    return vowel_count, consonant_count


def sum_until_threshold(numbers: list[float], threshold: float) -> tuple[float, int, bool]:
    """Exercise 4: Add numbers using a while loop until total >= threshold.

    Stops early once the running total reaches or exceeds threshold, or when
    all numbers have been consumed. Raises ValueError for negative threshold
    or negative numbers.

    Returns (total, items_used, threshold_reached).
    """
    if threshold < 0:
        raise ValueError(f"threshold must be non-negative, got {threshold}")

    total: float = 0
    index = 0
    while index < len(numbers) and total < threshold:
        value = numbers[index]
        if value < 0:
            raise ValueError(f"numbers must be non-negative, got {value}")
        total += value
        index += 1

    return total, index, total >= threshold


def is_prime(num: int) -> bool:
    """Return True if num is a prime integer, False otherwise."""
    if isinstance(num, bool) or not isinstance(num, int):
        raise TypeError("num must be an integer")
    if num < 2:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False

    divisor = 3
    while divisor * divisor <= num:
        if num % divisor == 0:
            return False
        divisor += 2
    return True


def find_primes(limit: int) -> list[int]:
    """Exercise 5: Return all prime numbers from 2 up to limit inclusive."""
    if isinstance(limit, bool) or not isinstance(limit, int):
        raise TypeError("limit must be an integer")
    if limit < 2:
        return []

    return [num for num in range(2, limit + 1) if is_prime(num)]


if __name__ == "__main__":
    print("Day 4 sample outputs (using labeled sample inputs):")
    print("1. classify_score(87) ->", classify_score(87))
    print("2. fizzbuzz(15) ->", fizzbuzz(15))
    print("3. count_vowels_and_consonants('NVIDIA AI 2026!') ->", count_vowels_and_consonants("NVIDIA AI 2026!"))
    print("4. sum_until_threshold([4, 7, 5, 10], 15) ->", sum_until_threshold([4, 7, 5, 10], 15))
    print("5. find_primes(30) ->", find_primes(30))
