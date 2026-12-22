# Agent guide

## Project overview

`filext` identifies files from their binary signatures. Public entry points are
`whatfile`, `whatdoc`, and `whatimage` in `filext/functions.py`; individual
signature checks live in `filext/classifiers.py`. Shared byte and signature
helpers live in `filext/utils.py`.

## Development

- Use uv for environment and dependency management. Run `make sync` to install
  the project and development dependencies.
- Run `make lint` and `make test` before submitting changes. `make all` runs
  lint, tests, and a package build.
- Use `make format` to apply Ruff fixes and formatting.
- Keep `pyproject.toml` and `uv.lock` in sync when changing dependencies.
- Keep pre-commit hook revisions in `.pre-commit-config.yaml` current when
  intentionally updating the hook toolchain.

## Classifier behavior

- Classifiers accept paths and bytes; preserve both input forms when changing
  public classifier behavior.
- `whatfile` reads the input once and passes the resulting bytes through the
  document and image checks. Keep lookup serial and deterministic: the first
  matching entry in each ordered mapping wins.
- Preserve the existing signature and trailer checks unless a behavior change
  is intentional and covered by tests. Office formats share ZIP or CFBF
  container signatures, so retain their internal marker checks.
- Add focused tests for supported signatures, invalid matches, path and bytes
  inputs, and any changed ordering or read behavior.

## Repository conventions

- Keep runtime dependencies minimal; development tools belong in the `dev`
  dependency group in `pyproject.toml`.
- Avoid adding concurrency to the classifier lookup: its ordered serial checks
  provide deterministic results and avoid executor overhead.
- Build output and local environments are generated artifacts; do not commit
  them.
