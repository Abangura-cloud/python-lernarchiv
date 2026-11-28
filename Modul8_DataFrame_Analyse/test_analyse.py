"""Tests zu analyse.py."""

import pytest

import analyse


def test_lade_dataframe():
    df = analyse.lade_dataframe()
    assert len(df) == 10
    assert list(df.columns) == ["sensor", "ort", "messwert", "qualitaet"]


def test_filtere_verlaessliche_innenmessungen():
    df = analyse.lade_dataframe()
    gefiltert = analyse.filtere_verlaessliche_innenmessungen(df)
    assert len(gefiltert) == 4
    assert (gefiltert["ort"] == "innen").all()
    assert (gefiltert["qualitaet"] == "gut").all()


def test_durchschnitt_pro_sensor():
    df = analyse.lade_dataframe()
    gefiltert = analyse.filtere_verlaessliche_innenmessungen(df)
    ergebnis = analyse.durchschnitt_pro_sensor(gefiltert)

    assert list(ergebnis.columns) == ["mean", "count"]
    assert ergebnis.loc["A", "mean"] == pytest.approx(20.95)
    assert ergebnis.loc["A", "count"] == 2
    assert ergebnis.loc["B", "mean"] == pytest.approx(23.1)
    assert ergebnis.loc["B", "count"] == 1
    assert ergebnis.loc["C", "mean"] == pytest.approx(22.9)
    assert ergebnis.loc["C", "count"] == 1


def test_deutung_nicht_leer():
    text = analyse.deutung()
    assert isinstance(text, str)
    assert len(text.strip()) > 30
