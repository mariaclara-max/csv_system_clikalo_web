import pandas as pd
import os

def generar_log_dominios(df, consola, output_path):

    if df is None or df.empty:
        return

    df = df.copy()
    df['dominio'] = df['Email'].str.split('@').str[1].str.lower().str.strip()

    if not os.path.exists(output_path) or os.path.getsize(output_path) == 0:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write("GLOSARIO DOMINIOS\n")
            f.write("ITALIAONLINE, TIM, WIND_TRE, TISCALI, GMAIL, MICROSOFT, OTROS\n\n")

    def agrupar(dom):
        if not dom:
            return "DESCONOCIDO"

        if any(x in dom for x in ['libero.it','virgilio.it','giallo.it','blu.it','iol.it']):
            return 'ITALIAONLINE'
        if any(x in dom for x in ['wind.it','inwind.it']):
            return 'WIND_TRE'
        if 'tiscali' in dom:
            return 'TISCALI'
        if any(x in dom for x in ['alice.it','tim.it','tin.it']):
            return 'TIM'
        if any(x in dom for x in ['gmail','googlemail']):
            return 'GMAIL'
        if any(x in dom for x in ['outlook','hotmail','live']):
            return 'MICROSOFT'

        return 'OTROS'

    df['categoria'] = df['dominio'].apply(agrupar)
    conteo = df['categoria'].value_counts()

    with open(output_path, "a", encoding="utf-8") as f:
        f.write(f"\nCONSOLA: {consola}\n")
        for cat, c in conteo.items():
            f.write(f"{cat} | {c}\n")