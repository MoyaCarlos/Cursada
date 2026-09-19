import sqlite3

from domain.recordatorio import Recordatorio


class SqliteRecordatorioRepository:
    def __init__(self, conexion: sqlite3.Connection) -> None:
        self._conexion = conexion

    def configurar(self, evento_id: int, anticipacion_minutos: int) -> Recordatorio:
        self._conexion.execute(
            """
            INSERT INTO recordatorios (evento_id, anticipacion_minutos)
            VALUES (?, ?)
            ON CONFLICT(evento_id) DO UPDATE SET anticipacion_minutos = excluded.anticipacion_minutos
            """,
            (evento_id, anticipacion_minutos),
        )
        self._conexion.commit()
        return Recordatorio(evento_id=evento_id, anticipacion_minutos=anticipacion_minutos)

    def obtener_por_evento(self, evento_id: int) -> Recordatorio | None:
        fila = self._conexion.execute(
            "SELECT evento_id, anticipacion_minutos FROM recordatorios WHERE evento_id = ?",
            (evento_id,),
        ).fetchone()
        if fila is None:
            return None
        return Recordatorio(evento_id=fila[0], anticipacion_minutos=fila[1])

    def quitar_por_evento(self, evento_id: int) -> None:
        self._conexion.execute("DELETE FROM recordatorios WHERE evento_id = ?", (evento_id,))
        self._conexion.commit()
