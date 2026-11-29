import string

print(string.ascii_uppercase)
print(string.ascii_lowercase)
print(string.digits)
print(len(string.ascii_uppercase), len(string.ascii_lowercase), len(string.digits))

import random

letras = "ABCDE"

print("choice x5:", [random.choice(letras) for _ in range(5)])
print("sample 5 :", random.sample(letras, 5))

import random

lista = ["A", "b", "7", "#"]
random.shuffle(lista)
print(lista)

# --- Receta de generar(), en práctica ---
MAY = string.ascii_uppercase
MIN = string.ascii_lowercase
DIG = string.digits
ESP = "¿¡?=)(/¨*+-%&$#!."
longitud = 10

# Paso 1: uno de cada categoría
escogidos = [random.choice(MAY), random.choice(MIN),
             random.choice(DIG), random.choice(ESP)]

# Paso 2: bolsa = todos - escogidos (diferencia de conjuntos)
bolsa = set(MAY + MIN + DIG + ESP) - set(escogidos)

# Paso 3: completar sin repetir
resto = random.sample(sorted(bolsa), longitud - 4)

# Paso 4: revolver
todos = escogidos + resto
random.shuffle(todos)

# Paso 5: convertir en texto
contrasena = "".join(todos)

print("Contraseña:", contrasena)
print("¿Sin repetidos?", len(contrasena) == len(set(contrasena)))