# Recordatorio: uno solo por Evento, no una lista

`docs/modelo-datos.md` originalmente diseñó `recordatorios` como una relación
1-a-muchos con `eventos` (varios recordatorios por tarea/examen, cada uno con
su propio `id`). Al implementar HU-09 se decidió, consultando con el usuario,
limitarlo a **como máximo un recordatorio activo por evento**: configurar uno
nuevo reemplaza al anterior. La tabla pasa a ser una extensión 1-a-1 de
`eventos` (mismo patrón que `tareas`/`examenes`): `evento_id` es a la vez PK y
FK, sin columna `id` propia.

Motivo: simplifica la UI (un campo cantidad + unidad, en vez de una lista con
alta/baja) y el round-trip de edición (no hay ambigüedad de qué recordatorio
se está editando). No había ningún requisito concreto de recordatorios
múltiples simultáneos sobre el mismo evento.

Costo aceptado: si en el futuro se necesitan varios recordatorios por evento,
hace falta migrar `recordatorios` a tener un `id` propio otra vez y ajustar
`recordatorio_envios.recordatorio_id` en consecuencia (ver
`docs/modelo-datos.md`).

**Status**: accepted
