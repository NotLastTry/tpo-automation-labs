"""Модульные тесты класса Calculator."""

from __future__ import annotations

import pytest

from calculator import Calculator


class TestAdd:
    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [
            pytest.param(2, 3, 5, id="positive-integers"),
            pytest.param(-5, -7, -12, id="negative-integers"),
            pytest.param(-5, 5, 0, id="opposite-numbers"),
            pytest.param(0, 0, 0, id="both-zero"),
            pytest.param(1.5, 2.25, 3.75, id="positive-floats"),
            pytest.param(-0.5, 0.25, -0.25, id="negative-float"),
            pytest.param(10**12, 10**12, 2 * 10**12, id="large-integers"),
            pytest.param(0.1, 0.2, 0.30000000000000004, id="float-precision"),
        ],
    )
    def test_add(self, a, b, expected):
        assert Calculator.add(a, b) == pytest.approx(expected)


class TestDivide:
    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [
            pytest.param(10, 2, 5.0, id="exact-integer-quotient"),
            pytest.param(7, 2, 3.5, id="fractional-quotient"),
            pytest.param(-9, 3, -3.0, id="negative-dividend"),
            pytest.param(9, -3, -3.0, id="negative-divisor"),
            pytest.param(-9, -3, 3.0, id="both-negative"),
            pytest.param(0, 5, 0.0, id="zero-dividend"),
            pytest.param(1, 3, 1 / 3, id="repeating-fraction"),
            pytest.param(1.5, 0.5, 3.0, id="float-arguments"),
        ],
    )
    def test_divide(self, a, b, expected):
        assert Calculator.divide(a, b) == pytest.approx(expected)

    @pytest.mark.parametrize("dividend", [10, -10, 0, 0.5])
    def test_divide_by_zero_raises_exception(self, dividend):
        with pytest.raises(ZeroDivisionError, match="Деление на ноль"):
            Calculator.divide(dividend, 0)

    def test_divide_by_float_zero_raises_exception(self):
        with pytest.raises(ZeroDivisionError):
            Calculator.divide(1, 0.0)


class TestIsPrimeNumber:
    @pytest.mark.parametrize(
        "number",
        [2, 3, 5, 7, 11, 13, 17, 19, 23, 97, 7919],
    )
    def test_prime_numbers_return_true(self, number):
        assert Calculator.is_prime_number(number) is True

    @pytest.mark.parametrize(
        "number",
        [0, 1, 4, 6, 8, 9, 15, 25, 49, 100, 7917],
    )
    def test_composite_and_small_numbers_return_false(self, number):
        assert Calculator.is_prime_number(number) is False

    @pytest.mark.parametrize("number", [-1, -2, -7, -11])
    def test_negative_numbers_are_not_prime(self, number):
        assert Calculator.is_prime_number(number) is False

    @pytest.mark.parametrize("number", [2.5, 3.0, "7", None, True, False])
    def test_non_integer_values_are_not_prime(self, number):
        assert Calculator.is_prime_number(number) is False
