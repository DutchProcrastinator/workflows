# workflows

Reusable GitHub Actions workflows for my repositories.

## Python tests
`python-test.yml` runs tests from the repository root, on Python 3.14 by default, with a read-only
token. By default it runs `python -m unittest` and installs no dependencies. A run that finds no
tests fails.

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

For pytest, add this to the `test` job:

```yaml
    with:
      pytest-version: "9.1.1"
```

## Versioning
Each release has a fixed tag (`v1.1.0`). `v1` moves to the latest compatible release.

## License
GPL-3.0-or-later, see `LICENSE`.
