import random
from pathlib import Path
from fraction_gen.cli import build_tasks, main
from fraction_gen.generators import gen_add_sub, gen_mixed, gen_mul_div, gen_simplify


def test_exact_rational_results():
    rng = random.Random(42)
    for _ in range(50):
        s = gen_simplify(rng)
        rn, rd = s.metadata["raw"]
        assert s.answer.numerator * rd == s.answer.denominator * rn
        m = gen_mixed(rng)
        assert m.answer.numerator == m.metadata["num"] and m.answer.denominator == m.metadata["den"]
        a = gen_add_sub(rng)
        f1, f2, op = a.metadata["f1"], a.metadata["f2"], a.metadata["op"]
        assert a.answer == (f1 + f2 if op == "+" else f1 - f2)
        md = gen_mul_div(rng)
        m1, m2, mop = md.metadata["f1"], md.metadata["f2"], md.metadata["op"]
        assert md.answer == (m1 * m2 if mop == "*" else m1 / m2)


def test_serbian_html_export(tmp_path: Path):
    out = tmp_path / "razlomci.html"
    assert main(["--topic", "all", "--count", "4", "--seed", "11", "--lang", "sr", "--format", "html", "--solutions", "--output", str(out)]) == 0
    content = out.read_text(encoding="utf-8")
    assert "Vežba: Razlomci" in content and "NZS(" in content
    assert [t.answer for t in build_tasks("all", 4, 11, "en")] == [t.answer for t in build_tasks("all", 4, 11, "sr")]
