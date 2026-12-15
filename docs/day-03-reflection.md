# Day 3 Reflection — Docker Compose & Startup Ordering

**Date:** 3 December 2026

## What I built
`compose.yaml` with three services on a dedicated `backend` network, named
`pgdata` volume, and healthchecks for Postgres (`pg_isready`) and Redis
(`redis-cli ping`). API waits on `condition: service_healthy` for both.

## Reflection

**The experiment that mattered.** Removing `condition: service_healthy` and
watching the API hit `connection refused` while Postgres was still initializing
made the lesson physical. "Container running" and "service ready" are different
states, and Compose only guarantees the first unless you ask for the second.

**What `depends_on` does NOT do.** It does not restart my API when Postgres
dies later. Experiment B proved that. Healthchecks solve boot ordering; runtime
resilience still lives in the app (retries, timeouts) and in `restart:` policy.

**A mistake I almost made.** No `start_period` on the Postgres healthcheck.
Without it, the first slow boot would have burned through `retries` and marked
a healthy DB as dead — a self-inflicted outage that looks like a database
problem.

**Why the network is separate.** The `backend` network is a small act of
least-privilege: the API can reach the DB and cache, and nothing on the default
bridge can reach them by accident.

## Tomorrow
Kubernetes cluster setup — moving from one Compose file to the primitives that
Compose is quietly hiding.

## Continuity
Paused 5–15 Dec. Resumed 16 Dec for Day 4. Day 3's psycopg fix was verified
before pausing. Calendar shifted +12 days; end date now 11 Jan 2027.