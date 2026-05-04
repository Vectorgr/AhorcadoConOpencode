import random
from pathlib import Path

from output_manager import OutputManager
from renderer import AhorcadoRenderer
from terminal_utils import TerminalColor, TerminalIO
from yaml_file_manager import YAMLFileManager


class Game:
    PALABRAS = YAMLFileManager.cargar_lista(Path(__file__).with_name("palabras.yaml"))

    def __init__(self, renderer: AhorcadoRenderer | None = None, output: OutputManager | None = None) -> None:
        self.output = output if output is not None else OutputManager()
        self.renderer = renderer if renderer is not None else AhorcadoRenderer(output=self.output)
        self.palabra = random.choice(self.PALABRAS).upper()
        self.aciertos: set[str] = set()
        self.usadas: set[str] = set()
        self.errores = 0

    def _mostrar_cabecera(self) -> None:
        self.output.mostrar_color("=== AHORCADO ===", TerminalColor.CIAN)

    def _ha_ganado(self) -> bool:
        return all(c in self.aciertos for c in self.palabra)

    def _en_progreso(self) -> bool:
        return self.errores < self.renderer.INTENTOS_MAXIMOS and not self._ha_ganado()

    def _procesar_turno(self) -> None:
        entrada = input("Ingresa una letra: ").strip().upper()
        if len(entrada) != 1 or not entrada.isalpha():
            self.output.mostrar_color("Entrada inválida. Escribe solo una letra.\n", TerminalColor.ROJO)
            return

        letra = entrada
        if letra in self.usadas:
            self.output.mostrar_color("Esa letra ya la intentaste.\n", TerminalColor.AMARILLO)
            return

        self.usadas.add(letra)
        if letra in self.palabra:
            self.aciertos.add(letra)
            self.output.mostrar_color("¡Bien! La letra está en la palabra.\n", TerminalColor.VERDE)
            return

        self.errores += 1
        self.output.mostrar_color("No está esa letra.\n", TerminalColor.ROJO)

    def jugar(self) -> None:
        TerminalIO.limpiar_terminal()
        self._mostrar_cabecera()
        self.output.mostrar_color("Adivina la palabra letra por letra.\n", TerminalColor.CIAN)

        while self._en_progreso():
            TerminalIO.limpiar_terminal()
            self._mostrar_cabecera()
            self.renderer.mostrar_estado(self.errores, self.palabra, self.aciertos, self.usadas)
            self._procesar_turno()

        TerminalIO.limpiar_terminal()
        self._mostrar_cabecera()
        self.renderer.mostrar_estado(self.errores, self.palabra, self.aciertos, self.usadas)
        if self._ha_ganado():
            self.output.mostrar_color(f"🎉 Ganaste. La palabra era: {self.palabra}", TerminalColor.VERDE)
        else:
            self.output.mostrar_color(f"💀 Perdiste. La palabra era: {self.palabra}", TerminalColor.ROJO)
