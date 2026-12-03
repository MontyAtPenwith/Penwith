

stock_file: str = r"jn\stock.txt"
stock: dict[str, list[float]] = {}



def load_stock(file: str) -> dict:
    try:
        with open(file, "r") as file:
            content: str = file.readlines()

    except FileNotFoundError:
        print("File doesn't exist")

    for line in content:
        line = line.strip().split(",")
        #     item     :      amount          price
        stock[line[0]] = [int(line[1]), float(line[2])]

    return stock


def sell(stock: dict, item: str, amount: int) -> float | None:
    if item not in stock:
        print(f"{item} not available")
        return None

    elif stock[item][0] <= 0:
        print(f"{item} is out of stock")
        return None

    elif stock[item][0] - amount < 0:
        print(f"Cannot sell {amount}x {item}")
        print(f"Max amount to sell is {stock[item][0]}")
        return None

    elif stock[item][0] - amount >= 0:
        price: float = amount*stock[item][1]
        price: float = f"{price:.2f}"

        print(f"Sold {amount} {item} for £{price}")
        stock[item][0] = stock[item][0] - amount
        
        return price

    else:
        print("Sale error")
        return None


def restock(stock: dict, item: str, amount: int):
    if item <= 0:
        print("Cannot restock that amount")

    else:
        stock[item][0] = stock[item][0] + amount


def low_stock(stock: dict, limit: int) -> list[str]:
    pass

def save_stock(stock: dict, file: str):
    pass


stock = load_stock(stock_file)

print(sell(stock, "crisps", 2))
print(stock)