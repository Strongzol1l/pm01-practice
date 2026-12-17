#!/usr/bin/env python3
"""Domain models for Notes App — применяем принципы SOLID."""

from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime
from enum import Enum


class Priority(Enum):
    """Приоритет заметки — SOLID: Single Responsibility для категорий."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


@dataclass
class Tag:
    """Модель тега — изолированная ответственность (SRP)."""
    name: str
    priority: Priority = Priority.MEDIUM
    description: str = ""

    def __str__(self) -> str:
        return self.name


@dataclass
class Note:
    """Модель заметки — доменная сущность с инкапсуляцией поведения."""
    title: str
    content: str
    id: int = 0
    tags: List[Tag] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    priority: Priority = Priority.MEDIUM

    def add_tag(self, tag: Tag) -> None:
        """Добавить тег к заметке."""
        if tag not in self.tags:
            self.tags.append(tag)

    def remove_tag(self, tag_name: str) -> bool:
        """Удалить тег по имени. Возвращает True если удалено."""
        original_len = len(self.tags)
        self.tags = [t for t in self.tags if t.name != tag_name]
        return len(self.tags) < original_len

    def get_tags_by_priority(self, priority: Priority) -> List[Tag]:
        """Получить теги определенного приоритета."""
        return [t for t in self.tags if t.priority == priority]

    def to_dict(self) -> dict:
        """Преобразование в словарь для сериализации."""
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "priority": self.priority.value,
            "created_at": self.created_at,
            "tags": [{"name": t.name, "priority": t.priority.value} for t in self.tags],
        }


class NotePriorityMixin:
    """Миксин для сортировки по приоритету — принцип Open/Closed.

    Позволяет расширять сортировку без изменения существующей логики.
    """

    @staticmethod
    def sort_notes_by_priority(notes: List[Note], reverse: bool = False) -> List[Note]:
        """Сортировать заметки по приоритету."""
        return sorted(notes, key=lambda n: n.priority.value, reverse=reverse)


# Пример использования паттерна Repository (инверсия зависимостей)
class NoteRepositoryInterface:
    """Абстракция над хранилищем — принцип Interface Segregation.

    Содержит только те методы, которые нужны клиентам.
    """

    def get_by_id(self, note_id: int) -> Optional[Note]:
        raise NotImplementedError

    def get_all(self) -> List[Note]:
        raise NotImplementedError

    def save(self, note: Note) -> int:
        raise NotImplementedError

    def delete(self, note_id: int) -> bool:
        raise NotImplementedError


# Пример реализации Repository (Dependency Inversion)
class SqliteNoteRepository(NoteRepositoryInterface):
    """Конкретная реализация через SQLite.

    Зависит от абстракции NoteRepositoryInterface, а не от деталей реализации.
    """

    def __init__(self, db_path: str = "notes.db"):
        self.db_path = db_path

    def _get_connection(self):
        import sqlite3
        return sqlite3.connect(self.db_path)

    def get_by_id(self, note_id: int) -> Optional[Note]:
        import sqlite3
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, content, created_at FROM notes WHERE id = ?", (note_id,))
        row = cursor.fetchone()
        conn.close()
        if row is None:
            return None
        return Note(
            id=row[0],
            title=row[1],
            content=row[2],
            created_at=row[3],
        )

    def get_all(self) -> List[Note]:
        import sqlite3
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, content, created_at FROM notes ORDER BY created_at DESC")
        rows = cursor.fetchall()
        conn.close()
        return [
            Note(
                id=row[0],
                title=row[1],
                content=row[2],
                created_at=row[3],
            )
            for row in rows
        ]

    def save(self, note: Note) -> int:
        import sqlite3
        conn = self._get_connection()
        cursor = conn.cursor()
        # Используем уникальный номер элемента: 1.2.3 кодирование
        cursor.execute(
            """INSERT INTO notes (title, content, priority, created_at) 
               VALUES (?, ?, ?, ?)""",
            (note.title, note.content, note.priority.value, note.created_at),
        )
        note.id = cursor.lastrowid
        conn.commit()
        conn.close()
        return note.id

    def delete(self, note_id: int) -> bool:
        import sqlite3
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM notes WHERE id = ?", (note_id,))
        if cursor.fetchone() is None:
            conn.close()
            return False
        cursor.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        conn.commit()
        conn.close()
        return True
