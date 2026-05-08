# classification_logger.py
import os
from datetime import datetime

def generar_classification_log(class_log, consola, error_counter, fecha_csv="N/A"):
    # GLOSARIO (Solo la primera vez)
    if not os.path.exists(class_log) or os.path.getsize(class_log) == 0:
        with open(class_log, "w", encoding="utf-8") as f:
            f.write("============================================================\n")
            f.write("             GLOSARIO DE CATEGORÍAS DE ERROR\n")
            f.write("============================================================\n")
            f.write("• ARUBA_SPECIFIC_BLOCK: Bloqueo específico de Aruba.it.\n")
            f.write("• BLOCKED_OR_SPAM: Bloqueo por spam.\n")
            f.write("• CONNECTION_ERROR: Fallo técnico de red.\n")
            f.write("• GMAIL_RATE_LIMIT: Gmail detectó demasiados envíos.\n")
            f.write("• MAILBOX_NOT_FOUND: El correo no existe.\n")
            f.write("• LOW_REPUTATION_OR_IP_BLOCKED: Bloqueo por IP en listas negras.\n")
            f.write("• SPAM_FILTER_REJECTION: Marcado como spam.\n")
            f.write("• SMTP_ERROR: Error técnico en el protocolo de comunicación de correo.\n")
            f.write("• QUOTA_EXCEEDED: El buzón del destinatario está lleno.\n")
            f.write("• UNKNOWN_ERROR: Errores no clasificados.\n")
            f.write("============================================================\n\n")
    
    # Fecha de hoy para el registro
    fecha_descarga = datetime.now().strftime("%d/%m/%Y")

    with open(class_log, "a", encoding="utf-8") as f:
        f.write(f"NOMBRE_CONSOLA: {consola}\n")
        f.write("============================================================\n\n")
        f.write(f"FECHA DESCARGA: {fecha_descarga}\n")
        f.write(f"FECHA CREACION CSV: {fecha_csv}\n")

        for err, count in error_counter.items():
            f.write(f"TIPO_ERROR: {err} | CANTIDAD: {count}\n")

        f.write("-" * 40 + "\n\n")