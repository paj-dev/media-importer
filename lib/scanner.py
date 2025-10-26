import os
from pathlib import Path
from typing import List, Dict


class PhotoScanner:
    """Scanne un répertoire pour trouver les photos"""

    PHOTO_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.heic', '.raw'}

    def __init__(self, source_dir: Path):
        self.source_dir = source_dir

    def scan(self, parser) -> List[Dict]:
        """Scanne le répertoire et retourne les métadonnées des photos"""
        photos = []

        for root, dirs, files in os.walk(self.source_dir):
            for filename in files:
                file_path = Path(root) / filename
                extension = file_path.suffix.lower()

                if extension not in self.PHOTO_EXTENSIONS:
                    continue

                capture_date = parser.parse_filename_date(filename)

                if capture_date:
                    dest_path = self._compute_dest_path(capture_date, filename)
                    photo_info = {
                        "source_path": str(file_path.absolute()),
                        "filename": filename,
                        "capture_date": capture_date.isoformat(),
                        "destination_path": str(dest_path),
                        "file_size": file_path.stat().st_size,
                        "extension": extension,
                    }
                    photos.append(photo_info)
                else:
                    print(f"⚠️  Impossible de parser la date pour: {filename}")

        return photos

    def _compute_dest_path(self, capture_date, filename: str) -> Path:
        """Calcule le chemin de destination YYYY/MM/DD/filename"""
        year = capture_date.strftime("%Y")
        month = capture_date.strftime("%m")
        day = capture_date.strftime("%d")
        return Path(year) / month / day / filename