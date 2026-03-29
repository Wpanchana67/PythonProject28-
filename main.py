import tkinter as tk
from servicios.tarea_servicio import TareaServicio
from ui.app_tkinter import AppTarea

def main():
    root = tk.Tk()
    # Inicializamos el servicio (Lógica)
    servicio = TareaServicio()
    # Inicializamos la App enviando el servicio (Arquitectura Capas)
    app = AppTarea(root, servicio)
    root.mainloop()

if __name__ == "__main__":
    main()