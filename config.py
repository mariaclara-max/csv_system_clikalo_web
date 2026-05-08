# config.py
from pathlib import Path

BASE_PATH = Path("/Users/mariaclara/Desktop/Proyectos/CONSOLAS_CLIKALOWEB")

CONSOLAS = [
    "CompostelaTour_01",
    "CompostelaTour_02",
    "Santiago_viaggi_01",
    "Santiago_viaggi_02",
    "SantaMaria_01",
    "SantaMaria_02",
    "SantaMaria_tour_01",
    "SantaMaria_tour_02"
]

EXPECTED_COLUMNS = ['Email', 'Bounce type', 'Message', 'Date added']

VALID_DOMAINS = {
    "libero.it","virgilio.it","giallo.it","blu.it","windi.it",
    "inwind.it","iol.it","tiscali.it","tiscalinet.it","alice.it",
    "aliceposta.it","tim.it","tin.it"
}