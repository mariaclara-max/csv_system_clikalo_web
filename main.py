from config import BASE_PATH, CONSOLAS
from processor import process_consola


def setup():
    for consola in CONSOLAS:
        base = BASE_PATH / consola

        for folder in [
            "INTERNAL",
            "LOG",
            "CSV_PROCESADOS",
            "CSV_CORRUPTOS"
        ]:
            (base / folder).mkdir(parents=True, exist_ok=True)


def detectar_csv():
    for consola in CONSOLAS:
        path = BASE_PATH / consola
        csvs = list(path.glob("*.csv"))

        if csvs:
            print(f"✔ {consola} → {len(csvs)} CSV")
        else:
            print(f"⚠ {consola} → vacío")


def menu():
    print("\n========================")
    print(" BOUNCE SYSTEM")
    print("========================")
    print("1. Crear estructura")
    print("2. Procesar CSV")
    print("3. Salir")
    return input("Opción: ")


def main():
    try:
        while True:
            op = menu()

            if op == "1":
                setup()
                print("✔ Estructura creada")

            elif op == "2":
                detectar_csv()

                for consola in CONSOLAS:
                    path = BASE_PATH / consola
                    print(f"\n▶ Procesando {consola}")
                    process_consola(path, consola)

                print("\n✔ PROCESO COMPLETADO")

            elif op == "3":
                break
            else:
                print("Opción inválida")

    except KeyboardInterrupt:
        print("\n⚠ Programa detenido por el usuario")


if __name__ == "__main__":
    main()