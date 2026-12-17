# День 3: Архитектура приложения

## 1. Диаграмма классов (UML)

```mermaid
classDiagram
    class Note {
        +int id
        +string title
        +string content
        +Priority priority
        +datetime created_at
        +List~Tag~ tags
        +~void~ addTag(Tag tag)
        +~bool~ removeTag(string name)
        +~List~Tag~ getTagsByPriority(Priority p)
        +~dict~ toDict()
    }
    
    class Tag {
        +string name
        +Priority priority
        +string description
        +~str~ __str__()
    }
    
    class Priority~enum~ {
        +LOW
        +MEDIUM
        +HIGH
    }
    
    class NoteRepositoryInterface {
        +~Note~ getById(int id)
        +~List~Note~ getAll()
        +~int~ save(Note note)
        +~bool~ delete(int id)
        +~List~Note~ search(string keyword)
        +~List~Note~ getByPriority(Priority p)
    }
    
    class SqliteNoteRepository {
        -~string~ dbPath
        +~~__init__~ (dbPath="notes.db")
        +~Note~ getById(int id)
        +~List~Note~ getAll()
        +~int~ save(Note note)
        +~bool~ delete(int id)
        +~List~Note~ search(string keyword)
        +~List~Note~ getByPriority(Priority p)
    }
    
    class CLI~interface~ {
        +~void~ processCommand(string command)
        +~void~ showHelp()
    }
    
    Note "1" *-- "many" Tag
    NoteRepositoryInterface <|-- SqliteNoteRepository
    CLI~interface~ <|-- CLIImplementation
```

## 2. Структура проекта после дня 3

```
notes-app/
├─ .gitignore
├─ README.md
├─ main.py
├─ notes.db
├─ requirements.txt
├─ src/
│   ├─ __init__.py
│   ├─ models.py           # Note, Tag, Priority (SOLID)
│   ├─ database.py         # Repository pattern (DIP)
│   ├─ cli.py              # Command-line interface
│   └─ tests/
│       ├─ test_database.py
│       └─ test_services.py
├─ docs/
│  ├─ day1/               # (артефайты с дней 1-2)
│  ├─ day2/
│  ├─ day3/
│  │  ├─ architecture.md
│  │  ├─ code_refactoring.md
│  │  ├─ new_features.md
│  │  └─ unit_tests.md
│  └─ day4/               # (будет создан на день 4)
├─ backups/               # Резервные копии БД
└─ exports/               # Экспортированные файлы
```

## 3. Ключевые изменения кода

### 3.1. Модель Note (принцип Single Responsibility)
```python
@dataclass
class Note:
    """Доменная сущность - отвечает только за данные заметки."""
    id: int
    title: str
    content: str
    tags: List[Tag] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    priority: Priority = Priority.MEDIUM
    
    # Бизнес-логика внутри модели (SRP - модель содержит поведение)
    def add_tag(self, tag: Tag) -> None:
        """Добавить тег - единственная ответственность метода."""
        if tag not in self.tags:
            self.tags.append(tag)
    
    def to_dict(self) -> dict:
        """Сериализация в словарь - метод инкапсуляции."""
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "priority": self.priority.value,
            "created_at": self.created_at,
            "tags": [{"name": t.name, "priority": t.priority.value} for t in self.tags],
        }
```

### 3.2. Репозиторий (принцип Dependency Inversion)
```python
# Абстракция (интерфейс)
class NoteRepositoryInterface:
    """Абстракция над хранилищем - принцип Interface Segregation.
    Содержит только те методы, которые нужны клиентам."""
    
    def get_by_id(self, note_id: int) -> Optional[Note]: ...
    def get_all(self) -> List[Note]: ...
    def save(self, note: Note) -> int: ...
    def delete(self, note_id: int) -> bool: ...
    def search(self, keyword: str) -> List[Note]: ...
    def get_by_priority(self, priority: Priority) -> List[Note]: ...

# Конкретная реализация
class SqliteNoteRepository(NoteRepositoryInterface):
    """Конкретная реализация через SQLite.
    Зависит от абстракции NoteRepositoryInterface, а не от деталей БД."""
    
    def __init__(self, db_path: str = "notes.db"):
        self.db_path = db_path
        self._init_db()
    
    def _get_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def _init_db(self) -> None:
        """Инициализация таблицы с индексами для производительности."""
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
        # Индексы для ускорения поиска (добавлено на день 4)
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_notes_title ON notes(title)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_notes_priority ON notes(priority)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_notes_created ON notes(created_at DESC)")
        conn.commit()
        conn.close()
    
    # Реализация всех методов интерфейса...
```

## 4. Примеры использования (для CLI)

```python
# Инициализация репозитория
repo = SqliteNoteRepository("notes.db")

# Создание заметки с приоритетом
note = Note(title="Совещание", content="Обсудить проект", priority=Priority.HIGH)
note_id = repo.save(note)
print(f"Создана заметка ID: {note_id}")

# Поиск заметок
results = repo.search("проект")
for r in results:
    print(f"Найдено: {r.title} (приоритет: {r.priority})")

# Фильтрация по приоритету
high_priority = repo.get_by_priority(Priority.HIGH)
print(f"Срочные заметки: {len(high_priority)} шт.")

# Добавление тега
from src.models import Tag
tag = Tag(name="работа", priority=Priority.MEDIUM)
note = repo.get_by_id(note_id)
note.add_tag(tag)
repo.save(note)  # Сохранение изменений
```

## 5. Чек-лист дня 3 (обновленный)
- [x] Разработана архитектура приложения (диаграмма классов UML)
- [x] Принцип SRP: разделение модели, репозитория и CLI
- [x] Принцип DIP: зависимость от абстракций (интерфейса репозитория)
- [x] Принцип ISP: интерфейс содержит минимальный набор методов
- [x] Код рефакторен с применением SOLID
- [x] Написана документация architecture.md
- [x] Сделан коммит с тегом day3
- [x] Unit-тесты пройдены успешно