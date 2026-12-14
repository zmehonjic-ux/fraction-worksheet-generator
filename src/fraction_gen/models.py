"""Data model shared by all fraction generators."""

from dataclasses import dataclass, field
from fractions import Fraction
from typing import Any


@dataclass
class FractionTask:
    """One worksheet task: the text, the solution steps and the exact answer."""

    category: str
    prompt: str
    steps: list[str]
    answer: Fraction
    answer_str: str
    metadata: dict[str, Any] = field(default_factory=dict)
