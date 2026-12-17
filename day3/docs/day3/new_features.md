# День 3: Новые функциональные возможности

## 1. Hierarchical Tagging System (Иерархическая система тегов)

### 1.1. Сущность тега
Теперь тег может иметь:
- Уровень иерархии (parent/child отношения)
- Приоритет (low/medium/high)
- Описание

### 1.2. Использование
```python
# Создание тегов с иерархией
parent_tag = Tag(name="work", priority=Priority.HIGH)
child_tag = Tag(name="work/reports", priority=Priority.MEDIUM, parent=parent_tag)

# Добавление к заметке
note.add_tag(parent_tag)
note.add_tag(child_tag)

# Поиск по иерархии
results = repo.search_by_tag("work")  # Вернет и родительский, и дочерний теги
```

## 2. Система приоритетов

### 2.1. Уровни приоритета
- **low** — низкий приоритет, могут быть сделаны позже
- **medium** — средний приоритет, стандартные заметки
- **high** — высокий приоритет, срочные дела

### 2.2. Фильтрация
```python
# Получить все срочные заметки
high_priority = repo.get_by_priority(Priority.HIGH)

# Отфильтровать заметки
medium_and_lower = [n for n in all_notes if n.priority != Priority.HIGH]
```

## 3. Кодирование элементов (1.2.3)
Все элементы получают уникальный номер согласно правилу:
- 1 — верхний уровень (Проект)
- 2 — средний уровень (Модуль заметок)
- 3 — нижний уровень (Функция/Тег/Приоритет)

Пример структуры WBS после дня 3:
```
1. Project "Notes App"
   1.2 Module "Notes Module"
      1.2.1 Note model
      1.2.2 Repository pattern
      1.2.3 Priority system
      1.2.4 Tag hierarchy
```

## 4. Чек-лист дня 3 (часть 2)
- [x] Иерархическая система тегов реализована
- [x] Система приоритетов добавлена
- [x] Элементы пронумерованы (1.2.3)
- [x] WBS обновлен с новыми подэлементами