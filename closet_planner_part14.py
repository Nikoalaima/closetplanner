# === Stage 14: Недельный отчёт ===
# Project: ClosetPlanner
from datetime import datetime, timedelta


def format_color(color):
    if color is None:
        return "—"
    return color


def build_week_report(items, outfits, start_date):
    today = start_date
    lines = []
    lines.append("Недельный отчёт по гардеробу")
    lines.append("=" * 30)
    lines.append(f"Неделя с {today.strftime('%d.%m.%Y')}")
    lines.append("")

    lines.append("Вещи:")
    lines.append(f"{'Название':<20}{'Цвет':<12}{'Сезон':<10}{'Материал':<12}")
    lines.append("-" * 54)
    for item in items:
        name = getattr(item, "name", "")
        color = format_color(getattr(item, "color", None))
        season = getattr(item, "season", "")
        material = getattr(item, "material", "")
        lines.append(
            f"{name:<20}{format_color(color):<12}"
            f"{format_color(season):<10}{format_color(material):<12}"
        )
    lines.append("")

    lines.append("Образы:")
    lines.append(f"{'№':<4}{'Дата':<12}{'Вещи в образе'}")
    lines.append("-" * 30)
    for index, outfit in enumerate(outfits, start=1):
        date = getattr(outfit, "date", None)
        date_str = date.strftime("%d.%m.%Y") if date else "—"
        item_names = getattr(outfit, "items", [])
        names = ", ".join(
            getattr(i, "name", "—") if i else "—" for i in item_names
        )
        lines.append(f"{index:<4}{date_str:<12}{names}")
    lines.append("")

    return "\n".join(lines)


if __name__ == "__main__":
    sample_items = [
        {"name": "Джинсы", "color": "синие", "season": "лето", "material": "деним"},
        {"name": "Футболка", "color": "белая", "season": "лето", "material": "хлопок"},
        {"name": "Куртка", "color": "чёрная", "season": "зима", "material": "тweed"},
    ]
    sample_outfits = [
        {
            "date": datetime(2024, 6, 3),
            "items": [sample_items[0], sample_items[1]],
        },
        {
            "date": datetime(2024, 6, 4),
            "items": [sample_items[2], sample_items[0]],
        },
    ]
    start = datetime(2024, 6, 3)
    print(build_week_report(sample_items, sample_outfits, start))
