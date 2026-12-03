# Contributing to Cura

Thank you for your interest in improving Cura. Contributions are welcome, especially improvements to correctness, usability, accessibility, documentation, testing, and data quality.

Cura handles health-related measurements and interpretations. Changes in this area need particular care: a plausible-looking result is not necessarily a valid clinical result.

## Before you start

1. Search existing issues and pull requests to avoid duplicating work.
2. For a substantial change, open an issue first to discuss the problem and scope.
3. Use synthetic values in examples, tests, screenshots, and issue reports.
4. Never commit real personal health information, medical records, credentials, API keys, or other private data.

Use the issue forms for bug reports, feature requests, improvements, and health-methodology or data concerns.

## Branch conventions

Create a focused branch from the latest `main` branch. Do not commit directly to `main`.

Use lowercase names with hyphens:

| Prefix | Use | Example |
| --- | --- | --- |
| `feat/` | New functionality | `feat/daily-checkin` |
| `fix/` | Bug fixes | `fix/cvd-risk-null-handling` |
| `refactor/` | Internal restructuring | `refactor/metrics-engine` |
| `docs/` | Documentation | `docs/setup-guide` |
| `test/` | Tests and test infrastructure | `test/scoring-boundaries` |
| `chore/` | Tooling and maintenance | `chore/update-dependencies` |
| `ui/` | User-interface work | `ui/report-layout` |

When useful, include the issue number after the prefix, for example `fix/18-cvd-risk-null-handling`.

Keep each branch focused on one coherent change. Avoid mixing unrelated refactors, features, and fixes.

Typical commands:

```bash
git switch main
git pull origin main
git switch -c fix/123-short-description
```

## Commit messages

Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/):

```text
feat: add daily health check-in
fix: handle missing CVD risk inputs
refactor(scoring): centralize lifestyle score calculation
docs: clarify local setup instructions
test: add BMI boundary cases
chore: update development tooling
```

Use an optional scope when it adds clarity, such as `feat(nutrition): ...`. Keep the subject concise and imperative. Use a `BREAKING CHANGE:` footer when a commit introduces a breaking change.

## Pull requests

1. Push your branch and open a pull request against `main`.
2. Fill in the pull request template. Explain the problem, solution, and validation performed.
3. Link the relevant issue with `Closes #123` when the PR resolves it.
4. Keep the diff focused and explain any trade-offs or follow-up work.
5. Respond to review feedback and update the branch as needed.

Prefer small, reviewable pull requests. A PR should not claim that checks passed unless those checks were actually run.

## Validation

The current CI workflow performs a Python syntax/bytecode compilation check. It is not a substitute for unit tests, integration tests, or runtime verification; the repository's automated test suite is still to be established.

Run the same syntax check locally:

```bash
python -m compileall -q app.py main.py modules utils data
```

Also run:

```bash
git diff --check
```

When tests exist for the area you change, run them and add or update regression tests. For calculation changes, include boundary cases, missing/invalid inputs, and reference examples where available.

## Health calculations, methodology, and data

For changes involving health metrics, thresholds, risk models, recommendations, or nutrition data:

- Cite the original guideline, peer-reviewed source, official dataset, or model documentation.
- Record the source version/publication date, units, intended population, and eligibility limits.
- Explain assumptions, missing-data handling, and known limitations.
- Add tests based on published reference cases or synthetic examples where possible.
- Do not silently substitute zero or another meaningful value for missing data.
- Do not imply diagnosis, treatment, or clinical validity beyond what the source supports.
- Seek qualified clinical review for consequential changes before presenting them as clinically reliable.

A source citation alone does not establish that an implementation is correct or appropriate for every population.

## Security and privacy

Do not disclose vulnerabilities in public issues. Follow [SECURITY.md](SECURITY.md) for private reporting guidance.

Do not add real user or patient information to fixtures, logs, screenshots, commits, pull requests, or documentation. Use synthetic examples.

## Review and merging

The maintainer coordinates review and merging. Squash merging is preferred so that each pull request lands as one coherent change on `main`. Branches should be deleted after they are merged.


## Roadmap milestones

The repository includes a manually triggered workflow for setting up the GitHub roadmap:

1. Merge the workflow into `main`.
2. Open **Actions → Configure roadmap milestones**.
3. Select **Run workflow** on the `main` branch.
4. Tick the confirmation input and run it.

The workflow creates the four roadmap milestones if they do not already exist, then assigns the specified issue numbers. It is safe to re-run: issues already in the intended milestone are left alone, and issues assigned to a different milestone are skipped and reported rather than silently moved.

The workflow requires the repository's `GITHUB_TOKEN` to have the `issues: write` permission, which is declared in the workflow. No personal access token is needed. It only assigns milestones; priority labels and repository branch-protection settings are configured separately.
