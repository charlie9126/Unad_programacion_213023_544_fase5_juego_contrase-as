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
        """Genera una contraseña aleatoria de la longitud especificada."""

        caracteres = self.MAYUSCULAS + self.MINUSCULAS + self.DIGITOS + self.ESPECIALES
        self.valor = ''.join(random.choice(caracteres) for _ in range(self.longitud))
        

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
    c = Contrasena(10, 0.05)
    c.generar()
    print("Contraseña:", repr(c.valor))