#!/usr/bin/env python3
"""Командная строка интерфейса для Notes App."""

from src.database import NotesDatabase
from datetime import datetime


class CLI:
    """Класс для обработки команд пользователя."""

    def __init__(self, db: NotesDatabase):
        self.db = db

    def process_command(self, command: str):
        """Обработать введенную команду.

        Args:
            command: Строка команды от пользователя
        """
        parts = command.strip().split()
        if not parts:
            return

        cmd = parts[0].lower()

        if cmd == "add" and len(parts) >= 3:
            title = parts[1]
            content = " ".join(parts[2:])
            note_id = self.db.create_note(title, content)
            print(f"✓ Заметка создана (ID: {note_id})")

        elif cmd == "list":
            notes = self.db.get_all_notes()
            if not notes:
                print("Список заметок пуст.")
            else:
                print(f"\n{'ID':<5} | {'Дата':<15} | {'Приор.':<8} | {'Заголовок':<30} | Теги")
                print("-" * 80)
                for note in notes:
                    print(f"{note['id']:<5} | {note['created']:<15} | {note['priority']:<8} | {note['title']:<30} | {note['tags']}")

        elif cmd == "search" and len(parts) >= 2:
            keyword = " ".join(parts[1:])
            results = self.db.search_notes(keyword)
            if not results:
                print(f"Заметки по ключевому слову '{keyword}' не найдены.")
            else:
                print(f"\nНайдено {len(results)} заметок по слову '{keyword}':")
                for note in results:
                    print(f"  - ID {note['id']}: {note['title']}")

        elif cmd == "tag" and len(parts) >= 2:
            tag_name = parts[1]
            if len(parts) < 3:
                print("Использование: tag <id> <тег>")
            else:
                try:
                    note_id = int(parts[1])
                    note = self.db.get_note(note_id)
                    if note is None:
                        print(f"✗ Заметка {note_id} не найдена.")
                    else:
                        tags = [x.strip() for x in note["tags"].split(",") if x.strip()]
                        if parts[2] not in tags:
                            tags.append(parts[2])
                        self.db.update_note(note_id, tags=", ".join(tags))
                        print(f"✓ Тег добавлен к заметке {note_id}.")
                except ValueError:
                    print("Использование: tag <id> <тег>")

        elif cmd == "edit" and len(parts) >= 3:
            try:
                note_id = int(parts[1])
                title = parts[2]
                content = " ".join(parts[3:])
                if self.db.update_note(note_id, title=title, content=content):
                    print(f"✓ Заметка {note_id} изменена.")
                else:
                    print(f"✗ Заметка {note_id} не найдена.")
            except ValueError:
                print("Использование: edit <id> <заголовок> <содержимое>")

        elif cmd == "filter" and len(parts) >= 3:
            kind, value = parts[1].lower(), parts[2]
            notes = self.db.filter_by_tag(value) if kind == "tag" else self.db.filter_by_priority(value)
            for note in notes:
                print(f"ID {note['id']}: {note['title']} [{note['priority']}] {note['tags']}")

        elif cmd == "priority" and len(parts) >= 3:
            try:
                note_id = int(parts[1])
                if self.db.update_note(note_id, priority=parts[2].lower()):
                    print(f"✓ Приоритет заметки {note_id} изменён.")
                else:
                    print(f"✗ Заметка {note_id} не найдена.")
            except ValueError:
                print("Использование: priority <id> <low|medium|high>")

        elif cmd == "delete" and len(parts) >= 2:
            try:
                note_id = int(parts[1])
                if self.db.delete_note(note_id):
                    print(f"✓ Заметка {note_id} удалена.")
                else:
                    print(f"✗ Заметка {note_id} не найдена.")
            except ValueError:
                print("✗ Неверный формат ID. Используйте число.")

        elif cmd == "export":
            export_path = "notes_export.txt"
            cursor = self.db.conn.cursor()
            cursor.execute("SELECT id, title, created_at FROM notes ORDER BY created_at DESC")
            rows = cursor.fetchall()
            with open(export_path, "w", encoding="utf-8") as f:
                f.write("=== Экспорт заметок Notes App ===\n")
                f.write(f"Дата экспорта: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"Всего заметок: {len(rows)}\n")
                f.write("=" * 40 + "\n\n")
                for row in rows:
                    f.write(f"ID: {row[0]}\n")
                    f.write(f"Заголовок: {row[1]}\n")
                    f.write(f"Дата создания: {row[2]}\n")
                    f.write("-" * 30 + "\n")
            print(f"✓ Список заметок экспортирован в {export_path}")

        else:
            print("Неизвестная команда. Доступные: add, list, search, edit, tag, filter, priority, delete, export, exit")
