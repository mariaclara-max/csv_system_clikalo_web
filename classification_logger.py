import os

def generar_classification_log(class_log, consola, error_counter):

    # GLOSARIO (solo primera vez en el archivo del día)
    if not os.path.exists(class_log) or os.path.getsize(class_log) == 0:
        with open(class_log, "w", encoding="utf-8") as f:
            f.write("GLOSARIO TIPOS DE ERROR\n")
            f.write("BOUNCED_BACK\n")
            f.write("QUOTA_EXCEEDED\n")
            f.write("MAILBOX_NOT_FOUND\n")
            f.write("CONNECTION_ERROR\n")
            f.write("BLOCKED_OR_SPAM\n")
            f.write("SMTP_ERROR\n")
            f.write("UNKNOWN_ERROR\n\n")

    with open(class_log, "a", encoding="utf-8") as f:
        f.write(f"CONSOLA: {consola}\n")

        for err, count in error_counter.items():
            f.write(f"{err} | {count}\n")

        f.write("\n")