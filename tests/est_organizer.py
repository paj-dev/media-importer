"""Tests pour le module organizer"""
import pytest
from pathlib import Path
from lib.organizer import PhotoOrganizer


class TestPhotoOrganizer:
    def test_initialization(self, tmp_path):
        """Test l'initialisation de l'organizer"""
        source = tmp_path / "source"
        dest = tmp_path / "dest"
        manifest = tmp_path / "manifest.njson"

        organizer = PhotoOrganizer(
            source_dir=str(source),
            dest_dir=str(dest),
            njson_path=str(manifest)
        )

        assert organizer.source_dir == source
        assert organizer.dest_dir == dest
        assert organizer.njson_path == manifest
