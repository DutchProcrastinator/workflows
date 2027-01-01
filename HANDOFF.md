# HANDOFF

- State (2027-01-01): `v1` is `v1.5.0`.
  - `python-test.yml`: optional directory, pytest, pip and Playwright inputs (see `README.md`).
  - `lua-test.yml`: LuaJIT, every `tests/test_*.lua`, no inputs. Callers: `ffxi-auto-engage`,
    `ffxi-now-playing`, `inventory-helper`.
  - `userscript-check.yml`: `node --check` and `@version` on every `*.user.js`, no inputs, called by
    all seven userscript repos.
- `shell-check.yml`: `-n` and ShellCheck errors on shell scripts, no inputs. Callers: 16 repos (every repo with shell scripts of its own).
- `selftest.yml` runs all four on every push and pull request: Python without and with pytest on
  `test_fixture*.py` plus the directory and pip inputs on `selftest/`, Lua and the userscript
  check on `tests/`.
- Rollback: move `v1` back one release (remove callers of the workflow it drops first). Back to
  `v1.1.0`, callers that use the newer Python inputs also fail until their caller is removed.
