from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

root = Path(__file__).parents[1]
out = root / "docs" / "day1-2" / "WBS_и_план.xlsx"
out.parent.mkdir(parents=True, exist_ok=True)

wb = Workbook()
wbs = wb.active
wbs.title = "WBS"
wbs.append(["Код", "Пакет работ", "Результат", "Оценка, ч", "День"])
rows = [
    ["1.1", "Инициация и требования", "ТЗ, user stories", 2, "1–2"],
    ["1.2", "Планирование", "WBS, календарный план, риски", 2, "1–2"],
    ["1.3", "Git и структура", "README, .gitignore, репозиторий", 2, "1–2"],
    ["2.1", "Модель заметки", "Note, Tag, Priority", 2, "3"],
    ["2.2", "CRUD и Repository", "Создание, чтение, изменение, удаление", 2, "3"],
    ["3.1", "Файловые операции", "JSON, CSV, TXT, backup", 2, "4"],
    ["3.2", "Интеграция", "SQLite, индексы, Mock API", 2, "5"],
    ["4.1", "Тестирование", "Тест-кейсы, unit-тесты, баг-репорты", 2, "6"],
    ["5.1", "Релиз и документация", "Release notes, отчёт, презентация", 2, "7–8"],
    ["6.1", "Резервная доработка", "Исправления и проверка", 2, "9"],
    ["7.1", "Архив и ASM", "Безопасный статический анализ", 2, "10–12"],
]
for row in rows:
    wbs.append(row)

plan = wb.create_sheet("Календарный план")
plan.append(["День", "Этап", "Задачи", "Результат", "Зависимость"])
plan_rows = [
    ["1–2", "Инициация", "ТЗ, user stories, WBS, риски, Git", "Документы планирования", "—"],
    ["3", "Разработка модуля", "Модель, Repository, CLI", "Исходный код", "1–2"],
    ["4", "Файлы и SQLite", "JSON/CSV, backup, индексы", "Интеграционные модули", "3"],
    ["5", "API", "Mock API и обработка ошибок", "Сетевой модуль", "4"],
    ["6", "Тестирование", "Тест-кейсы, unit-тесты, баги", "Результаты проверки", "3–5"],
    ["7–8", "Релиз и отчёт", "Документация и презентация", "Финальные документы", "6"],
    ["9", "Резерв", "Исправления и оптимизация", "Исправленная версия", "1–8"],
    ["10–12", "Архив и ASM", "Анализ файлов без запуска EXE/ASM", "Финальные материалы", "9"],
]
for row in plan_rows:
    plan.append(row)

for sheet in wb.worksheets:
    sheet.freeze_panes = "A2"
    for cell in sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E78")
        cell.alignment = Alignment(horizontal="center", vertical="center")
    for column in sheet.columns:
        letter = column[0].column_letter
        values = [len(str(c.value or "")) for c in column]
        sheet.column_dimensions[letter].width = min(max(max(values) + 2, 12), 48)

wb.save(out)
print(out)
