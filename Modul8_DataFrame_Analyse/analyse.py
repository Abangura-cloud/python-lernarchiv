"""Gerüst für die Übung: Eine eigene Datenanalyse mit einem DataFrame.

Fülle die markierten Stellen aus. Führe die Datei danach mit
`python analyse.py` aus, um deine Zwischenergebnisse zu prüfen.
"""

import pandas as pd

daten = {
    "sensor": ["A", "A", "B", "B", "C", "C", "A", "B", "C", "A"],
    "ort": ["innen", "aussen", "innen", "aussen", "innen", "aussen", "innen", "innen", "aussen", "aussen"],
    "messwert": [21.5, 8.3, 19.8, 5.1, 22.9, 7.6, 20.4, 23.1, 6.9, 9.0],
    "qualitaet": ["gut", "gut", "schlecht", "gut", "gut", "schlecht", "gut", "gut", "gut", "schlecht"],
}


def lade_dataframe() -> pd.DataFrame:
    """Baut aus dem Dictionary `daten` einen DataFrame und gibt ihn zurück."""
    return pd.DataFrame(daten)


def filtere_verlaessliche_innenmessungen(df: pd.DataFrame) -> pd.DataFrame:
    """Filtert auf Zeilen mit ort == 'innen' und qualitaet == 'gut'."""
    return df[(df["ort"] == "innen") & (df["qualitaet"] == "gut")]


def durchschnitt_pro_sensor(gefiltert: pd.DataFrame) -> pd.DataFrame:
    """Gruppiert die gefilterte Teilmenge nach sensor und berechnet je
    Sensor den durchschnittlichen messwert sowie die Anzahl der
    eingeflossenen Messungen.
    """
    return gefiltert.groupby("sensor")["messwert"].agg(["mean", "count"])


def deutung() -> str:
    """Hält die Deutung der Ergebnisse in zwei bis drei Sätzen fest."""
    return (
        "Sensor B liefert mit 23,10 im Schnitt den höchsten verlässlichen Innenwert, "
        "knapp vor Sensor C (22,90) und Sensor A (20,95). Diese Aussage ist jedoch "
        "kaum belastbar, da für Sensor B und Sensor C jeweils nur ein einziger gültiger "
        "Innenmesswert vorliegt (und selbst für Sensor A nur zwei). Zudem zeigt die "
        "reine Zahlentabelle nicht auf einen Blick, wie stark die Einzelwerte streuen "
        "und ob der Unterschied von rund zwei Einheiten im Gesamtkontext groß oder "
        "gering ist – genau das lässt sich mit einem Diagramm deutlich besser erfassen."
    )


def main() -> None:
    df = lade_dataframe()
    print("Kompletter DataFrame:")
    print(df)

    gefiltert = filtere_verlaessliche_innenmessungen(df)
    print(f"\nVerlässliche Innenmessungen (Anzahl: {len(gefiltert)}):")
    print(gefiltert)

    ergebnis = durchschnitt_pro_sensor(gefiltert)
    print("\nDurchschnitt pro Sensor:")
    print(ergebnis)

    print("\nDeutung:")
    print(deutung())


if __name__ == "__main__":
    main()
