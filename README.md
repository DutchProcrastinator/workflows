# workflows

Reusable GitHub Actions workflows for my repositories.

## Python tests
`python-test.yml` runs `python -m unittest` from the repository root, on Python 3.14 by default,
with a read-only token. It installs no dependencies, and a run that finds no tests fails.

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

Optional input: `python-version`.

## Versioning
Each release has a fixed tag (`v1.0.0`). `v1` moves to the latest compatible release.

## License
GPL-3.0-or-later, see `LICENSE`.
