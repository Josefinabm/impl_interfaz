import tkinter as tk
from tkinter import ttk, messagebox

# Importar figuras
from figuras.circulo import Circulo
from figuras.cuadrado import Cuadrado
from figuras.rectangulo import Rectangulo
from figuras.triangulo import Triangulo
from figuras.rombo import Rombo
from figuras.trapecio import Trapecio
from figuras.pentagono import Pentagono
from figuras.hexagono import Hexagono
from figuras.octagono import Octagono

# Diccionario con clases y cantidad de parámetros que necesitan
FIGURAS = {
    "Círculo": (Circulo, ["Radio"]),
    "Cuadrado": (Cuadrado, ["Lado"]),
    "Rectángulo": (Rectangulo, ["Base", "Altura"]),
    "Triángulo": (Triangulo, ["Lado"]),
    "Rombo": (Rombo, ["Diagonal mayor", "Diagonal menor", "Lado"]),
    "Trapecio": (Trapecio, ["Base mayor", "Base menor", "Altura", "Lado"]),
    "Pentágono": (Pentagono, ["Lado"]),
    "Hexágono": (Hexagono, ["Lado"]),
    "Octágono": (Octagono, ["Lado"])
}

# Ventana principal
root = tk.Tk()
root.title("Calculadora de Figuras")
root.geometry("400x400")

# Variables
figura_var = tk.StringVar()
entradas_vars = [tk.StringVar() for _ in range(4)]

# Función para actualizar las etiquetas de entrada según la figura
def actualizar_entradas(event=None):
    _, etiquetas = FIGURAS[figura_var.get()]
    for i, var in enumerate(entradas_vars):
        entry_labels[i].config(text=etiquetas[i] if i < len(etiquetas) else "")
        entry_fields[i].pack() if i < len(etiquetas) else entry_fields[i].pack_forget()
        entry_labels[i].pack() if i < len(etiquetas) else entry_labels[i].pack_forget()
        var.set("")

# Función para calcular área y perímetro
def calcular():
    try:
        clase, etiquetas = FIGURAS[figura_var.get()]
        valores = [float(entradas_vars[i].get()) for i in range(len(etiquetas))]
        figura = clase(*valores)
        resultado.config(text=f"Área: {figura.calcular_area():.2f}\nPerímetro: {figura.calcular_perimetro():.2f}")
    except ValueError as ve:
        messagebox.showerror("Error", f"Entrada inválida: {ve}")
    except Exception as e:
        messagebox.showerror("Error", f"Error inesperado: {e}")

# Widgets
ttk.Label(root, text="Selecciona la figura:").pack(pady=5)
combo_figuras = ttk.Combobox(root, textvariable=figura_var, values=list(FIGURAS.keys()))
combo_figuras.pack()
combo_figuras.current(0)
combo_figuras.bind("<<ComboboxSelected>>", actualizar_entradas)

entry_labels = [ttk.Label(root, text="") for _ in range(4)]
entry_fields = [ttk.Entry(root, textvariable=var) for var in entradas_vars]

actualizar_entradas()  # Inicializa entradas para la figura por defecto

ttk.Button(root, text="Calcular", command=calcular).pack(pady=10)
resultado = ttk.Label(root, text="Área: \nPerímetro: ", font=("Arial", 12))
resultado.pack(pady=10)

root.mainloop()
