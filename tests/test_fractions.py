"""Each test reads the numbers from the task text and recomputes the answer itself."""

import math
import random
import re
from fractions import Fraction

import pytest

from fraction_gen.generators import gen_add_sub, gen_mixed, gen_mul_div, gen_simplify

ROUNDS = 300
FRACTION = re.compile(r"(\d+)/(\d+)")


@pytest.fixture
def rng() -> random.Random:
    return random.Random(2026)


def written_fractions(prompt: str) -> list[tuple[int, int]]:
    """Numerators and denominators as written in the task, e.g. [(3, 4), (5, 6)]."""
    return [(int(n), int(d)) for n, d in FRACTION.findall(prompt)]


def test_simplify(rng):
    for _ in range(ROUNDS):
        task = gen_simplify(rng)
        [(num, den)] = written_fractions(task.prompt)
        assert task.answer == Fraction(num, den)
        assert task.answer.denominator < den  # the task really needs simplifying


def test_mixed_number_gives_back_the_fraction(rng):
    for _ in range(ROUNDS):
        task = gen_mixed(rng)
        [(num, den)] = written_fractions(task.prompt)
        whole, rest = task.answer_str.split(" ")  # "2 1/6" -> "2", "1/6"
        assert int(whole) + Fraction(rest) == Fraction(num, den)
        assert 0 < Fraction(rest) < 1


@pytest.mark.parametrize("lang", ["en", "sr"])
def test_add_and_subtract(rng, lang):
    for _ in range(ROUNDS):
        task = gen_add_sub(rng, lang)
        (n1, d1), (n2, d2) = written_fractions(task.prompt)
        f1, f2 = Fraction(n1, d1), Fraction(n2, d2)
        expected = f1 + f2 if " + " in task.prompt else f1 - f2
        assert task.answer == expected
        assert task.answer >= 0
        assert d1 != d2  # different denominators, so the LCD step makes sense


@pytest.mark.parametrize("lang", ["en", "sr"])
def test_multiply_and_divide(rng, lang):
    times, divided_by = ("×", "÷") if lang == "en" else ("·", ":")
    for _ in range(ROUNDS):
        task = gen_mul_div(rng, lang)
        (n1, d1), (n2, d2) = written_fractions(task.prompt)
        f1, f2 = Fraction(n1, d1), Fraction(n2, d2)
        expected = f1 * f2 if f" {times} " in task.prompt else f1 / f2
        assert task.answer == expected
        assert f" {times} " in task.prompt or f" {divided_by} " in task.prompt


@pytest.mark.parametrize("generator", [gen_add_sub, gen_mul_div])
def test_numbers_in_tasks_are_in_lowest_terms_and_not_whole(rng, generator):
    for _ in range(ROUNDS):
        task = generator(rng)
        for num, den in written_fractions(task.prompt):
            assert math.gcd(num, den) == 1  # never 4/8
            assert den > 1  # never a whole number written as 2/2


def test_english_never_uses_a_slash_as_division_sign(rng):
    for _ in range(ROUNDS):
        assert " / " not in gen_mul_div(rng, "en").prompt


@pytest.mark.parametrize("generator", [gen_simplify, gen_mixed, gen_add_sub, gen_mul_div])
def test_last_step_shows_the_answer(rng, generator):
    for _ in range(50):
        task = generator(rng)
        assert task.answer_str in task.steps[-1]
