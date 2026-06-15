"""
tictactoe.py
Lógica principal del juego Tic Tac Toe (Tres en raya).
Clase TicTacToe que cubre los requerimientos funcionales RF01 - RF07.

Desarrollado bajo TDD (Test Driven Development).
"""


class TicTacToe:
    # Constantes de clase
    VACIO = " "
    JUGADOR_X = "X"
    JUGADOR_O = "O"

    ESTADO_EN_CURSO = "en_curso"
    ESTADO_VICTORIA = "victoria"
    ESTADO_EMPATE = "empate"

    # Las 8 combinaciones ganadoras del tablero 3x3:
    # 3 filas, 3 columnas, 2 diagonales.
    COMBINACIONES_GANADORAS = [
        # Filas
        [(0, 0), (0, 1), (0, 2)],
        [(1, 0), (1, 1), (1, 2)],
        [(2, 0), (2, 1), (2, 2)],
        # Columnas
        [(0, 0), (1, 0), (2, 0)],
        [(0, 1), (1, 1), (2, 1)],
        [(0, 2), (1, 2), (2, 2)],
        # Diagonales
        [(0, 0), (1, 1), (2, 2)],
        [(0, 2), (1, 1), (2, 0)],
    ]

    def __init__(self):
        """RF01: Inicializa el juego con tablero vacío y jugador X comenzando."""
        self.tablero = [[self.VACIO for _ in range(3)] for _ in range(3)]
        self.turno_actual = self.JUGADOR_X
        self.estado = self.ESTADO_EN_CURSO
        self.ganador = None
        self.jugadas = 0

    # ------------------------------------------------------------------ #
    # RF02 / RF03 / RF04 / RF05 / RF06 — Colocar ficha y avanzar el juego
    # ------------------------------------------------------------------ #
    def colocar_ficha(self, fila: int, columna: int) -> bool:
        """
        Intenta colocar la ficha del jugador actual en la posición indicada.

        Args:
            fila (int): Índice de fila (0-2).
            columna (int): Índice de columna (0-2).

        Returns:
            bool: True si la jugada fue válida y se realizó, False en caso contrario.

        Raises:
            ValueError: Si las coordenadas están fuera del rango permitido.
        """
        # Control de errores: coordenadas fuera de rango
        if not (0 <= fila <= 2 and 0 <= columna <= 2):
            raise ValueError(
                f"Coordenadas inválidas ({fila}, {columna}). "
                "Deben estar entre 0 y 2."
            )

        # RF07: Juego ya finalizado, no se permite jugar
        if self.estado != self.ESTADO_EN_CURSO:
            return False

        # RF03: Celda ocupada
        if self.tablero[fila][columna] != self.VACIO:
            return False

        # Realizar la jugada
        self.tablero[fila][columna] = self.turno_actual
        self.jugadas += 1

        # RF05: Verificar victoria
        if self._verificar_victoria(self.turno_actual):
            self.estado = self.ESTADO_VICTORIA
            self.ganador = self.turno_actual
            return True

        # RF06: Verificar empate
        if self._verificar_empate():
            self.estado = self.ESTADO_EMPATE
            return True

        # RF04: Alternar turno
        self._alternar_turno()
        return True

    def intentar_colocar_ficha(self, fila: int, columna: int) -> bool:
        """
        Versión segura de colocar_ficha para la interfaz de usuario.
        Nunca propaga excepciones: una jugada inválida simplemente
        retorna False, de modo que el flujo del juego no se rompe.
        """
        try:
            return self.colocar_ficha(fila, columna)
        except (ValueError, IndexError):
            # Coordenadas inválidas o fuera de rango -> jugada inválida
            return False
        except Exception:
            # Cualquier otro error inesperado: no propagamos en esta interfaz segura
            return False

    # ------------------------------------------------------------------ #
    # RF03 — Validación de celda ocupada
    # ------------------------------------------------------------------ #
    def celda_ocupada(self, fila: int, columna: int) -> bool:
        """Retorna True si la celda ya está ocupada."""
        return self.tablero[fila][columna] != self.VACIO

    # ------------------------------------------------------------------ #
    # RF04 — Manejo de turnos
    # ------------------------------------------------------------------ #
    def _alternar_turno(self):
        """Cambia el turno al otro jugador (uso interno)."""
        self.turno_actual = (
            self.JUGADOR_O if self.turno_actual == self.JUGADOR_X
            else self.JUGADOR_X
        )

    def obtener_turno(self) -> str:
        """Retorna el jugador cuyo turno es el actual."""
        return self.turno_actual

    # ------------------------------------------------------------------ #
    # RF05 — Verificación de victoria
    # ------------------------------------------------------------------ #
    def _verificar_victoria(self, jugador: str) -> bool:
        """
        Verifica si el jugador indicado ha ganado la partida.

        Args:
            jugador (str): 'X' o 'O'.

        Returns:
            bool: True si el jugador tiene tres en línea.
        """
        for combinacion in self.COMBINACIONES_GANADORAS:
            if all(self.tablero[f][c] == jugador for f, c in combinacion):
                return True
        return False

    def hay_ganador(self) -> bool:
        """Retorna True si existe un ganador en la partida actual."""
        return self.estado == self.ESTADO_VICTORIA

    def obtener_ganador(self):
        """Retorna el jugador ganador o None si no hay ganador todavía."""
        return self.ganador

    # ------------------------------------------------------------------ #
    # RF06 — Verificación de empate
    # ------------------------------------------------------------------ #
    def _verificar_empate(self) -> bool:
        """Retorna True si el tablero está lleno (9 jugadas) sin ganador."""
        return self.jugadas == 9

    def es_empate(self) -> bool:
        """Retorna True si la partida terminó en empate."""
        return self.estado == self.ESTADO_EMPATE

    # ------------------------------------------------------------------ #
    # RF07 — Estado del juego
    # ------------------------------------------------------------------ #
    def obtener_estado(self) -> str:
        """Retorna 'en_curso', 'victoria' o 'empate'."""
        return self.estado

    def juego_terminado(self) -> bool:
        """Retorna True si la partida ya finalizó (victoria o empate)."""
        return self.estado != self.ESTADO_EN_CURSO

    # ------------------------------------------------------------------ #
    # Utilidades
    # ------------------------------------------------------------------ #
    def obtener_tablero(self):
        """Retorna la matriz interna del tablero."""
        return self.tablero

    def celdas_vacias(self) -> int:
        """Retorna la cantidad de celdas vacías que quedan."""
        return 9 - self.jugadas

    def reiniciar(self):
        """Resetea el juego a su estado inicial."""
        self.__init__()

    def __str__(self) -> str:
        """Representación en texto del tablero para mostrar en consola."""
        filas_texto = []
        for i, fila in enumerate(self.tablero):
            filas_texto.append(" " + " | ".join(fila) + " ")
            if i < 2:
                filas_texto.append("---+---+---")
        return "\n".join(filas_texto)
