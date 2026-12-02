# Day 1 Reflection — Foundations & Branching Strategy

**Date:** 1 December 2026

## What I built
- Mono-repo skeleton: `apps/`, `infra/`, `gitops/`, `docs/`, `.github/workflows/`
- Protected `main`, trunk-based branching strategy, README

## Reflection

**Doing DevOps vs. building a platform.** Doing DevOps means I ship and run my
own service well. Building a platform means I build the paved road so *other*
teams ship and run theirs well. Today shifted my lens from "my code" to
"my customer's experience."

**Why trunk-based over GitFlow.** As a solo learner, GitFlow would let me hide
behind long-lived branches and delay integration. Trunk-based forces small,
frequent merges and keeps `main` always deployable — the exact discipline a
GitOps platform depends on.

**The risk I'm accepting.** A broken commit on `main` blocks everything.
I'll mitigate it with small PRs, CI gates (from Day 13), and revert-first
recovery rather than long debugging sessions on trunk.

**What my structure says.** The top-level folders mirror the platform's
lifecycle — build (`apps`), provision (`infra`), deliver (`gitops`),
document (`docs`), automate (`.github`). The repo is the architecture.

## Tomorrow
Docker fundamentals and multi-stage builds — the first artifact my platform
will deploy.