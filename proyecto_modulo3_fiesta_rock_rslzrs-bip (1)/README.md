# Proyecto Módulo 3 — Sistema de gestión de datos (Venta de entradas “Fiesta Rock”)

Autor (GitHub): **rslzrs-bip**

## Descripción
Sistema **simple y funcional** en **Python** para gestionar eventos y **venta/cancelación de entradas**.
Incluye:
- Entrada/salida de datos con `print()` y **f-strings**
- Validación de entradas y manejo de errores con `try/except`
- Condicionales, bucles `for/while`, `break` y `continue`
- Funciones con parámetros y `return`
- **Recursividad** (cálculo recursivo de ingresos por evento y búsqueda recursiva)
- Estructuras de datos: `list`, `dict`, `tuple`, `set`
- **Modularización** en archivos `.py` separados y uso de `import`

> Requerimientos del enunciado: ver `docs/documentacion_tecnica.md`.

## Estructura del proyecto
```
.
├── main.py
├── core/
│   ├── models.py
│   ├── storage.py
│   ├── utils.py
│   └── reports.py
├── data/
│   ├── eventos_entrada.csv
│   ├── salida_log.csv
│   └── salida_resumen.txt
└── docs/
    ├── documentacion_tecnica.md
    ├── informe_validacion.md
    └── presentacion.md
```

## Cómo ejecutar
1) Asegúrate de tener Python 3.10+ (ideal).
2) En una terminal dentro de la carpeta del proyecto:
```bash
python main.py
```

## Cómo probar rápido (demo)
- Al iniciar, el sistema carga eventos desde `data/eventos_entrada.csv`.
- Usa el menú para:
  - listar eventos
  - vender entradas
  - cancelar ventas
  - exportar reporte
