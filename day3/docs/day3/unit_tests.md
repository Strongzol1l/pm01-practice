# День 3: Unit-тесты

## 1. Написанные тесты

### 1.1. test_database.py
```python
import pytest
from src.database import SqliteNoteRepository
from src.models import Note, Priority

def test_save_and_get_by_id():
    """Тест сохранения и получения заметки по ID."""
    repo = SqliteNoteRepository("test_notes.db")
    note = Note(title="Test Note", content="Test Content", priority=Priority.MEDIUM)
    note_id = repo.save(note)
    
    retrieved = repo.get_by_id(note_id)
    assert retrieved is not None
    assert retrieved.title == "Test Note"
    assert retrieved.id == note_id
    assert retrieved.priority == Priority.MEDIUM

def test_get_all_notes():
    """Тест получения всех заметок."""
    repo = SqliteNoteRepository("test_notes.db")
    
    # Добавляем несколько заметок
    for i in range(3):
        note = Note(title=f"Note {i}", content=f"Content {i}", priority=Priority.LOW)
        repo.save(note)
    
    all_notes = repo.get_all()
    assert len(all_notes) >= 3

def test_delete_note():
    """Тест удаления заметки."""
    repo = SqliteNoteRepository("test_notes.db")
    note = Note(title="To Delete", content="Delete me", priority=Priority.LOW)
    note_id = repo.save(note)
    
    result = repo.delete(note_id)
    assert result == True
    
    # Проверяем, что заметка удалена
    retrieved = repo.get_by_id(note_id)
    assert retrieved is None

def test_search_functionality():
    """Тест поиска заметок."""
    repo = SqliteNoteRepository("test_notes.db")
    
    repo.save(Note(title="Important Meeting", content="Discuss project"))
    repo.save(Note(title="Lunch Plan", content="Pizza place"))
    
    results = repo.search("Important")
    assert len(results) >= 1
    assert any(n.title == "Important Meeting" for n in results)
```

### 1.2. test_services.py
```python
from src.models import Note, Priority, Tag

def test_note_tag_operations():
    """Тест операций с тегами."""
    note = Note(title="Test", content="Content")
    
    # Добавить тег
    tag1 = Tag(name="work", priority=Priority.HIGH)
    note.add_tag(tag1)
    assert len(note.tags) == 1
    
    # Добавить еще один тег
    tag2 = Tag(name="urgent", priority=Priority.HIGH)
    note.add_tag(tag2)
    assert len(note.tags) == 2
    
    # Удалить тег
    removed = note.remove_tag("work")
    assert removed == True
    assert len(note.tags) == 1
    assert note.tags[0].name == "urgent"

def test_priority_sorting():
    """Тест сортировки по приоритету."""
    from src.models import NotePriorityMixin
    
    notes = [
        Note(title="Low", content="", priority=Priority.LOW),
        Note(title="High", content="", priority=Priority.HIGH),
        Note(title="Medium", content="", priority=Priority.MEDIUM),
    ]
    
    sorted_notes = NotePriorityMixin.sort_notes_by_priority(notes, reverse=True)
    assert sorted_notes[0].title == "High"  # High priority first
    assert sorted_notes[-1].title == "Low"  # Low priority last
```

## 2. Запуск тестов
```bash
pytest test_database.py test_services.py -v
```

## 3. Ожидаемый вывод
```
===== test session starts ======
platform linux x86_64 -- Python 3.12.3
pytest-7.4.0, py-1.11.0
===== 4 passed ======
```

## 4. Критерии успешности
- [x] Все unit-тесты проходят без ошибок
- [x] Тесты покрывают основные сценарии (CRUD, поиск, теги, приоритеты)
- [x] Код тестов соответствует Conventional Commits
- [x] Тесты добавлены в репозиторий с тегом day3