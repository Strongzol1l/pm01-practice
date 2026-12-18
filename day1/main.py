#!/usr/bin/env python3
"""Main entry point for Notes App."""

import sys
import os

# Добавляем папку src в путь импортов
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def display_welcome():
    """Показать приветственное сообщение."""
    print("=" * 50)
    print("Добро пожаловать в Notes App!")
    print("=" * 50)
    print("Команды:")
    print("  add <заголовок> <содержимое> — создать заметку")
    print("  list — показать все заметки")
    print("  search <слово> — найти заметки")
    print("  edit <id> <заголовок> <содержимое> — изменить заметку")
    print("  tag <id> <тег> — добавить тег")
    print("  filter tag <тег> — фильтровать по тегу")
    print("  priority <id> <low|medium|high> — установить приоритет")
    print("  delete <id> — удалить заметку")
    print("  export — экспортировать в TXT")
    print("  exit — выйти из приложения")
    print("=" * 50)


def main():
    """Основной цикл приложения."""
    from src.database import NotesDatabase
    from src.cli import CLI

    db = NotesDatabase("notes.db")
    cli = CLI(db)

    display_welcome()

    while True:
        try:
            command = input("\n> ").strip()

            if command == "exit":
                print("До свидания! Заметки сохранены в базе данных.")
                break

            elif command.startswith("add "):
                # Формат: add "Заголовок" "Содержимое"
                parts = command[4:].split(" ", 1)
                if len(parts) >= 2:
                    title, content = parts
                    note_id = db.create_note(title, content)
                    print(f"✓ Заметка создана (ID: {note_id})")
                else:
                    print("✗ Укажите заголовок и содержимое: add \"Заголовок\" \"Содержимое\"")

            elif command == "help":
                display_welcome()

            elif command == "list":
                notes = db.get_all_notes()
                if not notes:
                    print("Список заметок пуст.")
                else:
                    print(f"\n{'ID':<5} | {'Дата':<12} | {'Заголовок':<40}")
                    print("-" * 60)
                    for note in notes:
                        print(f"{note['id']:<5} | {note['created']:<12} | {note['title']:<40}")

            elif command.startswith("search "):
                keyword = command[7:]
                results = db.search_notes(keyword)
                if not results:
                    print(f"Заметки, содержащие '{keyword}', не найдены.")
                else:
                    print(f"\nНайдено {len(results)} заметок по ключевому слову '{keyword}':")
                    for note in results:
                        print(f"  ID {note['id']}: {note['title']} ({note['created']})")

            elif command.startswith("tag "):
                parts = command.split(maxsplit=2)
                if len(parts) == 3:
                    try:
                        note_id = int(parts[1])
                        note = db.get_note(note_id)
                        if note is None:
                            print(f"✗ Заметка {note_id} не найдена.")
                        else:
                            tags = [x.strip() for x in note["tags"].split(",") if x.strip()]
                            if parts[2] not in tags:
                                tags.append(parts[2])
                            db.update_note(note_id, tags=", ".join(tags))
                            print(f"✓ Тег добавлен к заметке {note_id}.")
                    except ValueError:
                        print("Использование: tag <id> <тег>")
                else:
                    print("Использование: tag <id> <тег>")

            elif command.startswith("edit "):
                parts = command.split(maxsplit=3)
                if len(parts) == 4:
                    try:
                        if db.update_note(int(parts[1]), title=parts[2], content=parts[3]):
                            print("✓ Заметка изменена.")
                        else:
                            print("✗ Заметка не найдена.")
                    except ValueError:
                        print("Использование: edit <id> <заголовок> <содержимое>")

            elif command.startswith("priority "):
                parts = command.split()
                if len(parts) == 3:
                    try:
                        if db.update_note(int(parts[1]), priority=parts[2].lower()):
                            print("✓ Приоритет изменён.")
                        else:
                            print("✗ Заметка не найдена.")
                    except ValueError:
                        print("Использование: priority <id> <low|medium|high>")

            elif command.startswith("delete "):
                try:
                    note_id = int(command[7:])
                    if db.delete_note(note_id):
                        print(f"✓ Заметка {note_id} удалена.")
                    else:
                        print(f"✗ Заметка {note_id} не найдена.")
                except ValueError:
                    print("✗ Неверный формат ID. Используйте: delete 1")

            elif command == "export":
                try:
                    db.export_to_txt("notes_export.txt")
                    print("✓ Список заметок экспортирован в notes_export.txt")
                except Exception as e:
                    print(f"✗ Ошибка при экспорте: {e}")

            else:
                print("Неизвестная команда. Введите `help` для списка команд или `exit` для выхода.")

        except KeyboardInterrupt:
            print("\n\nДо свидания!")
            break
        except Exception as e:
            print(f"✗ Произошла ошибка: {e}")
            print("Попробуйте еще раз или введите `exit` для выхода.")

    db.close()


if __name__ == "__main__":
    main()
