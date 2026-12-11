path: str = r"C:\Users\mc494338\OneDrive - Truro and Penwith College\Desktop\Jonas"
mypath: str = r"C:\Users\mc494338\OneDrive - Truro and Penwith College\Desktop\J"
zipped: list[str] = []

import zipfile
import os


def get_name(path: str) -> str:

    path = path.split("\\")
    filename = path[-1]
    name = filename[:-4]
    return name


for dirpath, dirnames, filenames in os.walk(path):
    for filename in filenames:
        path = os.path.join(dirpath, filename)
        zipped.append((path, get_name(path)))


for i in range(len(zipped)):
    #print(zipped[i])

    filepath, name = zipped[i]


    final_path = mypath + "\\" + name
    os.mkdir(final_path)
    print(filepath)
    print(final_path)
    print()

    with zipfile.ZipFile(filepath, 'r') as zip:
        zip.extractall(final_path)