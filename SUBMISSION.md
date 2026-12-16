# Take-home submission notes

## What I built

I built TaskFlow, a small FastAPI task-management API, and a first-hour Codex workshop for developers who are new to coding agents. The tutorial takes participants from repository exploration to a bounded feature change, automated tests, and a human-led code review. The repository also includes a four-week adoption program with measurable outcomes.

## How I used the coding agent

In this Codex session, I inspected the starter API and its existing tests, added `GET /tasks/{task_id}` using the existing in-memory store and 404 convention, and added tests for a found task and a missing task. I reviewed the changed code. I could not run `pytest -q`: the available `python` command is a Windows Store stub that cannot start in this environment, so dependency installation and runtime verification remain outstanding.

## What I would change with more time

I would replace the in-memory task store with SQLite and add persistence, migration, and integration tests. I kept the initial project deliberately small so a first-time user can spend the hour learning the agent workflow rather than configuring infrastructure.

## Final checks before submission

- [ ] I personally ran the setup commands from a clean clone.
- [ ] I ran `pytest -q` and confirmed the result.
- [ ] I completed the tutorial using Codex and updated this note to reflect what I actually did.
- [ ] I reviewed the complete Git diff and can explain every line.
- [ ] I removed secrets, tokens, personal data, and employer material.
- [ ] The repository is public and the URL opens in a logged-out browser.
- [ ] I checked that the repository name and links in this document are correct.
