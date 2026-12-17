# День 5: Unit-тесты для API и интеграции

## 1. Тесты для api_client.py

### 1.1. test_api_client.py
```python
import pytest
from src.network.api_client import MockAPIClient, get_api_client

def test_get_notes():
    """Тест получения заметок с.mocked API."""
    client = MockAPIClient()
    notes = client.get_notes()
    assert isinstance(notes, list)
    assert len(notes) >= 1  # Не менее 1 заметки в.mocked данных
    # Проверяем структуру первой заметки
    assert "id" in notes[0]
    assert "title" in notes[0]

def test_get_weather_moscow():
    """Тест получения погоды для Москвы."""
    client = MockAPIClient()
    weather = client.get_weather("Moscow")
    assert weather is not None
    assert "city" in weather
    assert "temp" in weather
    assert "condition" in weather
    # Проверяем типы данных
    assert isinstance(weather["temp"], (int, float))

def test_get_weather_unknown_city():
    """Тест погоды для несуществующего города."""
    client = MockAPIClient()
    weather = client.get_weather("NonExistentCity")
    # В.mocked режиме возвращает None или пустой dict
    # В зависимости от реализации
    assert weather is None or isinstance(weather, dict)

def test_get_random_quote():
    """Тест получения случайной цитаты."""
    client = MockAPIClient()
    quote = client.get_random_quote()
    assert "author" in quote
    assert "text" in quote
    # Оба поля должны быть непустыми строками
    assert isinstance(quote["author"], str)
    assert isinstance(quote["text"], str)
    assert len(quote["author"]) > 0
    assert len(quote["text"]) > 0

def test_post_note():
    """Тест отправки заметки."""
    client = MockAPIClient()
    result = client.post_note({"id": 1, "title": "Test"})
    assert result == True  # В.mocked режиме всегда True

def test_check_connection():
    """Тест проверки соединения."""
    client = MockAPIClient()
    connected = client.check_connection()
    assert isinstance(connected, bool)
    # В.mocked режиме может быть True или False (случайно)

def test_singleton_pattern():
    """Тест паттерна Singleton для get_api_client."""
    client1 = get_api_client()
    client2 = get_api_client()
    # Оба клиента должны быть тем же самым экземпляром
    assert client1 is client2