import pandas as pd
from pathlib import Path

# Filtros solicitados para el segundo CSV
FILTROS_REASON = r"user unknown|bounce(d)? back|internal bounce"

def sanitize_csv(value):
    dangerous = ("=", "+", "-", "@")
    if isinstance(value, str) and value.startswith(dangerous):
        return f"'{value}"
    return value

def procesar_registros_internal(df_valid: pd.DataFrame, internal_dir: Path):
    if df_valid.empty:
        return 0

    # Normalización
    df = df_valid.copy()
    df["Bounce type"] = df["Bounce type"].fillna("").astype(str).str.strip()
    df["Message"] = df["Message"].fillna("").astype(str).str.strip()
    df["Email"] = df["Email"].fillna("").astype(str).str.strip().str.lower()

    # --- ARCHIVO 1: internal_bounces.csv (Solo Emails únicos de tipo Internal) ---
    mask_internal = df["Bounce type"].str.lower() == "internal"
    df_internal_total = df[mask_internal].copy()

    if not df_internal_total.empty:
        path_total = internal_dir / "internal_bounces.csv"
        nuevos_emails = df_internal_total[["Email"]].drop_duplicates()

        if path_total.exists():
            try:
                old = pd.read_csv(path_total, dtype=str)
                old["Email"] = old["Email"].str.lower().str.strip()
                export_total = pd.concat([old, nuevos_emails]).drop_duplicates(subset=["Email"])
            except:
                export_total = nuevos_emails
        else:
            export_total = nuevos_emails

        export_total.to_csv(path_total, index=False, encoding="utf-8")

    # --- ARCHIVO 2: internals_filtrados.csv (Emails + Reason específicos) ---
    mask_motivos = df["Message"].str.lower().str.contains(FILTROS_REASON, na=False)
    df_f = df[mask_motivos].copy()

    if not df_f.empty:
        path_f = internal_dir / "internals_filtrados.csv"
        df_f = df_f.rename(columns={"Message": "Reason"})
        nuevos_f = df_f[["Email", "Reason"]].drop_duplicates()

        if path_f.exists():
            try:
                old_f = pd.read_csv(path_f, dtype=str)
                export_f = pd.concat([old_f, nuevos_f]).drop_duplicates(subset=["Email", "Reason"])
            except:
                export_f = nuevos_f
        else:
            export_f = nuevos_f

        export_f.to_csv(path_f, index=False, encoding="utf-8")

    # Retornamos el conteo de emails únicos procesados en este archivo
    return len(df_internal_total.drop_duplicates(subset=["Email"]))