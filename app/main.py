import argparse
import sys
from pathlib import Path

from lib.organizer import PhotoOrganizer
from config.settings import Settings


def parse_arguments():
    """Parse les arguments de ligne de commande"""
    parser = argparse.ArgumentParser(
        description="Organise les photos par date de capture"
    )
    parser.add_argument(
        "--source",
        type=str,
        help="Répertoire source contenant les photos",
        default=None,
    )
    parser.add_argument(
        "--dest",
        type=str,
        help="Répertoire de destination",
        default=None,
    )
    parser.add_argument(
        "--manifest",
        type=str,
        help="Chemin du fichier NJSON",
        default=None,
    )
    parser.add_argument(
        "--scan-only",
        action="store_true",
        help="Seulement scanner et générer le manifest",
    )
    parser.add_argument(
        "--import-only",
        action="store_true",
        help="Seulement importer depuis le manifest existant",
    )
    return parser.parse_args()


def main():
    """Fonction principale"""
    args = parse_arguments()
    settings = Settings()

    # Utiliser les arguments CLI ou les valeurs par défaut du config
    source_dir = args.source or settings.SOURCE_DIR
    dest_dir = args.dest or settings.DESTINATION_DIR
    manifest_path = args.manifest or settings.get_manifest_path()

    print(f"🚀 Photo Organizer v{settings.VERSION}")
    print(f"📁 Source: {source_dir}")
    print(f"📁 Destination: {dest_dir}")
    print(f"📝 Manifest: {manifest_path}")
    print("=" * 60)

    try:
        organizer = PhotoOrganizer(
            source_dir=source_dir,
            dest_dir=dest_dir,
            njson_path=manifest_path,
        )

        if args.scan_only:
            photos = organizer.scan_photos()
            organizer.generate_njson(photos)
        elif args.import_only:
            organizer.import_photos()
        else:
            organizer.run_full_process()

        print("\n✨ Terminé avec succès!")
        return 0

    except Exception as e:
        print(f"\n❌ Erreur: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
