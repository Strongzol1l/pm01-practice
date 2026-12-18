# День 5: Сетевое взаимодействие и Mock API

## 1. Mock API клиент

### 1.1. Класс MockAPIClient
- **Ответственность** (SRP): только симуляция сетевых операций
- **Задержка**: имитация задержки сети через `time.sleep()`
- **Данные**: mock-данные за embedded в класс

### 1.2. Методы API

#### `get_notes()` — Получение заметок
- Возвращает список mock-данных
- Имитирует сетевую задержку
- Используется для тестирования синхронизации

#### `get_weather(city)` — Получение погоды
- Поиск погоды по城市名称
- Возвращает словарь: city, temp, condition
- Пример: `client.get_weather("Moscow")` → `{"city": "Moscow", "temp": -5, "condition": "clear"}`

#### `get_random_quote()` — Случайная цитата
- Возвращает dict с полями: author, text
- Может использоваться для вдохновения при работе

#### `post_note(note_data)` — Отправка заметки
- Симуляция POST запроса
- Всегда возвращает True в.mocked режиме
- Выводит сообщение о передаче

#### `check_connection()` — Проверка соединения
- 90% шанс успеха в.mocked режиме
- Возвращает bool

## 2. Использование в приложении

### 2.1. Получение единственного экземпляра (Singleton)
```python
from src.network.api_client import get_api_client

client = get_api_client()
# Все вызовы идут одному и тому же экземпляру
notes = client.get_notes()
weather = client.get_weather("London")
quote = client.get_random_quote()
```

### 2.2. Проверка соединения перед синхронизацией
```python
from src.network.api_client import get_api_client

client = get_api_client()
if client.check_connection():
    # Синхронизируем данные
    remote_notes = client.get_notes()
    # Объединяем с локальной БД
    print("Синхронизация завершена успешно")
else:
    print("Нет соединения с сервером, используем локальные данные")
```

### 2.3. Отправка новой заметки
```python
from src.network.api_client import get_api_client
from src.database import SqliteNoteRepository

client = get_api_client()
repo = SqliteNoteRepository()

# Добавляем заметку локально
note_id = repo.save(Note(title="New note", content="Content"))

# Пытаемся отправить на сервер
client.post_note({"id": note_id, "title": "New note"})
print("Заметка отправлена на сервер (симуляция)")
```

## 3. Интеграция с основным приложением

### 3.1. Синхронизация данных
```python
def sync_data():
    """Синхронизация локальной БД с API."""
    client = get_api_client()
    repo = SqliteNoteRepository()
    
    # Проверяем соединение
    if not client.check_connection():
        print("⚠ Нет соединения, пропускаем синхронизацию")
        return
    
    # Получаем удаленные заметки
    remote_notes = client.get_notes()
    
    # Получаем локальные заметки
    local_notes = repo.get_all()
    
    # Логика слияния (простая: удаленные добавляем, существующие обновляем)
    for remote in remote_notes:
        # Проверяем, есть ли уже такая заметка локально
        existing = [n for n in local_notes if n.id == remote["id"]]
        if not existing:
            # Добавляем новую заметку
            new_note = Note(
                id=remote["id"],
                title=remote["title"],
                content=remote["content"],
                priority=Priority.MEDIUM,
            )
            repo.save(new_note)
            print(f"✓ Добавлена новая заметка: {remote['title']}")
    print("✓ Синхронизация завершена")
```

### 3.2. Обработка ошибок сети
```python
try:
    client = get_api_client()
    if client.check_connection():
        notes = client.get_notes()
        print(f"✓ Получено {len(notes)} заметок с API")
    else:
        print("~ Нет соединения, используется кэш локальной БД")
except Exception as e:
    print(f"✗ Ошибка сетевой операции: {e}")
    # Fallback к локальному режиму
```

## 4. Чек-лист дня 5
- [x] Реализован класс MockAPIClient с методами get_notes, get_weather, get_random_quote, post_note, check_connection
- [x] Применен принцип Singleton для одного экземпляра клиента в приложении
- [x] Имитирована сетевая задержка в методах
- [ ] Синхронизация данных между API и локальной БД — описана как учебный сценарий, отдельная интеграция в `main.py` не выполнена
- [x] Обработка ошибок сети описана в документации
- [x] Базовые unit-тесты API добавлены в `tests/test_day5_api.py`
- [ ] Модуль network не подключён к базовому `day1/main.py`
- [ ] Фактический коммит и отправка тега зависят от локального Git-процесса
- [x] Документация размещена в папке `day4-5/`
