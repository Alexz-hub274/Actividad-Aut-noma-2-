# ============================================================
# JUEGO DEL AHORCADO - PRIMER AVANCE (60 %)
# Basado en: Diagrama de flujo 1 (inicio y configuración)
#            Diagrama de flujo 2 (desarrollo de la partida)
# ============================================================

import random  # Diagrama 1: "Importar módulo random"

# ------------------------------------------------------------
# DIBUJO ASCII (MEJORA VISUAL)
# ------------------------------------------------------------
def dibujar_ahorcado(errores):
    """Dibuja el ahorcado según la cantidad de errores cometidos (0 a 6).
        Cada parte del cuerpo aparece cuando los errores llegan a su número."""
    
    # Cada parte es un espacio vacío hasta que se cometa el error que la activa
    cabeza = "O" if errores >= 1 else " "         # 1er error: cabeza
    cuerpo = "|" if errores >= 2 else " "         # 2do error: cuerpo
    brazo_izq = "/" if errores >= 3 else " "      # 3er error: brazo izquierdo
    brazo_der = "\\" if errores >= 4 else " "      # 4to error: brazo derecho
    pierna_izq = "/" if errores >= 5 else " "     # 5to error: pierna izquierda
    pierna_der = "\\" if errores >= 6 else " "     # 6to error: pierna derecha

    # La horca siempre se muestra; el muñeco cambia según las variables de arriba
    print("  +---+")
    print("  |   |")
    print("  " + cabeza + "   |")
    print(" " + brazo_izq + cuerpo + brazo_der + "  |")
    print(" " + pierna_izq + " " + pierna_der + "  |")
    print("      |")
    print("=========")


INTENTOS_TOTALES = 6


def mostrar_estado(palabra_oculta, intentos):
    """Diagrama 2: 'Actualizar palabra oculta e intentos' (salida).
    Muestra el dibujo, la palabra y los intentos restantes."""
    errores = INTENTOS_TOTALES - intentos   # errores cometidos hasta ahora
    dibujar_ahorcado(errores)               # dibujo según errores
    print("\nPalabra:", " ".join(palabra_oculta))
    print("Intentos restantes:", intentos)
    print()


def jugar():
    # ---------- DIAGRAMA DE FLUJO 1: inicio y configuración ----------
    print("=================================")
    print("   BIENVENIDO AL JUEGO DEL AHORCADO")
    print("=================================")

    palabras = ["python", "variable", "ciclo"]           # lista de palabras
    palabra_secreta = random.choice(palabras)            # palabra al azar
    letra = ""                                           # variable de control
    intentos = INTENTOS_TOTALES                          # intentos = 6
    palabra_oculta = ["_"] * len(palabra_secreta)        # espacios vacíos

    mostrar_estado(palabra_oculta, intentos)             # presentación inicial

    # ---------- DIAGRAMA DE FLUJO 2: desarrollo de la partida ----------
    while True:  # ciclo de la partida: se repite hasta victoria o derrota
        letra = input("Ingresa una letra: ")             # solicitar letra

        # Decisión: ¿La letra pertenece a palabra_secreta?
        if letra in palabra_secreta:
            # SI: mostrar la letra en su posición (recorrer con for)
            for i in range(len(palabra_secreta)):
                if palabra_secreta[i] == letra:
                    palabra_oculta[i] = letra
            print("¡Bien! La letra está en la palabra.")
        else:
            # NO: descontar un intento
            intentos = intentos - 1
            print("Esa letra no está en la palabra.")

        mostrar_estado(palabra_oculta, intentos)         # actualizar pantalla

        # Decisión: ¿Palabra completa? (sin '_' restantes)
        if "_" not in palabra_oculta:
            print("¡Victoria! ¡Adivinó la palabra:", palabra_secreta + "!")
            break                                        # fin del ciclo

        # Decisión: ¿Quedan intentos? (si no, derrota)
        if intentos <= 0:
            print("Derrota. Se agotaron los intentos.")
            print("La palabra era:", palabra_secreta)
            break                                        # fin del ciclo
        # Si quedan intentos, el while vuelve a pedir otra letra

    print("\nFin de la partida.")


# Ejecuta el juego al correr el archivo
if __name__ == "__main__":
    jugar()