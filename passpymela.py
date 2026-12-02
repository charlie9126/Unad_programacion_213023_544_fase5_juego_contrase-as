###python
"""
Juego: ____
Curso: Programación ____ – Fase ____
Autor: ____ – Grupo ____
Descripción: ____ (una frase sobre qué hace el programa)
"""
import tkinter as tk
from tkinter import messagebox, ttk
import random
import string
# ============================================================
# 1. Excepciones
# ============================================================

class CazaError(Exception):
    """Excepción Madre base para errores en el juego."""
    pass

class LongitudInvalidaError(CazaError):
    """Excepción para errores de longitud de contraseña."""
    pass

class DatoNumericoError(CazaError):
    """Excepción para errores de tipo de dato numérico."""
    pass

class ContraseñaInvalidaError(CazaError):
    """Excepción para errores de contraseña inválida."""
    pass

class ApuestaInvalidaError(CazaError):
    """Excepción para errores de apuesta inválida."""
    pass

# ============================================================
# 2. Contraseña
# ============================================================

class Contrasena:

    ESPECIALES = "¿¡?=)(/¨*+-%&$#!."
    MAYUSCULAS = string.ascii_uppercase
    MINUSCULAS = string.ascii_lowercase
    DIGITOS = string.digits

    def __init__(self, longitud, prob_fallo):
        self.longitud = longitud
        self.prob_fallo = prob_fallo
        self.valor = ""

    def generar(self):
    ###Crea una contraseña aleatoria sin repetidos y con las 4 categorías.
    # Paso 1: uno de cada categoría
        escogidos = [random.choice(self.MAYUSCULAS), random.choice(self.MINUSCULAS),
                    random.choice(self.DIGITOS), random.choice(self.ESPECIALES)]

    # Paso 2: bolsa = todos los caracteres menos los escogidos (diferencia de conjuntos)
        todos = self.MAYUSCULAS + self.MINUSCULAS + self.DIGITOS + self.ESPECIALES
        bolsa = set(todos) - set(escogidos)

    # Paso 3: completar sin repetir
        resto = random.sample(sorted(bolsa), self.longitud - 4)

    # Paso 4: revolver
        caracteres = escogidos + resto
        random.shuffle(caracteres)

    # Paso 5: guardar como texto
        self.valor = "".join(caracteres)
        

    def validar(self, contrasena):
        """Valida la contraseña según la longitud y probabilidad de fallo."""
        pass

# ============================================================
# 3. ____ ← los premios, con herencia
# ============================================================

# ============================================================
# 4. ____ ← el director que usa a todos
# ============================================================

# ============================================================
# 5. ____ ← lo que arranca todo
# ============================================================
if __name__ == "__main__":
    for _ in range(5):
        c = Contrasena(10, 0.05)
        c.generar()
        print(c.valor, "| sin repetidos:", len(c.valor) == len(set(c.valor)))