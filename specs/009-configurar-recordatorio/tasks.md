# Tasks: Configurar Anticipación de Recordatorio (HU-09)

## Phase 1: Setup
Ninguno nuevo.

## Phase 2: Foundational

- [ ] T001 En `repository/db.py`, agregar la tabla `recordatorios`
  (`evento_id` PK/FK, `anticipacion_minutos`), ver `data-model.md`.
- [ ] T002 [P] Crear `domain/recordatorio.py`: dataclass `Recordatorio`
  (sin factory todavía).
- [ ] T003 [P] Crear `repository/recordatorio_repository.py` (`Protocol`,
  ver `contracts/recordatorio_repository.md`).
- [ ] T004 Implementar `repository/sqlite_recordatorio_repository.py`
  (upsert con `ON CONFLICT`).
- [ ] T005 [P] Agregar `RecordatorioRepositoryFake` a `tests/fakes.py`.

**Checkpoint**: infraestructura lista.

---

## Phase 3: User Story 1 - Configurar al crear (Priority: P1) 🎯 MVP

### Tests

- [ ] T006 [P] [US1] `tests/domain/test_recordatorio.py`:
  `crear_recordatorio` rechaza anticipación ≤ 0.
- [ ] T007 [P] [US1] `tests/services/test_configurar_recordatorio.py`:
  `ConfigurarRecordatorio` guarda cuando la anticipación es válida; no
  guarda nada si `anticipacion_minutos` es `None`; rechaza (sin guardar)
  si es ≤ 0.
- [ ] T008 [P] [US1] `tests/ui/test_formato_recordatorio.py`:
  `a_minutos(3, "días")` → 4320; `a_minutos(2, "horas")` → 120;
  `desde_minutos(4320)` → `(3, "días")`; `desde_minutos(120)` →
  `(2, "horas")`.

### Implementation

- [ ] T009 [US1] En `domain/recordatorio.py`: `crear_recordatorio(evento_id,
  anticipacion_minutos) -> Recordatorio`, valida > 0 (T006 en verde).
- [ ] T010 [US1] Crear `services/configurar_recordatorio.py`
  (`ConfigurarRecordatorio`): si `anticipacion_minutos` es `None`, llama
  `quitar_por_evento`; si no, valida con `crear_recordatorio()` y llama
  `configurar()` (T007 en verde).
- [ ] T011 [US1] Crear `ui/formato_recordatorio.py`: `a_minutos()`,
  `desde_minutos()` (T008 en verde).
- [ ] T012 [US1] En `ui/ventana_tareas.py` y `ui/ventana_examenes.py`:
  agregar campo "Recordatorio (opcional): [cantidad] [combo días/horas]";
  al guardar la tarea/examen con éxito, llamar
  `ConfigurarRecordatorio.ejecutar()` con el `id` resultante (mostrar
  error de anticipación aparte, sin deshacer el guardado ya hecho).

**Checkpoint**: crear con recordatorio funciona de punta a punta.

---

## Phase 4: User Story 2 - Configurar al editar (Priority: P2)

### Implementation
*(sin tests nuevos de dominio/service — reutilizan los de US1; se agrega
un test de integración del flujo completo)*

- [ ] T013 [P] [US2] `tests/services/test_configurar_recordatorio.py`:
  agregar caso "reemplaza un recordatorio existente" (configurar dos
  veces sobre el mismo evento_id, el segundo valor gana).
- [ ] T014 [US2] En `ui/ventana_tareas.py` y `ui/ventana_examenes.py`: al
  cargar una tarea/examen para editar, precargar el campo de
  recordatorio desde `RecordatorioRepository.obtener_por_evento()`
  (vacío si no tiene); al guardar, mismo flujo que T012 (upsert o quitar
  según corresponda).

**Checkpoint**: editar (agregar/cambiar/quitar) funciona.

---

## Phase 5: Polish

- [ ] T015 [P] Correr `quickstart.md` a mano (los 5 pasos).
- [ ] T016 Revisar el diff completo antes de mergear.
- [ ] T017 Marcar HU-09 como completada en `docs/backlog.md`.
