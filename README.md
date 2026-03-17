# Internal Attack Surface Drift Monitor (IASDM)

IASDM is a defensive security lab project that continuously scans an authorised internal network, stores structured snapshots, compares them over time, and flags risky changes such as new hosts, exposed ports, service changes, or web stack drift.

## Purpose

Traditional scanning gives a point-in-time view. IASDM is designed to answer a more useful security question:

**What changed in my internal attack surface since the last scan, and does that matter?**

This project is intended for:
- homelabs
- NAS-hosted cyber security labs
- internal monitoring demonstrations
- GitHub portfolio projects

## Features

- Scheduled internal reconnaissance
- Snapshot-based asset tracking
- Drift detection between scans
- Severity scoring
- JSON report output
- Optional Discord webhook alerts
- Lightweight API dashboard

## Tech stack

- Python 3.11
- FastAPI
- Uvicorn
- PyYAML
- Docker / Docker Compose

## Safe use

Only run this against systems and networks you own or are explicitly authorised to assess.

## Quick start

### 1. Clone repo

```bash
git clone https://github.com/YOUR_USERNAME/iasdm.git
cd iasdm