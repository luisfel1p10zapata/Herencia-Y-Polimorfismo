from VehiculoTurismo import VehiculoTurismo
from VehiculoDeportivo import VehiculoDeportivo
from VehiculoFurgoneta import VehiculoFurgoneta

def main():
    # Crear una lista de vehículos
    lista_vehiculos = [
        VehiculoTurismo("ABC123", "Toyota", "Corolla", 4),
        VehiculoDeportivo("XYZ789", "Ferrari", "F8", 3900),
        VehiculoFurgoneta("LMN456", "Mercedes", "Sprinter", 1200)
    ]

    # Imprimir los datos de cada uno
    for vehiculo in lista_vehiculos:
        print('\n===LISTA DE VEHICULOS===')
        print(vehiculo.mostrar_datos())
        print('==========================\n')

if __name__ == "__main__":
    main()
