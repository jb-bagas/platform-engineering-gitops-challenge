# Branching Strategy — Platform Engineering Mono-Repo

**Version:** 1.0  
**Date:** 2026-12-01  
**Owner:** Jaybee  
**Model:** Trunk-Based Development

---

## 1. Branch Types

| Branch | Purpose | Lifetime | Merges Into |
|---|---|---|---|
| `main` | Single source of truth. Always deployable. | Permanent | — |
| `feat/<slug>` | New feature or capability | ≤ 3 days | `main` via PR |
| `fix/<slug>` | Bug fix | ≤ 1 day | `main` via PR |
| `docs/<slug>` | Documentation-only change | ≤ 1 day | `main` via PR |
| `chore/<slug>` | Tooling, CI, dependency updates | ≤ 1 day | `main` via PR |

**Rule:** No direct pushes to `main`. All changes arrive via pull request.

---

## 2. Workflow

1. Branch from `main`.
2. Commit in small, logical increments using Conventional Commits.
3. Push the branch and open a PR early (draft PR encouraged).
4. CI must pass before merge.
5. Squash-merge into `main`.
6. Delete the branch immediately after merge.

---

## 3. Conventional Commits

Format: `type(scope): description`

Allowed types: `feat`, `fix`, `docs`, `chore`, `refactor`, `test`, `ci`, `infra`, `gitops`.

Examples:
- `feat(platform-api): add health endpoint`
- `infra(terraform): add remote backend configuration`
- `gitops(argocd): register staging application`

---

## 4. Merge Requirements

- CI pipeline green (lint, test, build — introduced Day 13)
- At least one approval (self-approval permitted during solo challenge, but the PR must exist)
- No merge commits — **squash merge only** to keep `main` history linear
- Branch up to date with `main` before merge

---

## 5. Tagging

- Tags follow SemVer: `vMAJOR.MINOR.PATCH`
- Tags are created **only on `main`** after a merge
- Example: `v0.1.0` after the first working deployment

---

## 6. Rollback Strategy

- **Preferred:** `git revert <commit>` on `main`, then let CI/CD reconcile.
- **Emergency:** Re-deploy the previous tagged release.
- Feature flags (introduced later) are the first line of defense for incomplete features.

---

## 7. Branch Protection Rules (configure on GitHub)

- `main` is protected: no force-push, no deletion.
- Require status checks to pass before merging.
- Require a pull request before merging (even with zero required approvals for solo work).
- Require linear history (enforces squash merge).