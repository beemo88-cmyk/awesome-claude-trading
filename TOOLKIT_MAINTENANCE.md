# Personal toolkit maintenance standard

Applies to 777 Python Toolkit, 100x Claude Engineer and Awesome Claude Trading.
Maintenance baseline: 1.0.0. This version tracks our integration separately from
upstream software releases and from the overall 777 research phase.

## Install and diagnose

Use Python 3.12 and Node.js 22/npm for the shared diagnostic workflow.
From the repository root:

```bash
python3 -B opencode_doctor.py --bootstrap
```

The doctor installs the pinned OpenCode V1 CLI (1.19.6) in the ignored local
runtime directory. It checks project profiles in a temporary directory with
a separate HOME and password-protected loopback server. It does not make
model calls, open a public port, or upgrade your global OpenCode installation.
Use `--binary /path/to/opencode` to check an existing compatible runtime.

For day-to-day use, follow OPENCODE.md from the repository root; keep all experiments synthetic-only and credentials absent.

## Regression gates

```bash
python3 -B opencode_tools/test_runner.py
python3 -B opencode_tools/run_backtests.py --all
python3 -B -m unittest test_opencode_doctor -v
```

CI runs these commands and the live diagnostic on pushes, pull requests and
manual dispatches. The 777 public gate is source-free; full private-data tests
remain a separate local responsibility. Existing upstream CI remains unchanged.
A loaded permission rule is not an operating-system sandbox; the doctor does
not exercise real model tool calls or test your desktop's global configuration.

## Release discipline

1. Inspect the current branch and inventory before changing files.
2. Work in a scoped branch or clean worktree; preserve upstream code and licenses.
3. Run relevant regression tests and doctor; inspect failures, do not waive silently.
4. Bump maintenance version using semantic versioning: patch for fixes, minor
   for compatible capabilities, major for breaking changes. Record the change
   and test evidence in the commit or release notes.
5. Review diff, exclude private data and secrets, commit and verify the SHA.
   Review automated CI results separately; do not claim a green run until seen.
6. On desktop, pull the verified revision and smoke-test in a clean OpenCode
   profile with a provider you control; confirm any approval prompts.

No automatic deployment, credentials, model subscriptions or external broker
connections are required. No cross-repository agent merging or global profile
changes are implied by this standard.
