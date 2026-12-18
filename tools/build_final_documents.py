"""Генерация расширенного отчёта и презентации по практике ПМ.01."""

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt as SlidePt


ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "final"
OUT.mkdir(exist_ok=True)


def configure_doc(doc: Document) -> None:
    section = doc.sections[0]
    section.left_margin = Cm(3)
    section.right_margin = Cm(1.5)
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(14)
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.first_line_indent = Cm(1.25)
    for name in ("Heading 1", "Heading 2", "Heading 3"):
        style = doc.styles[name]
        style.font.name = "Times New Roman"
        style.font.color.rgb = None


def heading(doc: Document, text: str, level: int = 1) -> None:
    doc.add_heading(text, level=level)


def bullets(doc: Document, values: list[str]) -> None:
    for value in values:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.first_line_indent = Cm(0)
        p.add_run(value)


def numbered(doc: Document, values: list[str]) -> None:
    for value in values:
        p = doc.add_paragraph(style="List Number")
        p.paragraph_format.first_line_indent = Cm(0)
        p.add_run(value)


def table(doc: Document, headers: list[str], rows: list[list[str]]) -> None:
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    for cell, value in zip(t.rows[0].cells, headers):
        cell.text = value
    for row in rows:
        cells = t.add_row().cells
        for cell, value in zip(cells, row):
            cell.text = value


def build_report() -> Path:
    doc = Document()
    configure_doc(doc)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.add_run("ОТЧЁТ\n").bold = True
    title.add_run("ПО УЧЕБНОЙ ПРАКТИКЕ ПО ПМ.01\n").bold = True
    title.add_run("Разработка модулей программного обеспечения\nдля компьютерных систем").bold = True
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run("Тема проекта\n").bold = True
    p.add_run("«Notes App — приложение для управления заметками»")
    doc.add_paragraph("\n\nСтудент: ______________________________________________")
    doc.add_paragraph("Группа: ________________________________________________")
    doc.add_paragraph("Руководитель практики: _________________________________")
    doc.add_paragraph("\n\n2026")
    doc.add_page_break()

    heading(doc, "Содержание")
    for item in [
        "1. Общая характеристика проекта",
        "2. Задание и требования",
        "3. Дневник учебной практики",
        "4. Теоретические сведения",
        "5. Проектирование и реализация",
        "6. Тестирование и исправление ошибок",
        "7. Работа с архивом и ассемблерными материалами",
        "8. Организация проекта в Git",
        "9. Заключение",
        "Приложение А. Структура проекта",
        "Приложение Б. Команды запуска и проверки",
    ]:
        doc.add_paragraph(item)
    doc.add_page_break()

    heading(doc, "1. Общая характеристика проекта")
    doc.add_paragraph("Учебная практика по ПМ.01 посвящена полному циклу разработки программного модуля: от анализа требований и планирования до реализации, тестирования, документирования и подготовки защиты. В качестве сквозного проекта выбрано консольное приложение Notes App.")
    doc.add_paragraph("Приложение предназначено для локального хранения личных заметок. Базовая реализация использует Python и SQLite, не требует подключения к внешним сервисам и запускается на компьютере с установленным Python 3.")
    heading(doc, "1.1. Цель и задачи", 2)
    bullets(doc, [
        "сформировать требования и границы проекта;",
        "разработать рабочий программный модуль для заметок;",
        "применить принципы ООП, SOLID и DRY;",
        "использовать SQLite и операции с файлами;",
        "составить тест-кейсы, выполнить проверки и описать дефекты;",
        "подготовить отчёт, презентацию и комплект материалов для GitHub.",
    ])
    heading(doc, "1.2. Используемые технологии", 2)
    table(doc, ["Технология", "Назначение"], [
        ["Python 3", "Реализация приложения и вспомогательных скриптов"],
        ["SQLite", "Локальное хранение заметок"],
        ["pytest", "Планируемый запуск автоматических тестов"],
        ["JSON/CSV/TXT", "Экспорт и обмен данными"],
        ["Git/GitHub", "Контроль версий и публикация проекта"],
        ["Microsoft Word/PowerPoint", "Отчёт и презентация"],
    ])

    heading(doc, "2. Задание и требования")
    heading(doc, "2.1. Функциональные требования", 2)
    table(doc, ["Категория", "Требование", "Статус"], [
        ["Must", "Создание заметки с заголовком и содержимым", "Реализовано в day1"],
        ["Must", "Просмотр списка заметок", "Реализовано в day1"],
        ["Must", "Поиск по заголовку и содержимому", "Реализовано в day1"],
        ["Must", "Удаление по идентификатору", "Реализовано в day1"],
        ["Should", "Теги и приоритеты", "Модель и документация подготовлены"],
        ["Should", "Экспорт данных", "TXT реализован; JSON/CSV подготовлены в day4"],
        ["Could", "Авторизация и облачная синхронизация", "Не входит в версию 1.0"],
    ])
    heading(doc, "2.2. Пользовательские истории", 2)
    numbered(doc, [
        "Как пользователь, я хочу создавать заметку, чтобы сохранять важные мысли.",
        "Как пользователь, я хочу просматривать список заметок, чтобы находить информацию.",
        "Как пользователь, я хочу искать заметки по ключевым словам, чтобы быстро находить записи.",
        "Как пользователь, я хочу удалять заметки, чтобы поддерживать порядок.",
        "Как пользователь, я хочу добавлять теги, чтобы группировать записи по темам.",
        "Как пользователь, я хочу задавать приоритет, чтобы выделять важные записи.",
        "Как пользователь, я хочу экспортировать данные, чтобы иметь резервную копию.",
    ])
    heading(doc, "2.3. Риски", 2)
    table(doc, ["Риск", "Вероятность", "Мера реагирования"], [
        ["Неверная оценка объёма", "Средняя", "Декомпозиция до задач 1–2 часа и резервный день"],
        ["Ошибка при работе с SQLite", "Средняя", "Параметризованные запросы, закрытие соединений и smoke-тесты"],
        ["Потеря данных", "Низкая", "Резервное копирование и экспорт"],
        ["Недостаток времени на отчёт", "Средняя", "Ведение документации по мере выполнения"],
        ["Опасный внешний файл", "Низкая, но высокий ущерб", "Не запускать неизвестные EXE/ASM, использовать статический анализ"],
    ])

    heading(doc, "3. Дневник учебной практики")
    diary = [
        ["1–2", "Инициация", "ТЗ, user stories, WBS, календарный план, риски, структура проекта и базовый Git."],
        ["3", "Разработка модуля", "Модель Note, Priority, Tag, Repository pattern, архитектурная документация."],
        ["4–5", "Интеграция", "JSON/CSV, резервное копирование, индексы SQLite, Mock API."],
        ["6", "Тестирование", "Тест-кейсы чёрного ящика, баг-репорты и проверки сценариев."],
        ["7", "Релиз", "Release notes, подготовка демонстрации и материалов защиты."],
        ["8", "Документирование", "Подготовка отчёта, дневника и презентации."],
        ["9", "Резервный день", "Исправление найденных ошибок, проверка Python-файлов и smoke-тесты."],
        ["10–11", "Архив", "Анализ Файлы.zip; добавлены 1.ASM, Fasm.pdf и DOCX; 1.EXE исключён."],
        ["12", "Финализация", "Статический анализ VIRUS20.ASM, подготовка итоговых документов и публикации."],
    ]
    table(doc, ["День", "Тема", "Результат"], diary)

    heading(doc, "4. Теоретические сведения")
    heading(doc, "4.1. Принципы SOLID", 2)
    bullets(doc, [
        "SRP: модель, репозиторий и интерфейс пользователя разделены по ответственности.",
        "OCP: модель приоритетов расширяется без переписывания логики хранения.",
        "LSP: конкретный SQLite-репозиторий реализует контракт репозитория.",
        "ISP: интерфейс репозитория содержит только операции, необходимые клиенту.",
        "DIP: бизнес-логика обращается к абстракции хранилища, а не к деталям SQLite.",
    ])
    heading(doc, "4.2. Repository pattern", 2)
    doc.add_paragraph("Repository pattern скрывает детали SQL-запросов от остальной программы. В проекте модель Note описывает сущность, а SqliteNoteRepository выполняет операции сохранения, чтения, поиска и удаления. Такой подход упрощает тестирование и позволяет заменить SQLite другой реализацией.")
    heading(doc, "4.3. Контроль версий", 2)
    doc.add_paragraph("Для проекта используется Git. Материалы организованы по папкам дней. Восстановленная последовательность коммитов отражает состав этапов, но не должна выдаваться за фактические коммиты, сделанные в соответствующие даты практики.")

    heading(doc, "5. Проектирование и реализация")
    heading(doc, "5.1. Архитектура", 2)
    doc.add_paragraph("Проект разделён на уровни: модель предметной области, слой доступа к данным, консольный интерфейс, файловые утилиты и сетевой демонстрационный клиент. Базовая рабочая точка входа находится в day1/main.py.")
    heading(doc, "5.2. Схема SQLite", 2)
    table(doc, ["Поле", "Тип", "Назначение"], [
        ["id", "INTEGER", "Первичный ключ заметки"],
        ["title", "TEXT", "Заголовок"],
        ["content", "TEXT", "Содержимое"],
        ["tags", "TEXT", "Теги в базовой версии"],
        ["priority", "TEXT", "Приоритет в расширенной модели"],
        ["created_at", "TIMESTAMP", "Дата создания"],
    ])
    heading(doc, "5.3. Запуск приложения", 2)
    doc.add_paragraph("Команды выполняются из папки проекта:")
    code = doc.add_paragraph()
    code.style = "No Spacing"
    code.add_run('cd day1\npython main.py\n').font.name = "Consolas"
    doc.add_paragraph("После запуска доступны команды add, list, search, tag, delete, export, help и exit. SQLite-файл создаётся локально и исключён из Git.")

    heading(doc, "6. Тестирование и исправление ошибок")
    heading(doc, "6.1. Тест-кейсы", 2)
    table(doc, ["ID", "Сценарий", "Ожидаемый результат"], [
        ["TC-01", "Создание заметки с корректными данными", "Заметка появляется в списке"],
        ["TC-02", "Список заметок", "Выводятся ID, дата и заголовок"],
        ["TC-03", "Поиск существующего слова", "Найдены подходящие записи"],
        ["TC-04", "Поиск отсутствующего слова", "Выводится пустой результат"],
        ["TC-05", "Удаление существующего ID", "Запись удаляется"],
        ["TC-06", "Удаление неизвестного ID", "Показывается сообщение об отсутствии"],
        ["TC-07", "Экспорт пустого списка", "Создаётся корректный файл"],
        ["TC-08", "Специальные символы", "Приложение не завершается с ошибкой"],
        ["TC-09", "100 заметок", "Операции выполняются без критической задержки"],
        ["TC-10", "Повторное открытие БД", "Данные сохраняются между запусками"],
    ])
    heading(doc, "6.2. Исправленные проблемы", 2)
    bullets(doc, [
        "исправлена синтаксическая ошибка в dataclass Note;",
        "исправлена опечатка в выборе приоритета;",
        "исправлены импорты и согласованы методы Repository;",
        "добавлен экспорт TXT в базовую реализацию;",
        "добавлены индексы SQLite и timeout подключения;",
        "исключены кэши Python и локальная база данных из публикации.",
    ])
    doc.add_paragraph("Проверка проекта показала: 15 Python-файлов успешно проходят синтаксическую компиляцию; smoke-тест day1 и smoke-тест Repository day3 завершены успешно.")

    heading(doc, "7. Работа с архивом и ассемблерными материалами")
    doc.add_paragraph("Архив Файлы.zip содержит 1.ASM, 1.EXE, Fasm.pdf и документ Word. В репозиторий добавлены только материалы, пригодные для документирования: ASM-текст, PDF и DOCX. Файл 1.EXE не добавлялся и не запускался.")
    doc.add_paragraph("VIRUS20.ASM также не запускается и не компилируется. Он сохранён для статического анализа. В docs/day12/source_materials.md указан SHA-256-хеш файла, что позволяет проверить целостность материала.")
    doc.add_paragraph("Документ Word из дополнительных материалов содержит учебное описание работы COM-файлов и низкоуровневых механизмов DOS. В отчёт он включён как внешний учебный материал дня 12, а не как часть исполняемого приложения.")

    heading(doc, "8. Организация проекта в Git")
    doc.add_paragraph("Репозиторий проекта: https://github.com/Strongzol1l/pm01-practice")
    table(doc, ["Каталог", "Содержание"], [
        ["day1", "Базовое приложение и материалы планирования"],
        ["day3–day5", "Архитектура, файловые операции и Mock API"],
        ["day6–day8", "Тестирование, релиз и документация"],
        ["day9–day12", "Доработка, архив, ASM и финализация"],
        ["docs", "Артефакты, сгруппированные по дням"],
        ["assets", "Безопасные исходные материалы"],
        ["final", "Word-отчёт и презентация"],
    ])
    doc.add_paragraph("На GitHub материалы опубликованы в ветке master. Теги и коммиты показывают последовательность добавления материалов, но из-за поздней инициализации Git являются восстановленной историей, а не дневными коммитами, сделанными в прошлом.")

    heading(doc, "9. Заключение")
    doc.add_paragraph("В результате практики подготовлен учебный проект Notes App и комплект сопроводительных материалов. Реализована рабочая базовая версия приложения с SQLite, описаны расширенная архитектура и интеграционные модули, подготовлены тестовые сценарии и отчётность. Отдельно выполнена безопасная обработка материалов ассемблера и архива без запуска неизвестных исполняемых файлов.")
    doc.add_paragraph("Дальнейшее развитие проекта может включать полноценное редактирование заметок, отдельную таблицу тегов, графический интерфейс, реальные автоматические unit-тесты и синхронизацию с сервером.")

    heading(doc, "Приложение А. Структура проекта")
    doc.add_paragraph("Основные каталоги проекта перечислены в README.md. Документация по дням находится в docs/, исходные учебные материалы — в assets/, финальные документы — в final/.")
    heading(doc, "Приложение Б. Команды проверки")
    code = doc.add_paragraph()
    code.style = "No Spacing"
    code.add_run("python -m compileall day1 day3 day4 day5\n")
    code.add_run("cd day1\npython main.py\n")
    code.add_run("git status\n git log --oneline --decorate --all\n git tag\n").font.name = "Consolas"

    path = OUT / "Отчет_по_практике_ПМ01.docx"
    doc.save(path)
    return path


def add_textbox(slide, left, top, width, height, text, size=24, color=RGBColor(235, 240, 248), bold=False):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    tf.clear()
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = SlidePt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    return box


def build_presentation() -> Path:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    navy = RGBColor(18, 31, 54)
    blue = RGBColor(48, 135, 240)
    light = RGBColor(235, 240, 248)
    muted = RGBColor(170, 185, 205)

    slides = [
        ("Notes App", ["Учебная практика по ПМ.01", "Приложение для управления заметками", "Python • SQLite • Git"], "01"),
        ("Задача проекта", ["Спроектировать и реализовать локальное приложение", "Пройти путь от ТЗ до тестирования и отчёта", "Организовать материалы по дням в GitHub"], "02"),
        ("Что умеет приложение", ["Создание заметок", "Список и поиск", "Удаление по ID", "Хранение в SQLite", "Экспорт в TXT"], "03"),
        ("Архитектура и технологии", ["Модель Note / Tag / Priority", "Repository pattern", "Принципы SOLID и DRY", "JSON/CSV, резервное копирование", "Демонстрационный Mock API"], "04"),
        ("Проверка качества", ["10 чёрно-белых тест-кейсов в отчёте", "Smoke-тест базового приложения", "Проверка Repository-модуля", "15 Python-файлов без синтаксических ошибок", "Исправлены ошибки импорта, модели и SQLite"], "05"),
        ("Дни 9–12", ["Резервная доработка и исправления", "Безопасный разбор Файлы.zip", "1.EXE не запускался и не добавлялся", "VIRUS20.ASM анализировался только статически", "Подготовлены отчёт и презентация"], "06"),
        ("Итоги и результат", ["Проект: github.com/Strongzol1l/pm01-practice", "Отчёт Word и презентация находятся в final/", "Исходный код — в day1–day5", "Документация — в docs/", "Спасибо за внимание"], "07"),
    ]
    for index, (title, items, number) in enumerate(slides):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        bg = slide.background.fill
        bg.solid()
        bg.fore_color.rgb = navy
        # decorative bar
        shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(0.18), prs.slide_height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = blue
        shape.line.fill.background()
        add_textbox(slide, Inches(0.8), Inches(0.55), Inches(10.8), Inches(0.8), title, 34, light, True)
        add_textbox(slide, Inches(11.8), Inches(0.55), Inches(0.8), Inches(0.5), number, 20, blue, True)
        y = 1.65
        for item in items:
            add_textbox(slide, Inches(1.05), Inches(y), Inches(11), Inches(0.55), "•  " + item, 23, light)
            y += 0.7
        add_textbox(slide, Inches(0.85), Inches(7.02), Inches(11), Inches(0.25), "Учебная практика ПМ.01  |  Notes App", 10, muted)
    path = OUT / "Презентация_Notes_App_ПМ01.pptx"
    prs.save(path)
    return path


if __name__ == "__main__":
    print(build_report())
    print(build_presentation())
