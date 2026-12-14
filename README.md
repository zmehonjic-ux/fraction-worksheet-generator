# Fraction Worksheet Generator

Exact rational-arithmetic fraction practice generator for elementary school students using Python's `fractions.Fraction`, with step-by-step solutions and **Markdown / printable HTML** export in English and Serbian.

## Usage
`PYTHONPATH=src python3 -m fraction_gen.cli --topic all --count 8 --seed 42 --solutions`

Generate printable Serbian HTML worksheet:
`PYTHONPATH=src python3 -m fraction_gen.cli --topic all --count 10 --seed 7 --lang sr --format html --output razlomci.html`

## Tests
`pytest -v`
