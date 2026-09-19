from ui.formato_recordatorio import a_minutos, desde_minutos


def test_a_minutos_dias():
    assert a_minutos(3, "días") == 4320


def test_a_minutos_horas():
    assert a_minutos(2, "horas") == 120


def test_desde_minutos_multiplo_de_dia():
    assert desde_minutos(4320) == (3, "días")


def test_desde_minutos_no_multiplo_de_dia():
    assert desde_minutos(120) == (2, "horas")
