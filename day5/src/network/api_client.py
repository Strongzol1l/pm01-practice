#!/usr/bin/env python3
"""Mock API клиент для Notes App — День 5.

Симулирует сетевое взаимодействие с внешним API для получения
дополнительных данных (например, курсов валют, погоды и т.п.).
"""

import time
import random
from typing import Any, Dict, Optional, List


class MockAPIClient:
    """Клиент для.mocked API взаимодействия.

    Принцип Single Responsibility: только сетевые операции.
    Принцип Dependency Inversion: зависит от абстракции интерфейса.
    """

    # "База".mocked данных
    _MOCK_DATA = {
        "notes": [
            {"id": 1, "title": "Sync note 1", "content": "Synced from API"},
            {"id": 2, "title": "Sync note 2", "content": "Another synced note"},
        ],
        "weather": [
            {"city": "Moscow", "temp": -5, "condition": "clear"},
            {"city": "London", "temp": 12, "condition": "cloudy"},
            {"city": "New York", "temp": 8, "condition": "rain"},
        ],
        "quotes": [
            {"author": "Steve Jobs", "text": "Stay hungry, stay foolish"},
            {"author": "Albert Einstein", "text": "Imagination is more important than knowledge"},
        ],
    }

    def __init__(self, delay: float = 0.5):
        """Инициализация клиента.

        Args:
            delay: Имитация задержки сети (в секундах)
        """
        self.delay = delay

    def _simulate_network_delay(self) -> None:
        """Имитация задержки сетевого запроса."""
        time.sleep(self.delay * random.random())

    def get_notes(self) -> List[Dict[str, Any]]:
        """Получить заметки с.mocked API.

        Returns:
            List[Dict]: Список заметок от API
        """
        self._simulate_network_delay()
        # Возвращаем копию.mocked данных
        return self._MOCK_DATA["notes"].copy()

    def get_weather(self, city: str = "Moscow") -> Optional[Dict[str, Any]]:
        """Получить погоду для города.

        Args:
            city: Название города

        Returns:
            Optional[Dict]: Данные о погоде или None
        """
        self._simulate_network_delay()
        for weather in self._MOCK_DATA["weather"]:
            if weather["city"].lower() == city.lower():
                return weather
        return None

    def get_random_quote(self) -> Dict[str, str]:
        """Получить случайную цитату.

        Returns:
            Dict: Цитата с автором
        """
        self._simulate_network_delay()
        return random.choice(self._MOCK_DATA["quotes"])

    def post_note(self, note_data: Dict[str, Any]) -> bool:
        """Отправить заметку на сервер (симуляция).

        Args:
            note_data: Данные заметки для отправки

        Returns:
            bool: True если отправка успешно симулирована
        """
        self._simulate_network_delay()
        # В.mocked режиме всегда возвращаем True
        print(f"📤 Отправка заметки на сервер: {note_data.get('title', 'Untitled')}")
        return True

    def check_connection(self) -> bool:
        """Проверить соединение с API (симуляция).

        Returns:
            bool: True если симулированное соединение установлено
        """
        self._simulate_network_delay()
        # 90% шанс успешного соединения в.mocked режиме
        return random.random() > 0.1


# Пример использования паттерна Singleton для одного клиента в приложении
_api_client_instance: Optional[MockAPIClient] = None


def get_api_client() -> MockAPIClient:
    """Получить единственный экземпляр API клиента (Singleton pattern).

    Returns:
        MockAPIClient: Экземпляр клиента
    """
    global _api_client_instance
    if _api_client_instance is None:
        _api_client_instance = MockAPIClient()
    return _api_client_instance
