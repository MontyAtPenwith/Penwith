
reservations: list[str] = []
running: bool = True


while running:

    print("\nEnter a command")
    print("(add, cancel, return, done)")
    choice: str = input("- ")
    choice = choice.lower()

    match choice:
        case "add" | "a":
            name: str = input("Enter name: ")
            name = name.capitalize()

            if name in reservations:
                print("Already reserved")
            else:
                reservations.append(name)
                print(f"Added: {name}")


        case "cancel" | "c":
            name: str = input("Enter name: ")
            name = name.capitalize()

            if name in reservations:
                reservations.remove(name)
                print(f"Cancelled: {name}")
            else:
                print("Not found")


        case "return" | "r":
            if len(reservations) <= 0:
                print("No reservations")
            else:
                name = reservations.pop(0)
                print(f"Collect: {name}")


        case "done" | "d":
            print(f"Left: {len(reservations)}")
            running = False


        case _:
            input("Enter a valid command")