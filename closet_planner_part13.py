# === Stage 13: Общая сводка ===
# Project: ClosetPlanner
def summarize_closet(items):
    """Формирует сводку по всем вещам: общее количество, распределение по цвету и самые свежие записи."""
    if not items:
        return {
            "total": 0,
            "by_color": {},
            "most_recent": [],
        }

    by_color = {}
    for item in items:
        color = item.get("color", "unknown")
        by_color[color] = by_color.get(color, 0) + 1

    most_recent = sorted(items, key=lambda x: x.get("date_added", 0), reverse=True)

    return {
        "total": len(items),
        "by_color": by_color,
        "most_recent": most_recent[:5],
    }


def print_closet_summary(items):
    """Выводит сводку по гардеробу в читаемом виде."""
    summary = summarize_closet(items)
    print("Сводка по гардеробу")
    print("Всего вещей:", summary["total"])
    print("Распределение по цвету:")
    for color, count in sorted(summary["by_color"].items(), key=lambda kv: kv[1], reverse=True):
        print(f"  {color}: {count}")
    print("Самые свежие записи:")
    if summary["most_recent"]:
        for item in summary["most_recent"]:
            print(f"  {item.get('name', 'без названия')} ({item.get('color', 'без цвета')})")
    else:
        print("  Нет записей")
