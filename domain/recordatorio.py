from dataclasses import dataclass


@dataclass
class Recordatorio:
    evento_id: int
    anticipacion_minutos: int
