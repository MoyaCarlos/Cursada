# Feature Specification: Configurar Anticipación de Recordatorio (HU-09)

**Feature Branch**: `feature/HU-09-configurar-recordatorio`

**Created**: 2026-09-19

**Status**: Draft

**Input**: User description: "HU-09: Configurar anticipación de recordatorio al crear/editar una tarea o examen (ej: 3 días antes, 2 horas antes)."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Configurar un recordatorio al crear una tarea o examen (Priority: P1)

Como usuario, quiero indicar con cuánta anticipación (en días u horas)
quiero que me avisen sobre una tarea o examen, al mismo tiempo que la
cargo, para no tener que configurarlo por separado.

**Why this priority**: Es el prerequisito de todo el resto de Recordatorios
(HU-10/HU-11/HU-12) — sin esto no hay nada que el motor pueda disparar.

**Independent Test**: Crear una tarea (o examen) indicando una anticipación
y verificar que queda guardada, consultable contra esa tarea/examen.

**Acceptance Scenarios**:

1. **Given** el usuario está creando una tarea,
   **When** indica "3" con unidad "días" como anticipación,
   **Then** queda guardado un recordatorio de 4320 minutos de anticipación
   para esa tarea.
2. **Given** el usuario está creando un examen,
   **When** no indica ninguna anticipación,
   **Then** el examen se crea sin ningún recordatorio asociado.
3. **Given** el usuario está creando una tarea,
   **When** indica una cantidad de anticipación menor o igual a cero,
   **Then** el sistema rechaza esa parte de la operación y explica que la
   anticipación debe ser mayor a cero (la tarea en sí puede seguir
   creándose sin recordatorio, ver Assumptions).

---

### User Story 2 - Configurar el recordatorio al editar una tarea o examen (Priority: P2)

Como usuario, quiero poder agregar, cambiar o quitar la anticipación de una
tarea/examen que ya cargué.

**Why this priority**: Igual de necesaria que US1, pero depende de que la
tarea/examen ya exista (viene después en la implementación).

**Independent Test**: Editar una tarea con un recordatorio ya configurado,
cambiar la anticipación, y verificar que se actualiza (reemplaza a la
anterior, no se acumulan — ver `docs/adr/0002-recordatorio-unico-por-evento.md`).

**Acceptance Scenarios**:

1. **Given** una tarea tiene un recordatorio de "3 días antes",
   **When** el usuario la edita y cambia la anticipación a "2 horas antes",
   **Then** el recordatorio queda en 120 minutos (el anterior no persiste).
2. **Given** una tarea tiene un recordatorio configurado,
   **When** el usuario la edita y borra el valor de anticipación,
   **Then** la tarea queda sin ningún recordatorio asociado.
3. **Given** el usuario edita una tarea que ya tenía un recordatorio,
   **When** no toca el campo de anticipación,
   **Then** el recordatorio existente no se modifica.

---

### Edge Cases

Reglas en formato EARS:

- **Ubicuo**: El sistema SIEMPRE permite como máximo un recordatorio activo
  por tarea o examen — configurar uno nuevo reemplaza al anterior.
- **Basado en evento**: CUANDO el usuario indica una anticipación con
  cantidad menor o igual a cero, el sistema DEBE rechazar esa configuración
  e indicar el motivo, sin impedir que la tarea/examen en sí se guarde.
- **Opcional**: La anticipación es opcional; una tarea o examen puede
  existir sin ningún recordatorio configurado.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Users MUST be able to specify a reminder anticipación (an
  amount plus a unit: días or horas) when creating a tarea or examen.
- **FR-002**: Users MUST be able to add, change, or remove the anticipación
  of an existing tarea or examen when editing it.
- **FR-003**: System MUST store anticipación as a single value in minutes,
  associated to the tarea/examen (its evento_id).
- **FR-004**: System MUST reject an anticipación amount less than or equal
  to zero, without blocking the tarea/examen's own creation or edit.
- **FR-005**: Configuring a new anticipación for a tarea/examen MUST
  replace any previous one — never accumulate more than one.

### Key Entities

- **Recordatorio**: ver `CONTEXT.md`. En esta historia: `evento_id`,
  `anticipacion_minutos`. Como máximo uno por tarea/examen.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: El 100% de las tareas/exámenes con anticipación configurada
  la conservan correctamente en minutos, sin importar si el usuario la
  ingresó en días o en horas.
- **SC-002**: El 100% de los intentos de configurar una anticipación
  inválida (≤ 0) son rechazados sin impedir guardar la tarea/examen.

## Assumptions

- El disparo real del recordatorio (motor en background, notificación) es
  HU-10/HU-11/HU-12, historias aparte — acá solo se configura la regla.
- Para tareas (que no tienen hora), el motor de recordatorios (HU-10)
  deberá decidir a qué hora del día calcular el disparo — queda como nota
  para esa historia, no se resuelve acá.
