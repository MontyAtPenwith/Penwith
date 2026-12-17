
trains: list[list] = [["10:05", "Exeter", 0], ["10:20", "Truro", 5], ["10:42", "Exeter", 12],
                      ["11:00", "London", 0], ["11:15", "Truro", 0]]


def find_trains(trains: list[list], destination: str) -> list[list]:

    found: list[list] = []
  
    for i in range(len(trains)):
        if trains[i][1] == destination:
            found.append(trains[i])

    return found


destination: str = input("Enter a destination: ")
destination = destination.strip().title()

matches: list[list] = find_trains(trains, destination)

if len(matches) == 0:
    print(f"No trains to {destination}")

else:
    print(f"Trains to {destination}: {len(matches)}")

    for train in matches:
        if train[2] == 0:
            print(f"{train[0]} on time")
        else:
            print(f"{train[0]} {train[2]} min late")
