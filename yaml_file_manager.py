from pathlib import Path


class YAMLFileManager:
    @staticmethod
    def cargar_lista(ruta: Path) -> list[str]:
        palabras: list[str] = []

        for linea in ruta.read_text(encoding="utf-8").splitlines():
            contenido = linea.strip()
            if not contenido or contenido.startswith("#"):
                continue
            if not contenido.startswith("- "):
                raise ValueError("Solo se admite lista YAML simple con '- valor'")

            valor = contenido[2:].strip()
            if valor:
                palabras.append(valor)

        if not palabras:
            raise ValueError("Archivo YAML sin elementos")

        return palabras
