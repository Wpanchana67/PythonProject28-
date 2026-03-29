import tkinter as tk
from tkinter import messagebox

class AppTarea:
    def __init__(self, root, servicio):
        self.root = root
        self.servicio = servicio
        self.root.title("Gestor de Tareas")
        self.root.geometry("400x450")

        # --- Componentes UI ---
        self.label = tk.Label(root, text="Nueva Tarea:", font=('Arial', 10, 'bold'))
        self.label.pack(pady=5)

        self.entry_tarea = tk.Entry(root, width=40)
        self.entry_tarea.pack(pady=5)
        # Evento de Teclado: Enter
        self.entry_tarea.bind('<Return>', lambda event: self.añadir_tarea())

        self.btn_añadir = tk.Button(root, text="Añadir Tarea", command=self.añadir_tarea, bg="#e1e1e1")
        self.btn_añadir.pack(pady=5)

        self.listbox_tareas = tk.Listbox(root, width=50, height=15)
        self.listbox_tareas.pack(pady=10, padx=10)
        # Evento de Ratón: Doble Clic para completar
        self.listbox_tareas.bind('<Double-1>', lambda event: self.completar_tarea())

        # Contenedor para botones de acción
        frame_btns = tk.Frame(root)
        frame_btns.pack(pady=5)

        self.btn_completar = tk.Button(frame_btns, text="Marcar Completada", command=self.completar_tarea, bg="#d4edda")
        self.btn_completar.pack(side=tk.LEFT, padx=5)

        self.btn_eliminar = tk.Button(frame_btns, text="Eliminar", command=self.eliminar_tarea, bg="#f8d7da")
        self.btn_eliminar.pack(side=tk.LEFT, padx=5)

    def añadir_tarea(self):
        desc = self.entry_tarea.get()
        if self.servicio.agregar_tarea(desc):
            self.actualizar_lista()
            self.entry_tarea.delete(0, tk.END)
        else:
            messagebox.showwarning("Aviso", "La tarea no puede estar vacía")

    def completar_tarea(self):
        seleccion = self.listbox_tareas.curselection()
        if seleccion:
            self.servicio.marcar_completada(seleccion[0])
            self.actualizar_lista()

    def eliminar_tarea(self):
        seleccion = self.listbox_tareas.curselection()
        if seleccion:
            self.servicio.eliminar_tarea(seleccion[0])
            self.actualizar_lista()

    def actualizar_lista(self):
        self.listbox_tareas.delete(0, tk.END)
        for t in self.servicio.tareas:
            texto = f"{t.descripcion} {'[Hecho]' if t.completada else ''}"
            self.listbox_tareas.insert(tk.END, texto)
            # Feedback Visual: Cambiar color si está completada
            if t.completada:
                self.listbox_tareas.itemconfig(tk.END, fg="gray")