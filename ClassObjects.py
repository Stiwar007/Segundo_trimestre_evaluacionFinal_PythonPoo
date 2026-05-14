from Vehiculo_basico import Vehiculo
from Moto import Moto
from Taxi import Taxi
from Auto import Auto


print("\n")
print("==========================================================================")


Vehiculo = Vehiculo("Toyota", "Corolla", 50, True)

print(Vehiculo.mostrar_informacion())
print(Vehiculo.precio_alquiler())
print(Vehiculo.alquilar())
print(Vehiculo.devolver())
print(Vehiculo.actualizar_precio(60))
print("\n")
print("==========================================================================")

Moto = Moto("Honda", "CBR500R", 30, True, "Deportiva", 500)

print(Moto.mostrar_informacion())
print(Moto.precio_alquiler())
print(Moto.alquilar())
print(Moto.actualizar_precio(40))
print(Moto.devolver())
print("\n")
print("==========================================================================")

Taxi = Taxi("toyota", "Focus", 40, True, 0.3, 4, 0)
print(Taxi.mostrar_informacion())
print(Taxi.calcular_tarifa_total(50))
print(Taxi.alquilar())
print(Taxi.devolver())
print(f"Kilometraje del taxi se ha reiniciado a: {Taxi.km_recorridos}")
print("\n")
print("==========================================================================")

Auto = Auto("Chevrolet", "Camaro", 40, True, 2)

print(Auto.mostrar_informacion())
print(Auto.precio_alquiler())
print(Auto.alquilar())
print(Auto.devolver())
print("==========================================================================")
