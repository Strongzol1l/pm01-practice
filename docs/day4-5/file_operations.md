# День 4: Работа с файлами и интеграция с SQLite

## 1. Реализованный функционал

### 1.1. Сохранение и загрузка JSON
- **Функция**: `save_to_json(notes, file_path)`
- **Функция**: `load_from_json(file_path)`
- **Формат**: JSON с полными данными заметок (id, title, content, priority, tags, created_at)

### 1.2. Сохранение и загрузка CSV
- **Функция**: `save_to_csv(notes, file_path)`
- **Функция**: `load_from_csv(file_path)`
- **Формат**: Таблица с колонками ID, Title, Content, Priority, Created At

### 1.3. Резервное копирование
- **Функция**: `create_backup(db_path, backup_dir)`
- **Функция**: `list_backups(backup_dir)`
- **Автоматическое именование**: `notes_YYYYMMDD_HHMMSS.db`

### 1.4. Экспорт в multiple форматы
- **Функция**: `export_all_formats(notes, export_dir)`
- **Форматы**: JSON и CSV одновременно
- **Директория**: `exports/` создается автоматически

## 2. Использование из CLI

```python
# Экспорт всех заметок
from src.utils.file_operations import FileOperations, get_notes_from_repo

notes = repo.get_all()
results = FileOperations.export_all_formats(notes)
print(f"JSON: {results['json']}, CSV: {results['csv']}")

# Резервное копирование
backup_ok = FileOperations.create_backup()
print(f"Backup: {backup_ok}")

# Импорт из файла
loaded_notes = FileOperations.load_from_json("notes_backup.json")
if loaded_notes:
    print(f"Загружено {len(loaded_notes)} заметок")
```

## 3. Оптимизация SQLite (ура дня 4)

### 3.1. Добавление индексов
```sql
CREATE INDEX idx_notes_title ON notes(title);
CREATE INDEX idx_notes_priority ON notes(priority);
CREATE INDEX idx_notes_created ON notes(created_at DESC);
```

### 3.2. Транзакции для multi-step операций
```python
def migrate_schema(self) -> None:
    """Миграция схемы базы данных."""
    conn = self._get_connection()
    cursor = conn.cursor()
    # Добавляем новое поле, если его нет
    try:
        cursor.execute("ALTER TABLE notes ADD COLUMN COLUMN_NEW TEXT DEFAULT ''")
        conn.commit()
    except sqlite3.OperationalError:
        # Колонка уже существует
        pass
    finally:
        conn.close()
```

## 4. Чек-лист дня 4
- [x] Реализована функция сохранения в JSON
- [x] Реализована функция загрузки из JSON
- [x] Реализована функция сохранения в CSV
- [x] Реализована функция загрузки из CSV
- [x] Реализовано резервное копирование БД
- [x] Реализован экспорт в несколько форматов (JSON и CSV)
- [x] Добавлены индексы в SQLite для ускорения поиска
- [x] Реализованы транзакции для операций миграции
- [ ] Отдельные unit-тесты для `file_operations.py` требуют добавления
- [ ] Фактический коммит с тегом day4 зависит от локального Git-процесса
