from output_manager import OutputManager
from terminal_utils import TerminalColor


class AhorcadoRenderer:
    ESTADOS = [
        r"""
 +---+
 |   |
     |
     |
     |
===== """,
        r"""
 +---+
 |   |
 O   |
     |
     |
===== """,
        r"""
 +---+
 |   |
 O   |
 |   |
     |
===== """,
        r"""
 +---+
 |   |
 O   |
/|   |
     |
===== """,
        r"""
 +---+
 |   |
 O   |
/|\  |
     |
===== """,
        r"""
 +---+
 |   |
 O   |
/|\  |
/    |
===== """,
        r"""
 +---+
 |   |
 O   |
/|\  |
/ \  |
===== """
    ]

    ESTADO_FINAL_SANGRE = r"""
 +---+
 |   |
 X   |
/|\  |
/ \  |
===== 
  |||
 _|||_
"""

    INTENTOS_MAXIMOS = 6

    def __init__(self, output: OutputManager | None = None) -> None:
        self.output = output if output is not None else OutputManager()

    def mostrar_estado(self, errores: int, palabra: str, aciertos: set[str], usadas: set[str]) -> None:
        dibujo = self.ESTADO_FINAL_SANGRE if errores == self.INTENTOS_MAXIMOS else self.ESTADOS[errores]
        if errores == self.INTENTOS_MAXIMOS:
            self.output.mostrar_color(dibujo, TerminalColor.ROJO)
        else:
            self.output.mostrar_color(dibujo, TerminalColor.CIAN)

        oculta = " ".join(c if c in aciertos else "_" for c in palabra)
        self.output.mostrar_color(f"Palabra: {oculta}", TerminalColor.AMARILLO)
        self.output.mostrar_color("Usadas: " + (", ".join(sorted(usadas)) if usadas else "-"), TerminalColor.AMARILLO)
        self.output.mostrar_color(f"Intentos restantes: {self.INTENTOS_MAXIMOS - errores}\n", TerminalColor.AMARILLO)
