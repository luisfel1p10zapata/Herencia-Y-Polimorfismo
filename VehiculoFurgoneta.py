from Vehiculo import Vehiculo 

class VehiculoFurgoneta(Vehiculo):
    def __init__(self,Matricula:str,Marca:str,Modelo:str,Carga:int):
        super().__init__(Matricula,Marca,Modelo)
        self._Carga=Carga
        
    def get_Carga(self) ->int:
        return self._Carga
    
    def mostrar_datos(self) ->str:
        return f' Matricula: {self._Matricula} Marca: {self._Marca} Modelo: {self._Modelo} Carga: {self._Carga}Kg' 