
import zipfile
from pathlib import Path
from datetime import datetime

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
BACKUP_DIR = BASE_DIR / "backups"
DATA_DIR = BASE_DIR / "data"
LOG_DIR = BASE_DIR / "logs"


def restore_backup():

    print("\nStarting disaster recovery...")

    # Find available backups
    backups = sorted(
        BACKUP_DIR.glob("backup_*.zip"),
        key=lambda file: file.stat().st_mtime,
        reverse=True
    )

    if not backups:
        print("No backup files available!")
        return

    # Select latest backup
    latest_backup = backups[0]

    print("Selected backup:", latest_backup.name)

    try:
        with zipfile.ZipFile(latest_backup, "r") as zipf:

            # Verify backup integrity
            if zipf.testzip() is not None:
                raise Exception("Backup is corrupted!")

            # Restore files safely
            for member in zipf.infolist():

                target = (DATA_DIR / member.filename).resolve()

                if not target.is_relative_to(DATA_DIR.resolve()):
                    raise Exception("Unsafe file path detected!")

            zipf.extractall(DATA_DIR)

        print("\nRecovery completed successfully!")
        print("Restored data location:", DATA_DIR)

        LOG_DIR.mkdir(exist_ok=True)

        with open(LOG_DIR / "restore.log", "a") as log:
            log.write(
                f"{datetime.now()} - SUCCESS - "
                f"{latest_backup.name}\n"
            )

    except Exception as error:

        print("Recovery failed:", error)

        LOG_DIR.mkdir(exist_ok=True)

        with open(LOG_DIR / "restore.log", "a") as log:
            log.write(
                f"{datetime.now()} - FAILED - {error}\n"
            )


if __name__ == "__main__":
    restore_backup()
