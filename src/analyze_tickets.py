"""Calculate service-desk KPIs from a synthetic CSV export."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from datetime import datetime
from pathlib import Path
from statistics import mean

SLA_HOURS = {
    "P1": {"response": 0.25, "resolution": 4},
    "P2": {"response": 0.5, "resolution": 8},
    "P3": {"response": 2, "resolution": 24},
    "P4": {"response": 4, "resolution": 72},
}


def parse_time(value: str) -> datetime:
    return datetime.fromisoformat(value)


def hours_between(start: str, end: str) -> float:
    return (parse_time(end) - parse_time(start)).total_seconds() / 3600


def analyze(rows: list[dict[str, str]]) -> dict:
    if not rows:
        raise ValueError("No ticket rows supplied")

    enriched = []
    for row in rows:
        priority = row["priority"]
        if priority not in SLA_HOURS:
            raise ValueError(f"Unsupported priority: {priority}")

        response_hours = hours_between(row["opened_at"], row["first_response_at"])
        resolution_hours = hours_between(row["opened_at"], row["resolved_at"])
        targets = SLA_HOURS[priority]
        enriched.append(
            {
                **row,
                "response_hours": round(response_hours, 2),
                "resolution_hours": round(resolution_hours, 2),
                "response_sla_met": response_hours <= targets["response"],
                "resolution_sla_met": resolution_hours <= targets["resolution"],
            }
        )

    count = len(enriched)
    first_contact = [
        r for r in enriched
        if r["resolution_group"] == "Service Desk" and int(r["reopen_count"]) == 0
    ]

    return {
        "ticket_count": count,
        "response_sla_percent": round(100 * sum(r["response_sla_met"] for r in enriched) / count, 1),
        "resolution_sla_percent": round(100 * sum(r["resolution_sla_met"] for r in enriched) / count, 1),
        "first_contact_resolution_percent": round(100 * len(first_contact) / count, 1),
        "average_response_hours": round(mean(r["response_hours"] for r in enriched), 2),
        "average_resolution_hours": round(mean(r["resolution_hours"] for r in enriched), 2),
        "average_satisfaction": round(mean(int(r["satisfaction"]) for r in enriched), 2),
        "tickets_by_priority": dict(sorted(Counter(r["priority"] for r in enriched).items())),
        "tickets_by_category": dict(Counter(r["category"] for r in enriched).most_common()),
        "breached_ticket_ids": [
            r["ticket_id"] for r in enriched
            if not r["response_sla_met"] or not r["resolution_sla_met"]
        ],
    }


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=Path("data/tickets.csv"))
    parser.add_argument("--output", type=Path, default=Path("output/kpis.json"))
    args = parser.parse_args()

    result = analyze(load_csv(args.input))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
