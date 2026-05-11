from ejercicio2.resultado import Resultado


def main() -> None:
    resultado = Resultado()

    resultado.cargar_csv(
        r"C:\Users\j0seb\OneDrive\Escritorio\programacion3\TP2-estudiantes_RESUELTO\TP2-estudiantes\ejercicio2\f1_results.csv"
    )

    print("Cantidad de registros cargados:")
    print(len(resultado))

    print("\nÚltimos 20 resultados:")
    resultado.mostrar_resultado()

    print("\nTop 3 pilotos ganadores:")
    print(resultado.tres_ganadores())

    print("\nTop 3 escuderías ganadoras:")
    print(resultado.tres_escuderias())


if __name__ == "__main__":
    main()