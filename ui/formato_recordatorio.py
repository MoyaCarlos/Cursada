MINUTOS_POR_DIA = 24 * 60
MINUTOS_POR_HORA = 60


def a_minutos(cantidad: int, unidad: str) -> int:
    if unidad == "días":
        return cantidad * MINUTOS_POR_DIA
    if unidad == "horas":
        return cantidad * MINUTOS_POR_HORA
    raise ValueError(f"Unidad desconocida: {unidad!r}")


def desde_minutos(minutos: int) -> tuple[int, str]:
    if minutos % MINUTOS_POR_DIA == 0:
        return minutos // MINUTOS_POR_DIA, "días"
    return minutos // MINUTOS_POR_HORA, "horas"
