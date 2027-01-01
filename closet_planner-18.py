# === Stage 18: Текстовая гистограмма ===
# Project: ClosetPlanner
def season_histogram(items, width=40):
    seasons = ['Весна', 'Лето', 'Осень', 'Зима']
    counts = {s: 0 for s in seasons}
    for item in items:
        season = item.get('season')
        if season in counts:
            counts[season] += 1
        else:
            counts[season] = counts.get(season, 0) + 1
    max_count = max(counts.values()) if counts else 1
    total = sum(counts.values())
    for season in seasons:
        count = counts[season]
        bar_len = int(round(width * count / max_count)) if max_count else 0
        bar = '#' * bar_len
        print(f'{season:<8} {count:>3}  {bar}')
    if total:
        print(f'{total} вещей')
    return counts
