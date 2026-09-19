from typing import Protocol

from domain.recordatorio import Recordatorio


class RecordatorioRepository(Protocol):
    def configurar(self, evento_id: int, anticipacion_minutos: int) -> Recordatorio:
        """Crea o reemplaza (upsert) el recordatorio de ese evento."""

    def obtener_por_evento(self, evento_id: int) -> Recordatorio | None:
        """El recordatorio de ese evento, o None si no tiene."""

    def quitar_por_evento(self, evento_id: int) -> None:
        """Elimina el recordatorio de ese evento. Idempotente."""
