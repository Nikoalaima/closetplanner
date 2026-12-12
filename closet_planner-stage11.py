# === Stage 11: Избранное ===
# Project: ClosetPlanner
import datetime


class Favorite:
    """Пометка избранного для вещи и список избранных."""

    def __init__(self, name):
        self._name = name
        self._is_favorite = False
        self._favs = []

    def is_favorite(self):
        return self._is_favorite

    def set_favorite(self):
        self._is_favorite = True

    def unset_favorite(self):
        self._is_favorite = False

    def add_favorite(self, item):
        if item not in self._favs:
            self._favs.append(item)

    def remove_favorite(self, item):
        if item in self._favs:
            self._favs.remove(item)

    def get_favorites(self):
        return list(self._favs)

    def __str__(self):
        return "Favorite(" + self._name + ")"

    def __repr__(self):
        return "Favorite(" + self._name + ")"


if __name__ == "__main__":
    fav = Favorite("Пальто")
    print("Избранное: " + str(fav.is_favorite()))
    fav.set_favorite()
    print("Избранное: " + str(fav.is_favorite()))
    fav.unset_favorite()
    print("Избранное: " + str(fav.is_favorite()))
    fav.add_favorite("Пальто")
    fav.add_favorite("Пальто")
    print("Список избранных: " + str(fav.get_favorites()))
    fav.remove_favorite("Пальто")
    print("Список избранных: " + str(fav.get_favorites()))
    print("Дата: " + str(datetime.datetime.now()))
