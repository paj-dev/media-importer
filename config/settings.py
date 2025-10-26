import os
from pathlib import Path
from datetime import datetime


class Settings:
    """Paramètres de configuration"""

    VERSION = "1.0.0"

    # Chemins par défaut
    BASE_DIR = Path(__file__).parent.parent
    DATA_DIR = BASE_DIR / "data"

    SOURCE_DIR = os.getenv("SOURCE_DIR", str(DATA_DIR / "source"))
    DESTINATION_DIR = os.getenv("DESTINATION_DIR", str(DATA_DIR / "destination"))
    MANIFEST_DIR = os.getenv("MANIFEST_DIR", str(DATA_DIR / "manifests"))

    # Logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

    def get_manifest_path(self) -> str:
        """Génère un nom de fichier manifest unique avec timestamp"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return str(Path(self.MANIFEST_DIR) / f"photos_{timestamp}.njson")
