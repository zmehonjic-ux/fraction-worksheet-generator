"""Command-line interface.

Example:  fraction-gen --count 10 --seed 7 --lang sr --format html --output razlomci.html
"""

import argparse
import html
import random
from pathlib import Path

from .generators import GENERATORS
from .models import FractionTask
from .texts import TEXT

CSS = (
    "body{font-family:Arial,sans-serif;max-width:760px;margin:24px auto;line-height:1.5}"
    "ol>li{margin-bottom:18px}.prompt{font-weight:bold;font-size:1.05em}"
    ".work-box{height:48px;border-bottom:1px dashed #999;margin-top:6px}"
    ".steps{color:#222;margin-top:6px}.steps li{margin-bottom:2px}"
    "@media print{ol>li{break-inside:avoid}}"
)


def build_tasks(topic: str, count: int, seed: int | None, lang: str) -> list[FractionTask]:
    """Generate `count` tasks; with topic "all" the topics take turns."""
    rng = random.Random(seed)  # the same seed gives the same numbers in every language
    topics = list(GENERATORS) if topic == "all" else [topic]
    return [GENERATORS[topics[i % len(topics)]](rng, lang) for i in range(count)]


def render_markdown(tasks: list[FractionTask], solutions: bool, lang: str) -> str:
    t = TEXT[lang]
    lines = [f"# {t['title']}", ""]
    for number, task in enumerate(tasks, start=1):
        lines.append(f"{number}. {task.prompt}")
        if solutions:
            # Four spaces keep the steps inside the numbered item, also for items 10 and up.
            lines += ["", f"    **{t['solution']}**"]
            lines += [f"    - {step}" for step in task.steps]
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_html(tasks: list[FractionTask], solutions: bool, lang: str) -> str:
    """Printable HTML page; without solutions every task gets a line to write on."""
    title = html.escape(TEXT[lang]["title"])
    items = []
    for task in tasks:
        if solutions:
            steps = "".join(f"<li>{html.escape(step)}</li>" for step in task.steps)
            body = f"<ul class='steps'>{steps}</ul>"
        else:
            body = "<div class='work-box'></div>"
        items.append(f"<li><div class='prompt'>{html.escape(task.prompt)}</div>{body}</li>")
    return (
        f"<!doctype html><html lang='{lang}'><head><meta charset='utf-8'>"
        f"<title>{title}</title><style>{CSS}</style></head><body>"
        f"<h1>{title}</h1><ol>{''.join(items)}</ol></body></html>\n"
    )


def positive_int(text: str) -> int:
    """argparse type: accept only whole numbers greater than zero."""
    value = int(text)
    if value < 1:
        raise argparse.ArgumentTypeError("must be a whole number greater than 0")
    return value


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="fraction-gen",
        description="Generate fraction worksheets with exact answers.",
    )
    parser.add_argument("--topic", choices=[*GENERATORS, "all"], default="all")
    parser.add_argument("--count", type=positive_int, default=8)
    parser.add_argument("--seed", type=int, default=None, help="same seed = same tasks")
    parser.add_argument("--lang", choices=list(TEXT), default="en")
    parser.add_argument("--format", choices=["markdown", "html"], default="markdown")
    parser.add_argument("--solutions", action="store_true", help="add step-by-step solutions")
    parser.add_argument("--output", type=Path, default=None, help="write to this file")
    args = parser.parse_args(argv)

    tasks = build_tasks(args.topic, args.count, args.seed, args.lang)
    render = render_html if args.format == "html" else render_markdown
    text = render(tasks, args.solutions, args.lang)
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
