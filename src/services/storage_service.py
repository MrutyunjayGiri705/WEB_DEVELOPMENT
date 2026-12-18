"""File persistence: JSON for data storage and CSV for export."""

import csv
import json
import os
from pathlib import Path
from typing import Iterable, List

from src.exceptions import StorageError


class JsonStorage:
    def __init__(self, path):
        self.path = Path(path)

    def load(self) -> List[dict]:
        """Return stored records. A missing file means 'no data yet'."""
        try:
            with open(self.path, "r", encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            return []
        except json.JSONDecodeError as error:
            raise StorageError(f"{self.path.name} is not valid JSON: {error}") from error
        except OSError as error:
            raise StorageError(f"Could not read {self.path}: {error}") from error
        if not isinstance(data, list):
            raise StorageError(f"{self.path.name} must contain a list of students.")
        return data

    def save(self, records: Iterable[dict]) -> None:
        """Write atomically so a crash can't leave a half-written file."""
        temp_path = self.path.with_suffix(self.path.suffix + ".tmp")
        try:
            with open(temp_path, "w", encoding="utf-8") as file:
                json.dump(list(records), file, indent=4)
            os.replace(temp_path, self.path)
        except OSError as error:
            raise StorageError(f"Could not write {self.path}: {error}") from error


def export_csv(path, records: Iterable[dict]) -> int:
    rows = list(records)
    fields = ["student_id", "name", "age", "email", "course", "marks"]
    try:
        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
    except OSError as error:
        raise StorageError(f"Could not write {path}: {error}") from error
    return len(rows)
