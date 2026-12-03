from ut import cmd

words: list[str]   = ["python", "list", "function", "loop", "if"]
shortest: int      = 999
shortest_name: str = ""
longest: int       = 0
longest_name: str  = ""
four_count: int    = 0


for word in words:
    if len(word) > longest:
        longest = len(word)
        longest_name = word
    if len(word) < shortest:
        shortest = len(word)
        shortest_name = word

    if len(word) > 4:
        four_count += 1


cmd.cls()
print(f"Shortest is {shortest_name} with {shortest}")
print(f"Longest is {longest_name} with {longest}")
print(F"4 letter words: {four_count}")
print(*words, sep=", ")
words.sort()
print(*words, sep=", ")
print("6 cherry bakewells mr. kipling")
print("\n")