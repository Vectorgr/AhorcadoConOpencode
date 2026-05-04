from terminal_utils import TerminalColor


class OutputManager:
    @staticmethod
    def mostrar(texto: str = "") -> None:
        print(texto)

    @classmethod
    def mostrar_color(cls, texto: str, codigo: str) -> None:
        cls.mostrar(TerminalColor.aplicar(texto, codigo))
