# Tic Tac Toe

Juego de Tres en raya por consola, desarrollado con Test Driven Development.
Testing, Implantación y Mantenimiento de Sistemas - EPIS UCSM.

## Estructura

| Archivo | Propósito |
|---|---|
| `tictactoe.py` | Lógica principal del juego (clase `TicTacToe`, RF01-RF07). |
| `main.py` | Interfaz de consola: flujo completo del juego, entrada robusta y revancha. |
| `test_tictactoe.py` | Suite de pruebas: 50 casos (unitarias + integración del flujo). |

## Cómo jugar

Requiere Python 3.8 o superior.

```bash
python main.py
```

En cada turno se ingresa la jugada como `fila columna` (valores de 0 a 2).
Por ejemplo, `1 2` coloca la ficha en la fila 1, columna 2.
Escriba `salir` para terminar la partida.

## Cómo ejecutar las pruebas

Requiere pytest (`pip install pytest`).

```bash
pytest test_tictactoe.py -v
```

Resultado esperado: **50 passed**.

## Robustez del flujo

El juego no se rompe ante entradas inválidas. Si el usuario ingresa letras,
números fuera de rango, una celda ocupada o un formato incorrecto, el sistema
muestra un aviso y vuelve a pedir la jugada en lugar de detenerse con un error.
Esto está respaldado por la clase de pruebas `TestFlujoCompleto`.
