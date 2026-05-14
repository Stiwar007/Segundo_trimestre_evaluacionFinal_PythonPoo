from Vehiculo_basico import Vehiculo


class Moto(Vehiculo):
    def __init__(self, marca, modelo, precio_alquiler, disponible, tipo_moto, cilindrada):
        super().__init__(marca, modelo, precio_alquiler, disponible)
        self.tipo_moto = tipo_moto
        self.cilindrada = cilindrada

    def disponible_para_alquilar(self):
        if self.disponible:
            return f"La moto {self.marca} {self.modelo} está disponible para alquilar."
        else:
            return f"La moto {self.marca} {self.modelo} no está disponible para alquilar en este momento."

    def mostrar_informacion(self):
        info_base = super().mostrar_informacion()
        return f"{info_base}, Tipo de Moto: {self.tipo_moto}, Cilindrada: {self.cilindrada}cc"

    def alquilar(self):
        if self.disponible:
            self.disponible = True
            return f"Has alquilado la moto {self.marca} {self.modelo} por ${self._Vehiculo__precio_alquiler}."
        else:
            return f"Lo siento, la moto {self.marca} {self.modelo} no está disponible en este momento."

    def devolver(self):
        if self.disponible:
            self.disponible = False
            return f"Has devuelto la moto {self.marca} {self.modelo}. Ahora está disponible para alquilar nuevamente."
        else:
            return f"La moto {self.marca} {self.modelo} ya está disponible, no es necesario devolverla."
