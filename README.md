# 🚀 Platform Engineering & GitOps Challenge

A 30-day hands-on build of a GitOps-driven internal developer platform—
documenting the journey from Kubernetes fundamentals to production readiness.

> **Status:** Day 1 of 30 · **Started:** 1 December 2026 · **Model:** Trunk-Based Development

---

## 🎯 What This Repo Is

This repository is both a **learning log** and a **working platform**.
Over 30 days, it will contain:

- A containerized application and its deployment manifests
- Infrastructure as Code (Terraform) and Helm charts
- GitOps delivery pipelines (Argo CD) with progressive rollouts
- CI pipelines, observability, policy-as-code, and security controls
- Daily reflections documenting decisions, failures, and lessons learned

The goal is not just to *use* these tools, but to practice the **platform
engineering mindset**: treating the platform as a product and developers as
its customers.

---

## 🗂️ Repository Structure

| Path | Purpose |
|---|---|
| `apps/` | Application source code and container build context |
| `infra/terraform/` | Infrastructure as Code (Terraform modules, environments) |
| `gitops/argocd/` | Argo CD applications and GitOps-managed manifests |
| `docs/` | Branching strategy, daily reflections, architecture decisions |
| `.github/workflows/` | CI pipelines (lint, test, build, scan, push) |

```text
.
├── apps/                  # Application code
├── infra/terraform/       # Infrastructure as Code
├── gitops/argocd/         # GitOps applications
├── docs/                  # Strategy & daily reflections
├── .github/workflows/     # CI pipelines
└── README.md
```

---

## 🌿 Branching Model

This repo follows **Trunk-Based Development**:

- `main` is the single source of truth and is always deployable
- All changes arrive via **short-lived branches** and pull requests
- Merges are **squash-only** to keep history linear
- No direct pushes to `main`

Full details: [`docs/branching-strategy.md`](docs/branching-strategy.md)

**Branch naming:** `feat/<slug>` · `fix/<slug>` · `docs/<slug>` · `chore/<slug>`

**Commit format:** `type(scope): description`
(e.g. `feat(platform-api): add health endpoint`)

---

## 📅 30-Day Roadmap

| Week | Theme | Key Topics |
|---|---|---|
| **1** | Foundations | Docker, Kubernetes core objects, health probes |
| **2** | IaC & CI/CD | Terraform, Helm, GitHub Actions |
| **3** | GitOps & Delivery | Argo CD, Kustomize, Argo Rollouts |
| **4** | Production Readiness | Prometheus/Grafana, Kyverno, RBAC, Velero |

Daily reflections live in [`docs/`](docs/).

---

## ✅ Daily Progress

> **Status:** Day 3 of 30 complete · **Paused:** 5–15 Dec · **Resumed:** 16 Dec
> Calendar shifted +12 days — Days 4–30 now run 16 Dec 2026 → 11 Jan 2027

- [x] **Day 1** — Mono-repo setup, branching strategy, reflection
- [x] **Day 2** — Docker fundamentals & multi-stage builds — Multi-stage + distroless cut image 1.13 GB → ___ MB; now non-root, no shell ([benchmarks](docs/day-02-benchmarks.md))
- [x] **Day 3** — Docker Compose local stack  — Compose stack (api + Postgres + Redis) with health-gated startup; `depends_on` alone proven insufficient
- [ ] **Day 4** — Kubernetes cluster setup with kind *(starts 16 Dec)*
- [ ] **Day 5** — Deployments, Services, Namespaces
- [ ] … *(continue through Day 30)*

---

## 🛠️ Prerequisites (what I'm using)

- Docker & Docker Compose
- `kind` or `minikube` for local Kubernetes
- Terraform
- `kubectl`, `helm`, `kustomize`
- GitHub Actions + GHCR
- Argo CD

---

## 📚 Why This Challenge

Platform Engineering is not "DevOps with a new name"—it's the discipline of
building **paved roads** so product teams can ship faster, safer, and more
consistently. This repo is my attempt to build one from first principles,
in public, one day at a time.

---

## 📬 Connect

- **Author:** Jaybee
- **LinkedIn:** (https://www.linkedin.com/in/jaybee-bagas-2504bb116/)

*Consistency, discipline, and continuous learning are the keys to professional growth.* 💪