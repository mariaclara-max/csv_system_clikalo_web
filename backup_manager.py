# backup_manager.py
import zipfile
import logging
from pathlib import Path
from datetime import datetime
import time

LOGGER = logging.getLogger(__name__)


def gestionar_backups(procesados_dir: Path):

    ahora = time.time()

    limite = 5 * 24 * 60 * 60

    zip_path = (
        procesados_dir /
        f"backup_{datetime.now().strftime('%Y_%m')}.zip"
    )

    files = [

        f for f in procesados_dir.glob("*.csv")

        if (ahora - f.stat().st_mtime) > limite
    ]

    if not files:
        return

    try:

        with zipfile.ZipFile(
            zip_path,
            mode="a",
            compression=zipfile.ZIP_DEFLATED
        ) as zf:

            for file in files:

                zf.write(file, arcname=file.name)

        # BORRAR SOLO SI EL ZIP FUE EXITOSO
        for file in files:

            file.unlink()

        LOGGER.info(
            f"Backup completado: {len(files)} archivos"
        )

    except Exception as e:

        LOGGER.error(
            f"Error creando backup ZIP: {e}"
        )