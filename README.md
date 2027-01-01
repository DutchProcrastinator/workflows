# workflows

Reusable GitHub Actions workflows for my repositories.

## Python tests
`python-test.yml` runs Python tests on Python 3.14 by default, with a read-only
token. By default it runs `python -m unittest` in the repository root and installs no dependencies.
A run that finds no tests fails.

```yaml
name: Tests
on:
  push:
  pull_request:
permissions:
  contents: read
jobs:
  test:
    uses: DutchProcrastinator/workflows/.github/workflows/python-test.yml@v1
```

Optional inputs:

| Input | Default | Effect |
|-------|---------|--------|
| `python-version` | `3.14` | Python version to test on |
| `pytest-version` | empty | If set, install exactly this pytest version and run `python -m pytest` |
| `working-directory` | `.` | Folder to install and test in |
| `test-directory` | empty | Folder with the tests; with unittest this runs `discover -s <folder>` |
| `pip-install` | empty | Arguments for `pip install`, e.g. `-r requirements.txt` or `.[dev]` |
| `playwright-browsers` | empty | Browsers to install with Playwright, e.g. `chromium` (needs `playwright` in `pip-install`) |

For pytest, add this to the `test` job:

```yaml
    with:
      pytest-version: "9.1.1"
```

## Lua tests
`lua-test.yml` installs LuaJIT and runs every `tests/test_*.lua` from the repository root,
one file at a time, with a read-only token. A test file fails by exiting with a non-zero status.
A run that finds no test files fails. It has no inputs.

```yaml
jobs:
  test:
    uses: DutchProcrastinator/workflows/.github/workflows/lua-test.yml@v1
```

Use it in the same kind of caller file as above.

## Userscript check
`userscript-check.yml` parses every `*.user.js` in the repository with `node --check` and requires
a `@version` line in its metadata block. It never runs the scripts, has a read-only token and no
inputs. A run that finds no userscripts fails.

```yaml
jobs:
  check:
    uses: DutchProcrastinator/workflows/.github/workflows/userscript-check.yml@v1
```

## Shell check
`shell-check.yml` checks every tracked file with a `sh`, `bash` or `dash` shebang, and every
`.sh` or `.bash` file without a shebang (as bash). Each gets a syntax check (`-n`) and ShellCheck
at error severity. `gradlew` is skipped. Scripts are never run, the token is read-only and there
are no inputs. A run that finds no shell scripts fails.

```yaml
jobs:
  check:
    uses: DutchProcrastinator/workflows/.github/workflows/shell-check.yml@v1
```

## Versioning
Each release has a fixed tag (`v1.5.0`). `v1` moves to the latest compatible release.

## License
GPL-3.0-or-later, see `LICENSE`.
