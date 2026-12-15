import time
from datetime import datetime

from scripts.preise_sammeln import main as einmal_sammeln

INTERVALL_MINUTEN = 15

def schleife():
    while True:
        print(f"[{datetime.now():%H:%M:%S}] Durchlauf startet...")
        try:
            einmal_sammeln()
        except Exception as e:
            print(f"Fehler aufgetreten: {e}")
        print(f"Nächster Durchlauf in {INTERVALL_MINUTEN} Minuten.")
        time.sleep(INTERVALL_MINUTEN * 60)


if __name__ == "__main__":
    try:
        schleife()
    except KeyboardInterrupt:
        print("Sammeln beendet.")