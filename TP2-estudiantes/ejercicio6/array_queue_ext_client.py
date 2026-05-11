from ejercicio6.array_queue_ext import ArrayQueueExt


def mostrar_cola(nombre: str, cola: ArrayQueueExt) -> None:
    print(f"{nombre}: {list(cola)}")


def main() -> None:
    print("PRUEBA DE ArrayQueueExt")
    print("-" * 40)

    cola = ArrayQueueExt()

    print("\n1) Cola vacía")
    mostrar_cola("cola", cola)
    print("¿Está vacía?", cola.is_empty())
    print("bool(cola):", bool(cola))

    print("\n2) Agregando elementos")
    cola.enqueue(1)
    cola.enqueue(2)
    cola.enqueue(3)
    cola.enqueue(4)
    cola.enqueue(5)

    mostrar_cola("cola", cola)
    print("Tamaño:", len(cola))
    print("bool(cola):", bool(cola))

    print("\n3) Probando __contains__")
    print("¿3 está en cola?", 3 in cola)
    print("¿9 está en cola?", 9 in cola)

    print("\n4) Probando __iter__")
    print("Recorrido con for:")
    for elemento in cola:
        print(elemento)

    mostrar_cola("cola después del for", cola)

    print("\n5) Probando reverse_upto(3)")
    cola.reverse_upto(3)
    mostrar_cola("cola", cola)
    print("Esperado: [3, 2, 1, 4, 5]")

    print("\n6) Probando reverse_upto(0)")
    cola.reverse_upto(0)
    mostrar_cola("cola", cola)

    print("\n7) Probando reverse_upto(len(cola))")
    cola.reverse_upto(len(cola))
    mostrar_cola("cola", cola)
    print("Esperado: [5, 4, 1, 2, 3]")

    print("\n8) Probando intercalar")
    cola1 = ArrayQueueExt()
    cola2 = ArrayQueueExt()

    for item in [1, 2, 3]:
        cola1.enqueue(item)

    for item in ["A", "B", "C"]:
        cola2.enqueue(item)

    mostrar_cola("cola1 antes", cola1)
    mostrar_cola("cola2 antes", cola2)

    cola1.intercalar(cola2)

    mostrar_cola("cola1 después", cola1)
    mostrar_cola("cola2 después", cola2)
    print("Esperado cola1: [1, 'A', 2, 'B', 3, 'C']")
    print("Esperado cola2: []")

    print("\n9) Probando intercalar con queue más larga")
    cola3 = ArrayQueueExt()
    cola4 = ArrayQueueExt()

    for item in [10, 20]:
        cola3.enqueue(item)

    for item in ["X", "Y", "Z"]:
        cola4.enqueue(item)

    mostrar_cola("cola3 antes", cola3)
    mostrar_cola("cola4 antes", cola4)

    cola3.intercalar(cola4)

    mostrar_cola("cola3 después", cola3)
    mostrar_cola("cola4 después", cola4)
    print("Esperado cola3: [10, 'X', 20, 'Y']")
    print("Esperado cola4: ['Z']")

    print("\n10) Probando reverse_upto inválido")
    try:
        cola.reverse_upto(100)
    except ValueError as error:
        print("Error capturado correctamente:", error)


if __name__ == "__main__":
    main()