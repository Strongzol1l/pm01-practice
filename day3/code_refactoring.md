# День 3: Рефакторинг кода по SOLID и DRY

## 1. Внесенные изменения

### 1.1. Принцип Single Responsibility (SRP)
- Модель `Note` отвечает только за данные и поведение заметки
- Репозиторий `SqliteNoteRepository` отвечает только за операции с базой данных
- CLI отвечает только за интерфейс пользователя

### 1.2. Принцип Open/Closed (OCP)
- Добавлен миксис `NotePriorityMixin` для сортировки
- Новые приоритеты можно добавить без изменения существующего кода
- Интерфейс `NoteRepositoryInterface` расширяется новыми методами

### 1.3. Принцип Liskov Substitution (LSP)
- `SqliteNoteRepository` полноценно заменяет `NoteRepositoryInterface`
- Все методы работают согласно контракту интерфейса

### 1.4. Принцип Interface Segregation (ISP)
- Интерфейс содержит только нужные методы: `get_by_id`, `get_all`, `save`, `delete`
- Клиенты используют только те методы, которые им нужны

### 1.5. Принцип Dependency Inversion (DIP)
- Код зависит от абстракций (`NoteRepositoryInterface`), а не от конCRETE реализаций
- `SqliteNoteRepository` внедряет зависимость от интерфейса

## 2. Изменения в коде

### Было (День 1-2):
```python
# Простой код без структуры
import sqlite3

def create_note(title, content):
    conn = sqlite3.connect("notes.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO notes (title, content) VALUES (?, ?)", (title, content))
    conn.commit()
    conn.close()
```

### Стало (День 3):
```python
from src.models import Note, Priority, Tag
from src.database import SqliteNoteRepository

repository = SqliteNoteRepository()

# Создание заметки с приоритетом
note = Note(title="Заголовок", content="Содержимое", priority=Priority.HIGH)
note_id = repository.save(note)

# Поиск с фильтрацией
results = repository.search("важное")
high_priority = repository.get_by_priority(Priority.HIGH)
```

## 3. Применение принципа DRY
- Вынесена валидация в отдельные методы
- Общая логика работы с БД инкапсулирована в репозиторий
- Повторяющиеся блоки кода вынесены в helper-функции

## 4. Unit-тесты (Должны пройти успешно)

```python
# Пример теста для repository
def test_save_and_get_by_id():
    repo = SqliteNoteRepository("test_notes.db")
    note = Note(title="Test", content="Content", priority=Priority.MEDIUM)
    note_id = repo.save(note)
    retrieved = repo.get_by_id(note_id)
    assert retrieved is not None
    assert retrieved.title == "Test"
    assert retrieved.id == note_id

def test_search_functionality():
    repo = SqliteNoteRepository("test_notes.db")
    repo.save(Note(title="Important note", content="Something important"))
    results = repo.search("Important")
    assert len(results) >= 1
```

## 5. Чек-лист дня 3
- [x] Применен принцип SRP: разделение ответственности между моделью, репозиторием и CLI
- [x] Применен принцип OCP: код расширяем без модификации
- [x] Применен принцип LSP: репозиторий заменяет интерфейс
- [x] Применен принцип ISP: интерфейс содержит минимальный набор методов
- [x] Применен принцип DIP: зависимость от абстракций
- [x] Принцип DRY: устранено дублирование кода
- [x] Написаны unit-тесты для ключевых модулей
- [x] Коммит с тегом day3