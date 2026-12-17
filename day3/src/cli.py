#!/usr/bin/env python3
"""Командная строка интерфейса для Notes App — День 3 (SOLID/DRY)."""

from .database import SqliteNoteRepository
from .models import Note, Priority, Tag


class CLI:
    """Класс для обработки команд пользователя с учетом SOLID и DRY."""

    def __init__(self, db: SqliteNoteRepository):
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
            note_id = self.db.save(Note(title=title, content=content))
            print(f"✓ Заметка создана (ID: {note_id})")

        elif cmd == "list":
            notes = self.db.get_all()
            if not notes:
                print("Список заметок пуст.")
            else:
                print(f"\n{'ID':<5} | {'Дата':<15} | {'Заголовок':<30} | {'Приоритет':<10}")
                print("-" * 60)
                for note in notes:
                    print(f"{note.id:<5} | {note.created_at:<15} | {note.title:<30} | {note.priority.value:<10}")

        elif cmd == "search" and len(parts) >= 2:
            keyword = " ".join(parts[1:])
            results = self.db.search(keyword)
            if not results:
                print(f"Заметки по ключевому слову '{keyword}' не найдены.")
            else:
                print(f"\nНайдено {len(results)} заметок по слову '{keyword}':")
                for note in results:
                    print(f"  - ID {note.id}: {note.title}")

        elif cmd == "tag" and len(parts) >= 2:
            tag_name = parts[1]
            notes = self.db.get_all()
            if notes:
                last_note = notes[0]
                tag = Tag(name=tag_name, priority=Priority.MEDIUM)
                last_note.add_tag(tag)
                print(f"ℹ Тег '{tag_name}' добавлен к заметке: {last_note.title}")
            else:
                print("⚠ Сначала создайте заметку командой `add`")

        elif cmd == "priority" and len(parts) >= 2:
            prio_name = parts[1].upper()
            try:
                prio = Priority[prio_name]
                notes = self.db.get_by_priority(prio)
                if not notes:
                    print(f"Заметок с приоритетом '{prio_name}' не найдено.")
                else:
                    print(f"\nЗаметки с приоритетом '{prio_name}':")
                    for note in notes:
                        print(f"  - ID {note.id}: {note.title} ({note.created_at})")
            except KeyError:
                print(f"✗ Неизвестный приоритет. Доступны: {', '.join([p.value for p in Priority])}")

        elif cmd == "delete" and len(parts) >= 2:
            try:
                note_id = int(parts[1])
                if self.db.delete(note_id):
                    print(f"✓ Заметка {note_id} удалена.")
                else:
                    print(f"✗ Заметка {note_id} не найдена.")
            except ValueError:
                print("✗ Неверный формат ID. Используйте число.")

        elif cmd == "export":
            print("ℹ Для экспорта используйте FileOperations из дня 4.")

        elif cmd == "help":
            self._show_help()

        elif cmd == "exit":
            print("До свидания! Заметки сохранены в базе данных.")
            raise SystemExit

        else:
            print("Неизвестная команда. Введите `help` для списка команд или `exit` для выхода.")

    def _show_help(self):
        """Показать справку по командам."""
        print("""
Доступные команды:
  add <заголовок> <содержимое> — создать заметку
  list — показать все заметки
  search <слово> — найти заметки
  tag <тег> — добавить тег к последней заметке
  priority <уровень> — фильтровать заметки по приоритету (low/medium/high)
  delete <id> — удалить заметку по ID
  export — экспортировать список в TXT
  help — показать эту справку
  exit — выйти из приложения
""")
