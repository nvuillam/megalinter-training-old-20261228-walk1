# Patchwork

Instructions for the coding agents working in this repository.

## Project

- `api/`: the Python service. Its tests are in `api/tests/`
- `web/`: the TypeScript page
- `scripts/`, `db/` and `config/`: deployment, database schema and settings

## How to work

- Work on a branch and open a pull request to `main`. Never push to `main`
- Start each change from an up to date `main`: pull requests are often merged on GitHub without telling you
- Add or update a test with each change of the API
- Run the tests before you open a pull request. From the `api` folder:
  `uv run --no-project --with pytest python -m pytest`
- Give the pull request a title that says what changes for the user
- Before you say a change is done, check it with MegaLinter on this machine, without Docker:
  `npx mega-linter-runner@beta --native`
  It runs only the `NATIVE_LINTERS` of `.mega-linter.yml`: CI runs the others too
- Never disable a MegaLinter rule or linter without asking me first, including with an ignore comment in the code
