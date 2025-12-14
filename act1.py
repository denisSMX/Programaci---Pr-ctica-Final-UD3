nombre = input("Cual es tu nombre:")
edad = input("Cual es tu edad:")

with open('dades_usuari.txt', 'w') as dades_usuari:
    dades_usuari.write(nombre)
    dades_usuari.write(edad)

with open('dades_usuari.txt', 'r') as dades_usuari:
    contingut = dades_usuari.read()
    print(contingut)

ciudad = input("En que ciudad vives:")

with open('dades_usuari.txt', 'a') as dades_usuari:
    dades_usuari.write(ciudad)

with open('dades_usuari.txt', 'r') as dades_usuari:
    contingut = dades_usuari.read()
    print(contingut)

try:
    with open('dades_usuari.txt', 'r') as dades_usuari:
        contingut = dades_usuari.read()
except FileNotFoundError:
    print("El fitxer no existeix.")
except PermissionError:
    print("No tens permisos per llegir el fitxer.")
else:
    print("Fitxer llegit correctament.")
finally:
    print("Operació de fitxer acabada.")


