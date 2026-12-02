from datetime import datetime, timezone

from app.database import SessionLocal
from app.models import Preis, Tankstelle
from app.tankerkoenig import alle_preise_abrufen

BERLIN_LAT = 52.52
BERLIN_LNG = 13.405
RADIUS_KM = 25
SORTEN = ["e5", "e10", "diesel"]


def ist_gueltiger_preis(wert) -> bool:
    return isinstance(wert, (int, float)) and not isinstance(wert, bool)



def main():
    stationen = alle_preise_abrufen(BERLIN_LAT, BERLIN_LNG, RADIUS_KM)
    zeitpunkt = datetime.now(timezone.utc)
    anzahl_neue_tankstellen = 0
    anzahl_preise = 0

    with SessionLocal() as session:
        for eintrag in stationen:
            tankstelle = session.get(Tankstelle, eintrag["id"])
            if tankstelle is None:
                tankstelle = Tankstelle(
                    id=eintrag["id"],
                    name=eintrag["name"],
                    marke=eintrag["marke"],
                    adresse=eintrag["adresse"],
                    ort=eintrag["ort"],
                    lat=eintrag["lat"],
                    lng=eintrag["lng"],
                )
                session.add(tankstelle)
                anzahl_neue_tankstellen += 1

            for sorte in SORTEN:
                preis_wert = eintrag.get(sorte)
                if not ist_gueltiger_preis(preis_wert):
                    continue

                preis = Preis(
                    tankstelle_id=eintrag["id"],
                    sorte=sorte,
                    preis=preis_wert,
                    geoeffnet=eintrag["geoeffnet"],
                    zeitpunkt=zeitpunkt,
                )
                session.add(preis)
                anzahl_preise += 1

        session.commit()

    print(f"{anzahl_neue_tankstellen} neue Tankstellen, {anzahl_preise} Preise gespeichert.")


if __name__ == "__main__":
    main()