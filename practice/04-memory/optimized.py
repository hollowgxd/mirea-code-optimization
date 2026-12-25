"""Вариант 1. Потоковое суммирование каждой третьей строки."""
import random


def build_and_copy(n: int) -> tuple[int, float]:
    total = 0.0
    selected = 0
    draw = random.random
    for i in range(n):
        if i % 3 == 0:
            selected += 1
            # Сохраняем именно последовательное сложение float из исходника.
            for _ in range(50):
                total += draw()
        else:
            # Пропускать вызовы нельзя: изменилась бы следующая выборка.
            for _ in range(50):
                draw()
    return selected, total


def run_task(n: int):
    return build_and_copy(n)


if __name__ == "__main__":
    random.seed(42)
    for n in [5_000, 10_000, 20_000]:
        print(f"N={n:>7}  result={run_task(n)}")

