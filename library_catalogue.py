from ut import *


BOOKS: list[int] = [1004, 1017, 1023, 1041, 1058, 1062, 1079, 1085, 1093, 1110]


def sorted_items(items: list[int], target: int) -> int:

    for i in range(len(items)):
        if items[i] == target:
            return i

        elif items[i] > target:
            return -1

    return -1


def insert_sorted(items: list[int], new: int) -> int:

    for i in range(len(items)):
        if items[i] > new:
            items.insert(i, new)
            return i
    else:
        items.insert(-1, new)
        return len(items) -1


while True:
    try:
        book = int(input("Enter in target book ID: "))
        break

    except KeyboardInterrupt:
        cmd.exit()

    except TypeError:
        print("Book ID must be an integer")
        cmd.sleep(3)
        cls()


#book = int(input("Enter in target book ID: "))
#print(f"Inserted book {book} at index {insert_sorted(BOOKS, book)}")


place: int = sorted_items(BOOKS, book)

if place == -1:
    print("Not found")
else:
    print(f"Book at {place}")


