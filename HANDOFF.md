# HANDOFF

- State (2027-01-01): `v1` is `v1.3.0`. `python-test.yml` (optional directory, pytest, pip and
  Playwright inputs; see `README.md`) and `lua-test.yml` (LuaJIT, every `tests/test_*.lua`,
  no inputs; callers: `ffxi-auto-engage`,
  `ffxi-now-playing`, `inventory-helper`).
- `selftest.yml` runs `python-test.yml` without and with pytest on `test_fixture*.py` for every
  push and pull request, plus the directory and pip inputs on `selftest/`. It runs
  `lua-test.yml` on `tests/`.
- Rollback of `v1.3.0`: move `v1` back to `v1.2.0` (remove Lua callers first). Further back to
  `v1.1.0`, callers that use the newer Python inputs fail until their caller file is removed.
