# Informe de validación — Sistema de gestión de datos

**Autor (GitHub):** rslzrs-bip

## 1) Entorno
- Python: ___
- Sistema operativo: ___

## 2) Evidencia (capturas de pantalla)
Inserta capturas (pegar imagen en Word/Google Docs o adjuntar en el LMS):
1. Menú principal
2. Listado de eventos
3. Venta exitosa (muestra el código)
4. Venta fallida (por falta de stock)
5. Cancelación exitosa
6. Archivo `data/salida_log.csv` con registros
7. Archivo `data/salida_resumen.txt` generado

## 3) Casos de prueba ejecutados
### Caso A: listar eventos
- Acción: opción 1
- Resultado esperado: tabla con eventos y disponibilidad
- Resultado obtenido: ✅ / ❌

### Caso B: vender entradas OK
- Acción: opción 3, evento 1, qty 2
- Resultado esperado: venta OK + código, log agregado
- Resultado obtenido: ✅ / ❌

### Caso C: vender entradas sin stock (validación)
- Acción: intentar vender más que disponibles
- Resultado esperado: mensaje de error y no modificar vendidos
- Resultado obtenido: ✅ / ❌

### Caso D: cancelar venta OK
- Acción: opción 4 con el código del Caso B
- Resultado esperado: status CANCELLED y stock devuelto
- Resultado obtenido: ✅ / ❌

## 4) Análisis breve del proceso
- ¿Qué fue lo más difícil?: ___
- ¿Qué aprendiste del módulo?: ___
- ¿Qué mejorarías si tuvieras más tiempo?: ___
