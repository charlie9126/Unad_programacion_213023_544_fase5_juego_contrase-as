"""
passpymela.py - Cazador de Contraseñas

Curso: Programación (213023) - Fase 5
Autor: Carlos Andrés Díaz Vargas - Grupo 544

Descripción: Implementación del juego de cazador de contraseñas
el Juego cuenta con diferentes tipos de cofres, y diferentes niveles con dificultad
suma puntos con cada nivel que sube y el cofre que abre.
"""
import random
import string
from abc import ABC, abstractmethod

# ============================================================
# 1. Excepciones
# ============================================================

class CazadorError(Exception):
    """Excepción Madre base para errores en el juego."""
    pass

class LongitudInvalidaError(CazadorError):
    """Excepción para errores de longitud de contraseña."""
    pass

class DatoNoNumericoError(CazadorError):
    """Excepción para errores de tipo de dato numérico."""
    pass

class ContrasenaInvalidaError(CazadorError):
    """Excepción para errores de contraseña inválida."""
    pass

class ApuestaInvalidaError(CazadorError):
    """Excepción para errores de apuesta inválida."""
    pass

# ============================================================
# 2. Contraseña
# ============================================================

class Contrasena:
    """Contraseña aleatoria que sabe generarse y validarse con las reglas de la guía."""
    ESPECIALES = "¿¡?=)(/¨*+-%&$#!."
    MAYUSCULAS = string.ascii_uppercase
    MINUSCULAS = string.ascii_lowercase
    DIGITOS = string.digits
    

    def __init__(self, longitud, prob_fallo):
        self.longitud = longitud
        self.prob_fallo = prob_fallo
        self.valor = ""
        self.es_valida = False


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
        
    # Validación y captura de errores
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
# 3. Cofre ← los premios, con herencia
# ============================================================
class Cofre(ABC):
    """Premio que, al abrirse, da o quita puntos según su tipo (clase abstracta)."""

    NOMBRE = ""        # cada hijo pone el suyo
    PUNTOS = 0         # cada hijo pone los suyos

    @abstractmethod
    def abrir(self, multiplicador=1):
        """Devuelve los puntos del cofre. Cada tipo lo responde a su manera."""
        pass

class CofreComun(Cofre):
    """Cofre común: +10 puntos, se multiplica según el nivel."""
    NOMBRE = "Común"
    PUNTOS = 10

    def abrir(self, multiplicador=1):
        """Devuelve los puntos multiplicados por el nivel."""
        return self.PUNTOS * multiplicador
 
class CofreRaro(Cofre):
    """Cofre raro: +25 puntos, se multiplica según el nivel."""
    NOMBRE = "Raro"
    PUNTOS = 25

    def abrir(self, multiplicador=1):
        """Devuelve los puntos multiplicados por el nivel."""
        return self.PUNTOS * multiplicador
    
class CofreLegendario(Cofre):
    """Cofre legendario: +50 puntos, se multiplica según el nivel."""
    NOMBRE = "Legendario"
    PUNTOS = 50

    def abrir(self, multiplicador=1):
        """Devuelve los puntos multiplicados por el nivel."""
        return self.PUNTOS * multiplicador
    
class CofreMaldito(Cofre):
    """El Cofre Maldito: Siempre devuelve -20 puntos, Sin importar el nivel."""
    NOMBRE = "Maldito"
    PUNTOS = -20

    def abrir(self, multiplicador=1):
        """Siempre devuelve -20, ignora el multiplicador."""
        return self.PUNTOS
    
# ============================================================
# 4. JuegoCazador ← el director que usa a todos
# ============================================================
class JuegoCazador:
    """Dirige la partida: pide datos, crea contraseñas, entrega cofres y lleva el puntaje."""

    VIDAS_INICIALES = 3
    BONO_POR_NIVEL = 50
    CASTIGO_POR_NIVEL = 20

    NIVELES = [
        {"nombre": "Novato", "fallo": 0.05, "extra": 0, "multiplicador": 1, "pesos": [70, 25, 5]},
        {"nombre": "Cuasi algo", "fallo": 0.12, "extra": 2, "multiplicador": 2, "pesos": [50, 35, 15]},
        {"nombre": "No la vas a saber", "fallo": 0.35, "extra": 4, "multiplicador": 3, "pesos": [30, 45, 25]},
        {"nombre": "Legendario", "fallo": 0.70, "extra": 7, "multiplicador": 4, "pesos": [15, 35, 50]}
    ]
        
    def __init__(self):
        self.puntaje = 0          # arranca sin puntos
        self.nivel = 0            # posición 0 de NIVELES = Novato
        self.vidas = self.VIDAS_INICIALES  # arranca con 3 vidas
        self.racha = 0            # no lleva válidas seguidas
        self.longitud_base = 8    # el mínimo, hasta que el jugador escoja
        self.apuesta = 0          # no ha apostado nada

    def pedir_longitud(self):
        """Pide la longitud base al jugador y la valida; repite hasta que sea correcta."""
        while True:
            texto = input("Longitud base de la contraseña (8 a 72, Enter = 8): ").strip()
            try:
                if texto == "":
                    longitud = 8
                else:
                    try:
                        longitud = int(texto)
                    except ValueError:
                        raise DatoNoNumericoError("Debes escribir un número entero") from None
                if longitud < 8 or longitud > 72:
                    raise LongitudInvalidaError("La longitud debe estar entre 8 y 72")
            except CazadorError as error:
                print(f"⚠ {error}. Intenta de nuevo.")
            else:
                self.longitud_base = longitud
                print(f"✔ Longitud base: {self.longitud_base}")
                break

    def mostrar_bienvenida(self):
        """Explica al jugador de qué trata el juego antes de empezar."""
        print("=" * 60)
        print("            🔐 CAZADOR DE CONTRASEÑAS 🔐")
        print("=" * 60)
        print("El programa genera contraseñas al azar y revisa si cumplen")
        print("las reglas de seguridad: mayúscula, minúscula, número,")
        print("carácter especial y ningún carácter repetido.")
        print()
        print("✔ Si la contraseña es válida, abres un cofre con premio.")
        print("✘ Si es inválida, te toca el Cofre Maldito y pierdes puntos.")
        print()
        print("Cofres: Común +10 | Raro +25 | Legendario +50 | Maldito -20")
        print()
        print("Niveles: Novato → Cuasi algo → No la vas a saber → Legendario")
        print("• Con 2 contraseñas válidas seguidas subes de nivel.")
        print("• En cada nivel la contraseña es más larga, el generador falla más")
        print("  y los premios se multiplican.")
        print("• Si logras 2 válidas seguidas en Legendario, ¡ganas el juego!")
        print()
        print("Tú eliges la longitud, apuestas cuántos niveles vas a pasar")
        print("y decides después de cada ronda si sigues jugando.")
        print("💔 Tienes 3 vidas: cada contraseña inválida te quita una. Si llegas a 0, pierdes.")
        print("Si cumples ganas +50 por nivel apostado; si no, -20 por cada nivel que te faltó.")
        print("=" * 60)


    def pedir_apuesta(self):
        """Pide cuántos niveles cree el jugador que va a pasar (0 a 4)."""
        while True:
            texto = input("¿Cuántos niveles crees que vas a pasar? (0 a 4, Enter = 0): ").strip()
            try:
                if texto == "":
                    apuesta = 0
                else:
                    try:
                        apuesta = int(texto)
                    except ValueError:
                        raise DatoNoNumericoError("Debes escribir un número entero") from None
                if apuesta < 0 or apuesta > 4:
                    raise ApuestaInvalidaError("La apuesta debe estar entre 0 y 4")
            except CazadorError as error:
                print(f"⚠ {error}. Intenta de nuevo.")
            else:
                self.apuesta = apuesta
                print(f"✔ Apuesta: {self.apuesta} nivel(es)")
                break

    def jugar_ronda(self):
        """Juega una ronda: genera y valida una contraseña y abre el cofre que corresponde."""
        nivel = self.NIVELES[self.nivel]                      # el diccionario del nivel actual
        longitud = self.longitud_base + nivel["extra"]          # la longitud base + extra del nivel
        contrasena = Contrasena(longitud, nivel["fallo"])     # composición: el juego crea la contraseña
        contrasena.generar()

        print(f"\n--- Nivel: {nivel['nombre']} | Longitud: {longitud} ---")
        print(f"Contraseña generada: {contrasena.valor}")

        try:
            contrasena.validar()
        except ContrasenaInvalidaError as error:
            print(f"✘ Inválida: {error}")
            cofre = CofreMaldito()
            puntos = cofre.abrir()
            self.racha = 0 
            self.vidas -= 1
        else:
            print("✔ Válida")
            cofre = random.choices([CofreComun(), CofreRaro(), CofreLegendario()],
                                   weights=nivel["pesos"])[0]
            puntos = cofre.abrir(nivel["multiplicador"])              # polimorfismo + sobrecarga simulada
            self.racha += 1

        self.puntaje += puntos
        print(f"🎁 Cofre {cofre.NOMBRE}: {puntos:+} puntos | Puntaje: {self.puntaje} "
              f"| Racha: {self.racha}/2 | Vidas: {'❤' * self.vidas}")

    def actualizar_nivel(self):
        """Sube de nivel con 2 válidas seguidas. Devuelve True si el jugador ganó."""
        if self.racha == 2:
            if self.nivel == len(self.NIVELES) - 1:      # ¿está en el último nivel?
                return True                               # ¡ganó!
            self.nivel += 1
            self.racha = 0
            print(f"⬆ ¡Subiste a {self.NIVELES[self.nivel]['nombre']}!")
        return False

    def preguntar_continuar(self):
        """Pregunta si el jugador quiere otra ronda. Devuelve True o False."""
        while True:
            respuesta = input("\n¿Sigues jugando? (s/n): ").strip().lower()
            if respuesta in ("s", "si", "sí"):
                return True
            if respuesta in ("n", "no"):
                return False
            print("⚠ Responde con 's' para seguir o 'n' para salir.")

    def jugar(self):
        """Dirige la partida completa hasta que el jugador gana, pierde o decide salir."""
        self.mostrar_bienvenida()
        self.pedir_longitud()
        self.pedir_apuesta()

        while True:
            self.jugar_ronda()
            if self.actualizar_nivel():
                motivo = "gano"
                break
            if self.vidas == 0:
                motivo = "perdio"
                break
            if not self.preguntar_continuar():                  # ¿sigue jugando?
                motivo = "salio"
                break

        self.mostrar_resumen(motivo)

    def mostrar_resumen(self, motivo):
        """Muestra cómo terminó la partida, el nivel alcanzado y el puntaje final."""
        print("\n" + "=" * 60)
        print("                  🏁 FIN DEL JUEGO 🏁")
        print("=" * 60)

        if motivo == "gano":
            print("🏆 ¡Ganaste! Lograste 2 válidas seguidas en Legendario.")
            premio = CofreLegendario().abrir(self.NIVELES[-1]["multiplicador"])
            self.puntaje += premio
            print(f"🎁 Cofre Legendario final: +{premio} puntos")
            niveles_superados = len(self.NIVELES)
        elif motivo == "perdio":
            print("💔 Perdiste: te quedaste sin vidas.")
            niveles_superados = self.nivel
        else:
            print("👋 Decidiste salir del juego.")
            niveles_superados = self.nivel

        print(f"Nivel alcanzado: {self.NIVELES[self.nivel]['nombre']}")
        print(f"Niveles superados: {niveles_superados} de {len(self.NIVELES)}")
        # Bono de la apuesta: +50 por nivel apostado si cumplió, -20 por cada nivel que faltó
        if niveles_superados >= self.apuesta:
            bono = self.apuesta * self.BONO_POR_NIVEL
            print(f"🎯 Apostaste {self.apuesta} y superaste {niveles_superados}: ¡cumpliste! Bono +{bono}")
        else:
            faltaron = self.apuesta - niveles_superados
            bono = -faltaron * self.CASTIGO_POR_NIVEL
            print(f"🎯 Apostaste {self.apuesta} y superaste {niveles_superados}: te faltaron {faltaron}. Castigo {bono}")
        self.puntaje += bono
        print(f"Puntaje final: {self.puntaje}")
        print("=" * 60)

# ============================================================
# 5. Inicio Del Programa ← lo que arranca todo
# ============================================================
if __name__ == "__main__":
    JuegoCazador().jugar()