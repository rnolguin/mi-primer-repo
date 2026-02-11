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
""""
Imagina que estamos diseñando un videojuego básico. 
Necesitamos una clase para los Jugadores.
Cada jugador tendrá un nombre, un nivel de salud y una cantidad de puntos de experiencia. 
Además, deberán poder realizar acciones como "atacar" o "curarse".
"""

class Jugador:
    def __init__(self, nombre):
        self.nombre = nombre
        self.salud = 100
        self.experiencia = 0

    def recibir_daño(self, cantidad):
        # Resta la cantidad a la salud
        self.salud -= cantidad
        if self.salud <= 0:
            self.salud = 0
            print(f"{self.nombre} ha sido derrotado.")
        else:
            print(f"{self.nombre} ha recibido {cantidad} de daño. Salud restante: {self.salud}")

    def ganar_experiencia(self, puntos):
        self.experiencia += puntos
        print(f"{self.nombre} ganó {puntos} XP. Total: {self.experiencia}")

    def curar(self):
        # Queremos que al curarse recupere 20 puntos de salud
        self.salud += 20
        print(f"{self.nombre} se ha curado. Salud actual: {self.salud}")

    def estado(self):
        return f"Jugador: {self.nombre} | Salud: {self.salud} | XP: {self.experiencia}"

# 1. Crea un objeto llamado 'heroe' con el nombre "Aragon"
heroe = Jugador("Aragon")

# 2. Haz que el héroe reciba 30 de daño
heroe.recibir_daño(30)

# 3. Imprime el estado actual del héroe
print(heroe.estado())

# --- HERENCIA: Creando un Mago ---
class Mago(Jugador): # Ponermos 'Jugador' entre paréntesis para heredar todo
    def __init__(self, nombre, mana):
        # 'super' llama al constructor de la clase padre (Jugador)
        super().__init__(nombre)
        self.mana = mana # El mago tiene un atributo extra

    def lanzar_hechizo(self):
        if self.mana >= 10:
            self.mana -= 10 
            return f"{self.nombre} lanza una bola de fuego! Mana restante: {self.mana}"
        else:
            return f"{self.nombre} no tiene suficiente mana."
        
# Creamos al mago
merlin = Mago('Merlin', 50)

# Usa métodos de Jugador (heredados)
merlin.recibir_daño(20)
merlin.ganar_experiencia(100)

# Usa métodos de Mago (propios)
print(merlin.lanzar_hechizo())

""""
Explicación de cómo hacer que el Mago y un Guerrero "peleen" entre sí usando sus métodos
¡Esto es lo más divertido! Para que dos objetos interactúen, simplemente pasamos un objeto como argumento al método de otro.
Vamos a crear una clase Guerrero y haremos que se enfrente a nuestro Mago. Verás cómo el "mundo" de tu código empieza a cobrar vida propia.
"""

class Guerrero(Jugador):
    def __init__(self, nombre, fuerza):
        super().__init__(nombre)
        self.fuerza = fuerza

    def atacar(self, objetivo):
        """
        Aquí ocurre la magia: 'objetivo' será otra INSTANCIA.
        Usamos los métodos del enemigo contra él mismo.
        """
        daño = self.fuerza * 2
        print(f"{self.nombre} ataca a {objetivo.nombre} con fuerza brutal!")
        objetivo.recibir_daño(daño)

class Mago(Jugador): 
    def __init__(self, nombre, mana):
        super().__init__(nombre)
        self.mana = mana # El mago tiene un atributo extra

    def lanzar_hechizo(self, objetivo):
        if self.mana >= 20:
            self.mana -= 20
            daño_magico = 40 
            print(f"{self.nombre} lanza una bola de fuego a {objetivo.nombre}!")
            objetivo.recibir_daño(daño_magico)
        else:
            print(f"{self.nombre} intentó lanzar un hechizo pero no tiene mana.")

# Pelea paso a paso
# 1. Creamos a los combatientes
roberto = Guerrero('Roberto', 15)
yupi = Mago('Yupi', 50)

# 2. El Guerrero ataca al Mago
# Pasamos el objeto 'yupi' como parámetro
roberto.atacar(yupi)

# 3. El Mago contraataca
yupi.lanzar_hechizo(roberto)

# 4. Vemos cómo quedaron
print("\n --- Resultados del Round ---")
print(roberto.estado())
print(yupi.estado())