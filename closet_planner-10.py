# === Stage 10: Группировка ===
# Project: ClosetPlanner
from collections import Counter


def group_by_color(items):
    """Группирует вещи по полю 'color' и подсчитывает количество в каждой группе.

    Возвращает список кортежей (color, count), отсортированный по названию цвета,
    чтобы результат был детерминированным и удобным для тестирования.
    """
    counts = Counter(item["color"] for item in items)
    return sorted(counts.items(), key=lambda pair: pair[0])


def group_by_color_map(items):
    """Группирует вещи по полю 'color' и возвращает словарь color -> count."""
    return dict(group_by_color(items))


def top_colors(items, limit=5):
    """Возвращает список кортежей (color, count) самых популярных цветов.

    Полезно, чтобы быстро видеть, какие цвета преобладают в гардеробе.
    """
    counts = Counter(item["color"] for item in items)
    return counts.most_common(limit)


def season_color_summary(items):
    """Группирует вещи по паре (season, color) и подсчитывает количество.

    Удобно, если нужно понять, какие цвета носят в разных сезонах.
    """
    counts = Counter((item["season"], item["color"]) for item in items)
    return sorted(counts.items(), key=lambda pair: (pair[0][0], pair[0][1]))
