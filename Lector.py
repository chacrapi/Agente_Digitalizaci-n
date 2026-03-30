# Lector.py
# Clase para leer el contenido del documento

class Lector:
    def __init__(self, ruta_archivo):
        self.ruta_archivo = ruta_archivo

    def leer_documento(self):
        try:
            with open(self.ruta_archivo, 'r', encoding='utf-8') as archivo:
                return archivo.read()
        except FileNotFoundError:
            return "El archivo no fue encontrado. Por favor verifica la ruta."

    def buscar_parrafo(self, palabra_clave):
        """
        Busca un párrafo que contenga la palabra clave en el documento.
        Devuelve el párrafo completo si encuentra la palabra clave, de lo contrario, devuelve un mensaje indicando que no se encontró.
        """
        contenido = self.leer_documento()
        if "El archivo no fue encontrado" in contenido:
            return contenido

        parrafos = contenido.split("\n\n")  # Dividir el contenido en párrafos
        for parrafo in parrafos:
            if palabra_clave.lower() in parrafo.lower():
                return parrafo.strip()

        return f"No se encontró ningún párrafo que contenga la palabra '{palabra_clave}'."

    def buscar_concepto(self, concepto):
        """
        Busca un concepto en el documento y devuelve el párrafo más relevante que lo explique.
        """
        contenido = self.leer_documento()
        if "El archivo no fue encontrado" in contenido:
            return contenido

        parrafos = contenido.split("\n\n")  # Dividir el contenido en párrafos
        for parrafo in parrafos:
            # Ignorar títulos (que suelen ser cortos) y buscar en párrafos con contenido explicativo
            if concepto.lower() in parrafo.lower() and len(parrafo.split()) > 10:
                # Verificar que el párrafo no sea un título
                if not parrafo.isupper() and not parrafo.endswith(":"):
                    return parrafo.strip()  # Devuelve el párrafo relevante

        return f"No se encontró información sobre '{concepto}' en el documento."
