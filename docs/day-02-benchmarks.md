# Day 2 Benchmarks — Docker Image Comparison

**Date:** 2 December 2026
**Host:**  WSL2 / Docker Desktop
**Method:** `docker build` timed with `time`, sizes from `docker images --format '{{.Size}}'`,
CVEs from `trivy image --severity HIGH,CRITICAL`

## Results

| Metric | v1 Naive (`python:3.12`) | v2 Multi-stage (`slim`) | v3 Distroless (nonroot) |
|---|---|---|---|
| Image size | 1.13 GB | 136 MB | 69.2 MB |
| Cold build | 55.8 s | 10.2 s | 7.9 s |
| Warm rebuild (source change only) | ___ s | ___ s | ___ s |
| Runs as root? | Yes (UID 0) | Yes (UID 0) | No (UID 65532) |
| Shell present? | Yes | Yes | No |
| HIGH/CRITICAL CVEs | not scanned | not scanned | not scanned |

## Commands used

```bash
time docker build -f Dockerfile.v1 -t platform-api:v1 .
docker images platform-api:v1 --format '{{.Size}}'
trivy image --severity HIGH,CRITICAL platform-api:v1