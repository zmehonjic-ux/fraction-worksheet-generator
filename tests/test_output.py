"""Tests for the command line and the Markdown / HTML output."""

from pathlib import Path

import pytest

from fraction_gen.cli import build_tasks, main


def test_serbian_html_export(tmp_path: Path):
    out = tmp_path / "razlomci.html"
    args = ["--count", "4", "--seed", "11", "--lang", "sr", "--format", "html", "--solutions"]
    assert main(args + ["--output", str(out)]) == 0
    content = out.read_text(encoding="utf-8")
    assert "Vežba: Razlomci" in content and "NZS(" in content
    assert "<html lang='sr'>" in content


def test_same_seed_gives_the_same_numbers_in_both_languages():
    english = build_tasks("all", 8, 11, "en")
    serbian = build_tasks("all", 8, 11, "sr")
    assert [t.answer for t in english] == [t.answer for t in serbian]


def test_worksheet_without_solutions_has_space_for_work(tmp_path: Path):
    out = tmp_path / "worksheet.html"
    assert main(["--count", "5", "--seed", "1", "--format", "html", "--output", str(out)]) == 0
    content = out.read_text(encoding="utf-8")
    assert content.count("class='work-box'") == 5
    assert "class='steps'" not in content


def test_markdown_steps_stay_inside_numbered_items(tmp_path: Path):
    markdown_it = pytest.importorskip("markdown_it")
    out = tmp_path / "worksheet.md"
    assert main(["--count", "12", "--seed", "3", "--solutions", "--output", str(out)]) == 0
    page = markdown_it.MarkdownIt().render(out.read_text(encoding="utf-8"))
    assert page.count("<ol") == 1  # one numbered list from 1 to 12
    assert page.count("<ul>") == 12  # every task has its own list of steps


def test_count_must_be_positive():
    with pytest.raises(SystemExit):
        main(["--count", "0"])
