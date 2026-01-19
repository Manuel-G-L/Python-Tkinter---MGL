class UsuarioController:
    def __init__(self, view, model):
        self.view = view
        self.model = model

        # Usamos lambda para pasar una función con lógica al botón de la vista
        self.view.btn_listar.config(
            command=lambda: self.cargar_usuarios()
        )

    def cargar_usuarios(self):
        print("Buscando usuarios en la base de datos...")
        # Aquí iría la lógica de llamar al modelo