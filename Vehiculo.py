#Vehiculo
class Vehiculo:
    def __init__(self,Matricula:str,Marca:str,Modelo:str):
        self._Matricula=Matricula
        self._Marca=Marca
        self._Modelo=Modelo
        
    def get_matricula(self) ->str:
        return self._Matricula
    
    def get_Marca(self) ->str:
        return self._Marca
    
    def get_Modelo(self) ->str:
        return self._Modelo
    
    def mostrar_datos(self) ->str:
        return f' Matricula: {self._Matricula} Marca: {self._Marca} Modelo: {self._Modelo}' 