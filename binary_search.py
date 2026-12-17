
STOCK: list[str] = ["apple", "banana", "cherry", "damson", "elder", "fig", "grape", "kiwi", "lemon", "lime", "mango", "melon", "olive", "peach", "pear", "plum"]


def binary_search(items: list[str], target: str) -> tuple:

    low: int  = 0
    high: int = len(items) + 1
    comp: int = 1

    while (low <= high):
        mid: int  = (low + high) // 2

        if items[mid] == target:
            return mid, comp

        elif items[mid] < target:
            low  = mid + 1
            comp = comp + 1

        else:
            high = mid - 1
            comp = comp + 1

    return -1, comp


def check_list(items: list[str], shopping: str) -> None:

    shopping: list[str] = shopping.split(",")

    for item in range(len(shopping)):
        item: str = shopping[item]
        item: str = item.strip()
        item: str = item.lower()

        ret: tuple[int] = binary_search(items, item)
        pos, comp       = ret

        if pos == -1:
            print(f"{item} not stocked")
        else:
            print(f"{item} in stock")



target: str = input("Enter fruit: ")
target      = target.lower()
ret: tuple  = binary_search(STOCK, target)
pos, comp   = ret


if pos == -1:
    print(f"{target} not in stock")
    print(f"Comparisons: {comp}")

else:
    print(f"{target} found at position {pos}")
    print(f"Comparisons: {comp}")


shopping: int = input("\nEnter your shopping list: ")
check_list(STOCK, shopping)
