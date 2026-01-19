"""
Script para compilar a .exe - VERSIÓN COMPLETA
"""
import PyInstaller.__main__
import shutil
import os

def limpiar():
    """Elimina builds anteriores"""
    print("🧹 Limpiando...")

    for carpeta in ['build', 'dist']:
        if os.path.exists(carpeta):
            try:
                shutil.rmtree(carpeta)
                print(f"  ✓ {carpeta}/ eliminada")
            except:
                pass

def compilar():
    """Compila la aplicación"""
    print("\n🔨 Compilando...\n")

    PyInstaller.__main__.run([
        'main.py',
        '--name=APP_MVC_Paquetes_Python',
        '--onefile',
        '--windowed',

        # Coleccionar TODAS las dependencias
        '--collect-all=customtkinter',
        '--collect-all=PIL',
        '--collect-submodules=pkg_resources',

        # Copiar metadata
        '--copy-metadata=customtkinter',
        '--copy-metadata=packaging',
        '--copy-metadata=platformdirs',

        # Hidden imports COMPLETOS
        '--hidden-import=PIL._tkinter_finder',
        '--hidden-import=platformdirs',
        '--hidden-import=jaraco.text',
        '--hidden-import=importlib_resources',
        '--hidden-import=importlib_metadata',
        '--hidden-import=pkg_resources',
        '--noconfirm',
        '--clean',
    ])

    print("\n✅ ¡Compilación exitosa!")
    print("📦 Ejecutable: dist/APP_MVC_Paquetes_Python.exe")

if __name__ == "__main__":
    print("=" * 60)
    print("  COMPILADOR APP MVC")
    print("=" * 60)
    print()

    limpiar()
    compilar()

    print("\n" + "=" * 60)
    print("  ¡LISTO!")
    print("=" * 60)
