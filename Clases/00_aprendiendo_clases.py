""" 
Este código tiene como finalidad aprender Clases
Para ello, se busca información en Gemini
Todo lo que se haga aquí, es basado en la conversición que se tuvo con esta IA
"""

### Ejeplo1: Clase Perro ###

class Perro:
    def __init__(self, nombre, raza):
        self.nombre = nombre # Atributo
        self.raza = raza # Atributo

    def ladrar(self):
        return f"Guau! Me llamo {self.nombre}"
    
    def describir(self):
        return f"{self.nombre} es un {self.raza}"
    
mi_perro = Perro("Toby", "Golden Retriever")
tu_perro = Perro("Luna", "Labrador")

print(mi_perro.ladrar())
print(tu_perro.describir())

### Ejemplo 2: Creando un video juego ###
