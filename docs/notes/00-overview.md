# 00 Overview: What is CI/CD?

## In one sentence each

- **CI (Continuous Integration):** every time you change the code, a machine **checks it automatically**
  (tests, lint, format). You find mistakes in minutes, not weeks.
- **CD (Continuous Delivery / Deployment):** after the checks pass, a machine **delivers the result
  automatically**, for example by publishing a package or a website.
  - *Delivery*: always ready to release; a human presses the button.
  - *Deployment*: the release itself is automatic too.

## Why it matters

| Without CI/CD | With CI/CD |
|---|---|
| "It works on my machine." | It works on a clean machine, every time. |
| You forget to run the tests. | The tests always run. |
| A bug is found much later. | A bug is found in the same pull request. |
| Release is a manual, scary job. | Release is one command, or none. |

## The basic flow

```
edit code → commit → push → CI runs checks → ✅ merge → CD releases
                                       └─ ❌ fix and push again
```

## The parts we need

1. **Version control** (git): CI runs on each commit or pull request.
2. **Automated checks**: tests (`pytest`), lint and format (`ruff`).
3. **A CI service**: GitHub Actions runs the checks on a server.
4. **A delivery target**: for example GitHub Pages or a GitHub release.

## Coming notes

Each note is written during its lesson (see `curriculum/`).

- 01 Git and project setup
- 02 Automated tests
- 03 Lint, format, and local hooks
- 04 CI with GitHub Actions
- 05 The pull request flow
- 06 Skills as automation
- 07 CD: delivering the result
