from ejercicio3.array_stack_ext import ArrayStackExt


def main():
    print("=== Constructor vacío ===")
    pila = ArrayStackExt()
    print("bool(pila):", bool(pila))

    print("\n=== Constructor con elems ===")
    pila = ArrayStackExt([1, 2, 3, 4])
    print("Contenido:")
    for item in pila:
        print(item)

    print("\n=== __bool__ ===")
    print("bool(pila):", bool(pila))

    print("\n=== __contains__ ===")
    print("2 in pila:", 2 in pila)
    print("9 in pila:", 9 in pila)

    print("\n=== __iter__ ===")
    for item in pila:
        print(item)

    print("\n=== __reversed__ ===")
    for item in reversed(pila):
        print(item)

    print("\n=== remove_first ===")
    eliminado = pila.remove_first()
    print("Elemento eliminado:", eliminado)
    print("Pila luego de eliminar:")
    for item in pila:
        print(item)

    print("\n=== remove_duplicates ===")
    pila_repetida = ArrayStackExt([1, 2, 2, 3, 1, 4, 4])
    print("Antes:", list(pila_repetida))
    pila_repetida.remove_duplicates()
    print("Después:", list(pila_repetida))

    print("\n=== __iadd__ ===")
    pila_a = ArrayStackExt([10, 20])
    pila_b = ArrayStackExt([30, 40])

    print("pila_a antes:", list(pila_a))
    print("pila_b:", list(pila_b))

    pila_a += pila_b

    print("pila_a después:", list(pila_a))

    print("\n=== remove_first con pila vacía ===")
    pila_vacia = ArrayStackExt()

    try:
        pila_vacia.remove_first()
    except IndexError as error:
        print("Error capturado correctamente:", error)


if __name__ == "__main__":
    main()