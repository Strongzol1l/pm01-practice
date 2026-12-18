#!/usr/bin/env python3
"""Утилиты работы с файлами — Принцип DRY."""

import json
import csv
import os
import shutil
from datetime import datetime
from typing import List, Optional, Dict, Any

from src.database import SqliteNoteRepository
from src.models import Note, Priority


class FileOperations:
    """Класс для операций с файлами — инкапсуляция логики выносятся в utils."""

    @staticmethod
    def save_to_json(notes: List[Note], file_path: str) -> bool:
        """Сохранить список заметок в JSON-файл.

        Args:
            notes: Список заметок для сохранения
            file_path: Путь к файлу

        Returns:
            bool: True если сохранение прошло успешно
        """
        try:
            data = [note.to_dict() for note in notes]
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except (IOError, OSError) as e:
            print(f"✗ Ошибка при сохранении в JSON: {e}")
            return False

    @staticmethod
    def load_from_json(file_path: str) -> Optional[List[Note]]:
        """Загрузить заметки из JSON-файла.

        Args:
            file_path: Путь к файлу

        Returns:
            Optional[List[Note]]: Список заметок или None при ошибке
        """
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            notes = []
            for item in data:
                note = Note(
                    id=item.get("id", 0),
                    title=item.get("title", ""),
                    content=item.get("content", ""),
                    priority=Priority(item.get("priority", "medium")),
                    created_at=item.get("created_at", datetime.now().isoformat()),
                )
                # Восстанавливаем теги если есть
                for tag_data in item.get("tags", []):
                    from src.models import Tag
                    note.add_tag(Tag(name=tag_data["name"], priority=Priority(tag_data.get("priority", "medium"))))
                notes.append(note)
            return notes
        except (FileNotFoundError, json.JSONDecodeError, IOError) as e:
            print(f"✗ Ошибка при загрузке из JSON: {e}")
            return None

    @staticmethod
    def save_to_csv(notes: List[Note], file_path: str) -> bool:
        """Сохранить список заметок в CSV-файл.

        Args:
            notes: Список заметок для сохранения
            file_path: Путь к файлу

        Returns:
            bool: True если сохранение прошло успешно
        """
        try:
            with open(file_path, "w", encoding="utf-8", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["ID", "Title", "Content", "Priority", "Created At"])
                for note in notes:
                    writer.writerow([
                        note.id,
                        note.title,
                        note.content.replace("\n", " "),
                        note.priority.value,
                        note.created_at,
                    ])
            return True
        except (IOError, OSError) as e:
            print(f"✗ Ошибка при сохранении в CSV: {e}")
            return False

    @staticmethod
    def load_from_csv(file_path: str) -> Optional[List[Note]]:
        """Загрузить заметки из CSV-файла.

        Args:
            file_path: Путь к файлу

        Returns:
            Optional[List[Note]]: Список заметок или None при ошибке
        """
        try:
            notes = []
            with open(file_path, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    from src.models import Note, Priority, Tag
                    note = Note(
                        id=int(row["ID"]),
                        title=row["Title"],
                        content=row["Content"],
                        priority=Priority(row["Priority"]),
                        created_at=row["Created At"],
                    )
                    notes.append(note)
            return notes
        except (FileNotFoundError, IOError, KeyError) as e:
            print(f"✗ Ошибка при загрузке из CSV: {e}")
            return None

    @staticmethod
    def create_backup(db_path: str = "notes.db", backup_dir: str = "backups") -> bool:
        """Создать резервную копию базы данных.

        Args:
            db_path: Путь к основной базе данных
            backup_dir: Директория для备份

        Returns:
            bool: True если резервная копия создана
        """
        try:
            os.makedirs(backup_dir, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_path = os.path.join(backup_dir, f"notes_{timestamp}.db")
            shutil.copy2(db_path, backup_path)
            print(f"✓ Резервная копия создана: {backup_path}")
            return True
        except (IOError, OSError, shutil.Error) as e:
            print(f"✗ Ошибка при создании резервной копии: {e}")
            return False

    @staticmethod
    def list_backups(backup_dir: str = "backups") -> List[str]:
        """Список доступных резервных копий.

        Args:
            backup_dir: Директория с бэкапами

        Returns:
            List[str]: Список путей к файлам резервных копий
        """
        if not os.path.exists(backup_dir):
            return []
        return sorted([
            os.path.join(backup_dir, f)
            for f in os.listdir(backup_dir)
            if f.endswith(".db")
        ])

    @staticmethod
    def export_all_formats(notes: List[Note], export_dir: str = "exports") -> Dict[str, bool]:
        """Экспортировать заметки в все форматы.

        Args:
            notes: Список заметок для экспорта
            export_dir: Директория для экспорта

        Returns:
            Dict[str, bool]: Результат экспорта для каждого формата
        """
        os.makedirs(export_dir, exist_ok=True)
        results = {}

        json_path = os.path.join(export_dir, "notes.json")
        results["json"] = FileOperations.save_to_json(notes, json_path)

        csv_path = os.path.join(export_dir, "notes.csv")
        results["csv"] = FileOperations.save_to_csv(notes, csv_path)

        return results