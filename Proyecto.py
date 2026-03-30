from Agente import Agente

def main():
    print("Bienvenido al Chatbot!")
    agente = Agente()

    while True:
        pregunta = input("Escribe tu pregunta (o escribe 'salir' para terminar): ")
        if pregunta.lower() == 'salir':
            print("¡Gracias por usar el Chatbot! Hasta luego.")
            break

        respuesta = agente.responder(pregunta)
        print(f"Respuesta: {respuesta}")

if __name__ == "__main__":
    main()
