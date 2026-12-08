"""Tests for the style differences between Blackest and upstream Black."""

from black import Mode, format_str


def format_source(source: str) -> str:
    return format_str(source, mode=Mode())


def test_two_space_indentation() -> None:
    source = "def f():\n    if True:\n        return 1\n"
    expected = "def f():\n  if True:\n    return 1\n"
    assert format_source(source) == expected


def test_two_space_docstring_indentation() -> None:
    source = 'def f():\n    """Doc.\n\n    More.\n    """\n'
    expected = "def f():\n  '''Doc.\n\n  More.\n  '''\n"
    assert format_source(source) == expected


def test_single_quotes_are_preferred() -> None:
    assert format_source('x = "hello"\n') == "x = 'hello'\n"
    assert format_source('x = f"hello {name}"\n') == "x = f'hello {name}'\n"


def test_triple_quotes_are_single() -> None:
    assert format_source('s = """hello"""\n') == "s = '''hello'''\n"


def test_double_quotes_are_kept_when_escaping_would_increase() -> None:
    assert format_source('x = "it\'s"\n') == 'x = "it\'s"\n'
