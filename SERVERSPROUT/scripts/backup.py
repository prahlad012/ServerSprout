import shutil
import os
from datetime import datetime

SOURCE_DIR = "SERVERSPROUT/uploads"  # Files to backup
BACKUP_ROOT = "SERVERSPROUT/backups"  # Backup destination

def create_backup():
    if not os.path.exists(BACKUP_ROOT):
        os.makedirs(BACKUP_ROOT)
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_dir = os.path.join(BACKUP_ROOT, f"backup_{timestamp}")
    shutil.copytree(SOURCE_DIR, backup_dir)
    print(f"Backup created: {backup_dir}")

if __name__ == "__main__":
    create_backup()
