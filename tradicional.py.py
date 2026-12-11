# Sistema de gestión de mascotas - Programación Tradicional
# Se usan solamente variables y funciones (sin clases ni objetos).


def registrar_mascota():
    """Solicita por teclado los datos de la mascota y los devuelve."""
    print("=== REGISTRO DE MASCOTA ===")
    nombre = input("Nombre: ").strip()
    especie = input("Especie: ").strip()

    # Se repite la pregunta hasta que la edad sea un número entero
    edad = input("Edad (en años): ").strip()
    while not edad.isdecimal():
        print("Ingrese un número entero, por ejemplo 3.")
        edad = input("Edad (en años): ").strip()

    return nombre, especie, int(edad)


def mostrar_mascota(nombre, especie, edad):
    """Muestra la información registrada de forma organizada."""
    print("\n=== INFORMACIÓN DE LA MASCOTA ===")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} año(s)")


# Programa principal: primero registra y luego muestra
nombre, especie, edad = registrar_mascota()
mostrar_mascota(nombre, especie, edad)
