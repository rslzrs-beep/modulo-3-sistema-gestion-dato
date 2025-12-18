import os


def clear_screen() -> None:
    # simple y portable
    os.system("cls" if os.name == "nt" else "clear")


def pause() -> None:
    input("\nPresiona Enter para continuar...")


def ask_int(prompt: str, min_value: int | None = None, max_value: int | None = None) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            val = int(raw)
            if min_value is not None and val < min_value:
                print(f"Debe ser >= {min_value}")
                continue
            if max_value is not None and val > max_value:
                print(f"Debe ser <= {max_value}")
                continue
            return val
        except ValueError:
            print("Ingresa un número válido.")


def ask_str(prompt: str, min_len: int = 1) -> str:
    while True:
        s = input(prompt).strip()
        if len(s) < min_len:
            print(f"Debe tener al menos {min_len} caracteres.")
            continue
        return s
