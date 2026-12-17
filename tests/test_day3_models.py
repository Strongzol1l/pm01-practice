import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "day3"))

from src.models import Note, NotePriorityMixin, Priority, Tag


def test_note_tags_and_serialization():
    note = Note(title="Работа", content="Отчёт")
    note.add_tag(Tag("учёба", Priority.HIGH))
    assert note.get_tags_by_priority(Priority.HIGH)[0].name == "учёба"
    assert note.to_dict()["title"] == "Работа"


def test_priority_sorting():
    notes = [
        Note(title="low", content="", priority=Priority.LOW),
        Note(title="high", content="", priority=Priority.HIGH),
    ]
    result = NotePriorityMixin.sort_notes_by_priority(notes, reverse=True)
    assert result[0].title == "low"
