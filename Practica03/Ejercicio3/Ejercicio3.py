class Sensor:
    tipo = "Genérico"
    def __init__(self, id, **kwargs):
        super().__init__(**kwargs)
        self.id = id
        self.encendido = False
    def activar(self):
        self.encendido = True
        print(f"Sensor {self.id} ({self.tipo}) activado.")
    def desactivar(self):
        self.encendido = False
        print(f"Sensor {self.id} ({self.tipo}) desactivado.")
class Camara(Sensor):
    tipo = "Cámara"
    def __init__(self, resolucion, **kwargs):
        super().__init__(**kwargs)
        self.resolucion = resolucion
class SensorLuzLaser(Sensor):
    tipo = "Luz Laser"
    def __init__(self, alcance, **kwargs):
        super().__init__(**kwargs)
        self.alcance = alcance
class VehiculoAutonomo(Camara, SensorLuzLaser):
    tipo = "Vehículo Autónomo"
    def __init__(self, id, resolucion, alcance):
        super().__init__(id=id, resolucion=resolucion, alcance=alcance)
    def mostrar_informacion(self):
        print(f"--- {self.tipo} ---")
        print(f"ID: {self.id}")
        print(f"Resolución de cámara: {self.resolucion}")
        print(f"Alcance láser: {self.alcance} metros")
        print(f"Estado encendido: {self.encendido}")
if __name__ == "__main__":
    mi_vehiculo = VehiculoAutonomo(id="VA-001", resolucion="4K", alcance=100)
    mi_vehiculo.mostrar_informacion()
    mi_vehiculo.activar()