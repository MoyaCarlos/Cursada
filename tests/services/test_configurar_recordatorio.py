import pytest

from services.configurar_recordatorio import ConfigurarRecordatorio
from tests.fakes import RecordatorioRepositoryFake


def test_configurar_recordatorio_guarda_anticipacion_valida():
    recordatorios = RecordatorioRepositoryFake()
    servicio = ConfigurarRecordatorio(recordatorios)

    servicio.ejecutar(evento_id=1, anticipacion_minutos=4320)

    assert recordatorios.obtener_por_evento(1).anticipacion_minutos == 4320


def test_configurar_recordatorio_none_no_guarda_nada():
    recordatorios = RecordatorioRepositoryFake()
    servicio = ConfigurarRecordatorio(recordatorios)

    servicio.ejecutar(evento_id=1, anticipacion_minutos=None)

    assert recordatorios.obtener_por_evento(1) is None


def test_configurar_recordatorio_none_quita_uno_existente():
    recordatorios = RecordatorioRepositoryFake()
    recordatorios.configurar(1, 4320)
    servicio = ConfigurarRecordatorio(recordatorios)

    servicio.ejecutar(evento_id=1, anticipacion_minutos=None)

    assert recordatorios.obtener_por_evento(1) is None


def test_configurar_recordatorio_rechaza_anticipacion_invalida():
    recordatorios = RecordatorioRepositoryFake()
    servicio = ConfigurarRecordatorio(recordatorios)

    with pytest.raises(ValueError):
        servicio.ejecutar(evento_id=1, anticipacion_minutos=0)

    assert recordatorios.obtener_por_evento(1) is None


def test_configurar_recordatorio_reemplaza_uno_existente():
    recordatorios = RecordatorioRepositoryFake()
    servicio = ConfigurarRecordatorio(recordatorios)
    servicio.ejecutar(evento_id=1, anticipacion_minutos=4320)

    servicio.ejecutar(evento_id=1, anticipacion_minutos=120)

    assert recordatorios.obtener_por_evento(1).anticipacion_minutos == 120
