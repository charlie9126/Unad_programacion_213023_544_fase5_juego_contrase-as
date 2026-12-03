"""Carlos Andres Diaz Vargas
Curso Porgramacion 213023 – Fase 5
Grupo 544"""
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

class ContrasenaInvalidaError(CazaError):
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
        """Crea una contraseña aleatoria sin repetidos y con las 4 categorías."""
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

        # Paso 6: con probabilidad prob_fallo, dañar la contraseña a propósito
        if random.random() < self.prob_fallo:
        # copiar el primer carácter en la última posición → crea un repetido
            self.valor = self.valor[:-1] + self.valor[0]
        

    def validar(self):
        """Revisa las reglas con conjuntos; si alguna falla, lanza ContrasenaInvalidaError."""
        caracteres = set(self.valor)            # la contraseña como conjunto

        if not caracteres & set(self.MAYUSCULAS):
            raise ContrasenaInvalidaError("No tiene mayúsculas")
        if not caracteres & set(self.MINUSCULAS):
            raise ContrasenaInvalidaError("No tiene minúsculas")
        if not caracteres & set(self.DIGITOS):
            raise ContrasenaInvalidaError("No tiene dígitos")
        if not caracteres & set(self.ESPECIALES):
            raise ContrasenaInvalidaError("No tiene caracteres especiales")
        if len(caracteres) != len(self.valor):
            raise ContrasenaInvalidaError("Tiene caracteres repetidos")

        self.es_valida = True                   # si llegó aquí, pasó todas las reglas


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
    invalidas = 0
    for _ in range(20):
        c = Contrasena(10, 0.5)
        c.generar()
        try:
            c.validar()
            print(c.valor, "→ válida")
        except ContrasenaInvalidaError as e:
            invalidas += 1
            print(c.valor, "→ inválida:", e)
    print(f"Inválidas: {invalidas} de 20 (se esperaban unas 10)")