import pytest
from tictactoe import TicTacToe


@pytest.fixture
def juego():
    """Crea una instancia nueva del juego para cada prueba."""
    return TicTacToe()


# ====================================================================== #
# TestInicializacion - CT01: estado inicial del juego
# ====================================================================== #
class TestInicializacion:

    def test_tablero_inicial_vacio(self, juego):
        """CT01: Al crear el tablero, las 9 celdas deben estar vacías."""
        tablero = juego.obtener_tablero()
        for fila in range(3):
            for columna in range(3):
                assert tablero[fila][columna] == TicTacToe.VACIO

    def test_tablero_es_3x3(self, juego):
        tablero = juego.obtener_tablero()
        assert len(tablero) == 3
        assert all(len(fila) == 3 for fila in tablero)

    def test_jugador_inicial_es_X(self, juego):
        assert juego.obtener_turno() == TicTacToe.JUGADOR_X

    def test_estado_inicial_en_curso(self, juego):
        assert juego.obtener_estado() == TicTacToe.ESTADO_EN_CURSO

    def test_sin_ganador_al_inicio(self, juego):
        assert juego.obtener_ganador() is None

    def test_celdas_vacias_al_inicio(self, juego):
        assert juego.celdas_vacias() == 9


# ====================================================================== #
# TestColocarFicha - CT02
# ====================================================================== #
class TestColocarFicha:

    def test_colocar_ficha_en_celda_vacia(self, juego):
        """CT02: Colocar una X en una celda vacía (0,0)."""
        juego.colocar_ficha(0, 0)
        assert juego.obtener_tablero()[0][0] == TicTacToe.JUGADOR_X

    def test_colocar_ficha_retorna_true_si_valido(self, juego):
        assert juego.colocar_ficha(1, 1) is True

    def test_ficha_se_registra_correctamente(self, juego):
        juego.colocar_ficha(2, 2)
        assert juego.celda_ocupada(2, 2) is True

    def test_coordenadas_fuera_de_rango(self, juego):
        with pytest.raises(ValueError):
            juego.colocar_ficha(3, 0)

    def test_coordenadas_negativas(self, juego):
        with pytest.raises(ValueError):
            juego.colocar_ficha(-1, 0)


# ====================================================================== #
# TestValidarCeldaOcupada - CT03
# ====================================================================== #
class TestValidarCeldaOcupada:

    def test_no_colocar_ficha_celda_ocupada(self, juego):
        """CT03: Intentar colocar ficha en una celda ya ocupada."""
        juego.colocar_ficha(0, 0)  # X
        resultado = juego.colocar_ficha(0, 0)  # O intenta misma celda
        assert resultado is False

    def test_celda_no_cambia_al_sobreescribir(self, juego):
        juego.colocar_ficha(0, 0)  # X
        juego.colocar_ficha(0, 0)  # intento inválido de O
        assert juego.obtener_tablero()[0][0] == TicTacToe.JUGADOR_X

    def test_turno_no_cambia_en_jugada_invalida(self, juego):
        juego.colocar_ficha(0, 0)  # X -> ahora turno O
        turno_antes = juego.obtener_turno()
        juego.colocar_ficha(0, 0)  # inválido
        assert juego.obtener_turno() == turno_antes

    def test_celda_ocupada_retorna_true(self, juego):
        juego.colocar_ficha(1, 1)
        assert juego.celda_ocupada(1, 1) is True

    def test_celda_vacia_retorna_false(self, juego):
        assert juego.celda_ocupada(1, 1) is False


# ====================================================================== #
# TestAlternarTurnos - CT04
# ====================================================================== #
class TestAlternarTurnos:

    def test_alternar_turnos(self, juego):
        """CT04: Después de que X juega, debe tocar el turno de O."""
        assert juego.obtener_turno() == TicTacToe.JUGADOR_X
        juego.colocar_ficha(0, 0)
        assert juego.obtener_turno() == TicTacToe.JUGADOR_O

    def test_turno_vuelve_a_X_despues_de_O(self, juego):
        juego.colocar_ficha(0, 0)  # X
        juego.colocar_ficha(0, 1)  # O
        assert juego.obtener_turno() == TicTacToe.JUGADOR_X

    def test_alternancia_multiples_turnos(self, juego):
        secuencia = [(0, 0), (0, 1), (1, 0), (1, 1)]
        esperados = [
            TicTacToe.JUGADOR_O, TicTacToe.JUGADOR_X,
            TicTacToe.JUGADOR_O, TicTacToe.JUGADOR_X,
        ]
        for (f, c), esperado in zip(secuencia, esperados):
            juego.colocar_ficha(f, c)
            assert juego.obtener_turno() == esperado

    def test_turno_no_avanza_en_jugada_invalida(self, juego):
        juego.colocar_ficha(0, 0)  # X -> turno O
        juego.colocar_ficha(0, 0)  # inválido
        assert juego.obtener_turno() == TicTacToe.JUGADOR_O


# ====================================================================== #
# TestDetectarVictoriaHorizontal - CT05
# ====================================================================== #
class TestDetectarVictoriaHorizontal:

    def test_detectar_ganador_horizontal_fila_0(self, juego):
        """CT05: Tres fichas X en la primera fila."""
        # X: (0,0)(0,1)(0,2)  O: (1,0)(1,1)
        for f, c in [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)]:
            juego.colocar_ficha(f, c)
        assert juego.obtener_ganador() == TicTacToe.JUGADOR_X

    def test_detectar_ganador_horizontal_fila_1(self, juego):
        for f, c in [(1, 0), (0, 0), (1, 1), (0, 1), (1, 2)]:
            juego.colocar_ficha(f, c)
        assert juego.obtener_ganador() == TicTacToe.JUGADOR_X

    def test_detectar_ganador_horizontal_fila_2(self, juego):
        for f, c in [(2, 0), (0, 0), (2, 1), (0, 1), (2, 2)]:
            juego.colocar_ficha(f, c)
        assert juego.obtener_ganador() == TicTacToe.JUGADOR_X

    def test_estado_victoria_tras_horizontal(self, juego):
        for f, c in [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)]:
            juego.colocar_ficha(f, c)
        assert juego.obtener_estado() == TicTacToe.ESTADO_VICTORIA


# ====================================================================== #
# TestDetectarVictoriaVertical - CT06
# ====================================================================== #
class TestDetectarVictoriaVertical:

    def test_detectar_ganador_vertical_columna_0(self, juego):
        """CT06: Tres fichas O en la primera columna."""
        # X: (0,1)(1,1)(2,2 lo evitamos)  O: (0,0)(1,0)(2,0)
        for f, c in [(0, 1), (0, 0), (1, 1), (1, 0), (2, 2), (2, 0)]:
            juego.colocar_ficha(f, c)
        assert juego.obtener_ganador() == TicTacToe.JUGADOR_O

    def test_detectar_ganador_vertical_columna_1(self, juego):
        for f, c in [(0, 0), (0, 1), (1, 0), (1, 1), (2, 2), (2, 1)]:
            juego.colocar_ficha(f, c)
        assert juego.obtener_ganador() == TicTacToe.JUGADOR_O

    def test_detectar_ganador_vertical_columna_2(self, juego):
        for f, c in [(0, 0), (0, 2), (1, 0), (1, 2), (2, 1), (2, 2)]:
            juego.colocar_ficha(f, c)
        assert juego.obtener_ganador() == TicTacToe.JUGADOR_O


# ====================================================================== #
# TestDetectarVictoriaDiagonal - CT07
# ====================================================================== #
class TestDetectarVictoriaDiagonal:

    def test_detectar_ganador_diagonal_principal(self, juego):
        """CT07: Tres fichas X en la diagonal principal."""
        for f, c in [(0, 0), (0, 1), (1, 1), (0, 2), (2, 2)]:
            juego.colocar_ficha(f, c)
        assert juego.obtener_ganador() == TicTacToe.JUGADOR_X

    def test_detectar_ganador_diagonal_secundaria(self, juego):
        for f, c in [(0, 2), (0, 0), (1, 1), (0, 1), (2, 0)]:
            juego.colocar_ficha(f, c)
        assert juego.obtener_ganador() == TicTacToe.JUGADOR_X

    def test_estado_victoria_tras_diagonal(self, juego):
        for f, c in [(0, 0), (0, 1), (1, 1), (0, 2), (2, 2)]:
            juego.colocar_ficha(f, c)
        assert juego.obtener_estado() == TicTacToe.ESTADO_VICTORIA


# ====================================================================== #
# TestDetectarEmpate - CT08
# ====================================================================== #
class TestDetectarEmpate:

    def _jugar_empate(self, juego):
        # X O X
        # X X O
        # O X O
        jugadas = [
            (0, 0), (0, 1), (0, 2),
            (1, 2), (1, 0), (2, 0),
            (1, 1), (2, 2), (2, 1),
        ]
        for f, c in jugadas:
            juego.colocar_ficha(f, c)

    def test_detectar_empate(self, juego):
        """CT08: Tablero lleno sin tres en línea -> empate."""
        self._jugar_empate(juego)
        assert juego.es_empate() is True

    def test_empate_sin_ganador(self, juego):
        self._jugar_empate(juego)
        assert juego.obtener_ganador() is None

    def test_no_hay_empate_tablero_parcial(self, juego):
        juego.colocar_ficha(0, 0)
        assert juego.es_empate() is False

    def test_juego_termina_en_empate(self, juego):
        self._jugar_empate(juego)
        assert juego.obtener_estado() == TicTacToe.ESTADO_EMPATE


# ====================================================================== #
# TestEstadoEnCurso - CT09
# ====================================================================== #
class TestEstadoEnCurso:

    def test_estado_en_curso(self, juego):
        """CT09: Partida con jugadas pero sin ganador ni tablero lleno."""
        juego.colocar_ficha(0, 0)
        juego.colocar_ficha(1, 1)
        assert juego.obtener_estado() == TicTacToe.ESTADO_EN_CURSO

    def test_juego_no_terminado_al_inicio(self, juego):
        assert juego.juego_terminado() is False

    def test_no_se_puede_jugar_tras_victoria(self, juego):
        # X gana en la fila 0
        for f, c in [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)]:
            juego.colocar_ficha(f, c)
        # Intento posterior debe ser rechazado
        assert juego.colocar_ficha(2, 2) is False

    def test_estado_correcto_durante_partida(self, juego):
        juego.colocar_ficha(0, 0)
        assert juego.juego_terminado() is False


# ====================================================================== #
# TestControlDeErrores - pruebas adicionales de robustez
# ====================================================================== #
class TestControlDeErrores:

    def test_celdas_vacias_inicialmente_son_9(self, juego):
        assert juego.celdas_vacias() == 9

    def test_celdas_vacias_disminuyen_con_jugadas(self, juego):
        juego.colocar_ficha(0, 0)
        juego.colocar_ficha(1, 1)
        assert juego.celdas_vacias() == 7

    def test_reiniciar_restablece_tablero(self, juego):
        juego.colocar_ficha(0, 0)
        juego.colocar_ficha(1, 1)
        juego.reiniciar()
        assert juego.celdas_vacias() == 9
        assert juego.obtener_turno() == TicTacToe.JUGADOR_X
        assert juego.obtener_estado() == TicTacToe.ESTADO_EN_CURSO

    def test_representacion_texto_tablero(self, juego):
        juego.colocar_ficha(0, 0)
        texto = str(juego)
        assert "X" in texto

    def test_no_hay_empate_si_hay_ganador(self, juego):
        for f, c in [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)]:
            juego.colocar_ficha(f, c)
        assert juego.es_empate() is False
        assert juego.hay_ganador() is True


# ====================================================================== #
# TestFlujoCompleto - ENTREGA 3: pruebas de integración del flujo
# Validan partidas completas de inicio a fin y la robustez ante
# entradas inválidas, garantizando que el juego no se rompe.
# ====================================================================== #
class TestFlujoCompleto:

    def test_partida_completa_gana_X(self, juego):
        """Flujo completo: una partida que termina con victoria de X."""
        # Secuencia (X empieza): X juega columna 0, O en fila 1.
        # X .  .       X O .       X O .
        # O .  .  ...  O . .  ...  O . .
        # .  . .       . . .       X . .   -> X gana columna 0 (0,0)(1,0 es de O)
        # Mejor: X en (0,0)(0,1)(0,2) gana fila 0. O responde en fila 1.
        # X: (0,0) -> O: (1,0) -> X: (0,1) -> O: (1,1) -> X: (0,2) gana
        jugadas = [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)]
        for f, c in jugadas:
            juego.intentar_colocar_ficha(f, c)
        assert juego.juego_terminado() is True
        assert juego.obtener_ganador() == TicTacToe.JUGADOR_X

    def test_partida_completa_gana_O(self, juego):
        """Flujo completo: una partida que termina con victoria de O."""
        # X empieza. O debe alinear su columna.
        # X: (0,0) -> O: (0,1) -> X: (1,0) -> O: (1,1) -> X: (2,2) -> O: (2,1) gana col 1
        #  X | O |
        #  X | O |
        #    | O | X    -> O gana la columna 1
        jugadas = [(0, 0), (0, 1), (1, 0), (1, 1), (2, 2), (2, 1)]
        for f, c in jugadas:
            juego.intentar_colocar_ficha(f, c)
        assert juego.obtener_ganador() == TicTacToe.JUGADOR_O
        assert juego.obtener_estado() == TicTacToe.ESTADO_VICTORIA

    def test_partida_completa_empate(self, juego):
        """Flujo completo: una partida que termina en empate."""
        # X O X
        # X X O
        # O X O
        jugadas = [
            (0, 0), (0, 1), (0, 2),
            (1, 2), (1, 0), (2, 0),
            (1, 1), (2, 2), (2, 1),
        ]
        for f, c in jugadas:
            juego.intentar_colocar_ficha(f, c)
        assert juego.juego_terminado() is True
        assert juego.es_empate() is True

    def test_flujo_no_se_rompe_con_coordenadas_invalidas(self, juego):
        """Las coordenadas fuera de rango no rompen el flujo (no lanza excepción)."""
        # intentar_colocar_ficha debe absorber el error y retornar False
        assert juego.intentar_colocar_ficha(5, 5) is False
        assert juego.intentar_colocar_ficha(-1, 0) is False
        # El juego sigue funcionando normalmente después
        assert juego.intentar_colocar_ficha(0, 0) is True
        assert juego.obtener_turno() == TicTacToe.JUGADOR_O

    def test_flujo_ignora_jugada_en_celda_ocupada(self, juego):
        """Intentar jugar en celda ocupada no rompe el flujo ni avanza el turno."""
        juego.intentar_colocar_ficha(1, 1)  # X
        turno_antes = juego.obtener_turno()
        resultado = juego.intentar_colocar_ficha(1, 1)  # intento inválido
        assert resultado is False
        assert juego.obtener_turno() == turno_antes

    def test_no_se_juega_despues_de_terminar(self, juego):
        """Tras finalizar, nuevas jugadas se ignoran sin romper el flujo."""
        for f, c in [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)]:  # X gana
            juego.intentar_colocar_ficha(f, c)
        ganador = juego.obtener_ganador()
        # Intento posterior no debe cambiar el resultado
        juego.intentar_colocar_ficha(2, 2)
        assert juego.obtener_ganador() == ganador

    def test_reinicio_permite_nueva_partida_completa(self, juego):
        """Tras reiniciar se puede jugar una partida nueva de inicio a fin."""
        for f, c in [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)]:  # X gana fila 0
            juego.intentar_colocar_ficha(f, c)
        juego.reiniciar()
        # Nueva partida (X empieza de nuevo): ahora gana O en la columna 1
        # X: (0,0) -> O: (0,1) -> X: (1,0) -> O: (1,1) -> X: (2,2) -> O: (2,1) gana
        for f, c in [(0, 0), (0, 1), (1, 0), (1, 1), (2, 2), (2, 1)]:
            juego.intentar_colocar_ficha(f, c)
        assert juego.obtener_ganador() == TicTacToe.JUGADOR_O
