import string
from Lector import Lector


class Agente:
    def __init__(self):
        self.lector = Lector("documento.txt")

    def responder(self, pregunta):
        """
        Procesa la pregunta, extrae el concepto clave y busca el párrafo que lo explique en el documento.
        """
        palabras_clave = self._extraer_palabras(pregunta)

        if not palabras_clave:
            return "No he entendido la pregunta. Por favor, intenta de nuevo con más detalles."

        # Buscar el concepto en el documento
        for palabra in palabras_clave:
            parrafo = self.lector.buscar_concepto(palabra)
            if parrafo and "No se encontró información" not in parrafo:
                return f"Concepto encontrado: {parrafo}"

        return "No se encontró información relevante en el documento."

    def _extraer_palabras(self, texto):
        """
        Fase 1.1: Elimina signos de puntuación, pasa a minúsculas
        y filtra palabras vacías (stopwords básicas en español).
        Ejemplo: '¿Qué es la digitalización?' → ['digitalización']
        """
        stopwords = {
            "que", "es", "la", "el", "lo", "los", "las", "un", "una",
            "unos", "unas", "de", "del", "en", "con", "por", "para",
            "a", "al", "y", "o", "e", "u", "se", "su", "sus", "me",
            "mi", "nos", "como", "si", "no", "son", "ser", "está",
            "esta", "este", "hay", "qué", "cuál", "cómo", "cuándo",
            "dónde", "quién", "cuánto",
        }

        # Eliminar signos de puntuación (incluye ¿ y ¡)
        signos = string.punctuation + "¿¡"
        texto_limpio = texto.translate(str.maketrans("", "", signos))

        # Separar en palabras y filtrar stopwords
        palabras = texto_limpio.lower().split()
        palabras_clave = [p for p in palabras if p not in stopwords]

        return palabras_clave
