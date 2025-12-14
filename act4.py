import os
import shutil

with open("archivo.txt", "w") as archivo:
    archivo.write("hola")

os.mkdir("carpeta777")
shutil.move("archivo.txt", "carpeta777")
print(os.listdir("carpeta777"))
