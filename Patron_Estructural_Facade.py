# --- 1. El Subsistema Complejo ---
# Estas son las clases que no queremos que el cliente maneje directamente.

class Proyector:
    def encender(self):
        print("Proyector encendido")
    def apagar(self):
        print("Proyector apagado")
    def modo_cine(self):
        print("Proyector en modo cine (16:9)")

class SistemaDeSonido:
    def encender(self):
        print("Sistema de sonido encendido")
    def apagar(self):
        print("Sistema de sonido apagado")
    def set_fuente(self, fuente):
        print(f"Fuente de sonido: {fuente}")
    def set_volumen(self, nivel):
        print(f"Volumen ajustado a {nivel}")

class LucesDeSala:
    def atenuar(self, porcentaje):
        print(f"Luces atenuadas al {porcentaje}%")
    def encender(self):
        print("Luces de sala encendidas")

# --- 2. La Fachada ---
# Esta es la interfaz simplificada para el cliente.
class FachadaHomeTheater:
    def __init__(self, proyector: Proyector, sonido: SistemaDeSonido, luces: LucesDeSala):
        """La fachada recibe los componentes del subsistema"""
        self._proyector = proyector
        self._sonido = sonido
        self._luces = luces

    def ver_pelicula(self, pelicula):
        """
        Un método simple que orquesta las llamadas complejas del subsistema.
        """
        print(f"\n--- Preparando todo para ver '{pelicula}' ---")
        self._luces.atenuar(10)
        self._proyector.encender()
        self._proyector.modo_cine()
        self._sonido.encender()
        self._sonido.set_fuente("Blu-ray")
        self._sonido.set_volumen(80)
        print("--- Listo para la película ---")

    def terminar_pelicula(self):
        print("\n--- Apagando el cine en casa ---")
        self._sonido.apagar()
        self._proyector.apagar()
        self._luces.encender()
        print("--- Sistema apagado ---")

# --- 3. Cliente ---
if __name__ == "__main__":
    # El cliente solo instancia los componentes una vez
    proyector = Proyector()
    sonido = SistemaDeSonido()
    luces = LucesDeSala()
    
    # Y crea la fachada
    home_theater = FachadaHomeTheater(proyector, sonido, luces)
    
    # El cliente ahora usa una interfaz simple:
    home_theater.ver_pelicula("The Matrix")
    home_theater.terminar_pelicula()