#!/usr/bin/env python3
"""Repository pattern для Notes App — Принцип инверсии зависимостей (DIP)."""

import sqlite3
from datetime import datetime
from typing import List, Optional

from .models import Note, NoteRepositoryInterface, Priority


class SqliteNoteRepository(NoteRepositoryInterface):
    """Конкретная реализация репозитория через SQLite.

    Зависит от абстракции NoteRepositoryInterface, а не от деталей БД.
    Реализует паттерн Repository для инкапсуляции операций CRUD.
    """

    def __init__(self, db_path: str = "notes.db"):
        self.db_path = db_path
        self._init_db()

    def _get_connection(self) -> sqlite3.Connection:
        """Получить соединение с БД."""
        conn = sqlite3.connect(self.db_path, timeout=30.0)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self) -> None:
        """Инициализация таблицы заметок при создании репозитория."""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT,
                priority TEXT DEFAULT 'medium',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_notes_title ON notes(title)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_notes_priority ON notes(priority)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_notes_created ON notes(created_at DESC)")
        conn.commit()
        conn.close()

    def get_by_id(self, note_id: int) -> Optional[Note]:
        """Получить заметку по ID."""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, content, priority, created_at FROM notes WHERE id = ?", (note_id,))
        row = cursor.fetchone()
        conn.close()
        if row is None:
            return None
        return Note(
            id=row["id"],
            title=row["title"],
            content=row["content"] if row["content"] else "",
            priority=Priority(row["priority"]),
            created_at=row["created_at"],
        )

    def get_all(self) -> List[Note]:
        """Получить все заметки, отсортированные по дате создания."""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, title, content, priority, created_at FROM notes ORDER BY created_at DESC"
        )
        rows = cursor.fetchall()
        conn.close()
        return [
            Note(
                id=row["id"],
                title=row["title"],
                content=row["content"] if row["content"] else "",
                priority=Priority(row["priority"]),
                created_at=row["created_at"],
            )
            for row in rows
        ]

    def save(self, note: Note) -> int:
        """Сохранить заметку. Возвращает ID сохраненной заметки."""
        conn = self._get_connection()
        cursor = conn.cursor()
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
        """Удалить заметку по ID. Возвращает True если удалено успешно."""
        conn = self._get_connection()
        cursor = conn.cursor()
        # Сначала проверяем, существует ли заметка
        cursor.execute("SELECT id FROM notes WHERE id = ?", (note_id,))
        if cursor.fetchone() is None:
            conn.close()
            return False
        cursor.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        conn.commit()
        conn.close()
        return True

    def search(self, keyword: str) -> List[Note]:
        """Поиск заметок по ключевому слову в заголовке или содержимом."""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """SELECT id, title, content, priority, created_at FROM notes 
               WHERE title LIKE ? OR content LIKE ?""",
            (f"%{keyword}%", f"%{keyword}%")
        )
        rows = cursor.fetchall()
        conn.close()
        return [
            Note(
                id=row["id"],
                title=row["title"],
                content=row["content"] if row["content"] else "",
                priority=Priority(row["priority"]),
                created_at=row["created_at"],
            )
            for row in rows
        ]

    def get_by_priority(self, priority: Priority) -> List[Note]:
        """Получить заметки по приоритету."""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, title, content, priority, created_at FROM notes WHERE priority = ? ORDER BY created_at DESC",
            (priority.value,)
        )
        rows = cursor.fetchall()
        conn.close()
        return [
            Note(
                id=row["id"],
                title=row["title"],
                content=row["content"] if row["content"] else "",
                priority=Priority(row["priority"]),
                created_at=row["created_at"],
            )
            for row in rows
        ]
