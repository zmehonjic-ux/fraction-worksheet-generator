# Fraction Worksheet Generator

[![tests](https://github.com/zmehonjic-ux/fraction-worksheet-generator/actions/workflows/tests.yml/badge.svg)](https://github.com/zmehonjic-ux/fraction-worksheet-generator/actions/workflows/tests.yml)

Printable fraction worksheets for elementary school, with exact answers and step-by-step
solutions, in **English and Serbian**. All arithmetic uses Python's `fractions.Fraction`,
so there are no rounding errors.

Built by a mathematics teacher (MSc in Mathematics) to create practice sheets with reliable answer keys.

## Task types

| Topic | English | Serbian |
|---|---|---|
| `simplify` | Simplify the fraction: 18/24 | Skrati razlomak: 18/24 |
| `mixed` | Convert the improper fraction to a mixed number: 13/6 | Pretvori nepravi razlomak u mešoviti broj: 13/6 |
| `add-sub` | Compute: 2/9 + 1/2 | Izračunaj: 2/9 + 1/2 |
| `mul-div` | Compute: 4/3 ÷ 10/7 | Izračunaj: 4/3 : 10/7 |

Fractions in the tasks are always in lowest terms and never whole numbers. As in school,
English uses × and ÷, and Serbian uses · and :. Every solution shows the steps: GCD or LCD,
expanding, simplifying, and the mixed number for improper results.

## Example

HTML output with solutions, ready to print:

![Fraction worksheet with step-by-step solutions](examples/worksheet.png)

More examples: [worksheet-en.md](examples/worksheet-en.md) (Markdown) ·
[razlomci.html](examples/razlomci.html) (Serbian, student sheet) ·
[razlomci-resenja.html](examples/razlomci-resenja.html) (Serbian, with solutions).
To view an HTML example, download it and open it in a browser.

## Installation

Python 3.10 or newer. The generator uses only the standard library.

```bash
git clone https://github.com/zmehonjic-ux/fraction-worksheet-generator.git
cd fraction-worksheet-generator
pip install -e ".[dev]"
```

## Usage

```bash
# eight tasks with solutions, in English, printed as Markdown
fraction-gen --count 8 --seed 42 --solutions

# a printable Serbian worksheet for students and the matching solutions
fraction-gen --count 10 --seed 7 --lang sr --format html --output razlomci.html
fraction-gen --count 10 --seed 7 --lang sr --format html --solutions --output razlomci-resenja.html
```

The same `--seed` gives the same numbers, so the student sheet and the solutions match.
Without `--solutions`, every task gets a line to write on. Open the HTML file in a browser and print it.

Without installing: `PYTHONPATH=src python3 -m fraction_gen.cli --count 8 --seed 42 --solutions`

## Tests

```bash
pytest -v
```

The tests read the numbers from each task text and recompute the answer with `Fraction`,
check that every fraction in a task is in lowest terms, and render the Markdown output with
`markdown-it-py` to make sure the numbered list stays in one piece. GitHub Actions runs
`ruff` and the tests on every push.

## Project structure

```text
src/fraction_gen/
    generators.py   task generators with exact answers
    texts.py        all sentences in English and Serbian (add a new language here)
    cli.py          command-line interface, Markdown and HTML output
    models.py       the FractionTask data class
tests/              pytest tests
examples/           generated sample output
```

## License

[MIT](LICENSE)
