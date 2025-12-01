from Vehiculo import Vehiculo 

class VehiculoDeportivo(Vehiculo):
    def __init__(self,Matricula:str,Marca:str,Modelo:str,Cilindraje:int):
        super().__init__(Matricula,Marca,Modelo)
        self._Cilindraje=Cilindraje
        
    def get_Cilindraje(self) ->int:
        return self._Cilindraje
    
    def mostrar_datos(self) ->str:
        return f' Matricula: {self._Matricula} Marca: {self._Marca} Modelo: {self._Modelo} Cilindros: {self._Cilindraje}' 