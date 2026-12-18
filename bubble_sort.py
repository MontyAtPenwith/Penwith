
TIMES: list[int] = [1712, 1588, 1903, 1645, 1588, 2010, 1499, 1776]

def bubble_sort(items: list[int], order: str) -> list[int]:

    match order:

        case "a" | "asc" | "ascending": 
            ascending: bool = True

        case "d" | "desc" | "descending":
            ascending: bool = False

        case _:
            print("please provide either 'asc' or 'desc' order")
            return 0, 0, 0


    comps:  int = 0
    swaps:  int = 0
    passes: int = 0

    for p in range(len(items) -1):

        passes += 1

        for s in range(len(items) -1 -p):

            swaps += 1

            if ascending:

                if items[s] > items[s +1]:

                    comps += 1
                    temp: int = 0
                    temp = items[s]
                    items[s] = items[s +1]
                    items[s +1] = temp

            else:

                if items[s] < items[s +1]:
                
                    comps += 1
                    temp: int = 0
                    temp = items[s]
                    items[s] = items[s +1]
                    items[s +1] = temp

    print("\nFinal list: ", end="")
    print(*items, sep=", ")

    return passes, comps, swaps


choice = input("Do you want it ascending or descending?: ")
passes, comps, swaps = bubble_sort(TIMES, choice)

print(f"Passes: {passes}, Comparisons: {comps}, Swaps: {swaps}")
