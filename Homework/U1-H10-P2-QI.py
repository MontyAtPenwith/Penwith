

amount = int(input("How many items to log: "))

with open("lost.txt", "a") as file:
    for i in range(amount):
        item = input("What item is it?: ")
        room = input("What room was it found in?: ")
        file.write(f"{item},{room}\n")

with open("lost.txt", "r") as file:
    lines = [line.strip() for line in file if line.strip()]

print(f"Items in file: {len(lines)}")

search = input("What room do you want to search?: ")
found = False
for line in lines:
    item, room = line.split(",", 1)
    if room.lower() == search.lower():
        print(item)
        found = True

if not found:
    print(f"Nothing found in {search}")


with open("report.txt", "w") as file:
    file.write(f"Items: {len(lines)}")