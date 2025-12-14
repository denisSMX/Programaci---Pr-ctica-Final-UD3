import json

estudiant = {
    "nom": "Joan",
    "edat": 20,
    "nota": 8.5,
    "assignatures": ["Matemàtiques", "Física"]
}

with open('/home/darkked/Descargas/dades_exercici.json', 'r') as fitxer:
    dades = json.load(fitxer)
