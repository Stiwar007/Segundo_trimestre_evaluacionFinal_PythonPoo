class Vehiculo:
    # Metodo constructor
    def __init__(self, marca, modelo, precio_alquiler, disponible):
        self.marca = marca
        self.modelo = modelo
        self.__precio_alquiler = precio_alquiler
        self.disponible = disponible

    def mostrar_informacion(self):
        return f"Marca: {self.marca}, Modelo: {self.modelo}, Precio de Alquiler: ${self.__precio_alquiler}, Disponible: {'Sí' if self.disponible else 'No'}"

    # Método para alquilar el vehículo
    def alquilar(self):
        if self.disponible:
            self.disponible = True
            return f"Has alquilado el {self.marca} {self.modelo} por ${self.__precio_alquiler}."
        else:
            return f"Lo siento, el {self.marca} {self.modelo} no está disponible en este momento."

    # En caso de estar disponible el vehiculo, mostrar la informacion
    def precio_alquiler(self):
        if self.disponible:
            return f"El precio de alquiler del {self.marca} {self.modelo} es ${self.__precio_alquiler}."
        else:
            return f"El {self.marca} {self.modelo} no está disponible para mostrar el precio."

    # Método setter para actualizar el precio de alquiler 
    def actualizar_precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self.__precio_alquiler = nuevo_precio
            return f"El precio de alquiler del {self.marca} {self.modelo} ha sido actualizado a ${self.__precio_alquiler}."
        else:
            return "El nuevo precio debe ser mayor que cero."

    # para devolver el vehículo si ya se ha alquilado, cambiando su estado a disponible
    def devolver(self):
        if self.disponible:
            self.disponible = False
            return f"Has devuelto el {self.marca} {self.modelo}. Ahora está disponible para alquilar nuevamente."
        else:
            return f"El {self.marca} {self.modelo} ya está disponible, no es necesario devolverlo."

