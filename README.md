# Service Desk SLA Analytics

[![Python tests](https://github.com/isaacyanney/service-desk-sla-dashboard/actions/workflows/python-tests.yml/badge.svg)](https://github.com/isaacyanney/service-desk-sla-dashboard/actions/workflows/python-tests.yml)

A tested Python project that turns a synthetic ticket export into clear service-desk KPIs: response SLA, resolution SLA, first-contact resolution, handling times, satisfaction, volume by priority/category and breached-ticket IDs.

## Why this project exists

Good support operations require more than closing tickets. Teams need transparent definitions, reproducible calculations and the ability to identify where service is failing. This repository keeps the calculation logic inspectable rather than hiding it inside a spreadsheet.

## Run the analysis

```bash
python src/analyze_tickets.py \
  --input data/tickets.csv \
  --output output/kpis.json
```

No third-party Python packages are required.

## Example KPI output

The script produces structured JSON containing:

- ticket count
- response and resolution SLA percentages
- first-contact-resolution percentage
- average response and resolution hours
- average satisfaction
- ticket volume by priority and category
- IDs requiring breach review

## Repository structure

```text
├── data/tickets.csv
├── src/analyze_tickets.py
├── tests/test_analysis.py
├── docs/metric-definitions.md
└── .github/workflows/python-tests.yml
```

## SLA targets used in the lab

| Priority | First response | Resolution |
|---|---:|---:|
| P1 | 15 minutes | 4 hours |
| P2 | 30 minutes | 8 hours |
| P3 | 2 hours | 24 hours |
| P4 | 4 hours | 72 hours |

These are illustrative calendar-hour targets, not a claim about an employer's SLA. Waiting states and business calendars are deliberately identified as future enhancements.

## Data integrity

Every ticket and organisation name is synthetic. The metric definitions document explains the limitations of each KPI, including the lab proxy used for first-contact resolution.

## Validation

GitHub Actions runs the unit tests and executes the full analysis on every relevant push or pull request.

## Next iteration

- add business-hours calendars and pause states
- generate an interactive HTML dashboard
- add backlog ageing and trend analysis
- segment performance by team and category
- create an anonymisation step for real exports

## Author

**Isaac Lovelace Yanney** — IT Support & Technical Operations  
[GitHub](https://github.com/isaacyanney) · [LinkedIn](https://www.linkedin.com/in/isaac-lovelace-yanney/)
