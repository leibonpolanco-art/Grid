import tkinter as tk
from tkinter import messagebox, ttk


ventana = tk.Tk()
ventana.title("Inscripcion de estudiante")
ventana.geometry("520x580")


carrera_var = tk.StringVar()
turno_var = tk.StringVar(value="Manana")
terminos_var = tk.BooleanVar(value=False)
novedades_var = tk.BooleanVar(value=False)


titulo = tk.Label(ventana, text="Inscripcion de estudiante", font=("Arial", 16, "bold"))
titulo.grid(row=0, column=0, columnspan=2, pady=15)


etiqueta_nombre = tk.Label(ventana, text="Nombre completo:")
etiqueta_nombre.grid(row=1, column=0, sticky="w", padx=15, pady=5)
entrada_nombre = tk.Entry(ventana, width=35)
entrada_nombre.grid(row=1, column=1, sticky="w", padx=15, pady=5)


etiqueta_correo = tk.Label(ventana, text="Correo:")
etiqueta_correo.grid(row=2, column=0, sticky="w", padx=15, pady=5)
entrada_correo = tk.Entry(ventana, width=35)
entrada_correo.grid(row=2, column=1, sticky="w", padx=15, pady=5)

etiqueta_carrera = tk.Label(ventana, text="Carrera:")
etiqueta_carrera.grid(row=3, column=0, sticky="w", padx=15, pady=5)
combo_carrera = ttk.Combobox(ventana, textvariable=carrera_var, width=32, state="readonly")
combo_carrera["values"] = ("Informatica", "Administracion", "Contabilidad", "Derecho", "Medicina")
combo_carrera.grid(row=3, column=1, sticky="w", padx=15, pady=5)


etiqueta_materias = tk.Label(ventana, text="Materias de interes:")
etiqueta_materias.grid(row=4, column=0, sticky="nw", padx=15, pady=5)
lista_materias = tk.Listbox(ventana, height=5, selectmode=tk.MULTIPLE)
lista_materias.insert(0, "Programacion")
lista_materias.insert(1, "Base de datos")
lista_materias.insert(2, "Redes")
lista_materias.insert(3, "Diseno web")
lista_materias.insert(4, "Matematicas")
lista_materias.grid(row=4, column=1, sticky="w", padx=15, pady=5)


etiqueta_turno = tk.Label(ventana, text="Turno:")
etiqueta_turno.grid(row=5, column=0, sticky="w", padx=15, pady=5)
radio_manana = tk.Radiobutton(ventana, text="Manana", variable=turno_var, value="Manana")
radio_manana.grid(row=5, column=1, sticky="w", padx=15, pady=2)
radio_tarde = tk.Radiobutton(ventana, text="Tarde", variable=turno_var, value="Tarde")
radio_tarde.grid(row=6, column=1, sticky="w", padx=15, pady=2)
radio_noche = tk.Radiobutton(ventana, text="Noche", variable=turno_var, value="Noche")
radio_noche.grid(row=7, column=1, sticky="w", padx=15, pady=2)


check_terminos = tk.Checkbutton(ventana, text="Acepto los terminos y condiciones", variable=terminos_var)
check_terminos.grid(row=8, column=0, columnspan=2, sticky="w", padx=15, pady=5)
check_novedades = tk.Checkbutton(ventana, text="Quiero recibir novedades", variable=novedades_var)
check_novedades.grid(row=9, column=0, columnspan=2, sticky="w", padx=15, pady=5)


def limpiar():
    entrada_nombre.delete(0, tk.END)
    entrada_correo.delete(0, tk.END)
    combo_carrera.set("")
    lista_materias.selection_clear(0, tk.END)
    turno_var.set("Manana")
    terminos_var.set(False)
    novedades_var.set(False)


def inscribirse():
    nombre = entrada_nombre.get().strip()
    correo = entrada_correo.get().strip()
    carrera = combo_carrera.get()
    materias = [lista_materias.get(i) for i in lista_materias.curselection()]
    turno = turno_var.get()

    if nombre == "":
        messagebox.showwarning("Falta el nombre", "Escribe tu nombre completo.")
        return
    if correo == "" or "@" not in correo:
        messagebox.showwarning("Correo no valido", "Escribe un correo valido con @.")
        return
    if carrera == "":
        messagebox.showwarning("Falta la carrera", "Elige una carrera.")
        return
    if len(materias) == 0:
        messagebox.showwarning("Falta la materia", "Elige al menos una materia.")
        return
    if terminos_var.get() == False:
        messagebox.showwarning("Faltan los terminos", "Debes aceptar los terminos.")
        return

    if novedades_var.get():
        novedades = "Si"
    else:
        novedades = "No"

    resumen = "Nombre: " + nombre + "\n"
    resumen = resumen + "Correo: " + correo + "\n"
    resumen = resumen + "Carrera: " + carrera + "\n"
    resumen = resumen + "Materias: " + ", ".join(materias) + "\n"
    resumen = resumen + "Turno: " + turno + "\n"
    resumen = resumen + "Novedades: " + novedades + "\n\n"
    resumen = resumen + "Confirmas la inscripcion?"

    respuesta = messagebox.askyesno("Confirmar inscripcion", resumen)
    if respuesta:
        messagebox.showinfo("Inscripcion registrada", "Tu inscripcion fue registrada correctamente.")


# Botones
boton_inscribirse = tk.Button(ventana, text="Inscribirse", command=inscribirse)
boton_inscribirse.grid(row=10, column=0, padx=15, pady=15, sticky="ew")
boton_limpiar = tk.Button(ventana, text="Limpiar", command=limpiar)
boton_limpiar.grid(row=10, column=1, padx=15, pady=15, sticky="ew")

ventana.mainloop()
