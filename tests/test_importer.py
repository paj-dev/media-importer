"""Tests pour le module importer"""
import pytest
import json
from pathlib import Path
from lib.importer import PhotoImporter


class TestPhotoImporter:
    def test_generate_manifest(self, tmp_path):
        """Test la génération d'un manifest NJSON"""
        manifest_path = tmp_path / "test.njson"
        importer = PhotoImporter(tmp_path, manifest_path)

        photos = [
            {"filename": "photo1.jpg", "capture_date": "2025-10-25T16:20:26"},
            {"filename": "photo2.jpg", "capture_date": "2025-10-25T18:30:15"},
        ]

        importer.generate_manifest(photos)

        assert manifest_path.exists()

        # Vérifier le contenu
        with open(manifest_path, 'r') as f:
            lines = f.readlines()
            assert len(lines) == 2
            first = json.loads(lines[0])
            assert first["filename"] == "photo1.jpg"