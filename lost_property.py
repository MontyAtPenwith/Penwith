LOST: list[str] = ["scarf", "water bottle", "phone charger", "glove", "scarf", "calculator", "hoodie", "glove", "scarf", "lunchbox"]


def linear_search(items: list[str], target: str) -> tuple:
    checks: int = 1
    
    for i in range(len(items)):
        if items[i] == target:
            return i, checks
        else:
            checks += 1
    return -1, checks-1

def find_all(items: list[str], target: str):
    found: list[int] = []

    for i in range(len(items)):
        if items[i] == target:
            found.append(i)

    return found



print(linear_search(LOST, "scarf"))
print(linear_search(LOST, "hoodie"))
print(linear_search(LOST, "umbrella"))
print(find_all(LOST, "scarf"))
print(find_all(LOST, "kite"))