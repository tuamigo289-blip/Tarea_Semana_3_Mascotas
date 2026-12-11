# Clase Mascota - Programación Orientada a Objetos
# Abstracción: solo se modelan los datos y acciones que el sistema necesita.


class Mascota:
    """Representa una mascota."""

    def __init__(self, nombre, especie, edad):
        # Atributos de cada objeto
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los datos de la mascota."""
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} año(s)")

    def hacer_sonido(self):
        """Muestra el sonido según la especie."""
        sonidos = {"perro": "Guau guau", "gato": "Miau", "ave": "Pío pío"}
        sonido = sonidos.get(self.especie.lower(), "(sonido no registrado)")
        print(f"{self.nombre} dice: {sonido}")
