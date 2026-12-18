import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "day4-5" / "src"))

from network.api_client import MockAPIClient, get_api_client


def test_mock_api():
    client = MockAPIClient(delay=0)
    assert client.get_notes()
    assert client.get_weather("Moscow")["city"] == "Moscow"
    assert client.post_note({"title": "Test"}) is True


def test_api_singleton():
    assert get_api_client() is get_api_client()
