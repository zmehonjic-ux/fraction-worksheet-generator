"""Fraction exercises with exact answers (fractions.Fraction).

Every generator can write the task in English ("en") or Serbian ("sr");
the numbers are the same in both languages for the same random seed.
"""

import math
import random
from fractions import Fraction

from .models import FractionTask
from .texts import TEXT


def fmt(f: Fraction) -> str:
    """Write a fraction as "3/4", or as a whole number such as "2"."""
    return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"


def mixed(f: Fraction) -> str:
    """Write an improper fraction as a mixed number: 7/4 -> "1 3/4"."""
    if f.denominator == 1 or abs(f.numerator) < f.denominator:
        return fmt(f)
    whole, rest = divmod(abs(f.numerator), f.denominator)
    sign = "-" if f < 0 else ""
    return f"{sign}{whole} {rest}/{f.denominator}"


def result_text(f: Fraction) -> str:
    """Final answer, with the mixed number when it helps: 7/4 -> "7/4 = 1 3/4"."""
    if f.denominator != 1 and abs(f.numerator) > f.denominator:
        return f"{fmt(f)} = {mixed(f)}"
    return fmt(f)


def random_fraction(rng: random.Random, denominators: list[int]) -> Fraction:
    """A fraction between 0 and 2, in lowest terms and never a whole number."""
    while True:
        den = rng.choice(denominators)
        num = rng.randint(1, 2 * den - 1)
        if math.gcd(num, den) == 1:  # lowest terms, so 2/2 or 4/8 never appear
            return Fraction(num, den)


def add_final_steps(steps: list[str], t: dict, raw_num: int, raw_den: int, answer: Fraction):
    """Add the "simplify" step (only when needed) and the result."""
    g = math.gcd(raw_num, raw_den)
    if g > 1:
        steps.append(t["reduce"].format(g=g, fraction=f"{raw_num}/{raw_den}", result=fmt(answer)))
    steps.append(t["result"].format(result=result_text(answer)))


def gen_simplify(rng: random.Random, lang: str = "en") -> FractionTask:
    """Simplify a fraction such as 18/24."""
    t = TEXT[lang]
    while True:
        a, b = rng.randint(1, 11), rng.randint(2, 15)
        if a < b and math.gcd(a, b) == 1:
            break
    k = rng.randint(2, 9)
    num, den = a * k, b * k  # a/b with numerator and denominator multiplied by k
    answer = Fraction(num, den)
    steps = [
        t["gcd"].format(num=num, den=den, k=k),
        t["divide_both"].format(num=num, den=den, k=k, a=a, b=b),
        t["result"].format(result=fmt(answer)),
    ]
    prompt = t["simplify_task"].format(num=num, den=den)
    metadata = {"raw": (num, den), "gcd": k}
    return FractionTask("simplify", prompt, steps, answer, fmt(answer), metadata)


def gen_mixed(rng: random.Random, lang: str = "en") -> FractionTask:
    """Convert an improper fraction such as 13/4 to a mixed number."""
    t = TEXT[lang]
    whole, den = rng.randint(1, 7), rng.randint(3, 12)
    while True:
        rest = rng.randint(1, den - 1)
        if math.gcd(rest, den) == 1:
            break
    num = whole * den + rest
    answer = Fraction(num, den)
    steps = [
        t["divide"].format(num=num, den=den, whole=whole, rest=rest),
        t["mixed_result"].format(result=mixed(answer)),
    ]
    prompt = t["mixed_task"].format(num=num, den=den)
    return FractionTask("mixed", prompt, steps, answer, mixed(answer), {"num": num, "den": den})


def gen_add_sub(rng: random.Random, lang: str = "en") -> FractionTask:
    """Add or subtract two fractions with different denominators."""
    t = TEXT[lang]
    denominators = [2, 3, 4, 5, 6, 8, 9, 10, 12]
    f1 = random_fraction(rng, denominators)
    f2 = random_fraction(rng, denominators)
    while f2.denominator == f1.denominator:
        f2 = random_fraction(rng, denominators)
    op = rng.choice(["+", "-"])
    if op == "-" and f1 < f2:
        f1, f2 = f2, f1  # keep the result positive
    answer = f1 + f2 if op == "+" else f1 - f2

    lcd = math.lcm(f1.denominator, f2.denominator)
    e1 = f1.numerator * (lcd // f1.denominator)
    e2 = f2.numerator * (lcd // f2.denominator)
    raw = e1 + e2 if op == "+" else e1 - e2

    steps = [
        t["lcd"].format(d1=f1.denominator, d2=f2.denominator, lcd=lcd),
        t["expand"].format(lcd=lcd, expr=f"{e1}/{lcd} {op} {e2}/{lcd} = {raw}/{lcd}"),
    ]
    add_final_steps(steps, t, raw, lcd, answer)
    prompt = t["compute_task"].format(expr=f"{fmt(f1)} {op} {fmt(f2)}")
    metadata = {"f1": f1, "f2": f2, "op": op, "lcd": lcd}
    return FractionTask("add-sub", prompt, steps, answer, result_text(answer), metadata)


def gen_mul_div(rng: random.Random, lang: str = "en") -> FractionTask:
    """Multiply or divide two fractions."""
    t = TEXT[lang]
    denominators = list(range(2, 11))
    f1, f2 = random_fraction(rng, denominators), random_fraction(rng, denominators)
    op = rng.choice(["*", "/"])
    n1, d1, n2, d2 = f1.numerator, f1.denominator, f2.numerator, f2.denominator
    x = t["times"]

    if op == "*":
        answer = f1 * f2
        raw_num, raw_den = n1 * n2, d1 * d2
        first = t["multiply"].format(expr=f"({n1} {x} {n2})/({d1} {x} {d2}) = {raw_num}/{raw_den}")
        sign = t["times"]
    else:
        answer = f1 / f2
        raw_num, raw_den = n1 * d2, d1 * n2
        first = t["reciprocal"].format(expr=f"{n1}/{d1} {x} {d2}/{n2} = {raw_num}/{raw_den}")
        sign = t["divided_by"]

    steps = [first]
    add_final_steps(steps, t, raw_num, raw_den, answer)
    prompt = t["compute_task"].format(expr=f"{fmt(f1)} {sign} {fmt(f2)}")
    metadata = {"f1": f1, "f2": f2, "op": op}
    return FractionTask("mul-div", prompt, steps, answer, result_text(answer), metadata)


# Topic name used on the command line -> generator function.
GENERATORS = {
    "simplify": gen_simplify,
    "mixed": gen_mixed,
    "add-sub": gen_add_sub,
    "mul-div": gen_mul_div,
}
