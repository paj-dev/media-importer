from pathlib import Path
from typing import List, Dict

from .scanner import PhotoScanner
from .parser import DateParser
from .importer import PhotoImporter


class PhotoOrganizer:
    """Organise les photos par date de capture"""

    def __init__(self, source_dir: str, dest_dir: str, njson_path: str):
        self.source_dir = Path(source_dir)
        self.dest_dir = Path(dest_dir)
        self.njson_path = Path(njson_path)

        self.scanner = PhotoScanner(self.source_dir)
        self.parser = DateParser()
        self.importer = PhotoImporter(self.dest_dir, self.njson_path)

    def scan_photos(self) -> List[Dict]:
        """Scanne et parse les photos"""
        print(f"📸 Scanning photos dans: {self.source_dir}")
        photos = self.scanner.scan(self.parser)
        print(f"✅ {len(photos)} photos trouvées")
        return photos

    def generate_njson(self, photos: List[Dict]) -> None:
        """Génère le fichier NJSON"""
        print(f"📝 Génération du fichier NJSON: {self.njson_path}")
        self.importer.generate_manifest(photos)
        print(f"✅ Fichier NJSON créé avec {len(photos)} entrées")

    def import_photos(self) -> None:
        """Importe les photos depuis le manifest"""
        print(f"📦 Import des photos depuis: {self.njson_path}")
        print(f"📁 Destination: {self.dest_dir}")
        stats = self.importer.import_from_manifest()
        
        print(f"\n📊 Résumé de l'import:")
        print(f"   ✅ Importés: {stats['imported']}")
        print(f"   ⏭️  Ignorés: {stats['skipped']}")
        print(f"   ❌ Erreurs: {stats['errors']}")

    def run_full_process(self) -> None:
        """Exécute le processus complet"""
        print("=" * 60)
        print("🚀 DÉMARRAGE DE L'ORGANISATION DES PHOTOS")
        print("=" * 60)

        photos = self.scan_photos()
        if not photos:
            print("❌ Aucune photo trouvée à organiser")
            return

        self.generate_njson(photos)
        self.import_photos()

        print("\n" + "=" * 60)
        print("✨ PROCESSUS TERMINÉ")
        print("=" * 60)
