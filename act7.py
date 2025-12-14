import csv

with open("/home/darkked/Descargas/dades_exercici.csv", "r") as dades:
    datos = list(csv.reader(dades))

print(datos)

datos = datos + [["Pepe", "25", "3r DAM"]]

with open("si.csv", "w", newline="") as dades:
    escritor = csv.writer(dades)
    escritor.writerows(datos)