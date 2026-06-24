# Git Workflow (Novation ReMOTE SL Compact)

Branches:
- main: protected release branch. Only merge release PRs here.
- develop: integration branch for merged features and CI validation.
- feature/<short-desc>: short-lived feature branches.

Commit messages:
- Use Conventional Commits style:
  - feat(scope): short description
  - fix(scope): short description
  - chore(scope): short description
- Reference session handoff files in commit messages when applicable.

Pull Requests:
- Feature -> develop
- develop -> main (release PR)
- Require CI green and at least one review before merging.
