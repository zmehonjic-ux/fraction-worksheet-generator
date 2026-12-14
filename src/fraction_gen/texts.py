"""All sentences used on the worksheets, in English and Serbian.

To add a language, copy one block and translate the sentences.
Operation signs follow school practice: × and ÷ in English, · and : in Serbian.
"""

TEXT = {
    "en": {
        "title": "Fraction Practice Worksheet",
        "solution": "Solution:",
        "times": "×",
        "divided_by": "÷",
        "simplify_task": "Simplify the fraction: {num}/{den}",
        "gcd": "GCD({num}, {den}) = {k}.",
        "divide_both": (
            "Divide the numerator and the denominator by {k}: {num} ÷ {k} = {a}, {den} ÷ {k} = {b}."
        ),
        "mixed_task": "Convert the improper fraction to a mixed number: {num}/{den}",
        "divide": "Divide {num} by {den}: {num} = {whole} × {den} + {rest}.",
        "mixed_result": "Mixed number: {result}.",
        "compute_task": "Compute: {expr}",
        "lcd": "LCD({d1}, {d2}) = {lcd}.",
        "expand": "Rewrite with denominator {lcd}: {expr}.",
        "multiply": "Multiply the numerators and the denominators: {expr}.",
        "reciprocal": "Multiply by the reciprocal: {expr}.",
        "reduce": "Simplify by {g}: {fraction} = {result}.",
        "result": "Result: {result}.",
    },
    "sr": {
        "title": "Vežba: Razlomci",
        "solution": "Postupak:",
        "times": "·",
        "divided_by": ":",
        "simplify_task": "Skrati razlomak: {num}/{den}",
        "gcd": "NZD({num}, {den}) = {k}.",
        "divide_both": "Podeli brojilac i imenilac sa {k}: {num} : {k} = {a}, {den} : {k} = {b}.",
        "mixed_task": "Pretvori nepravi razlomak u mešoviti broj: {num}/{den}",
        "divide": "Podeli {num} sa {den}: {num} = {whole} · {den} + {rest}.",
        "mixed_result": "Mešoviti broj: {result}.",
        "compute_task": "Izračunaj: {expr}",
        "lcd": "NZS({d1}, {d2}) = {lcd}.",
        "expand": "Proširi razlomke: {expr}.",
        "multiply": "Pomnoži brojioce i imenioce: {expr}.",
        "reciprocal": "Pomnoži recipročnom vrednošću: {expr}.",
        "reduce": "Skrati sa {g}: {fraction} = {result}.",
        "result": "Rezultat: {result}.",
    },
}
