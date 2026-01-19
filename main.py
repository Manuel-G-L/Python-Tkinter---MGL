import customtkinter as ctk
from src.views import main_view
from src.views.main_view import MainView


def ventanaSaludo():
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    app = MainView()
    app.mainloop()

if __name__ == '__main__':
    print("#" * 35 + " USO DE moduloSinInit")