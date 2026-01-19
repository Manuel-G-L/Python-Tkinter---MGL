APP_NAME = "instituto_tkinter"
WINDOW_SIZE = "400x300"
APP_VERSION = "1.0.0"
RESIZEABLE_W = False
RESIZEABLE_H = False

from resources import resource_path
try:
    ICON_PATH = resource_path("resources/icons/icon.ico")
except Exception as e:
    print(f"Error al cargar el icono: {e}")