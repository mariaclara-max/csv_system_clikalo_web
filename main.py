import sys
import logging
from pathlib import Path
from config import BASE_PATH, CONSOLAS
from processor import process_consola
from logger import setup_logger

# Configuración del logger principal para la consola y archivo
LOGGER = setup_logger("bounce_system.log")

def setup_folders():
    """Crea la estructura de carpetas necesaria para cada consola definida en config.py."""
    LOGGER.info("Verificando y creando estructura de carpetas...")
    for consola in CONSOLAS:
        base = BASE_PATH / consola
        folders = ["INTERNAL", "LOG", "CSV_PROCESADOS", "CSV_CORRUPTOS"]
        for folder in folders:
            (base / folder).mkdir(parents=True, exist_ok=True)
    print("\n✔ Estructura de carpetas lista.")

def detectar_csv_pendientes():
    """Muestra un resumen de cuántos archivos hay listos para procesar."""
    print("\n--- ESTADO DE CONSOLAS (CSV PENDIENTES) ---")
    total_encontrados = 0
    for consola in CONSOLAS:
        path = BASE_PATH / consola
        csvs = list(path.glob("*.csv"))
        if csvs:
            print(f"✔ {consola.ljust(20)} → {len(csvs)} archivos encontrados.")
            total_encontrados += len(csvs)
        else:
            print(f"⚠ {consola.ljust(20)} → Sin archivos.")
    return total_encontrados

def ejecutar_procesamiento():
    """Ejecuta la lógica de procesamiento para todas las consolas."""
    total_pendientes = detectar_csv_pendientes()
    
    if total_pendientes == 0:
        print("\nNo hay archivos para procesar. Mueve los CSV a las carpetas de las consolas.")
        return

    confirmar = input("\n¿Desea comenzar el procesamiento? (s/n): ").lower()
    if confirmar != 's':
        return

    resumen_global = {
        "procesados": 0,
        "internals": 0
    }

    for consola in CONSOLAS:
        path_consola = BASE_PATH / consola
        # Verificar si hay archivos antes de entrar al procesador
        if not list(path_consola.glob("*.csv")):
            continue

        print(f"\n▶ PROCESANDO: {consola}...")
        try:
            # Llamada al motor principal en processor.py
            resultado = process_consola(path_consola, consola)
            
            resumen_global["procesados"] += resultado["procesados"]
            resumen_global["internals"] += resultado["internals"]
            
            print(f"  OK: {resultado['procesados']} archivos procesados.")
            print(f"  Internals detectados: {resultado['internals']}")
        
        except Exception as e:
            LOGGER.error(f"Error crítico procesando la consola {consola}: {e}")
            print(f"  ✖ Error en consola {consola}. Revisa el log de errores.")

    print("\n" + "="*30)
    print("      RESUMEN FINAL")
    print("="*30)
    print(f"Total CSV procesados:   {resumen_global['procesados']}")
    print(f"Total Internals/Reason: {resumen_global['internals']}")
    print("="*30)

def mostrar_menu():
    print("\n" + "="*30)
    print("   SISTEMA DE BOUNCES V2")
    print("="*30)
    print("1. Crear/Verificar carpetas")
    print("2. Detectar archivos pendientes")
    print("3. PROCESAR TODO")
    print("4. Salir")
    return input("\nSeleccione una opción: ")

def main():
    try:
        while True:
            opcion = mostrar_menu()

            if opcion == "1":
                setup_folders()
            
            elif opcion == "2":
                detectar_csv_pendientes()
            
            elif opcion == "3":
                ejecutar_procesamiento()
            
            elif opcion == "4":
                print("\nSaliendo del sistema...")
                sys.exit()
            
            else:
                print("\n⚠ Opción no válida.")

    except KeyboardInterrupt:
        print("\n\nProceso interrumpido por el usuario.")
        sys.exit()

if __name__ == "__main__":
    main()