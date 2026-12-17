import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "day1" / "src"))

from database import NotesDatabase


def test_create_search_delete(tmp_path):
    db = NotesDatabase(str(tmp_path / "notes.db"))
    note_id = db.create_note("Покупки", "Молоко и хлеб")
    assert db.search_notes("Молоко")[0]["id"] == note_id
    assert db.delete_note(note_id) is True
    assert db.get_all_notes() == []
    db.close()


def test_export_txt(tmp_path):
    db = NotesDatabase(str(tmp_path / "notes.db"))
    db.create_note("Тест", "Содержимое")
    output = tmp_path / "export.txt"
    db.export_to_txt(str(output))
    assert output.exists()
    assert "Тест" in output.read_text(encoding="utf-8")
    db.close()
