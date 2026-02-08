import os

def saludar():
    nombre = os.getlogin()
    print(f"¡Hola, {nombre}! Este es tu primer script en Mac.")

if __name__ == "__main__":
    saludar()