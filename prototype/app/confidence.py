SOURCE_WEIGHTS = {
    "NPI": 1.0,
    "CMS": 0.95,
    "STATE_BOARD": 0.95,
    "PRACTICE_WEBSITE": 0.90
}

def calculate_confidence(sources):

    if len(sources) == 0:
        return 0

    total = 0

    for source in sources:
        total += SOURCE_WEIGHTS.get(source, 0.5)

    return round(total / len(sources), 2)