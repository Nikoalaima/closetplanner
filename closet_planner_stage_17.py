# === Stage 17: Подбор образа ===
# Project: ClosetPlanner
from collections import defaultdict
from datetime import date, timedelta


def group_by_week(clothes, start):
    buckets = defaultdict(list)
    for item in clothes:
        day_index = (start + timedelta(days=item['day_offset']))
        week_key = day_index.isocalendar()
        buckets[week_key].append(item)
    return buckets


def has_duplicates(items):
    seen = set()
    for item in items:
        key = tuple(sorted(item.get('key', {}).items()))
        if key in seen:
            return True
        seen.add(key)
    return False


def find_seasonal_outfits(clothes, outfits, season, current_date, week_start):
    available = [c for c in clothes if c.get('season') == season]
    outfits = outfits.copy()
    used_combinations = set()

    for outfit in outfits:
        outfit_clothes = outfit.get('clothes', [])
        if len(outfit_clothes) != len(set(id(c) for c in outfit_clothes)):
            continue

        day_items = defaultdict(list)
        for item in outfit_clothes:
            day_items[item['day_offset']].append(item)

        valid = True
        for offset, group in day_items.items():
            key = tuple(sorted((c.get('name'), c.get('color'), c.get('material')) for c in group))
            if key in used_combinations:
                valid = False
                break
            used_combinations.add(key)

        if valid:
            outfit['season'] = season
            outfit['valid_for_date'] = current_date
            outfit['week_start'] = week_start
            return outfit

    return None


def plan_week(clothes, outfits, season, current_date):
    week_start = current_date - timedelta(days=current_date.weekday())
    planned = find_seasonal_outfits(clothes, outfits, season, current_date, week_start)
    return planned
