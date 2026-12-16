# Your First Hour with Codex: Build with Confidence

A 60-minute, hands-on workshop for developers who are new to AI coding agents.

You will use **Codex** to understand a small API, make a meaningful change, run tests, and review the result. The goal is not to get the agent to write the most code. The goal is to learn a repeatable engineering workflow in which the developer stays responsible for the outcome.

## What you'll build

TaskFlow is a tiny task-management API built with Python, FastAPI, and in-memory storage. It supports:

- `GET /health` — check that the service is running.
- `GET /tasks` — list tasks.
- `GET /tasks/{task_id}` — retrieve one task or return a 404 when it is missing.
- `POST /tasks` — create a task.
- `PATCH /tasks/{task_id}/complete` — mark a task complete.

The in-memory store resets when the server restarts. This is intentional: it keeps the workshop focused on agent-assisted engineering rather than database setup.

## Prerequisites

- Python 3.10 or newer
- Git
- Codex installed and signed in
- A terminal and a code editor

## Run it in under ten minutes

```bash
git clone https://github.com/Kunika1999Malhotra/codex-first-hour.git
cd codex-first-hour
python -m venv .venv
```

Activate the environment:

**macOS/Linux**
```bash
source .venv/bin/activate
```

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies and start the API:

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open the interactive API docs at http://127.0.0.1:8000/docs. Keep the server running. In a second terminal, activate the same virtual environment before running tests.

## Your first hour

### 0–5 minutes: Ask before you change anything

Open this repository in Codex. Start with:

> Read this repository. Do not change any files yet. Explain the architecture, how to run it, the API endpoints, and where the tests live. List any assumptions or risks you notice.

**What to look for:** Does the explanation match the actual files? Ask follow-up questions when it doesn't. An agent's confident explanation is not proof.

### 5–15 minutes: Trace a request

Ask:

> Trace what happens when a client sends POST /tasks. Point me to the relevant files and explain the request validation, object creation, and response. Do not edit anything.

Then inspect `app/main.py` yourself. Confirm that the agent's explanation is grounded in the code.

### 15–25 minutes: Make a small, testable change

Ask Codex:

> I want task titles to be normalized by trimming leading and trailing whitespace. First propose the smallest implementation and a test. Do not edit yet. Explain any edge cases.

Review the proposal. Then ask it to implement the change and add a test. Keep the change small enough that you can understand every line.

### 25–40 minutes: Add a feature

Ask:

> Add `GET /tasks/{task_id}`. It should return the task when found and a 404 with `{"detail": "Task not found"}` when missing. First inspect the existing conventions, propose a plan, and identify tests. Wait for my approval before editing.

After reviewing the plan, authorize implementation. Ask Codex to show the files changed and explain why.

### 40–50 minutes: Verify, don't assume

Ask:

> Run the test suite. If anything fails, explain the failure before changing code. Add tests for both the successful lookup and missing-task case. Do not weaken or delete existing tests to make the suite pass.

Review the diff. Run `pytest -q` yourself too. A green test suite is useful evidence, not a guarantee of correctness.

### 50–60 minutes: Review like an engineer

Ask:

> Review the complete diff as a careful senior engineer. Look for correctness, security, maintainability, missing tests, and behavior changes. Separate definite bugs from suggestions. Do not modify files.

Before finishing, check:
- Can you explain every changed line?
- Do the tests cover success and failure?
- Did the agent introduce unnecessary dependencies or unrelated edits?
- Does the behavior match the requirement?
- Is there anything you would reject or rewrite?

## The agent-use loop

1. **Orient:** Ask the agent to read and explain before editing.
2. **Specify:** State the behavior, constraints, and acceptance criteria.
3. **Plan:** Ask for a small plan and inspect it.
4. **Delegate:** Approve a bounded change.
5. **Verify:** Run tests and inspect the diff yourself.
6. **Own:** Accept, revise, or reject the result. You remain accountable.

## Useful Codex habits

- Give it the relevant context and a clear definition of done.
- Ask it to inspect before editing.
- Prefer one small change over a broad instruction such as "improve the app."
- Ask for tests alongside behavior changes.
- Read the diff and run the project locally.
- Never paste secrets, credentials, customer data, or confidential employer code into an agent.
- Follow your organization's approved tools, data-handling rules, and permission settings.

## Troubleshooting

**`python` is not found:** Try `python3 --version` and use `python3` in place of `python` when creating the environment.

**PowerShell blocks activation:** You can run `.venv\Scripts\python.exe -m pip install -r requirements.txt` and `.venv\Scripts\python.exe -m uvicorn app.main:app --reload` without activating it.

**Port 8000 is busy:** Run `uvicorn app.main:app --reload --port 8001`.

**Tests cannot import the app:** Run `pytest -q` from the repository root with the virtual environment activated.

## Reset the workshop

Stop the server with Ctrl+C. Because the app uses in-memory storage, restarting it clears all tasks. To discard your workshop edits, use Git:

```bash
git status
git diff
```

Only run `git restore .` if you are certain you want to discard all uncommitted changes.

## Completion checklist

- [ ] I started the API locally.
- [ ] I asked Codex to explain before editing.
- [ ] I made a bounded change with a clear acceptance criterion.
- [ ] I added or reviewed tests.
- [ ] I ran the tests and inspected the diff.
- [ ] I can explain and take responsibility for every change.

**One thing I'd change with more time:** replace the in-memory dictionary with a small SQLite repository and add persistence-focused tests. I kept storage in memory for this first-hour exercise so beginners can focus on the agent workflow and engineering judgment.
