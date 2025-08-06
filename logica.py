from threading import Thread
from queue import Queue
import random
import time
from persistencia import inicializar_bd, insertar_lectura, insertar_alerta

ALERTAS = Queue()

class Sensor(Thread):
    def __init__(self, nombre, tipo):
        super().__init__()
        self.nombre = nombre
        self.tipo = tipo
        self.activo = True
        self.alertas_generadas = 0

    def leer_valor(self):
        if self.tipo == "temperatura":
            return random.randint(80, 120)
        elif self.tipo == "presión":
            return random.randint(70, 100)
        elif self.tipo == "agua":
            return random.randint(40, 100)
    def run(self):
        while self.activo:
            valor = self.leer_valor()
            fecha = time.strftime("%Y-%m-%d %H:%M:%S")

            insertar_lectura(self.tipo, valor, fecha)
            if (
                (self.tipo == "temperatura" and valor > 100) or
                (self.tipo == "presión" and valor > 90) or
                (self.tipo == "agua" and valor < 60)
            ):
                descripcion = "Condición critica detectada"
                ALERTAS.put((self.nombre, valor, descripcion, fecha))
                insertar_alerta(self.tipo, valor, descripcion, fecha)
                self.alertas_generadas += 1

            time.sleep(2)

    def detener(self):
        self.activo = False

def ejecutar_simulacion():
    inicializar_bd()
    sensores = [
        Sensor("Sensor temperatura", "temperatura"),
        Sensor("Sensor presión", "presión"),
        Sensor("Sensor agua", "agua")
    ]
    for sensor in sensores:
        sensor.start()

    print("Simulación iniciada")
    try:
        while True:
            while not ALERTAS.empty():
                nombre, valor, descripcion, fecha = ALERTAS.get()
                print(f"{nombre}: {valor} ({descripcion}) [{fecha}]")
            time.sleep(1)
    except KeyboardInterrupt:
        pass
    finally:
        print("\nDeteniendo sensores...")
        for sensor in sensores:
            sensor.detener()
        for sensor in sensores:
            sensor.join()

        print("\nResumen de alertas: ")
        for sensor in sensores:
            print(f"{sensor.nombre}: {sensor.alertas_generadas} alertas")
        print("Simulación finalizada")

def iniciar():
    ejecutar_simulacion()
