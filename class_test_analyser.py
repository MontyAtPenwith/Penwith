import statistics as s
from ut import cmd

class_x: list[int] = [45, 67, 89, 34, 72]
class_y: list[int] = [88, 91, 55, 40, 76, 62]

def analyse(class_a: list[int]) -> tuple:
    count: int     = 0
    highest: int   = max(class_a)
    lowest: int    = min(class_a)
    average: float = round(s.mean(class_a), 2)
    
    for score in class_a:
        if score >= 50:
            count += 1
    
    return (highest, lowest, average, count)

cmd.cls()
print(analyse(class_x))
print(analyse(class_y))
print("👌👌👌")
print("\n")