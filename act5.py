import os
import shutil

os.mkdir("carpeta1")

with open("carpeta1/cosa.txt", "w") as carpeta:
    carpeta.write("texto")

shutil.copytree("carpeta1", "carpeta2")

try:
    shutil.copytree("carpeta1", "carpeta2")
except:
    print("error")