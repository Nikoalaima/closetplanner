# === Stage 9: Поиск по нескольким словам ===
# Project: ClosetPlanner
def normalize(text):
    return text.strip().lower().replace('-', ' ')


def extract_terms(query):
    tokens = query.replace('-', ' - ').split()
    terms = []
    for token in tokens:
        if token == '':
            continue
        if token.startswith(' - '):
            continue
        terms.append(normalize(token))
    return terms


def find_items(items, query):
    if query.strip() == '':
        return items
    terms = extract_terms(query)
    if not terms:
        return items
    result = []
    for item in items:
        match = True
        for term in terms:
            if term == 'all' or term == 'any':
                continue
            if term.startswith('-'):
                if term[1:].strip() in item.name.lower():
                    match = False
                    break
            else:
                if term not in item.name.lower():
                    match = False
                    break
        if match:
            result.append(item)
    return result


class Item:
    def __init__(self, name, color, season, material):
        self.name = name
        self.color = color
        self.season = season
        self.material = material


if __name__ == '__main__':
    data = [
        Item('Кашемировый свитер', 'серый', 'зима', 'кашемир'),
        Item('Летнее платье', 'синее', 'лето', 'хлопок'),
        Item('Джинсы', 'голубой', 'весна', 'джинса'),
        Item('Шерстяной пиджак', 'чёрный', 'осень', 'шерсть'),
    ]
    print(find_items(data, 'свитер'))
    print(find_items(data, 'лето -платье'))
    print(find_items(data, 'синее'))
    print(find_items(data, 'шерсть -джинса'))
