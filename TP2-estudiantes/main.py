from ejercicio2.main_formula1 import main as main_formula1
from ejercicio3.array_stack_ext_client import main as main_stack
from ejercicio6.array_queue_ext_client import main as main_queue


def main() -> None:
    print("\n==============================")
    print("RESULTADOS FORMULA 1")
    print("==============================")
    main_formula1()

    print("\n==============================")
    print("CLIENTE ARRAY STACK EXT")
    print("==============================")
    main_stack()

    print("\n==============================")
    print("CLIENTE ARRAY QUEUE EXT")
    print("==============================")
    main_queue()


if __name__ == "__main__":
    main()