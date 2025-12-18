from core.storage import load_events_from_csv, save_sale_log_row, export_summary
from core.utils import ask_int, ask_str, pause, clear_screen
from core.reports import print_events_table, print_event_detail, build_summary_dict
from core.models import sell_tickets, cancel_sale_by_code

DATA_EVENTS = "data/eventos_entrada.csv"
DATA_LOG = "data/salida_log.csv"
DATA_SUMMARY = "data/salida_resumen.txt"


def menu() -> str:
    print("\n=== Sistema de Gestión — Venta de entradas (Fiesta Rock) ===")
    print("1) Listar eventos")
    print("2) Ver detalle de un evento")
    print("3) Vender entradas")
    print("4) Cancelar venta (por código)")
    print("5) Exportar resumen a TXT")
    print("0) Salir")
    return input("Elige una opción: ").strip()


def main():
    events = load_events_from_csv(DATA_EVENTS)
    if not events:
        print("No se cargaron eventos. Revisa data/eventos_entrada.csv")
        return

    # set para evitar códigos de venta duplicados (demostración de set)
    used_sale_codes = set()

    while True:
        clear_screen()
        opt = menu()

        if opt == "1":
            print_events_table(events)
            pause()

        elif opt == "2":
            event_id = ask_int("Ingresa ID del evento: ", min_value=1)
            print_event_detail(events, event_id)
            pause()

        elif opt == "3":
            event_id = ask_int("ID del evento a vender: ", min_value=1)
            qty = ask_int("Cantidad de entradas: ", min_value=1)

            try:
                sale = sell_tickets(events, event_id, qty)
            except ValueError as e:
                print(f"Error: {e}")
                pause()
                continue  # continue requerido en el enunciado

            # Evitar código duplicado: si ocurriera, se genera otro (muy raro, pero sirve para set)
            while sale["sale_code"] in used_sale_codes:
                sale["sale_code"] = sale["sale_code"] + "X"
            used_sale_codes.add(sale["sale_code"])

            save_sale_log_row(DATA_LOG, sale)
            print(f"✅ Venta realizada. Código: {sale['sale_code']}")
            pause()

        elif opt == "4":
            code = ask_str("Ingresa código de venta: ", min_len=4)
            try:
                row = cancel_sale_by_code(events, DATA_LOG, code)
            except ValueError as e:
                print(f"Error: {e}")
                pause()
                continue

            if row:
                print("✅ Venta cancelada y stock devuelto.")
            else:
                print("No se encontró ese código en el log.")
            pause()

        elif opt == "5":
            summary = build_summary_dict(events, DATA_LOG)
            export_summary(DATA_SUMMARY, summary)
            print(f"✅ Resumen exportado en {DATA_SUMMARY}")
            pause()

        elif opt == "0":
            print("Saliendo...")
            break  # break requerido en el enunciado

        else:
            print("Opción inválida.")
            pause()


if __name__ == "__main__":
    main()
