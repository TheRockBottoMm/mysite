# CLAUDE.md

This file provides guidance to AI assistants (Claude Code and others) working with this repository.

---

## Repository Status

This repository is currently **empty** — no application code, dependencies, or configuration files exist yet. This CLAUDE.md serves as a starting point and should be updated once the project is initialized.

---

## Development Workflow

### Branch Strategy

- Always develop on the branch specified in your task (e.g., `claude/add-claude-documentation-mMPiX`)
- Never push directly to `main` or `master` without explicit permission
- Create the feature branch locally if it does not yet exist

### Commits and Pushes

- Write clear, descriptive commit messages focused on the "why" rather than the "what"
- Push with: `git push -u origin <branch-name>`
- Do NOT create a pull request unless explicitly requested by the user

---

## AI Assistant Conventions

### General Principles

- Read files before modifying them
- Prefer editing existing files over creating new ones
- Do not add features, refactors, or improvements beyond what was asked
- Do not add comments, docstrings, or type annotations to code you did not change
- Do not introduce speculative abstractions or handle hypothetical future requirements
- Only validate at system boundaries (user input, external APIs) — trust internal framework guarantees

### Security

- Never introduce command injection, XSS, SQL injection, or other OWASP top-10 vulnerabilities
- Never commit secrets, credentials, or `.env` files
- Never skip git hooks (`--no-verify`) unless explicitly instructed

### Risky Actions — Always Confirm First

Before performing any of the following, confirm with the user:
- Deleting files or branches
- Force-pushing or `git reset --hard`
- Amending published commits
- Modifying CI/CD pipelines
- Pushing to `main`/`master`
- Creating/closing/commenting on PRs or issues
- Posting to external services

---

## Project Setup (To Be Completed)

Once the project is initialized, update this file with:

- **Project type**: (e.g., Next.js, Django, Rails, FastAPI, etc.)
- **Language & runtime**: (e.g., Node 20, Python 3.12, Ruby 3.3)
- **How to install dependencies**: (e.g., `npm install`, `pip install -r requirements.txt`)
- **How to start the dev server**: (e.g., `npm run dev`, `python manage.py runserver`)
- **How to run tests**: (e.g., `npm test`, `pytest`)
- **How to lint/format**: (e.g., `npm run lint`, `ruff check .`)
- **Required environment variables**: (document each one with a description)
- **Database setup**: (migrations, seed data, connection string format)
- **Key architectural patterns**: (e.g., MVC, feature-based folders, monorepo layout)

---

## Repository Information

- **Remote**: `http://local_proxy@127.0.0.1:41643/git/TheRockBottoMm/mysite`
- **GitHub**: `therockbottomm/mysite`
- **Default working branch for AI tasks**: `claude/add-claude-documentation-mMPiX`
