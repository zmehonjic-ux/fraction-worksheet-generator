import argparse, html, random
from pathlib import Path
from .generators import gen_add_sub, gen_mixed, gen_mul_div, gen_simplify
from .models import FractionTask

GENERATORS = {"simplify": gen_simplify, "mixed": gen_mixed, "add-sub": gen_add_sub, "mul-div": gen_mul_div}


def build_tasks(topic: str, count: int, seed: int | None, lang: str) -> list[FractionTask]:
    rng = random.Random(seed)
    keys = list(GENERATORS) if topic == "all" else [topic]
    return [GENERATORS[keys[i % len(keys)]](rng, lang) for i in range(count)]


def render_markdown(tasks: list[FractionTask], solutions: bool, lang: str) -> str:
    title = "# Vežba: Razlomci" if lang == "sr" else "# Fraction Practice Worksheet"
    lbl = "**Postupak:**" if lang == "sr" else "**Solution:**"
    out = [title, ""]
    for i, t in enumerate(tasks, 1):
        out.append(f"{i}. {t.prompt}")
        if solutions:
            out += [f"   {lbl}"] + [f"   - {s}" for s in t.steps]
        out.append("")
    return "\n".join(out).strip() + "\n"


def render_html(tasks: list[FractionTask], solutions: bool, lang: str) -> str:
    title = "Vežba: Razlomci" if lang == "sr" else "Fraction Practice Worksheet"
    items = []
    for t in tasks:
        sol_html = (
            "<ul class='steps'>" + "".join(f"<li>{html.escape(s)}</li>" for s in t.steps) + "</ul>"
            if solutions
            else "<div class='work-box'></div>"
        )
        items.append(f"<li><div class='prompt'>{html.escape(t.prompt)}</div>{sol_html}</li>")
    return (
        "<!doctype html><html><head><meta charset='utf-8'>"
        f"<title>{html.escape(title)}</title>"
        "<style>body{font-family:Arial,sans-serif;max-width:760px;margin:24px auto;line-height:1.5}"
        "li{margin-bottom:18px}.prompt{font-weight:bold;font-size:1.05em}"
        ".work-box{height:48px;border-bottom:1px dashed #999;margin-top:6px}"
        ".steps{color:#222;margin-top:6px}</style></head><body>"
        f"<h1>{html.escape(title)}</h1><ol>{''.join(items)}</ol></body></html>\n"
    )


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--topic", choices=["simplify", "mixed", "add-sub", "mul-div", "all"], default="all")
    ap.add_argument("--count", type=int, default=8)
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--lang", choices=["en", "sr"], default="en")
    ap.add_argument("--format", choices=["markdown", "html"], default="markdown")
    ap.add_argument("--solutions", action="store_true")
    ap.add_argument("--output", type=Path, default=None)
    args = ap.parse_args(argv)
    tasks = build_tasks(args.topic, args.count, args.seed, args.lang)
    text = render_html(tasks, args.solutions, args.lang) if args.format == "html" else render_markdown(tasks, args.solutions, args.lang)
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
