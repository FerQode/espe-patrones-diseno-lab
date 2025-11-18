import copy

# --- 1. Interfaz del Prototipo (Abstracta) ---
# En Python, esto puede ser una clase base abstracta.
class Clonable:
    def clone(self):
        """
        Crea una copia profunda (deep copy) de este objeto.
        """
        return copy.deepcopy(self)

# --- 2. Prototipo Concreto ---
# Este es el objeto costoso de crear.
class Enemigo(Clonable):
    def __init__(self, tipo, vida_base, recurso_grafico):
        # Simulamos un proceso de creación costoso (ej. cargar texturas)
        import time
        time.sleep(0.5) # Simulación de carga de recursos
        
        self.tipo = tipo
        self.vida = vida_base
        self.recurso = recurso_grafico
        print(f"¡Prototipo de {self.tipo} creado! (Carga pesada realizada)")

    def __str__(self):
        return f"Enemigo [Tipo: {self.tipo}, Vida: {self.vida}, Recurso: {self.recurso}]"

# --- 3. Registro de Prototipos (Opcional pero recomendado) ---
# Almacena los prototipos listos para ser clonados.
class RegistroDePrototipos:
    def __init__(self):
        self._prototipos = {}

    def agregar_prototipo(self, nombre, prototipo):
        self._prototipos[nombre] = prototipo

    def obtener_clon(self, nombre):
        if nombre in self._prototipos:
            # Devuelve una copia, no el original
            return self._prototipos[nombre].clone()
        else:
            raise ValueError(f"No existe un prototipo llamado '{nombre}'")

# --- 4. Cliente ---
if __name__ == "__main__":
    print("--- Creando prototipos (costoso) ---")
    registro = RegistroDePrototipos()
    
    # Creamos los prototipos una sola vez
    prototipo_goblin = Enemigo(tipo="Goblin", vida_base=50, recurso_grafico="goblin.png")
    registro.agregar_prototipo("goblin_base", prototipo_goblin)
    
    prototipo_ogro = Enemigo(tipo="Ogro", vida_base=200, recurso_grafico="ogro.tga")
    registro.agregar_prototipo("ogro_base", prototipo_ogro)

    print("\n--- Generando nuevos enemigos (rápido) ---")
    
    # Clonamos los prototipos (instantáneo, sin 'sleep')
    enemigo_1 = registro.obtener_clon("goblin_base")
    enemigo_2 = registro.obtener_clon("ogro_base")
    enemigo_3 = registro.obtener_clon("goblin_base")

    # Modificamos los clones sin afectar a los prototipos
    enemigo_1.vida = 45 # Este goblin está herido
    
    print(enemigo_1)
    print(enemigo_2)
    print(enemigo_3)
    
    print(f"\nPrototipo original: {prototipo_goblin}") # Sigue con 50 de vida