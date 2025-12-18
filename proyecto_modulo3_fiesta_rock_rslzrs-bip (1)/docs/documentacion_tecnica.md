# Documentación técnica — Sistema de gestión de datos (Módulo 3)

## 1) Objetivo del sistema
Implementar un sistema en Python que gestione **datos de eventos** y **ventas de entradas**.

Cumple con los requerimientos del enunciado:
- Entrada/salida + validaciones
- Condicionales, bucles, break/continue
- Funciones + return + recursividad
- Estructuras de datos (list/dict/tuple/set)
- Modularización por módulos e imports

## 2) Funcionalidades implementadas
- **Listar eventos** (tabla)
- **Ver detalle de evento** (búsqueda recursiva)
- **Vender entradas** (validación de stock y cantidad)
- **Cancelar venta** por código (marca CANCELLED y devuelve stock)
- **Exportar resumen** a TXT

## 3) Estructuras de datos utilizadas
- `list`: lista principal de `Event` (eventos) y lista de cantidades por evento (`qty_by_event[event_id]`)
- `dict`: resumen final y ventas (registro de venta en forma de diccionario)
- `tuple`: `SETTINGS = ("CLP", "es-CL")` como ejemplo de dato inmutable
- `set`: `used_sale_codes` y `events_with_sales` para evitar duplicados

## 4) Recursividad
- `find_event_recursive()` en `core/models.py`: busca un evento por id recorriendo la lista con llamadas recursivas.
- `revenue_recursive()` en `core/models.py`: calcula ingresos por evento sumando recursivamente.

## 5) Manejo de excepciones y validación
- Inputs numéricos: `ask_int()` valida entero y rangos (while + try/except).
- Ventas: `sell_tickets()` levanta `ValueError` si el evento no existe, si qty <= 0 o si no hay stock.
- El menú usa `continue` para volver al inicio si hubo error.

## 6) Modularización (archivos)
- `main.py`: menú e interacción con usuario
- `core/models.py`: modelo `Event`, ventas, y funciones recursivas
- `core/storage.py`: lectura/escritura CSV y exportación TXT
- `core/utils.py`: validación de entradas y utilidades
- `core/reports.py`: reportes en pantalla y resumen

## 7) Archivos de prueba (entrada y salida)
- `data/eventos_entrada.csv`: eventos de ejemplo
- `data/salida_log.csv`: log de ventas (se completa al vender/cancelar)
- `data/salida_resumen.txt`: resumen exportado

## 8) Buenas prácticas (PEP 8)
- Nombres en `snake_case`
- Indentación 4 espacios
- Código modular, con comentarios mínimos pero claros
