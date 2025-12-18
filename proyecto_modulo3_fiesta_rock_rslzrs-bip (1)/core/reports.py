from collections import defaultdict
from typing import Dict, List

from core.models import Event, find_event_recursive, revenue_recursive
from core.storage import read_log_rows


def print_events_table(events: List[Event]) -> None:
    print("\nID | Evento | Fecha | Lugar | Precio | Cupos | Vendidas | Disponibles")
    print("-" * 78)
    for ev in events:
        print(f"{ev.event_id:>2} | {ev.name} | {ev.date} | {ev.venue} | ${ev.price} | {ev.capacity} | {ev.sold} | {ev.available}")


def print_event_detail(events: List[Event], event_id: int) -> None:
    ev = find_event_recursive(events, event_id)  # usa recursividad
    if ev is None:
        print("Evento no encontrado.")
        return
    print("\n=== Detalle del Evento ===")
    print(f"ID: {ev.event_id}")
    print(f"Nombre: {ev.name}")
    print(f"Fecha: {ev.date}")
    print(f"Lugar: {ev.venue}")
    print(f"Precio: ${ev.price}")
    print(f"Capacidad: {ev.capacity}")
    print(f"Vendidas: {ev.sold}")
    print(f"Disponibles: {ev.available}")


def build_summary_dict(events: List[Event], log_path: str) -> Dict:
    rows = read_log_rows(log_path)
    total_sales = 0
    total_revenue = 0

    # dict: acumuladores por evento
    qty_by_event = defaultdict(list)  # lista por evento para demostrar list + recursividad

    # set: eventos con al menos 1 venta OK
    events_with_sales = set()

    for r in rows:
        if r.get("status") != "OK":
            continue
        event_id = int(r["event_id"])
        qty = int(r["qty"])
        unit_price = int(r["unit_price"])

        total_sales += 1
        qty_by_event[event_id].append(qty)
        total_revenue += qty * unit_price
        events_with_sales.add(event_id)

    # ingresos por evento (recursivo)
    revenue_by_event = {}
    for ev in events:
        qlist = qty_by_event.get(ev.event_id, [])
        revenue_by_event[ev.event_id] = revenue_recursive(qlist, ev.price)

    summary = {
        "eventos_totales": len(events),
        "ventas_ok_registradas": total_sales,
        "recaudacion_total_clp": total_revenue,
        "eventos_con_ventas_set": sorted(list(events_with_sales)),
        "recaudacion_por_evento_dict": revenue_by_event,
    }
    return summary
