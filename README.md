# Patchwork

> **Fictional story and code.** Patchwork is the practice project of the free
> [MegaLinter training](https://oxsecurity.github.io/megalinter-training/). The company is real, the
> hackathon, the team and this code are invented. Some problems in this repository are deliberate:
> the course teaches how to set MegaLinter up to find them.

Patchwork gathers the open pull requests of all your repositories in one place and suggests who
should review each of them. It won the internal 48-hour hackathon.

## What is inside

- `api/`: the Python service that reads the pull requests and scores the reviewers
- `web/`: the TypeScript page that lists them
- `scripts/`: deployment and backup helpers
- `db/`: the database schema
- `config/`: the settings and the list of reviewers

## Secrets

Patchwork reads its secrets from environment variables. Never write their values in the repository.

| Variable                | Used for                                                             |
|-------------------------|----------------------------------------------------------------------|
| `PATCHWORK_API_KEY`     | Reading the open pull requests (`api/patchwork/github_client.py`)    |
| `PATCHWORK_WEBHOOK_URL` | Daily digest address, password included (`config/notifications.yml`) |

No code of this repository sends the digest yet: the program that does must replace `${PATCHWORK_WEBHOOK_URL}` with the
value of the variable.

## Run it

```sh
cd api && python -m patchwork.app octo/demo
```

Add a number to choose how many reviewers to suggest (3 by default):

```sh
cd api && python -m patchwork.app octo/demo 5
```

The API will receive the repository name and return the suggested reviewers.

## Check your code before you push

[MegaLinter](https://megalinter.io/latest/install-native/) git hooks check your code on this machine, without Docker.
You need Node.js and [uv](https://docs.astral.sh/uv/), and Git Bash on Windows.

Each teammate runs these commands once, from the root of the repository:

```sh
npx mega-linter-runner@beta --install-linters
npx mega-linter-runner@beta --install-hooks pre-commit pre-push
npx mega-linter-runner@beta --approve-repo
```

The last command allows the hooks to run the linters able to execute code of the repository, and the commands listed in
`.mega-linter.yml`. Read what it shows before you answer, in an interactive terminal. It asks again when the
configuration changes. Until you approve, the hooks skip those linters and name them after `Not run:`.

- On commit, the hook checks the staged files. On push, it checks the whole repository
- The hooks run the `NATIVE_LINTERS` of `.mega-linter.yml` only: CI runs the others too
- The hooks **fix files** when they can, and block the commit or the push when errors remain. Review the fixes, stage
  and commit them
- To remove the hooks: `npx mega-linter-runner@beta --uninstall-hooks`

The design notes are in the [hackathon wiki](https://github.com/oxsecurity/patchwork-hackathon-notes/wiki).
