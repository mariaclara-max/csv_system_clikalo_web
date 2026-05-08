import csv
import shutil
import pandas as pd
from pathlib import Path
from collections import Counter
from datetime import datetime

from config import EXPECTED_COLUMNS, VALID_DOMAINS
from classifier import clasificar_error
from internal_processor import procesar_registros_internal
from classification_logger import generar_classification_log
from domain_logger import generar_log_dominios
from backup_manager import gestionar_backups

def detectar_delimitador(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        sample = f.read(2048)
    return csv.Sniffer().sniff(sample).delimiter

def process_consola(path: Path, name: str):
    internal_dir, log_dir = path / "INTERNAL", path / "LOG"
    procesados_dir, corruptos_dir = path / "CSV_PROCESADOS", path / "CSV_CORRUPTOS"

    error_counter = Counter()
    fecha_csv_detectada = "N/A"
    csv_procesados = 0
    total_internals = 0

    for file in path.glob("*.csv"):
        if file.name.startswith("~$"): continue
        try:
            sep = detectar_delimitador(file)
            df = pd.read_csv(file, dtype=str, encoding="utf-8", sep=sep)

            if df.empty or not set(EXPECTED_COLUMNS).issubset(df.columns):
                shutil.move(file, corruptos_dir / file.name)
                continue

            fecha_csv_detectada = pd.to_datetime(df["Date added"].iloc[0]).strftime("%d/%m/%Y")
            
            # Limpieza y filtrado de dominios
            df["Email"] = df["Email"].fillna("").str.strip()
            df["domain"] = df["Email"].str.extract(r'@(.+)$')[0].fillna("").str.lower()
            df_valid = df[df["domain"].isin(VALID_DOMAINS)].copy()

            if not df_valid.empty:
                # Clasificar para el log
                df_valid["error_type"] = df_valid["Message"].apply(lambda x: clasificar_error(x, log_dir))
                error_counter.update(df_valid["error_type"])

                # Procesar INTERNAL (CSV 1 y CSV 2)
                total_internals += procesar_registros_internal(df_valid, internal_dir)
                
                # Reporte dominios
                generar_log_dominios(df_valid, name, log_dir / "domain_report.log")

            shutil.move(file, procesados_dir / file.name)
            csv_procesados += 1

        except Exception:
            shutil.move(file, corruptos_dir / file.name)

    generar_classification_log(log_dir / "classification_log.log", name, error_counter, fecha_csv_detectada)
    gestionar_backups(procesados_dir)

    return {"procesados": csv_procesados, "internals": total_internals}