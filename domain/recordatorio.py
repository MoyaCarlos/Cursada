from dataclasses import dataclass


@dataclass
class Recordatorio:
    evento_id: int
    anticipacion_minutos: int


def crear_recordatorio(evento_id: int, anticipacion_minutos: int) -> Recordatorio:
    if anticipacion_minutos <= 0:
        raise ValueError("La anticipación debe ser mayor a cero minutos.")
    return Recordatorio(evento_id=evento_id, anticipacion_minutos=anticipacion_minutos)
