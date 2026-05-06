from pathlib import Path

BASE_PATH = Path("/Users/mariaclara/Desktop/Proyectos/CONSOLAS_CLIKALO")

CONSOLAS = [
    "ValenciaVisit_01",
    "ValenciaVisit_02",
    "Mistral_01",
    "Mistral_02",
    "Leaders",
    "SisiTariffe_IOL",
    "SisiTariffe_Telecom",
    "SisiTariffe_Tiscali"
]

EXPECTED_COLUMNS = ['Email', 'Bounce type', 'Message', 'Date added']

VALID_DOMAINS = {
    "libero.it","virgilio.it","giallo.it","blu.it","windi.it",
    "inwind.it","iol.it","tiscali.it","tiscalinet.it","alice.it",
    "aliceposta.it","tim.it","tin.it"
}