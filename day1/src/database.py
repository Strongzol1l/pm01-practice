#!/usr/bin/env python3
"""Модуль работы с базой данных SQLite для Notes App."""

import sqlite3


class NotesDatabase:
    """Класс для управления заметками в SQLite базе данных."""

    def __init__(self, db_path="notes.db"):
        self.db_path = db_path
        self.conn = None
        self._init_db()

    def _init_db(self):
        """Инициализация базы данных и создание таблицы."""
        self.conn = sqlite3.connect(self.db_path)
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT,
                tags TEXT DEFAULT '',
                priority TEXT DEFAULT 'medium',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.conn.commit()

        # Безопасная миграция старой базы, если она уже существовала.
        columns = {row[1] for row in cursor.execute("PRAGMA table_info(notes)")}
        if "priority" not in columns:
            cursor.execute("ALTER TABLE notes ADD COLUMN priority TEXT DEFAULT 'medium'")
            self.conn.commit()

    def create_note(self, title, content="", tags=""):
        """Создать новую заметку.

        Args:
            title: Заголовок заметки
            content: Содержимое заметки
            tags: Теги (через запятую)

        Returns:
            int: ID созданной заметки
        """
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO notes (title, content, tags) VALUES (?, ?, ?)",
            (title, content, tags)
        )
        self.conn.commit()
        return cursor.lastrowid

    def get_all_notes(self):
        """Получить все заметки, отсортированные по дате создания (последние primero).

        Returns:
            list: Список словарей с данными заметок
        """
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT id, title, content, tags, priority, created_at FROM notes ORDER BY created_at DESC"
        )
        rows = cursor.fetchall()
        return [
            {
                "id": row[0],
                "title": row[1],
                "content": row[2],
                "tags": row[3],
                "priority": row[4],
                "created": row[5],
            }
            for row in rows
        ]

    def search_notes(self, keyword):
        """Поиск заметок по ключевому слову в заголовке или содержимом.

        Args:
            keyword: Слово для поиска

        Returns:
            list: Список подходящих заметок
        """
        cursor = self.conn.cursor()
        cursor.execute(
            """SELECT id, title, content, tags, priority, created_at 
               FROM notes 
               WHERE title LIKE ? OR content LIKE ?""",
            (f"%{keyword}%", f"%{keyword}%")
        )
        rows = cursor.fetchall()
        return [
            {
                "id": row[0],
                "title": row[1],
                "content": row[2],
                "tags": row[3],
                "priority": row[4],
                "created": row[5],
            }
            for row in rows
        ]

    def delete_note(self, note_id):
        """Удалить заметку по ID.

        Args:
            note_id: ID заметки для удаления

        Returns:
            bool: True если удалено успешно, False если не найдено
        """
        cursor = self.conn.cursor()
        cursor.execute("SELECT id FROM notes WHERE id = ?", (note_id,))
        if cursor.fetchone() is None:
            return False
        cursor.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        self.conn.commit()
        return True

    def update_note(self, note_id, title=None, content=None, tags=None, priority=None):
        """Изменить указанные поля заметки."""
        current = self.get_note(note_id)
        if current is None:
            return False
        values = {
            "title": current["title"] if title is None else title,
            "content": current["content"] if content is None else content,
            "tags": current["tags"] if tags is None else tags,
            "priority": current["priority"] if priority is None else priority,
        }
        self.conn.execute(
            "UPDATE notes SET title = ?, content = ?, tags = ?, priority = ? WHERE id = ?",
            (values["title"], values["content"], values["tags"], values["priority"], note_id),
        )
        self.conn.commit()
        return True

    def get_note(self, note_id):
        """Получить одну заметку по идентификатору."""
        cursor = self.conn.execute(
            "SELECT id, title, content, tags, priority, created_at FROM notes WHERE id = ?",
            (note_id,),
        )
        row = cursor.fetchone()
        if row is None:
            return None
        return {"id": row[0], "title": row[1], "content": row[2], "tags": row[3], "priority": row[4], "created": row[5]}

    def filter_by_tag(self, tag):
        """Найти заметки, содержащие тег."""
        return [note for note in self.get_all_notes() if tag.lower() in [item.strip().lower() for item in note["tags"].split(",") if item.strip()]]

    def filter_by_priority(self, priority):
        """Найти заметки по приоритету."""
        return [note for note in self.get_all_notes() if note["priority"] == priority]

    def close(self):
        """Закрыть соединение с базой данных."""
        if self.conn:
            self.conn.close()
            self.conn = None

    def export_to_txt(self, file_path="notes_export.txt"):
        """Экспортировать заметки в простой текстовый файл."""
        notes = self.get_all_notes()
        with open(file_path, "w", encoding="utf-8") as file:
            for note in notes:
                file.write(f"ID: {note['id']}\n")
                file.write(f"Заголовок: {note['title']}\n")
                file.write(f"Содержимое: {note['content']}\n")
                file.write(f"Теги: {note['tags']}\n")
                file.write(f"Приоритет: {note['priority']}\n")
                file.write(f"Создано: {note['created']}\n")
                file.write("-" * 40 + "\n")
