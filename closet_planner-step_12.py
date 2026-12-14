# === Stage 12: История изменений ===
# Project: ClosetPlanner
class Change:
    def __init__(self, field, old_value, new_value, timestamp):
        self.field = field
        self.old_value = old_value
        self.new_value = new_value
        self.timestamp = timestamp

    def __str__(self):
        return f"{self.timestamp}: {self.field} {self.old_value} -> {self.new_value}"


class ChangeHistory:
    def __init__(self):
        self.changes = []

    def add(self, field, old_value, new_value, timestamp=None):
        if timestamp is None:
            import datetime
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.changes.append(Change(field, old_value, new_value, timestamp))

    def get_changes(self):
        return list(self.changes)

    def clear(self):
        self.changes = []

    def __len__(self):
        return len(self.changes)

    def __str__(self):
        if not self.changes:
            return "История изменений пуста"
        return "\n".join(str(change) for change in self.changes)


class ClothingItem:
    def __init__(self, name, color, season, material):
        self.name = name
        self.color = color
        self.season = season
        self.material = material
        self.history = ChangeHistory()

    def update(self, field, new_value):
        old_value = getattr(self, field)
        self.history.add(field, old_value, new_value)
        setattr(self, field, new_value)

    def __str__(self):
        info = f"Название: {self.name}, Цвет: {self.color}, Сезон: {self.season}, Материал: {self.material}"
        if self.history.changes:
            info += f"\nИстория:\n{self.history}"
        return info


class Closet:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def get_item(self, name):
        for item in self.items:
            if item.name == name:
                return item
        return None

    def __str__(self):
        result = "Вещи в гардеробе:\n"
        for item in self.items:
            result += f"- {item.name} ({item.color})\n"
        return result
