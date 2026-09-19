# Implementation Plan: Configurar Anticipación de Recordatorio (HU-09)

**Branch**: `feature/HU-09-configurar-recordatorio` | **Date**: 2026-09-19 | **Spec**: [spec.md](./spec.md)

## Summary

Agregar la posibilidad de configurar (crear/cambiar/quitar) un único
recordatorio por tarea o examen, expresado como cantidad + unidad
(días/horas) en la UI, guardado como minutos en la base.

## Technical Context

Sin cambios de stack. Se agrega la tabla `recordatorios` (ver ADR-0002 y
`docs/modelo-datos.md`, ya actualizados).

## Constitution Check

- ✅ **DRY**: la conversión cantidad+unidad → minutos vive en un solo lugar
  (`ui/formato_recordatorio.py`, mismo patrón que `ui/formato_fecha.py`).
- ✅ **KISS**: `recordatorios` es una extensión 1-a-1 de `eventos` (como
  `tareas`/`examenes`) — un solo `UPSERT`/`DELETE`, sin lista.
- ✅ **YAGNI**: no se resuelve en esta historia a qué hora del día se
  dispara el recordatorio de una tarea sin hora — eso es HU-10.
- ✅ **Repository / Factory function**: mismos patrones ya establecidos.

Sin violaciones.

## Project Structure

```text
specs/009-configurar-recordatorio/
├── plan.md / research.md / data-model.md / quickstart.md
├── contracts/recordatorio_repository.md
└── tasks.md

repository/db.py                              # + tabla recordatorios
domain/recordatorio.py                        # nuevo: Recordatorio, crear_recordatorio()
repository/recordatorio_repository.py         # nuevo: Protocol
repository/sqlite_recordatorio_repository.py  # nuevo
services/configurar_recordatorio.py           # nuevo
ui/formato_recordatorio.py                    # nuevo: cantidad+unidad <-> minutos
ui/ventana_tareas.py                          # + campo de anticipación
ui/ventana_examenes.py                        # + campo de anticipación
tests/domain/test_recordatorio.py             # nuevo
tests/services/test_configurar_recordatorio.py # nuevo
tests/ui/test_formato_recordatorio.py         # nuevo
tests/fakes.py                                # + RecordatorioRepositoryFake
```

**Structure Decision**: mismo proyecto único.

## Complexity Tracking

*Sin violaciones.*
