def cargar_preguntas():
    preguntas = [
        {
            "pregunta": "¿Qué significa la sigla HTML?",
            "opciones": [
                "A. Hyper Text Markup Language",
                "B. High Tech Machine Learning",
                "C. Hyper Transfer Main Log",
                "D. Home Tool Markup Language"
            ],
            "respuesta_correcta": "A"
        },
        {
            "pregunta": "En programación, ¿qué es un 'bucle' o un 'loop'?",
            "opciones": [
                "A. Una variable que cambia de nombre",
                "B. Una estructura que repite un bloque de código",
                "C. Un error que detiene el sistema",
                "D. Una función que solo se ejecuta una vez"
            ],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Cuál de los siguientes lenguajes se ejecuta principalmente en el navegador web?",
            "opciones": [
                "A. Python",
                "B. C++",
                "C. JavaScript",
                "D. Java"
            ],
            "respuesta_correcta": "C"
        },
        {
            "pregunta": "¿Para qué se utiliza el git clone?",
            "opciones": [
                "A. Para borrar un repositorio local",
                "B. Para copiar un repositorio existente en un nuevo directorio",
                "C. Para fusionar dos ramas de código",
                "D. Para subir cambios al servidor"
            ],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Qué tipo de dato almacena únicamente los valores true o false?",
            "opciones": [
                "A. String",
                "B. Integer",
                "C. Float",
                "D. Boolean"
            ],
            "respuesta_correcta": "D"
        },
        {
            "pregunta": "¿Qué lenguaje de programación es ampliamente conocido por su uso en ciencia de datos e inteligencia artificial?",
            "opciones": [
                "A. PHP",
                "B. Ruby",
                "C. Python",
                "D. Swift"
            ],
            "respuesta_correcta": "C"
        },
        {
            "pregunta": "¿Qué es un 'IDE' en el desarrollo de software?",
            "opciones": [
                "A. Un tipo de virus informático",
                "B. Un entorno de desarrollo integrado",
                "C. Un protocolo de internet seguro",
                "D. Un formato de compresión de archivos"
            ],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Qué símbolo se usa comúnmente en lenguajes como JavaScript, C y Java para terminar una línea de instrucción?",
            "opciones": [
                "A. Dos puntos ':'",
                "B. Punto y coma ';'",
                "C. Coma ','",
                "D. Punto '.'"
            ],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Cuál es la función principal de una base de datos?",
            "opciones": [
                "A. Diseñar interfaces de usuario gráficas",
                "B. Almacenar y organizar datos de forma estructurada",
                "C. Compilar el código fuente a binario",
                "D. Encriptar las contraseñas del sistema operativo"
            ],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Qué significa el término 'Debugging'?",
            "opciones": [
                "A. Escribir código lo más rápido posible",
                "B. Instalar extensiones en el editor",
                "C. Identificar y corregir errores en el código",
                "D. Traducir el código a otro idioma"
            ],
            "respuesta_correcta": "C"
        }
    ]

    return preguntas


def mostrar_pregunta(pregunta):
    print()
    print(pregunta["pregunta"])

    for opcion in pregunta["opciones"]:
        print(opcion)


def obtener_respuesta():
    respuesta = input("Tu respuesta: ")
    respuesta = respuesta.upper()

    while respuesta not in ["A", "B", "C", "D"]:
        print("Respuesta no válida.")
        respuesta = input("Tu respuesta: ")
        respuesta = respuesta.upper()

    return respuesta


def corregir_respuesta(respuesta, correcta):
    return respuesta == correcta


def mostrar_resultados(aciertos, total):
    porcentaje = aciertos / total * 100

    print()
    print("===== RESULTADOS =====")
    print("Total de preguntas:", total)
    print("Aciertos:", aciertos)
    print("Porcentaje:", porcentaje, "%")

    if porcentaje >= 90:
        print("¡Excelente!")
    elif porcentaje >= 70:
        print("¡Muy bien!")
    elif porcentaje >= 50:
        print("Puedes mejorar.")
    else:
        print("Necesitas practicar.")


def cuestionario():
    preguntas = cargar_preguntas()

    total = len(preguntas)
    aciertos = 0

    for pregunta in preguntas:
        mostrar_pregunta(pregunta)

        respuesta = obtener_respuesta()

        correcta = corregir_respuesta(
            respuesta,
            pregunta["respuesta_correcta"]
        )

        if correcta:
            print("¡Correcto!")
            aciertos = aciertos + 1
        else:
            print("Incorrecto.")

    mostrar_resultados(aciertos, total)


def menu():
    while True:
        print()
        print("===== MENÚ =====")
        print("1 - Empezar cuestionario")
        print("2 - Ranking")
        print("3 - Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            cuestionario()

        elif opcion == "2":
            print("Ranking próximamente.")

        elif opcion == "3":
            print("¡Hasta luego!")
            break

        else:
            print("Opción no válida.")


def main():
    menu()


if __name__ == "__main__":
    main()