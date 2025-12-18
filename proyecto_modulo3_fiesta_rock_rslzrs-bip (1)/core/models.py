from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple
import datetime
import random


# Tupla (tuple) para datos inmutables: (currency, locale)
SETTINGS: Tuple[str, str] = ("CLP", "es-CL")


@dataclass
class Event:
    event_id: int
    name: str
    date: str
    venue: str
    price: int
    capacity: int
    sold: int = 0

    @property
    def available(self) -> int:
        return self.capacity - self.sold


def find_event(events: List[Event], event_id: int) -> Optional[Event]:
    for ev in events:  # for requerido
        if ev.event_id == event_id:
            return ev
    return None


def generate_sale_code(event_id: int) -> str:
    # Simple, suficiente para la tarea
    stamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    rand = random.randint(100, 999)
    return f"EV{event_id}-{stamp}-{rand}"


def sell_tickets(events: List[Event], event_id: int, qty: int) -> Dict:
    ev = find_event(events, event_id)
    if ev is None:
        raise ValueError("Evento no existe.")
    if qty <= 0:
        raise ValueError("Cantidad inválida.")
    if qty > ev.available:
        raise ValueError("No hay stock suficiente.")

    ev.sold += qty

    sale = {
        "sale_code": generate_sale_code(event_id),
        "event_id": ev.event_id,
        "event_name": ev.name,
        "qty": qty,
        "unit_price": ev.price,
        "total": qty * ev.price,
        "timestamp": datetime.datetime.now().isoformat(timespec="seconds"),
        "status": "OK",
    }
    return sale


def restore_tickets(events: List[Event], event_id: int, qty: int) -> None:
    ev = find_event(events, event_id)
    if ev is None:
        raise ValueError("Evento no existe.")
    if qty <= 0:
        raise ValueError("Cantidad inválida.")

    # no permitir sold negativo
    ev.sold = max(0, ev.sold - qty)


# Recursividad 1: buscar evento por id recorriendo lista
def find_event_recursive(events: List[Event], event_id: int, idx: int = 0) -> Optional[Event]:
    if idx >= len(events):
        return None
    if events[idx].event_id == event_id:
        return events[idx]
    return find_event_recursive(events, event_id, idx + 1)


# Recursividad 2: calcular ingresos de un evento a partir de qty vendida en un arreglo de ventas
def revenue_recursive(sales_qty: List[int], unit_price: int, idx: int = 0) -> int:
    if idx >= len(sales_qty):
        return 0
    return sales_qty[idx] * unit_price + revenue_recursive(sales_qty, unit_price, idx + 1)
