# Programa principal: crea objetos de la clase Mascota y usa sus métodos.
from mascota import Mascota

# Creación de dos objetos
mascota1 = Mascota("Max", "Perro", 3)
mascota2 = Mascota("Luna", "Gato", 2)

# Se ejecutan los métodos de cada objeto
for mascota in (mascota1, mascota2):
    print("\n=== INFORMACIÓN DE LA MASCOTA ===")
    mascota.mostrar_informacion()
    mascota.hacer_sonido()
