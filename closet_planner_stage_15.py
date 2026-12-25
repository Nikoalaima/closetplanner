# === Stage 15: Скользящее среднее ===
# Project: ClosetPlanner
import statistics


def calculate_rolling_average(values, window):
    """Вычисляет скользящее среднее по числовому показателю с заданным окном."""
    if window <= 1:
        return list(values)
    result = []
    for i in range(len(values)):
        if i < window - 1:
            continue
        window_values = values[i - window + 1 : i + 1]
        result.append(sum(window_values) / len(window_values))
    return result


class Item:
    def __init__(self, name, color, season, material):
        self.name = name
        self.color = color
        self.season = season
        self.material = material
        self.quality_score = 0.0
        self.wear_count = 0


class Outfit:
    def __init__(self, items):
        self.items = items


def attach_rolling_quality_scores(items, window=3):
    """Присваивает каждой вещи скользящее среднее её показателя качества."""
    scores = [item.quality_score for item in items]
    average_scores = calculate_rolling_average(scores, window)
    for item, average in zip(items, average_scores):
        item.quality_score = average


def calculate_rolling_average_with_baseline(values, window, baseline):
    """Вычисляет скользящее среднее с базовым значением для начала ряда."""
    if window <= 1:
        return [baseline] + list(values)
    result = []
    for i in range(len(values)):
        if i < window - 1:
            result.append(baseline)
            continue
        window_values = values[i - window + 1 : i + 1]
        result.append(sum(window_values) / len(window_values))
    return result


if __name__ == "__main__":
    sample_items = [
        Item("Пальто", "чёрное", "осень", "шерсть"),
        Item("Платье", "красное", "лето", "хлопок"),
        Item("Свитер", "синий", "зима", "шерсть"),
        Item("Юбка", "зелёная", "весна", "шёлк"),
        Item("Рубашка", "белая", "весна", "хлопок"),
    ]
    sample_items[0].quality_score = 8.0
    sample_items[1].quality_score = 6.0
    sample_items[2].quality_score = 9.0
    sample_items[3].quality_score = 5.0
    sample_items[4].quality_score = 7.0

    attach_rolling_quality_scores(sample_items, window=3)
    for item in sample_items:
        print(f"{item.name}: {item.quality_score}")

    baseline_values = [8.0, 6.0, 9.0, 5.0, 7.0]
    baseline_window = calculate_rolling_average_with_baseline(baseline_values, 3, 5.0)
    print("С базой:", baseline_window)
