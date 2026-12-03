# === Stage 8: Текстовый поиск ===
# Project: ClosetPlanner
def highlight_matches(text: str, pattern: str, *, case_insensitive: bool = True) -> str:
    if not pattern:
        return text
    flags = re.IGNORECASE if case_insensitive else 0
    parts: list[str] = []
    last = 0
    for match in re.finditer(re.escape(pattern), text, flags):
        parts.append(text[last:match.start()])
        parts.append(f"\033[1;33m{match.group()}\033[0m")
        last = match.end()
    parts.append(text[last:])
    return "".join(parts)


class GarmentSearcher:
    def __init__(self, garments: list) -> None:
        self._garments = garments

    def search(self, query: str) -> list:
        query = query.strip()
        if not query:
            return []
        flag = re.IGNORECASE
        result = []
        for garment in self._garments:
            if any(query in getattr(garment, field, "").lower() for field in ("name", "color", "season", "material")):
                result.append((garment, query))
        return result

    def formatted_results(self, query: str) -> str:
        lines = [f"Поиск: {highlight_matches(query, query)}"]
        for garment, query in self.search(query):
            name = highlight_matches(getattr(garment, "name", ""), query)
            color = highlight_matches(getattr(garment, "color", ""), query)
            season = highlight_matches(getattr(garment, "season", ""), query)
            material = highlight_matches(getattr(garment, "material", ""), query)
            lines.append(f"  {name} | цвет: {color} | сезон: {season} | материал: {material}")
        return "\n".join(lines)
