"""Бизнес-логика калькулятора для демонстрации unit-тестирования."""

from __future__ import annotations

import math


class Calculator:
    """Простейший калькулятор: сложение, деление и проверка простоты числа."""

    @staticmethod
    def add(a: float, b: float) -> float:
        """Вернуть сумму двух чисел."""
        return a + b

    @staticmethod
    def divide(a: float, b: float) -> float:
        """Вернуть частное a / b.

        Явно проверяем делитель: деление на ноль должно приводить к
        исключению, а не к бесконечности или NaN.
        """
        if b == 0:
            raise ZeroDivisionError("Деление на ноль недопустимо")
        return a / b

    @staticmethod
    def is_prime_number(number: int) -> bool:
        """Проверить, является ли целое число простым.

        Для нецелых значений и булевых флагов возвращается False: такие
        аргументы не являются простыми числами.
        """
        if isinstance(number, bool) or not isinstance(number, int):
            return False
        if number < 2:
            return False
        if number in (2, 3):
            return True
        if number % 2 == 0:
            return False

        divisor = 3
        limit = math.isqrt(number)
        while divisor <= limit:
            if number % divisor == 0:
                return False
            divisor += 2
        return True
