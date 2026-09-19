import pytest

from domain.recordatorio import crear_recordatorio


def test_crear_recordatorio_rechaza_anticipacion_cero():
    with pytest.raises(ValueError):
        crear_recordatorio(evento_id=1, anticipacion_minutos=0)


def test_crear_recordatorio_rechaza_anticipacion_negativa():
    with pytest.raises(ValueError):
        crear_recordatorio(evento_id=1, anticipacion_minutos=-10)


def test_crear_recordatorio_con_anticipacion_valida():
    recordatorio = crear_recordatorio(evento_id=1, anticipacion_minutos=4320)

    assert recordatorio.evento_id == 1
    assert recordatorio.anticipacion_minutos == 4320
