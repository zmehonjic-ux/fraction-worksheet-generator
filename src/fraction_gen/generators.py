import math, random
from fractions import Fraction
from .models import FractionTask


def _fmt(f: Fraction) -> str:
    return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"


def _mixed(f: Fraction) -> str:
    if f.denominator == 1 or abs(f.numerator) < f.denominator:
        return _fmt(f)
    w, r = divmod(abs(f.numerator), f.denominator)
    s = "-" if f.numerator < 0 else ""
    return f"{s}{w} {r}/{f.denominator}"


def gen_simplify(rng: random.Random, lang: str = "en") -> FractionTask:
    while True:
        a, b = rng.randint(1, 11), rng.randint(2, 15)
        if a < b and math.gcd(a, b) == 1:
            break
    k = rng.randint(2, 9)
    rn, rd = a * k, b * k
    ans = Fraction(rn, rd)
    prompt = f"Skrati razlomak: {rn}/{rd}" if lang == "sr" else f"Simplify the fraction: {rn}/{rd}"
    steps = (
        [f"NZD({rn}, {rd}) = {k}.", f"Podeli brojilac i imenilac sa {k}: ({rn}:{k})/({rd}:{k}) = {_fmt(ans)}."]
        if lang == "sr"
        else [f"GCD({rn}, {rd}) = {k}.", f"Divide numerator and denominator by {k}: ({rn}/{k})/({rd}/{k}) = {_fmt(ans)}."]
    )
    return FractionTask("simplify", prompt, steps, ans, _fmt(ans), {"raw": (rn, rd), "gcd": k})


def gen_mixed(rng: random.Random, lang: str = "en") -> FractionTask:
    w, d = rng.randint(1, 7), rng.randint(3, 12)
    while True:
        r = rng.randint(1, d - 1)
        if math.gcd(r, d) == 1:
            break
    num = w * d + r
    ans = Fraction(num, d)
    ans_s = _mixed(ans)
    prompt = (
        f"Pretvori nepravi razlomak u mešoviti broj: {num}/{d}"
        if lang == "sr"
        else f"Convert the improper fraction to a mixed number: {num}/{d}"
    )
    steps = (
        [f"Podeli {num} sa {d}: {num} = {w} · {d} + {r}.", f"Mešoviti broj: {ans_s}."]
        if lang == "sr"
        else [f"Divide {num} by {d}: {num} = {w} * {d} + {r}.", f"Mixed number: {ans_s}."]
    )
    return FractionTask("mixed", prompt, steps, ans, ans_s, {"num": num, "den": d})


def gen_add_sub(rng: random.Random, lang: str = "en") -> FractionTask:
    dens = [2, 3, 4, 5, 6, 8, 9, 10, 12]
    d1, d2 = rng.sample(dens, 2)
    n1, n2 = rng.randint(1, d1 * 2 - 1), rng.randint(1, d2 * 2 - 1)
    f1, f2 = Fraction(n1, d1), Fraction(n2, d2)
    op = rng.choice(["+", "-"])
    if op == "-" and f1 < f2:
        n1, d1, f1, n2, d2, f2 = n2, d2, f2, n1, d1, f1
    ans = f1 + f2 if op == "+" else f1 - f2
    lcd = math.lcm(d1, d2)
    e1, e2 = n1 * (lcd // d1), n2 * (lcd // d2)
    ans_s = f"{_fmt(ans)} ({_mixed(ans)})" if ans.numerator > ans.denominator and ans.denominator != 1 else _fmt(ans)
    prompt = f"Izračunaj: {n1}/{d1} {op} {n2}/{d2}" if lang == "sr" else f"Compute: {n1}/{d1} {op} {n2}/{d2}"
    steps = (
        [f"NZS({d1}, {d2}) = {lcd}.", f"Proširi razlomke: {e1}/{lcd} {op} {e2}/{lcd} = {e1 + e2 if op == '+' else e1 - e2}/{lcd}.", f"Rezultat: {ans_s}."]
        if lang == "sr"
        else [f"LCD({d1}, {d2}) = {lcd}.", f"Expand: {e1}/{lcd} {op} {e2}/{lcd} = {e1 + e2 if op == '+' else e1 - e2}/{lcd}.", f"Result: {ans_s}."]
    )
    return FractionTask("add-sub", prompt, steps, ans, ans_s, {"f1": f1, "f2": f2, "op": op, "lcd": lcd})


def gen_mul_div(rng: random.Random, lang: str = "en") -> FractionTask:
    d1, d2 = rng.randint(2, 10), rng.randint(2, 10)
    n1, n2 = rng.randint(1, d1 + 3), rng.randint(1, d2 + 3)
    f1, f2 = Fraction(n1, d1), Fraction(n2, d2)
    op = rng.choice(["*", "/"])
    ans = f1 * f2 if op == "*" else f1 / f2
    ans_s = _fmt(ans)
    sym = ("·" if op == "*" else ":") if lang == "sr" else op
    prompt = f"Izračunaj: {n1}/{d1} {sym} {n2}/{d2}" if lang == "sr" else f"Compute: {n1}/{d1} {sym} {n2}/{d2}"
    if op == "*":
        steps = (
            [f"Pomnoži brojioce i imenioce: ({n1}·{n2})/({d1}·{d2}) = {n1*n2}/{d1*d2}.", f"Skraćeno: {ans_s}."]
            if lang == "sr"
            else [f"Multiply numerators and denominators: ({n1}*{n2})/({d1}*{d2}) = {n1*n2}/{d1*d2}.", f"Simplified: {ans_s}."]
        )
    else:
        steps = (
            [f"Pomnoži recipročnom vrednošću: {n1}/{d1} · {d2}/{n2} = {n1*d2}/{d1*n2}.", f"Skraćeno: {ans_s}."]
            if lang == "sr"
            else [f"Multiply by reciprocal: {n1}/{d1} * {d2}/{n2} = {n1*d2}/{d1*n2}.", f"Simplified: {ans_s}."]
        )
    return FractionTask("mul-div", prompt, steps, ans, ans_s, {"f1": f1, "f2": f2, "op": op})
