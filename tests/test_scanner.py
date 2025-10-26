"""Tests pour le module scanner"""
import pytest
from pathlib import Path
from lib.scanner import PhotoScanner
from lib.parser import DateParser


class TestPhotoScanner:
    def test_photo_extensions(self):
        """Test que les extensions de photos sont correctement définies"""
        scanner = PhotoScanner(Path("."))
        assert '.jpg' in scanner.PHOTO_EXTENSIONS
        assert '.png' in scanner.PHOTO_EXTENSIONS
        assert '.txt' not in scanner.PHOTO_EXTENSIONS
