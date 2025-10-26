import re
from datetime import datetime
from typing import Optional


class DateParser:
    """Parse les dates depuis les noms de fichiers"""

    # Pattern: YYYY-MM-DD HH.MM.SS.mmm.ext
    FILENAME_PATTERN = r'(\d{4})-(\d{2})-(\d{2})\s+(\d{2})\.(\d{2})\.(\d{2})\.(\d{3})'

    def parse_filename_date(self, filename: str) -> Optional[datetime]:
        """
        Parse la date depuis le nom de fichier au format: 2025-10-25 16.20.26.504.jpg
        """
        match = re.search(self.FILENAME_PATTERN, filename)

        if match:
            year, month, day, hour, minute, second, millisec = match.groups()
            return datetime(
                int(year),
                int(month),
                int(day),
                int(hour),
                int(minute),
                int(second),
                int(millisec) * 1000,  # Convert to microseconds
            )
        return None