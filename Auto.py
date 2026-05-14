from Vehiculo_basico import Vehiculo


class Auto(Vehiculo):
    def __init__(self, marca, modelo, precio_alquiler, disponible, num_puertas):
        super().__init__(marca, modelo, precio_alquiler, disponible)
        self.num_puertas = num_puertas

    def disponible_para_alquilar(self):
        if self.disponible:
            return f"El auto {self.marca} {self.modelo} está disponible para alquilar."
        else:
            return f"El auto {self.marca} {self.modelo} no está disponible para alquilar en este momento."

    def mostrar_informacion(self):
        info_base = super().mostrar_informacion()
        return f"{info_base}, Número de Puertas: {self.num_puertas}"

    def alquilar(self):
        if self.disponible:
            self.disponible = True
            return f"Has alquilado el auto {self.marca} {self.modelo} por ${self._Vehiculo__precio_alquiler}."
        else:
            return f"Lo siento, el auto {self.marca} {self.modelo} no está disponible en este momento."

    def devolver(self):
        if self.disponible:
            self.disponible = False
            return f"Has devuelto el auto {self.marca} {self.modelo}. Ahora está disponible para alquilar nuevamente."
        else:
            return f"El auto {self.marca} {self.modelo} ya está disponible, no es necesario devolverlo."
