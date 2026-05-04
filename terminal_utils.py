import os


class TerminalColor:
    RESET = "\033[0m"
    ROJO = "\033[91m"
    VERDE = "\033[92m"
    AMARILLO = "\033[93m"
    CIAN = "\033[96m"

    @classmethod
    def aplicar(cls, texto: str, codigo: str) -> str:
        return f"{codigo}{texto}{cls.RESET}"


class TerminalIO:
    @staticmethod
    def limpiar_terminal() -> None:
        os.system("cls" if os.name == "nt" else "clear")
