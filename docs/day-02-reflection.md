# Day 2 Reflection — Docker Fundamentals & Multi-Stage Builds

**Date:** 2 December 2026

## Measured results
| Variant | Size | Cold build | Runs as root? | Shell? |
|---|---|---|---|---|
| v1 Naive (`python:3.12`) | 1.13 GB | 55.8 s | Yes (UID 0) | Yes |
| v2 Multi-stage (`slim`) | 136 MB | ___ s | Yes (UID 0) | Yes |
| v3 Distroless (nonroot) | 69.2 MB | ___ s | No (UID 65532) | No |

Full benchmarks: [`day-02-benchmarks.md`](day-02-benchmarks.md)

## Reflection

**The number that landed.** 1.13 GB → 69.2 MB is a 94% reduction, and none
of it came from clever optimizations — just stage separation and a smaller
base. The build tools never shipped. Most of that 1.13 GB was weight I was
paying to pull, scan, and store on every deploy.

**The shell test was the real lesson.** Sizes are abstract. Running
`--entrypoint sh` inside v3 and getting "executable file not found" made the
attack-surface reduction tangible. No shell, no package manager, no `apt`,
no `curl` — an attacker who lands code execution has almost nothing to pivot
with.

**What distroless costs me.** No `docker exec` for debugging. I accept that
trade here, but I now understand why real teams ship a matching `-debug`
variant rather than giving up on observability.

**Why v2 still runs as root.** I measured it — 136 MB and root — which is
exactly the trap: size and privilege are separate axes. v3 fixed both.
Worth remembering that "small" is not the same as "hardened."

## Tomorrow
Docker Compose — running the API alongside Postgres and Redis as a local stack.