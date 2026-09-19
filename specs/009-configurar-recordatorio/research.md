# Research: Configurar Anticipación de Recordatorio (HU-09)

## Conversión cantidad+unidad ↔ minutos vive en la UI, no en el dominio

- **Decisión**: `ui/formato_recordatorio.py` tiene
  `a_minutos(cantidad: int, unidad: str) -> int` y
  `desde_minutos(minutos: int) -> tuple[int, str]` (elige "días" si es
  múltiplo exacto de 1440, si no "horas"). El dominio (`Recordatorio`,
  `crear_recordatorio`) solo trabaja en minutos.
- **Rationale**: mismo criterio que `ui/formato_fecha.py` (HU-06/HU-07
  post-hoc): la unidad día/hora es una conveniencia de presentación para
  que el usuario no calcule minutos a mano, no una regla de negocio.
  `docs/modelo-datos.md` ya había decidido "unidad única (minutos)" desde
  la planificación inicial, precisamente para no tener columnas separadas
  por día/hora en la base.
- **Round-trip**: un valor cargado en horas que resulta ser múltiplo exacto
  de 1440 (ej. 48 horas) se muestra de vuelta como días (2 días) al
  reabrir para editar — son equivalentes, no es un bug, solo se normaliza
  a la unidad más grande posible.

## `configurar_recordatorio` es una operación separada de crear/editar la tarea

- **Decisión**: no se modifica `CrearTarea`/`EditarTarea`/`CrearExamen`/
  `EditarExamen`. La UI, después de guardar la tarea/examen con éxito,
  llama a un service nuevo `ConfigurarRecordatorio(evento_id,
  anticipacion_minutos: int | None)` — `None` significa "sin
  recordatorio", cualquier entero válido crea o reemplaza el existente.
- **Rationale**: mantiene los services de HU-02/03/06/07 sin tocar (ya
  probados, SRP intacto — "crear una tarea" y "configurarle un
  recordatorio" son casos de uso distintos aunque la UI los combine en un
  solo formulario). FR-004 de la spec pide explícitamente que un error de
  anticipación no bloquee el guardado de la tarea/examen — separarlos en
  dos llamadas hace esto trivial: si `ConfigurarRecordatorio` falla, la
  tarea ya se guardó.

## `RecordatorioRepository`: `configurar`/`obtener_por_evento`/`quitar`

- **Decisión**: dado el ADR-0002 (1 a 1 con evento), el contrato no
  necesita `listar`/`obtener(id)` como `TareaRepository` — alcanza con
  `configurar(evento_id, anticipacion_minutos) -> Recordatorio` (upsert),
  `obtener_por_evento(evento_id) -> Recordatorio | None`, y
  `quitar_por_evento(evento_id) -> None`.
- **Rationale**: el contrato refleja exactamente las operaciones que
  `ConfigurarRecordatorio` necesita — no se agregan métodos especulativos
  (YAGNI). `SqliteRecordatorioRepository.configurar()` usa `INSERT ... ON
  CONFLICT(evento_id) DO UPDATE` (SQLite soporta upsert nativo), evitando
  un `SELECT` previo para decidir entre insertar o actualizar.
