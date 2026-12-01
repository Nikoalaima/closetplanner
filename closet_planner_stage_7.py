# === Stage 7: Сортировка записей ===
# Project: ClosetPlanner
import datetime


def sort_items_by_name(items, descending=False):
    """Сортирует список вещей по названию, по возрастанию или убыванию."""
    reverse = descending
    return sorted(items, key=lambda item: item["name"].lower(), reverse=reverse)


def sort_items_by_created_at(items, descending=False):
    """Сортирует список вещей по дате создания, по возрастанию или убыванию."""
    reverse = descending
    return sorted(items, key=lambda item: item["created_at"], reverse=reverse)


def sort_items_by_multiple_fields(items, fields=None, descending=False):
    """
    Сортирует вещи по нескольким полям.

    fields: список ключей, например ["name", "created_at"].
    descending: если True, сортировка по убыванию, иначе по возрастанию.
    """
    reverse = descending
    if fields is None:
        fields = ["name", "created_at"]
    return sorted(
        items,
        key=lambda item: tuple(item[field] for field in fields),
        reverse=reverse,
    )


if __name__ == "__main__":
    items = [
        {
            "name": "Свитер",
            "color": "синий",
            "season": "осень",
            "material": "шерсть",
            "created_at": datetime.datetime(2024, 1, 15, 10, 30),
        },
        {
            "name": "Футболка",
            "color": "белый",
            "season": "лето",
            "material": "хлопок",
            "created_at": datetime.datetime(2024, 1, 10, 8, 0),
        },
        {
            "name": "Платье",
            "color": "красный",
            "season": "лето",
            "material": "шелк",
            "created_at": datetime.datetime(2024, 1, 20, 12, 45),
        },
    ]

    print("По названию (возрастание):")
    for item in sort_items_by_name(items):
        print(item["name"])

    print("\nПо названию (убывание):")
    for item in sort_items_by_name(items, descending=True):
        print(item["name"])

    print("\nПо дате создания (возрастание):")
    for item in sort_items_by_created_at(items):
        print(item["name"], item["created_at"])

    print("\nПо дате создания (убывание):")
    for item in sort_items_by_created_at(items, descending=True):
        print(item["name"], item["created_at"])

    print("\nПо нескольким полям (название, дата):")
    for item in sort_items_by_multiple_fields(items):
        print(item["name"], item["created_at"])
