import csv
import re
from ejercicio2.auto import Auto

class Resultado:
    def __init__(self) -> None:
        self.lista_formula1 : list[Auto] = []

    def __len__(self) -> int:
        return len(self.lista_formula1) 
    
    def cargar_csv(self, file_path: str) -> None:
        patron= r"^(\d+),(\d+),([^,]+),([^,]+),([^,]+),(\d+)$"
        try:    
            with open(file_path, mode="r", encoding="utf-8") as archivo:
                next(archivo)

                for linea in archivo:
                    linea = linea.strip()

                    resultado = re.match(patron, linea) 
                    if resultado:
                        try:
                            auto = Auto(
                                int(resultado.group(1)),
                                int(resultado.group(2)),
                                resultado.group(3),
                                resultado.group(4),
                                resultado.group(5),
                                int(resultado.group(6))
                            )   

                            self.lista_formula1.append(auto)        
                        except ValueError as error:
                            print(f"Error al convertir{linea}")
                            print(error)

                    else:
                        print(f"Formato incorrecto{linea}")
                        print(error)

        except FileNotFoundError:
            print("No se encontro el archivo")
            

        except StopIteration:
            print("El archivo esta vacio")

    def mostrar_resultado(self) -> str:
        ultimos = self.lista_formula1[-20:]
        for auto in ultimos:
            print(auto)
            
    def tres_ganadores(self)-> dict:
        autos={}
        for auto in self.lista_formula1:
            if auto.position == 1:

                if auto.driver_name in autos:
                    autos[auto.driver_name] += 1
                else:
                    autos[auto.driver_name] = 1
        
        top_3 = dict(
            sorted(
                autos.items(),
                key=lambda item: item[1],
                reverse=True
            )[:3] 
        )     
        return top_3
    
    def tres_escuderias(self)-> dict:
        autos={}
        for auto in self.lista_formula1:
            if auto.position == 1:
                if auto.constructor in autos:
                    autos[auto.constructor]+= 1
                else:
                    autos[auto.constructor]= 1
        top3= dict(
            sorted(
                autos.items(),
                key=lambda item: item[1],
                reverse=True
            )[:3]
        )
        return top3 
    
        