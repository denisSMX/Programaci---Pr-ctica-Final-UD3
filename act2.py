with open("archivo1.txt", 'w') as archivo:
    archivo.write("hola")

with open("archivo2.txt", 'w') as archivo:
    archivo.write(" que")

with open("archivo3.txt", 'w') as archivo:
    archivo.write(" tal")


try:
     with open("archivo1.txt", "r") as texto:
          texto1 = texto.read()
     
     with open("archivo2.txt", "r") as texto:
          texto2 = texto.read()
     
     with open("archivo3.txt", "r") as texto:
          texto3 = texto.read()

     with open("todo_junto.txt", "w") as texto:
          texto.write(texto1 + texto2 + texto3)
     
     print(texto1 + texto2 + texto3)

except FileNotFoundError:
    print("Algun archivo no existe")

