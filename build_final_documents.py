from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from pptx import Presentation
from pptx.util import Inches, Pt as SlidePt

ROOT = Path(__file__).parent
OUT = ROOT / "final"
OUT.mkdir(exist_ok=True)


def add_heading(doc, text, level=1):
    doc.add_heading(text, level=level)


def add_bullets(doc, items):
    for item in items:
        doc.add_paragraph(item, style="List Bullet")


def build_report():
    doc = Document()
    section = doc.sections[0]
    section.left_margin = Cm(3)
    section.right_margin = Cm(1.5)
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)

    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(14)
    style.paragraph_format.line_spacing = 1.5

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run("ОТЧЁТ\nПО УЧЕБНОЙ ПРАКТИКЕ ПО ПМ.01\n").bold = True
    p.add_run("Разработка модулей программного обеспечения\nдля компьютерных систем").bold = True
    doc.add_paragraph("\n\nТема проекта: «Notes App — приложение для управления заметками»")
    doc.add_paragraph("\nСтудент: ______________________________\nГруппа: ______________________________")
    doc.add_paragraph("\n2026")
    doc.add_page_break()

    add_heading(doc, "1. Задание на практику")
    doc.add_paragraph("Цель практики — разработать программный модуль, пройти этапы планирования, реализации, интеграции, тестирования и документирования, а также оформить историю проекта в Git.")
    doc.add_paragraph("В качестве проекта выбрано консольное приложение Notes App на Python с локальным хранением данных в SQLite.")

    add_heading(doc, "2. Дневник практики")
    diary = [
        ("Дни 1–2", "Выбрана тема, подготовлены ТЗ, user stories, WBS, календарный план, риски и структура Git-репозитория."),
        ("День 3", "Спроектированы модель Note, Repository и архитектура core-модуля; исправлены ошибки и подготовлена документация."),
        ("Дни 4–5", "Добавлены операции JSON/CSV, резервное копирование, индексы SQLite и демонстрационный Mock API."),
        ("День 6", "Подготовлены тест-кейсы, unit-тесты, результаты функциональной проверки и баг-репорты."),
        ("День 7", "Подготовлены релизные заметки и материалы к защите."),
        ("День 8", "Сформирована структура отчёта и презентации."),
        ("День 9", "Резервный день: исправление ошибок, проверка компиляции и smoke-тесты."),
        ("Дни 10–11", "Проанализирован архив; безопасно добавлены текстовый ASM, PDF и DOCX. Исполняемый файл 1.EXE не запускался и не добавлялся."),
        ("День 12", "Выполнен статический анализ VIRUS20.ASM без запуска, подготовлены финальные материалы и проверена структура проекта."),
    ]
    table = doc.add_table(rows=1, cols=2)
    table.style = "Table Grid"
    table.rows[0].cells[0].text = "День"
    table.rows[0].cells[1].text = "Выполненная работа"
    for day, work in diary:
        cells = table.add_row().cells
        cells[0].text = day
        cells[1].text = work

    add_heading(doc, "3. Теоретическая часть")
    add_bullets(doc, [
        "Python 3 — язык реализации базового приложения.",
        "SQLite — локальная реляционная база данных.",
        "Repository pattern — отделение бизнес-логики от хранения данных.",
        "SOLID и DRY — принципы структурирования и повторного использования кода.",
        "Git — система контроля версий с веткой master и содержательными коммитами.",
        "Тестирование — smoke-проверки, функциональные тест-кейсы и unit-тесты.",
    ])

    add_heading(doc, "4. Практическая часть")
    add_heading(doc, "4.1. Возможности приложения", 2)
    add_bullets(doc, ["создание заметки", "просмотр списка", "поиск по заголовку и содержимому", "удаление", "экспорт в TXT", "приоритеты и работа с SQLite в расширенной модели"])
    add_heading(doc, "4.2. Проверка качества", 2)
    doc.add_paragraph("Все Python-файлы проекта прошли синтаксическую проверку. Smoke-тесты базового приложения и Repository-модуля успешно завершены. Исполняемые файлы из внешнего архива не запускались.")
    add_heading(doc, "4.3. Безопасность материалов", 2)
    doc.add_paragraph("Файл VIRUS20.ASM и материалы ассемблера рассматриваются только статически. Файл 1.EXE из архива исключён из репозитория, поскольку это исполняемый файл неизвестного происхождения.")

    add_heading(doc, "5. Заключение")
    doc.add_paragraph("В ходе практики создан и документирован учебный проект Notes App. Подготовлены требования, архитектура, программные модули, тестовые материалы, документация и презентация. Проект организован по дням в Git-репозитории.")
    doc.add_paragraph("Ссылка на репозиторий: https://github.com/Strongzol1l/pm01-practice")

    path = OUT / "Отчет_по_практике_ПМ01.docx"
    doc.save(path)
    return path


def build_presentation():
    prs = Presentation()
    slides = [
        ("Notes App", ["Учебная практика по ПМ.01", "Приложение для управления заметками", "Python + SQLite"]),
        ("Цель и план проекта", ["ТЗ, user stories и WBS", "Планирование по дням", "Git и документация"]),
        ("Функциональность", ["Создание и удаление заметок", "Список и поиск", "Хранение в SQLite", "Экспорт данных"]),
        ("Архитектура", ["Модель Note", "Repository pattern", "SOLID и DRY", "JSON/CSV и Mock API"]),
        ("Тестирование", ["Функциональные тест-кейсы", "Unit-тесты", "Smoke-проверка Python-файлов", "Баг-репорты и исправления"]),
        ("Дни 9–12", ["Доработка и проверка", "Безопасный анализ архива", "Статический анализ ASM без запуска", "Финальная документация"]),
        ("Итоги", ["Проект структурирован по дням", "Отчёт и презентация подготовлены", "Репозиторий готов к отправке на GitHub"]),
    ]
    for idx, (title, bullets) in enumerate(slides):
        layout = prs.slide_layouts[0] if idx == 0 else prs.slide_layouts[1]
        slide = prs.slides.add_slide(layout)
        slide.shapes.title.text = title
        if idx == 0:
            slide.placeholders[1].text = "\n".join(bullets)
        else:
            tf = slide.placeholders[1].text_frame
            tf.clear()
            for n, bullet in enumerate(bullets):
                p = tf.paragraphs[0] if n == 0 else tf.add_paragraph()
                p.text = bullet
                p.level = 0
                p.font.size = SlidePt(24)
    path = OUT / "Презентация_Notes_App_ПМ01.pptx"
    prs.save(path)
    return path


if __name__ == "__main__":
    print(build_report())
    print(build_presentation())
