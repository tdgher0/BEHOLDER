INDIA = {
    "Q1071500": "Chhatrapati Shivaji Maharaj Vastu Sangrahalaya, Mumbai",
    "Q1338832": "National Gallery of Modern Art, India",
    "Q1356138": "National Museum, New Delhi",
    "Q1364900": "Indian Museum, Kolkata",
    "Q1864572": "Salar Jung Museum, Hyderabad",
}
AFRICA = {
    "Q1419469": "Iziko South African National Gallery, Cape Town",
    "Q6217142": "Johannesburg Art Gallery",
    "Q4115728": "Mohamed Mahmoud Khalil Museum, Giza",
    "Q2912600": "National Museum of Fine Arts of Algiers",
}
ASIA = {
    "Q494407": "National Museum of Korea, Seoul",
    "Q1362629": "National Museum of Western Art, Tokyo",
    "Q2047427": "Palace Museum, Beijing",
    "Q1051293": "Shanghai Museum",
    "Q653433": "Tokyo National Museum",
    "Q6970475": "National Gallery Singapore",
    "Q1359908": "National Museum of Modern Art, Tokyo",
    "Q1074318": "National Museum of China, Beijing",
    "Q1667156": "National Museum of the Philippines",
}
SOUTH_AMERICA = {
    "Q1848918": "Museo Nacional de Bellas Artes, Buenos Aires",
    "Q2095209": "Pinacoteca de São Paulo",
    "Q82941": "Museu de Arte de São Paulo",
    "Q775376": "Chilean National Museum of Fine Arts, Santiago",
    "Q1954370": "Museu Nacional de Belas Artes, Rio de Janeiro",
    "Q6033913": "Lima Art Museum",
    "Q671264": "National Museum of Colombia, Bogotá",
    "Q1786577": "National Museum of Visual Arts, Montevideo",
}

PRIORITY = INDIA | AFRICA | ASIA | SOUTH_AMERICA


def rotation(museums, day):
    from itertools import zip_longest
    groups = []
    for region in (INDIA, AFRICA, ASIA, SOUTH_AMERICA):
        keys = list(region.keys())
        start = day % len(keys)
        groups.append(keys[start:] + keys[:start])
    first = [k for group in zip_longest(*groups) for k in group if k in museums]
    from .india import WORLD
    return first + sorted((k for k in museums if k not in PRIORITY), key=lambda k: k != WORLD)
