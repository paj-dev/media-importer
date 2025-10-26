"""Tests pour le module parser"""
import pytest
from datetime import datetime
from lib.parser import DateParser


class TestDateParser:
    def setup_method(self):
        self.parser = DateParser()

    def test_parse_valid_filename(self):
        """Test parsing d'un nom de fichier valide"""
        filename = "2025-10-25 16.20.26.504.jpg"
        result = self.parser.parse_filename_date(filename)

        assert result is not None
        assert result.year == 2025
        assert result.month == 10
        assert result.day == 25
        assert result.hour == 16
        assert result.minute == 20
        assert result.second == 26

    def test_parse_invalid_filename(self):
        """Test parsing d'un nom de fichier invalide"""
        filename = "photo_vacances.jpg"
        result = self.parser.parse_filename_date(filename)

        assert result is None

    def test_parse_partial_date(self):
        """Test parsing d'une date partielle"""
        filename = "2025-10-25.jpg"
        result = self.parser.parse_filename_date(filename)

        assert result is None
