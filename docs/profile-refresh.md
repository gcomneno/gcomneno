# Scheduled profile refresh

The workflow checks the profile every four hours and still supports manual runs on main. Every pull request targeting `main`, including documentation-only changes, runs the read-only `generate` check. Wait for that check before merging. The PR workflow does not run generators that need secrets or create a review branch. On main, the generation job also runs both generators before handing the two README files to a separate proposal job. No change produces no artifact, commit or branch.

Only the proposal job can write. It pushes to an automation/profile-refresh-* branch, never to main. It has read-only access to pull requests, so it cannot create, approve or merge them. Open the comparison link in the Actions run summary, review the bilingual diff, then open a PR and check its CI before merging. Existing open refresh PRs, stale bases and repeated runs for the same base do not create extra branches. README-only merges do not retrigger generation.

Keep main protected: changes go through a PR, with no administrator or workflow-token bypass. Leave the repository setting that lets GitHub Actions create and approve pull requests off. No personal access token or app credential is needed.

After rollout, verify a no-change run and one real refresh branch; inspect its README-only diff and verify a README-only merge does not restart generation. Generator failure or unexpected tracked file changes must prevent publishing.
