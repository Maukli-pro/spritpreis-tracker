from scripts.preise_sammeln import ist_gueltiger_preis


def test_kommazahl_ist_gueltig():
    assert ist_gueltiger_preis(1.869) is True

def test_ganze_zahl_ist_gueltig():
    assert ist_gueltiger_preis(2) is True

def test_string_ist_nicht_gueltig():
    assert ist_gueltiger_preis("1.869") is False

def test_false_ist_nicht_gueltig():
    assert ist_gueltiger_preis(False) is False

def test_true_ist_nicht_gueltig():
    assert ist_gueltiger_preis(True) is False

def test_none_ist_nicht_gueltig():
    assert ist_gueltiger_preis(None) is False