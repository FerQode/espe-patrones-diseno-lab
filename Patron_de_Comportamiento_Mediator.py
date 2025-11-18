from abc import ABC, abstractmethod

# --- 1. Interfaz del Mediador ---
class IMediador(ABC):
    @abstractmethod
    def notificar(self, remitente: object, evento: str):
        pass

# --- 2. Componentes (Colegas) ---
# Clases base para los componentes. Notar que conocen al mediador.
class ComponenteBase:
    def __init__(self, mediador: IMediador = None):
        self._mediador = mediador

    def set_mediador(self, mediador: IMediador):
        self._mediador = mediador

    def notificar(self, evento: str):
        if self._mediador:
            self._mediador.notificar(self, evento)

# Colegas concretos
class CheckboxAceptar(ComponenteBase):
    def __init__(self, esta_marcado=False):
        super().__init__()
        self._esta_marcado = esta_marcado
        print(f"Checkbox creado: {'Marcado' if esta_marcado else 'No Marcado'}")

    @property
    def esta_marcado(self):
        return self._esta_marcado

    def marcar(self, estado: bool):
        self._esta_marcado = estado
        print(f"Checkbox ahora está: {'Marcado' if estado else 'No Marcado'}")
        self.notificar("checkbox_cambio")

class BotonEnviar(ComponenteBase):
    def __init__(self, esta_habilitado=False):
        super().__init__()
        self._esta_habilitado = esta_habilitado
        print(f"Botón creado: {'Habilitado' if esta_habilitado else 'Deshabilitado'}")

    @property
    def esta_habilitado(self):
        return self._esta_habilitado
    
    def set_habilitado(self, estado: bool):
        self._esta_habilitado = estado
        print(f"Botón ahora está: {'Habilitado' if estado else 'Deshabilitado'}")

# --- 3. Mediador Concreto ---
# Aquí reside toda la lógica de la aplicación
class MediadorDeDialogo(IMediador):
    def __init__(self):
        self._checkbox_aceptar = CheckboxAceptar(False)
        self._checkbox_aceptar.set_mediador(self)
        
        self._boton_enviar = BotonEnviar(False)
        self._boton_enviar.set_mediador(self)

    def notificar(self, remitente: object, evento: str):
        """
        Recibe notificaciones y centraliza la lógica.
        """
        if evento == "checkbox_cambio" and isinstance(remitente, CheckboxAceptar):
            # LÓGICA: Habilitar el botón solo si el checkbox está marcado.
            if remitente.esta_marcado:
                self._boton_enviar.set_habilitado(True)
            else:
                self._boton_enviar.set_habilitado(False)

    # Métodos para simular la interacción del usuario
    def simular_clic_checkbox(self):
        print("\n--- Usuario hace clic en el Checkbox ---")
        self._checkbox_aceptar.marcar(True)

    def simular_segundo_clic_checkbox(self):
        print("\n--- Usuario vuelve a hacer clic en el Checkbox ---")
        self._checkbox_aceptar.marcar(False)


# --- 4. Cliente ---
if __name__ == "__main__":
    print("--- Creando el diálogo ---")
    dialogo = MediadorDeDialogo()
    
    # El botón y el checkbox no se conocen entre sí.
    # El cliente interactúa con los componentes (o con el mediador)
    
    dialogo.simular_clic_checkbox()
    dialogo.simular_segundo_clic_checkbox()