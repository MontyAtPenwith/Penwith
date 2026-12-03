from ut import cmd
import statistics as s

cmd.cls()
scores:  str = r"jn\scores.txt"
target:  str = r"jn\summary.txt"
student: str = "Jago,99"


with open(scores, "a") as f:
    f.write("\n" + student)


with open(scores, "r") as f:
    lines: list[str] = f.readlines()
    scores_list: list = []
    for line in lines:

        line = line.strip()

        if not line:
            continue

        name, amount = line.split(",") 
        scores_list.append(int(amount))


with open(target, "w") as f:

    high: int   = max(scores_list)
    low:  int   = min(scores_list)
    avg:  float = round(s.mean(scores_list) ,1)

    f.write(f"Highest: {high:<7}\n")
    f.write(f"Lowest: {low:<7}\n")
    f.write(f"Average: {avg:<7}\n")
