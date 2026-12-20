
import os
import zipfile
from datetime import datetime
from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
BACKUP_DIR = BASE_DIR / "backups"
LOG_DIR = BASE_DIR / "logs"

# Create required directories
BACKUP_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)

def create_backup():

    print("\nStarting backup process...")

    # Generate timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    backup_file = BACKUP_DIR / f"backup_{timestamp}.zip"

    try:
        files_found = list(DATA_DIR.rglob("*"))

        with zipfile.ZipFile(
            backup_file, "w", zipfile.ZIP_DEFLATED
        ) as zipf:

            for file in files_found:
                if file.is_file():
                    zipf.write(
                        file,
                        file.relative_to(DATA_DIR)
                    )

        # Verify backup
        with zipfile.ZipFile(backup_file, "r") as zipf:
            if zipf.testzip() is not None:
                raise Exception("Backup verification failed")

        # Record backup log
        with open(LOG_DIR / "backup.log", "a") as log:
            log.write(
                f"{datetime.now()} - SUCCESS - {backup_file.name}\n"
            )

        print("\nBackup completed successfully!")
        print("Backup location:", backup_file)

    except Exception as error:

        print("Backup failed:", error)

        with open(LOG_DIR / "backup.log", "a") as log:
            log.write(
                f"{datetime.now()} - FAILED - {error}\n"
            )


if __name__ == "__main__":
    create_backup()
