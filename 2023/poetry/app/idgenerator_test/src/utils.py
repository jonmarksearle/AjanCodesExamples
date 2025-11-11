from __future__ import annotations


def digits_of(number_sequence: str | int) -> list[int]:
    return [int(digit) for digit in str(number_sequence)]


def luhn_checksum(card_number: str) -> bool:
    digits: list[int] = digits_of(card_number)
    odd_digits: list[int] = digits[-1::-2]
    even_digits: list[int] = digits[-2::-2]
    checksum = 0
    checksum += sum(odd_digits)
    for d in even_digits:
        checksum += sum(digits_of(d * 2))
    return checksum % 10 == 0
