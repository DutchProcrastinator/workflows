# HANDOFF

- State (2027-01-01): `python-test.yml` released as `v1.2.0` and `v1` (optional directory,
  pytest, pip and Playwright inputs; see `README.md`).
- `lua-test.yml` released as `v1.3.0` and `v1`: LuaJIT, every `tests/test_*.lua`, no inputs.
  No caller yet.
- `selftest.yml` runs it without and with pytest on `test_fixture*.py` for every push and pull request, plus the directory and pip inputs on `selftest/`.
- Rollback: move `v1` back to `v1.1.0`. Callers that use the newer inputs fail until
  their caller file is removed.
