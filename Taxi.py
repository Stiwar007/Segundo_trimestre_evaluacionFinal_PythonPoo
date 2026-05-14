from Vehiculo_basico import Vehiculo


class Taxi(Vehiculo):
    # Agregamos nuevos atributos para el taxi, como tarifa_por_km, num_puertas
    def __init__(self, marca, modelo, precio_alquiler, disponible, tarifa_por_km, puertas, km_recorridos):
        super().__init__(marca, modelo, precio_alquiler, disponible)
        self.tarifa_por_km = tarifa_por_km
        self.puertas = puertas
        self.km_recorridos = km_recorridos

    def disponible_para_alquilar(self):
        if self.disponible:
            return f"El taxi {self.marca} {self.modelo} está disponible para alquilar."
        else:
            return f"El taxi {self.marca} {self.modelo} no está disponible para alquilar en este momento."

    def mostrar_informacion(self):
        info_base = super().mostrar_informacion()
        return f"{info_base}, Tarifa por km: ${self.tarifa_por_km}, Número de Puertas: {self.puertas}"

    def alquilar(self):
        if self.disponible:
            self.disponible = True
            return f"Has alquilado el taxi {self.marca} {self.modelo} por ${self._Vehiculo__precio_alquiler}."
        else:
            return f"Lo siento, el taxi {self.marca} {self.modelo} no está disponible en este momento."

    def calcular_tarifa_total(self, km_recorridos):
        if self.disponible:
            tarifa_total = self._Vehiculo__precio_alquiler + \
                (self.tarifa_por_km * km_recorridos)
            return f"El precio total del alquiler del taxi {self.marca} {self.modelo} por recorrer {km_recorridos} km es: ${tarifa_total}."
        else:
            return f"El taxi {self.marca} {self.modelo} no está disponible para calcular la tarifa total en este momento."

    def devolver(self):
        if self.disponible:
            self.disponible = False
            return f"Has devuelto el taxi {self.marca} {self.modelo}. Ahora está disponible para alquilar nuevamente."
        else:
            return f"El taxi {self.marca} {self.modelo} ya está disponible, no es necesario devolverlo."
