from tkinter import *

def abrir_ventana():
    nueva = Toplevel(window)   # Crea una nueva ventana
    nueva.title("Nuevo Hábito")
    nueva.geometry("300x200")

    Label(nueva, text="Aquí puedes crear un hábito", font=("MV Boli", 12)).pack(pady=20)
    entrada = Entry(nueva, font=("MV Boli", 12))
    entrada.pack(pady=10)

    def guardar_habito():
        texto = entrada.get().strip()
        if texto:
            # Crear un contenedor para el hábito
            habito_frame = Frame(frame_habitos)
            habito_frame.pack(fill="x", padx=5, pady=2)

            # Label con el hábito
            Label(habito_frame, text=texto, font=("MV Boli", 12), anchor="w").pack(side="left", padx=5)

            # Botón para eliminar el hábito
            Button(habito_frame, text="Eliminar", font=("MV Boli", 10), 
                command=habito_frame.destroy).pack(side="right", padx=5)

        nueva.destroy()

    Button(nueva, text="Guardar", font=("MV Boli", 12), command=guardar_habito).pack(pady=10)

# Ventana principal
window = Tk()
window.title("Creador de Hábitos")
window.geometry('400x500')

# Configurar columnas (2 columnas en total)
window.grid_columnconfigure(0, weight=1)
window.grid_columnconfigure(1, weight=1)

# Fila para el título
lbl = Label(window, text="Creador De Hábitos", font=("MV Boli", 20))
lbl.grid(column=0, row=0, columnspan=2, pady=10)  # ocupa las 2 columnas

# Botón en columna 0
btn = Button(window, text="Crear hábito", font=("MV Boli", 15), command=abrir_ventana)
btn.grid(column=0, row=1, padx=10, pady=10, sticky="ew")

# Texto en columna 1
lbl1 = Label(window, text="Tus hábitos", font=("MV Boli", 15))
lbl1.grid(column=1, row=1, padx=10, pady=10, sticky="ew")

# Frame para mostrar los hábitos creados
frame_habitos = Frame(window, bd=2, relief="groove")
frame_habitos.grid(column=1, row=2, padx=10, pady=10, sticky="nsew")

window.mainloop()
