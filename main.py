from tictactoe import TicTacToe


def mostrar_bienvenida():
    print("=" * 32)
    print("         TIC TAC TOE")
    print("=" * 32)
    print("Ingrese su jugada como: fila columna")
    print("Las posiciones van de 0 a 2.")
    print("Ejemplo:  1 2  (fila 1, columna 2)")
    print("Escriba 'salir' para terminar.")
    print("=" * 32)


def mostrar_tablero_referencia():
    """Muestra al usuario las coordenadas de cada celda."""
    print("\nReferencia de coordenadas (fila, columna):")
    print(" 0,0 | 0,1 | 0,2 ")
    print("-----+-----+-----")
    print(" 1,0 | 1,1 | 1,2 ")
    print("-----+-----+-----")
    print(" 2,0 | 2,1 | 2,2 ")


def leer_jugada(juego):
    """
    Lee y valida la jugada del usuario.

    Devuelve una tupla (fila, columna) válida, o None si el usuario
    decide salir. Repite la solicitud mientras la entrada sea inválida,
    garantizando que el flujo del juego no se interrumpa por un error.
    """
    while True:
        try:
            entrada = input(f"\nTurno de {juego.obtener_turno()} -> ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            # El usuario cerró la entrada (Ctrl+D) o interrumpió (Ctrl+C)
            print("\nEntrada finalizada.")
            return None

        # Permitir salir en cualquier momento
        if entrada in ("salir", "exit", "q"):
            return None

        partes = entrada.split()

        # Validación de formato: deben ser exactamente dos valores
        if len(partes) != 2:
            print("  [!] Formato incorrecto. Escriba: fila columna (ej: 1 2)")
            continue

        # Validación de tipo: ambos deben ser números enteros
        try:
            fila = int(partes[0])
            columna = int(partes[1])
        except ValueError:
            print("  [!] Debe ingresar números enteros. Ej: 0 2")
            continue

        # Validación de rango
        if not (0 <= fila <= 2 and 0 <= columna <= 2):
            print("  [!] Las posiciones deben estar entre 0 y 2.")
            continue

        # Validación de celda ocupada
        if juego.celda_ocupada(fila, columna):
            print("  [!] Esa celda ya está ocupada. Elija otra.")
            continue

        return (fila, columna)


def jugar_partida():
    """
    Ejecuta una partida completa de principio a fin.
    Devuelve True si la partida terminó normalmente,
    False si el usuario decidió salir a mitad de la partida.
    """
    juego = TicTacToe()
    mostrar_tablero_referencia()

    while not juego.juego_terminado():
        print("\n" + str(juego))

        jugada = leer_jugada(juego)
        if jugada is None:
            print("\nPartida cancelada por el usuario.")
            return False

        fila, columna = jugada
        # intentar_colocar_ficha nunca lanza excepción: flujo seguro
        juego.intentar_colocar_ficha(fila, columna)

    # Mostrar tablero final y resultado
    print("\n" + str(juego))
    print("\n" + "=" * 32)
    if juego.obtener_estado() == TicTacToe.ESTADO_VICTORIA:
        print(f"  ¡El jugador {juego.obtener_ganador()} ha ganado!")
    else:
        print("  ¡Empate! El tablero se llenó.")
    print("=" * 32)
    return True


def preguntar_revancha() -> bool:
    """Pregunta si se desea jugar otra partida. Entrada robusta."""
    while True:
        try:
            respuesta = input("\n¿Jugar de nuevo? (s/n): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            return False
        if respuesta in ("s", "si", "sí", "y", "yes"):
            return True
        if respuesta in ("n", "no"):
            return False
        print("  [!] Responda 's' para sí o 'n' para no.")


def main():
    mostrar_bienvenida()
    while True:
        jugar_partida()
        if not preguntar_revancha():
            print("\n¡Gracias por jugar! Hasta la próxima.")
            break


if __name__ == "__main__":
    main()
