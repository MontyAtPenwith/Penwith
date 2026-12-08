
PATH: str = r"sessions.txt"


def load_sessions(filename: str) -> dict[str, list[int]]:

    activities: dict[str, list[int]] = {}

    try:
        with open(filename, "r") as f:
            for line in f:
                line = line.strip().split(",")
                activities[line[0]] = [int(line[1]), int(line[2])]

        return activities

    except FileNotFoundError:
        print(f"File {PATH} not found")
        return {}


activities = load_sessions(PATH)

choice = input("Enter an activity: ")
amount = int(input("Enter the amount of people: "))

if choice not in activities:
    print("Unknown activity")

else:
    # places booked
    places: int = activities[choice][0]
    booked: int = activities[choice][1]

    if (places - booked) >= amount:
        print(f"Booked: {amount} places on {choice}")
        print(f"Places left: {places - booked - amount}")
        activities[choice][1] += amount

        with open("sessions.txt", "w") as f:
            for activity in activities:
                a: str = f"{activity},{activities[activity][0]},{activities[activity][1]}\n"
                f.write(a)

            line: int = list(activities).index(choice)+1
            print(f"sessions.txt line {line}: {choice},{activities[choice][0]},{activities[choice][1]}")

    else:
        print(f"Only {places - booked} places left")