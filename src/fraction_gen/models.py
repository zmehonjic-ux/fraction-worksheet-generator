from dataclasses import dataclass, field
from fractions import Fraction
from typing import Any


@dataclass
class FractionTask:
    category: str
    prompt: str
    steps: list[str]
    answer: Fraction
    answer_str: str
    metadata: dict[str, Any] = field(default_factory=dict)
