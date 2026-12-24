# Changelog

All notable changes to ORA Warden will be documented here.

## 0.1.0 - Unreleased

- A fresh install works again: `mcp` 2.x renamed what the server imports, so it is held below 2.
- The words say what the broker really stops, and what it does not. `tests/test_words.py` holds them.
- Every install line uses GitHub. There is no PyPI package.
- Initial PyPI/MCP registry release candidate.
- Provides a stdio MCP bridge for governed shell, file access, approval queue, audit, and health
  tools.
- Adds a local broker launcher for a separately installed `ora-runtime` broker.
- Adds release-readiness tests, CI, registry metadata, client examples, and security documentation.
