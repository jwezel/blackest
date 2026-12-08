# Blackest changes

_Blackest_ is a fork of [Black](https://github.com/psf/black). The upstream changelog is
kept in [CHANGES.md](CHANGES.md).

## Unreleased

## 26.12.0.post1

- Rebased the fork on Black 26.12.0.
- Updated the distribution metadata to `blackest` and the project URLs to the
  `jwezel/blackest` repository. The import package remains `black` and the console
  commands remain `black` and `blackd`.
- Kept Blackest's default style:
  - 2 spaces per indentation level.
  - 2-space indentation for multi-line docstrings.
  - Single-quoted strings are preferred when this does not require additional escaping.
- Preserved the source of the previous `blackest` 24.10.0 release on the
  `legacy/blackest-24.10.0` branch and the `legacy-blackest-24.10.0` tag.
