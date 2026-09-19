# Quickstart: Configurar Anticipación de Recordatorio (HU-09)

```bash
.venv/bin/python -m pytest -q
.venv/bin/python main.py
```

Escenario manual:

1. Crear una tarea con anticipación "3" / "días" → guardarla, editarla de
   nuevo y confirmar que el campo de anticipación muestra "3 días".
2. Crear un examen sin indicar anticipación → no debe fallar ni pedir el
   campo como obligatorio.
3. Editar una tarea con recordatorio configurado, cambiar a "2" / "horas"
   → al reabrir para editar, debe mostrar "2 horas" (no "3 días").
4. Editar una tarea con recordatorio y borrar el campo de cantidad → al
   guardar, la tarea queda sin recordatorio.
5. Intentar configurar una anticipación de "0" → se rechaza con un
   mensaje, pero la tarea/examen en sí se guarda igual.
