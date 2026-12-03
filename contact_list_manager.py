contacts: list[str] = ["Ada", "Grace", "Alan"]

contacts.append("Marie")
contacts.insert(1, "Tom")
contacts.remove("Alan")

if "Grace" in contacts:
    print("Grace in contacts")

contacts.sort()
print(*contacts, sep=", ")
