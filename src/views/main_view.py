import ctk

from config.settings import APP_NAME, APP_VERSION, WINDOW_SIZE, ICON_PATH, RESIZEABLE_H, RESIZEABLE_W


class MainView(ctk.CTK):


    def __init__(self):
        super().__init__()
        self.title(f"{APP_NAME} v{APP_VERSION}")
        self.geometry(WINDOW_SIZE)
        self.iconbitmap(ICON_PATH)
        self.resizable(RESIZEABLE_W, RESIZEABLE_H)
        self._crear_interfaz()

    def _crear_interfaz(self):
        label = ctk.CtkLabel(
            self,
            text="HOLA",
            font=("Arial", 48, "bold")
        )
        label.pack(expand=True)