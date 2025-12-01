from Vehiculo import Vehiculo 
from VehiculoTurismo import VehiculoTurismo
from VehiculoFurgoneta import VehiculoFurgoneta
from VehiculoDeportivo import VehiculoDeportivo

def main():
    #Creamos lo objetos con Diferentes tipo de autos
    Auto = Vehiculo('GL64R','Toyota','A01')
    Auto2 = VehiculoTurismo('TK87E','Taxivan','E02', 4)
    Auto3 = VehiculoDeportivo('LK95T','Ferrari','I03', 12)
    Auto4 = VehiculoFurgoneta("MN24J","Ford","O04", 90)
    
    #Imprimimos la informacion de los autos
    print('\nDatos Clase Padre Vehiculo:')
    print(Auto.mostrar_datos())
    print('\nDatos Clase Vehiculo De Turismo:')
    print(Auto2.mostrar_datos())
    print('\nDatos Clase Vehiculo Deportivo:')
    print(Auto3.mostrar_datos())
    print('\nDatos Clase Vehiculo Furgoneta:')
    print(f'{Auto4.mostrar_datos()}\n')

if __name__ == "__main__":
    main()