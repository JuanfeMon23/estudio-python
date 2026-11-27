# D1 - contar_palabras (resuelto)

def contar_palabras(texto):

    resultado = {}

    for x in texto.split():
        x = x.lower().strip("!¡.,?¿")
        if x == "":
            continue
        if x in resultado:
            resultado[x] += 1
        else:
            resultado[x] = 1

    return resultado


assert contar_palabras("") == {}
assert contar_palabras("hola !") == {"hola": 1}
assert contar_palabras("hola") == {"hola": 1}
assert contar_palabras("Hola hola HOLA") == {"hola": 3}
assert contar_palabras("el perro, el gato. ¡el!") == {"el": 3, "perro": 1, "gato": 1}
assert contar_palabras("¿Qué? Qué qué") == {"qué": 3}
print("Todo pasó")
