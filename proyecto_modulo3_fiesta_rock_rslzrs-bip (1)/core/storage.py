import csv
import os
from typing import Dict, List, Optional

from core.models import Event, restore_tickets


def load_events_from_csv(path: str) -> List[Event]:
    events: List[Event] = []
    if not os.path.exists(path):
        return events

    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                event = Event(
                    event_id=int(row["event_id"]),
                    name=row["name"].strip(),
                    date=row["date"].strip(),
                    venue=row["venue"].strip(),
                    price=int(row["price"]),
                    capacity=int(row["capacity"]),
                    sold=int(row.get("sold", 0) or 0),
                )
                events.append(event)
            except (ValueError, KeyError):
                # Validación: si una fila está mala, se salta
                continue
    return events


def ensure_log_header(path: str) -> None:
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["sale_code", "event_id", "qty", "unit_price", "total", "timestamp", "status"])


def save_sale_log_row(path: str, sale: Dict) -> None:
    ensure_log_header(path)
    with open(path, "a", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            sale["sale_code"],
            sale["event_id"],
            sale["qty"],
            sale["unit_price"],
            sale["total"],
            sale["timestamp"],
            sale["status"],
        ])


def read_log_rows(path: str) -> List[Dict]:
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        return []
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return [row for row in reader]


def write_log_rows(path: str, rows: List[Dict]) -> None:
    ensure_log_header(path)
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["sale_code", "event_id", "qty", "unit_price", "total", "timestamp", "status"])
        writer.writeheader()
        for r in rows:
            writer.writerow(r)


def cancel_sale_by_code(events: List[Event], log_path: str, code: str) -> Optional[Dict]:
    rows = read_log_rows(log_path)
    if not rows:
        return None

    found: Optional[Dict] = None

    for r in rows:
        if r["sale_code"] == code and r["status"] == "OK":
            # devolver stock
            restore_tickets(events, int(r["event_id"]), int(r["qty"]))
            r["status"] = "CANCELLED"
            found = r
            break

    write_log_rows(log_path, rows)
    return found


def export_summary(path: str, summary: Dict) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    lines = []
    lines.append("=== Resumen del Sistema (Fiesta Rock) ===")
    lines.append("")
    for k, v in summary.items():
        lines.append(f"{k}: {v}")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
