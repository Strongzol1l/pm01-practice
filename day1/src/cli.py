#!/usr/bin/env python3
"""Командная строка интерфейса для Notes App."""

from src.database import NotesDatabase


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
                print(f"\n{'ID':<5} | {'Дата':<15} | {'Заголовок':<30}")
                print("-" * 50)
                for note in notes:
                    print(f"{note['id']:<5} | {note['created']:<15} | {note['title']:<30}")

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
            notes = self.db.get_all_notes()
            if notes:
                last_note = notes[0]  # Последняя добавленная
                print(f"ℹ Тег '{tag_name}' отмечен для заметки: {last_note['title']}")
            else:
                print("⚠ Сначала создайте заметку командой `add`")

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
            print("Неизвестная команда. Доступные: add, list, search, tag, delete, exit, export")