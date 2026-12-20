
from flask import Flask, render_template, redirect, url_for
from pathlib import Path
import sys

BASE_DIR = Path(__file__).resolve().parent.parent
BACKUP_DIR = BASE_DIR / "backups"

sys.path.insert(0, str(Path(__file__).resolve().parent))

from backup import create_backup
from restore import restore_backup

app = Flask(__name__)


@app.route("/")
def dashboard():

    backups = sorted(
        BACKUP_DIR.glob("backup_*.zip"),
        key=lambda file: file.stat().st_mtime,
        reverse=True
    )

    return render_template(
        "index.html",
        total_backups=len(backups),
        latest_backup=backups[0].name if backups else "No backups yet",
        backup_list=backups
    )


@app.route("/backup")
def backup():

    create_backup()
    return redirect(url_for("dashboard"))


@app.route("/restore")
def restore():

    restore_backup()
    return redirect(url_for("dashboard"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)