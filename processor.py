import shutil
import pandas as pd
from pathlib import Path
from collections import Counter, defaultdict
from datetime import datetime

from config import EXPECTED_COLUMNS, VALID_DOMAINS
from classifier import clasificar_error
from logger import write_log
from domain_logger import generar_log_dominios
from classification_logger import generar_classification_log

RUN_DATE = datetime.now().strftime("%Y-%m-%d")


def validate_dataframe(df):
    if set(df.columns) != set(EXPECTED_COLUMNS):
        raise ValueError("Columnas inválidas")


def clean_dataframe(df):
    df = df.copy()
    df = df.dropna()
    df = df[df["Email"].str.contains("@", na=False)]
    df["domain"] = df["Email"].str.split("@").str[-1].str.lower()

    df_valid = df[df["domain"].isin(VALID_DOMAINS)]
    df_invalid = df[~df["domain"].isin(VALID_DOMAINS)]

    return df_valid, df_invalid


def process_consola(path: Path, name: str):

    internal_dir = path / "INTERNAL"
    log_dir = path / "LOG"
    procesados_dir = path / "CSV_PROCESADOS"
    corruptos_dir = path / "CSV_CORRUPTOS"

    # 📅 Subcarpetas por día
    daily_internal = internal_dir / RUN_DATE
    daily_log = log_dir / RUN_DATE

    daily_internal.mkdir(exist_ok=True)
    daily_log.mkdir(exist_ok=True)

    # 📁 Archivos diarios
    output_csv = daily_internal / "internal_clean.csv"
    blocked_csv = daily_internal / "blocked_users.csv"

    error_log = daily_log / "error_log.log"
    class_log = daily_log / "classification_log.log"
    domain_report = daily_log / "domain_report.log"
    domain_detailed_log = daily_log / "domain_detailed.log"

    error_counter = Counter()
    domain_counter = defaultdict(int)

    for file in path.glob("*.csv"):

        try:
            df = pd.read_csv(file, dtype=str, encoding="utf-8")
            validate_dataframe(df)

            df_valid, df_invalid = clean_dataframe(df)

            if df_valid.empty:
                raise ValueError("Sin datos válidos")

            # =========================
            # CLASIFICACIÓN GLOBAL
            # =========================
            df_valid["error_type"] = df_valid["Message"].apply(clasificar_error)
            error_counter.update(df_valid["error_type"])

            # =========================
            # INTERNAL ORDENADO
            # =========================
            internal = df_valid[df_valid["Bounce type"] == "Internal"].copy()

            if not internal.empty:

                priority_map = {
                    "MAILBOX_NOT_FOUND": 1,
                    "BOUNCED_BACK": 2
                }

                internal["priority"] = internal["error_type"].map(priority_map).fillna(3)

                def map_reason(err):
                    if err == "MAILBOX_NOT_FOUND":
                        return "User unknown"
                    elif err == "BOUNCED_BACK":
                        return "Bounce back"
                    return "Internal bounce"

                internal["Reason"] = internal["error_type"].apply(map_reason)

                internal = internal.sort_values(by="priority")

                internal[["Email", "Reason"]].to_csv(
                    output_csv,
                    mode="a",
                    index=False,
                    header=not output_csv.exists()
                )

            # =========================
            # BLOCKED
            # =========================
            blocked = df_valid[df_valid["error_type"] == "BLOCKED_OR_SPAM"]

            if not blocked.empty:
                blocked[["Email", "Message"]].rename(
                    columns={"Message": "Reason"}
                ).to_csv(blocked_csv, mode="a", index=False, header=not blocked_csv.exists())

            # =========================
            # DOMINIOS
            # =========================
            domain_counts = df_valid["domain"].value_counts()
            for d, c in domain_counts.items():
                domain_counter[d] += c

            generar_log_dominios(df_valid, name, domain_detailed_log)

            # =========================
            # MOVIMIENTO ARCHIVOS
            # =========================
            if not df_invalid.empty:
                df_invalid.to_csv(corruptos_dir / f"{file.stem}.csv", index=False)
                shutil.move(file, corruptos_dir / file.name)
            else:
                shutil.move(file, procesados_dir / file.name)

        except Exception as e:
            write_log(error_log, f"{file.name} | {str(e)}")
            shutil.move(file, corruptos_dir / file.name)

    # =========================
    # LOGS FINALES
    # =========================
    generar_classification_log(class_log, name, error_counter)

    with open(domain_report, "a", encoding="utf-8") as f:
        for dom, c in sorted(domain_counter.items(), key=lambda x: x[1], reverse=True):
            f.write(f"{dom} | {c}\n")