# Scheduled profile refresh

The workflow checks the profile every four hours and still supports manual runs on main. Pull requests run the generator test suite with read-only permissions. On main, the generation job also runs both generators before handing the two README files to a separate publishing job. No change produces no artifact, commit or pull request.

Only the proposal job can write. It pushes to a new automation/profile-refresh-* branch and opens a PR, never pushes to main, and never approves or merges its own PR. Existing open refresh PRs and snapshots generated against stale main are skipped. README-only merges do not retrigger generation. If a refresh PR remains open long enough to become stale, review or close it before the next refresh.

## Repository prerequisites

- Require a pull request before merging into main, with no bypass for the workflow token. Keep the usual maintainer review path.
- In this repository only, allow GitHub Actions to create pull requests using GITHUB_TOKEN if the setting is off. GitHub may require an explicit workflow-run approval for checks on a token-created PR; approve the check from GitHub after inspecting its origin. Do not introduce a PAT or auto-approve.
- Before enabling the new path, verify the targeted branch protection and the Actions setting. After rollout, verify a no-change run and one real refresh PR; inspect its README-only diff and verify a README-only merge does not restart generation.

Generator failure or an unexpected file change prevents publishing. If PR creation fails after a branch was pushed, diagnose the access error before retrying or cleaning up the branch. Neither case alters main.
