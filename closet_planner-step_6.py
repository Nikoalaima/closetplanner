# === Stage 6: Связанная сущность ===
# Project: ClosetPlanner
from dataclasses import dataclass
from typing import Dict, List

@dataclass
class Image:
    name: str
    season: str
    color: str
    material: str
    item_ids: List[str] = None

    def __post_init__(self):
        if self.item_ids is None:
            self.item_ids = []

    def add_item(self, item_id: str) -> None:
        if item_id not in self.item_ids:
            self.item_ids.append(item_id)

    def remove_item(self, item_id: str) -> None:
        if item_id in self.item_ids:
            self.item_ids.remove(item_id)

    def __len__(self) -> int:
        return len(self.item_ids)

    def __iter__(self):
        return iter(self.item_ids)

class Closet:
    def __init__(self):
        self._images: Dict[str, Image] = {}

    def add_image(self, name: str, season: str, color: str, material: str, item_ids: List[str]) -> Image:
        image = Image(name=name, season=season, color=color, material=material, item_ids=list(item_ids))
        self._images[name] = image
        return image

    def get_image(self, name: str) -> Image:
        return self._images.get(name)

    def list_images(self) -> List[Image]:
        return list(self._images.values())

    def images_by_season(self, season: str) -> List[Image]:
        return [img for img in self._images.values() if img.season == season]

    def images_by_color(self, color: str) -> List[Image]:
        return [img for img in self._images.values() if img.color == color]

    def images_by_material(self, material: str) -> List[Image]:
        return [img for img in self._images.values() if img.material == material]
