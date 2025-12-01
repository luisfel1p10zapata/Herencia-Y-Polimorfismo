from Vehiculo import Vehiculo 

class VehiculoTurismo(Vehiculo):
    def __init__(self,Matricula:str,Marca:str,Modelo:str,NumeroPuertas:int):
        super().__init__(Matricula,Marca,Modelo)
        self._NumeroPuertas=NumeroPuertas
        
    def get_NumeroPuertas(self) ->int:
        return self._NumeroPuertas
    
    def mostrar_datos(self) ->str:
        return f' Matricula: {self._Matricula} Marca: {self._Marca} Modelo: {self._Modelo} Número De Puertas: {self._NumeroPuertas}' 