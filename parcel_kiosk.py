

BANDS: list[tuple[float]] = [(1, 3.5), (5, 6), (10, 9.5)]
ZONES: dict[str, int]     = {"uk": 1, "eu": 2, "world": 3} 
MEMBER_DISC = 0.1


def band_weight(weight: float) -> float | None:

    for i in range(len(BANDS)):
        limit, price = BANDS[i]

        if weight <= limit:
            return price

    return None


def parcel_price(weight: float, zone: str, member: bool) -> float | None:

    price = band_weight(weight)
    if zone in ZONES:
        multiplier = ZONES[zone]
    else:
        print(zone, "not an option, options are: ")
        print(*ZONES, sep=", ")
        return None

    total = price * multiplier

    if member:
        total
    else:
        print(f"Become a member to get 10% off each orther")
