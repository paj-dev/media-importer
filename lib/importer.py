import json
import shutil
from pathlib import Path
from typing import Dict


class PhotoImporter:
    """Importe les photos dans la structure de destination"""

    def __init__(self, dest_dir: Path, njson_path: Path):
        self.dest_dir = dest_dir
        self.njson_path = njson_path

    def generate_manifest(self, photos: list) -> None:
        """Génère un fichier NJSON avec les métadonnées"""
        self.njson_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(self.njson_path, 'w', encoding='utf-8') as f:
            for photo in photos:
                json.dump(photo, f, ensure_ascii=False)
                f.write('\n')

    def import_from_manifest(self) -> Dict[str, int]:
        """Importe les photos depuis le fichier NJSON"""
        if not self.njson_path.exists():
            raise FileNotFoundError(f"Fichier NJSON non trouvé: {self.njson_path}")

        stats = {"imported": 0, "skipped": 0, "errors": 0}

        with open(self.njson_path, 'r', encoding='utf-8') as f:
            for line in f:
                try:
                    photo = json.loads(line.strip())
                    self._import_single_photo(photo, stats)
                except Exception as e:
                    print(f"❌ Erreur lors de l'import: {e}")
                    stats["errors"] += 1

        return stats

    def _import_single_photo(self, photo: dict, stats: dict) -> None:
        """Importe une seule photo"""
        source = Path(photo['source_path'])
        dest = self.dest_dir / photo['destination_path']

        if not source.exists():
            print(f"⚠️  Fichier source introuvable: {source}")
            stats["skipped"] += 1
            return

        dest.parent.mkdir(parents=True, exist_ok=True)

        if dest.exists():
            print(f"⏭️  Fichier déjà existant: {dest}")
            stats["skipped"] += 1
        else:
            shutil.copy2(source, dest)
            stats["imported"] += 1

            if stats["imported"] % 100 == 0:
                print(f"   ... {stats['imported']} fichiers importés")