
from ut import cmd

DAYS: list[str] = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
running: bool   = True

while True:
    try:
        cmd.cls()
        size = int(input("Enter size of party: "))
        if size < 2 or size > 6:
            print("Team size must be between 2 and 6")
            cmd.sleep(4)
        else:
            break
    except KeyboardInterrupt:
        cmd.exit()
    except:
        print("Must be an integer")
        cmd.sleep(4)

try:
    today = input("What day is it today?: ")
    today = today.lower()

    while (not isinstance(today, str)) or not (today in DAYS):
        print("Enter in todays date, i.e: ")
        print(*DAYS, sep=", ")
        cmd.sleep(4)
        cmd.cls()
        print(f"Enter size of party: {size}")
        today = input("What day is it today?: ")

except KeyboardInterrupt:
    cmd.exit()

if today == "sat" or today == "sun":
    cost: int = 18
else:
    cost: int = 15


if size >= 5:
    total = size * cost
    total -= 10

else:
    total = size * cost

print(f"\nPrice: £{total:.2f}")