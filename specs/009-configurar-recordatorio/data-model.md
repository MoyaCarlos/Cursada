# Data Model: Configurar Anticipación de Recordatorio (HU-09)

## Recordatorio (dominio)

| Campo                  | Tipo | Reglas                                    |
|-------------------------|------|--------------------------------------------|
| `evento_id`              | int  | Obligatorio. Es el id de la tarea/examen (PK/FK). |
| `anticipacion_minutos`   | int  | Obligatorio. Debe ser mayor a cero.        |

## Tabla SQLite creada en esta historia

```sql
CREATE TABLE IF NOT EXISTS recordatorios (
    evento_id INTEGER PRIMARY KEY REFERENCES eventos(id),
    anticipacion_minutos INTEGER NOT NULL
);
```

Ver ADR-0002: `evento_id` es PK (no hay columna `id` separada) porque se
limita a un recordatorio activo por evento.

## Reglas de validación

- `anticipacion_minutos > 0` → domain (`crear_recordatorio`).
- Configurar un recordatorio nuevo reemplaza al existente para ese
  `evento_id` (upsert) → repository (`configurar`).
- Quitar el recordatorio de un evento no falla si no tenía ninguno →
  repository (`quitar_por_evento`, `DELETE` idempotente).
