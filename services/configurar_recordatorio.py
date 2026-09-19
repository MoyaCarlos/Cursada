from domain.recordatorio import crear_recordatorio
from repository.recordatorio_repository import RecordatorioRepository


class ConfigurarRecordatorio:
    def __init__(self, recordatorio_repositorio: RecordatorioRepository) -> None:
        self._recordatorios = recordatorio_repositorio

    def ejecutar(self, evento_id: int, anticipacion_minutos: int | None) -> None:
        if anticipacion_minutos is None:
            self._recordatorios.quitar_por_evento(evento_id)
            return
        crear_recordatorio(evento_id, anticipacion_minutos)
        self._recordatorios.configurar(evento_id, anticipacion_minutos)
