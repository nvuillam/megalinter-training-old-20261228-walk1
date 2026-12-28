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

The design notes are in the [hackathon wiki](https://github.com/oxsecurity/patchwork-hackathon-notes/wiki).
