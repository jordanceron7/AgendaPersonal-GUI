# Agenda Personal - Tkinter
# Proyecto sencillo de programación con interfaz gráfica
# Permite agregar y eliminar eventos con fecha, hora y descripción

import tkinter as tk
from tkinter import ttk, messagebox

# Intentar usar calendario ( si está instalada la libreria)
try:
    from tkcalendar import DateEntry
    DATEPICKER_AVAILABLE = True
except ImportError:
    DATEPICKER_AVAILABLE = False


class AgendaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Agenda Personal")
        self.root.geometry("650x500")

        # ----- Lista de eventos -----
        frame_lista = tk.LabelFrame(root, text="Eventos")
        frame_lista.pack(fill="both", expand=True, padx=10, pady=10)

        self.tree = ttk.Treeview(
            frame_lista,
            columns=("Fecha", "Hora", "Descripcion"),
            show='headings'
        )

        self.tree.heading("Fecha", text="Fecha")
        self.tree.heading("Hora", text="Hora")
        self.tree.heading("Descripcion", text="Descripción")

        self.tree.pack(fill="both", expand=True)

        # ----- Entradas -----
        frame_inputs = tk.LabelFrame(root, text="Nuevo evento")
        frame_inputs.pack(fill="x", padx=10, pady=5)

        tk.Label(frame_inputs, text="Fecha:").grid(row=0, column=0, padx=5, pady=5)

        if DATEPICKER_AVAILABLE:
            self.fecha_entry = DateEntry(frame_inputs, date_pattern='yyyy-mm-dd')
        else:
            self.fecha_entry = tk.Entry(frame_inputs)
            self.fecha_entry.insert(0, "YYYY-MM-DD")

        self.fecha_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame_inputs, text="Hora:").grid(row=1, column=0, padx=5, pady=5)
        self.hora_entry = tk.Entry(frame_inputs)
        self.hora_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(frame_inputs, text="Descripción:").grid(row=2, column=0, padx=5, pady=5)
        self.desc_entry = tk.Entry(frame_inputs, width=40)
        self.desc_entry.grid(row=2, column=1, padx=5, pady=5)

        # ----- Botones -----
        frame_botones = tk.Frame(root)
        frame_botones.pack(pady=10)

        tk.Button(frame_botones, text="Agregar", command=self.agregar_evento).grid(row=0, column=0, padx=10)
        tk.Button(frame_botones, text="Eliminar", command=self.eliminar_evento).grid(row=0, column=1, padx=10)
        tk.Button(frame_botones, text="Salir", command=self.root.quit).grid(row=0, column=2, padx=10)

    def agregar_evento(self):
        fecha = self.fecha_entry.get()
        hora = self.hora_entry.get().strip()
        descripcion = self.desc_entry.get().strip()

        if not fecha or not hora or not descripcion:
            messagebox.showwarning("Error", "Completa todos los campos")
            return

        if ":" not in hora:
            messagebox.showerror("Error", "Usa formato HH:MM")
            return

        self.tree.insert("", "end", values=(fecha, hora, descripcion))

        self.hora_entry.delete(0, tk.END)
        self.desc_entry.delete(0, tk.END)

    def eliminar_evento(self):
        seleccion = self.tree.selection()

        if not seleccion:
            messagebox.showwarning("Error", "Selecciona un evento")
            return

        if messagebox.askyesno("Confirmar", "¿Eliminar evento?"):
            self.tree.delete(seleccion)


if __name__ == "__main__":
    root = tk.Tk()
    app = AgendaApp(root)
    root.mainloop()
