with open("prueba.txt", 'w') as prueba:
    prueba.write("Primera linia")
with open("prueba.txt", 'w') as prueba:
    prueba.write("Segona linia")
#El text "Primera linia" es borra i es sustitueix pero "Segona linia"

import os
os.remove("prueba.txt")
with open("prueba.txt", "x") as archivo:
    archivo.write("Tercera linia")

#Em llança el error de "FileExistsError: [Errno 17] File exists: 'prueba.txt'" perque ya existeix el arxiu prueba.txt
#Cuan borre el arxiu amb import os primer, es crea el arxiu de nou y escriu "Tercera linia"

with open("prueba.txt", "a") as archivo:
    archivo.write(" Quarta linia")
with open("prueba.txt", "a") as archivo:
    archivo.write(" Cinquena linia")
    archivo.write(" Sisena linia")
with open("prueba.txt", 'r') as archivo:
    arch = archivo.read()
    print(arch)
    archivo.close

#with open("error.txt", 'r') as archivo:
    #arch = archivo.read()

#Cuan descomente el codig de dalt que esta comentad me ix este error de que no troba el arxius: FileNotFoundError: [Errno 2] No such file or directory: 'error.txt'





