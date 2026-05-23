import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
import json

MENSAJES = {
    "A": "Puño cerrado con el pulgar al costado",
    "B": "Mano abierta con dedos juntos",
    "C": "Forma de la letra C con la mano",
    "D": "Índice levantado, demás dedos juntos",
    "E": "Dedos doblados hacia la palma",
    "F": "Pulgar e índice formando un círculo",
    "G": "Mano horizontal con índice apuntando",
    "H": "Índice y medio extendidos horizontalmente",
    "I": "Meñique levantado",
    "J": "Movimiento en forma de J con el meñique",
    "K": "Índice y medio en forma de V con pulgar",
    "L": "Pulgar e índice formando una L",
    "M": "Tres dedos sobre el pulgar",
    "N": "Dos dedos sobre el pulgar",
    "O": "Forma de círculo con los dedos",
    "P": "Como K pero hacia abajo",
    "Q": "Como G pero hacia abajo",
    "R": "Índice y medio cruzados",
    "S": "Puño cerrado",
    "T": "Pulgar entre índice y medio",
    "U": "Índice y medio juntos hacia arriba",
    "V": "Índice y medio separados (paz)",
    "W": "Tres dedos extendidos",
    "X": "Índice doblado en forma de gancho",
    "Y": "Pulgar y meñique extendidos",
    "Z": "Movimiento en forma de Z con el dedo"
}

class TraductorSenas:
    def __init__(self, root):
        self.root = root
        self.root.title("Traductor Inteligente de Lenguaje de Señas")
        self.root.geometry("1200x750")
        self.root.config(bg="#0f172a")

        self.historial = []

        titulo = tk.Label(
            root,
            text="TRADUCTOR INTELIGENTE DE SEÑAS",
            font=("Segoe UI", 24, "bold"),
            bg="#0f172a",
            fg="white"
        )
        titulo.pack(pady=20)

        self.entrada = tk.Entry(
            root,
            font=("Segoe UI", 16),
            width=40
        )
        self.entrada.pack(pady=10, ipady=10)

        frame_botones = tk.Frame(root, bg="#0f172a")
        frame_botones.pack()

        tk.Button(
            frame_botones,
            text="Traducir",
            command=self.traducir,
            bg="#22c55e",
            fg="white",
            font=("Segoe UI", 12, "bold")
        ).pack(side="left", padx=5)

        tk.Button(
            frame_botones,
            text="Limpiar",
            command=self.limpiar,
            bg="#ef4444",
            fg="white",
            font=("Segoe UI", 12, "bold")
        ).pack(side="left", padx=5)

        self.salida = tk.Text(
            root,
            width=80,
            height=25,
            font=("Consolas", 12)
        )
        self.salida.pack(pady=20)

    def traducir(self):
        texto = self.entrada.get().upper()
        resultado = ""

        for letra in texto:
            if letra in MENSAJES:
                resultado += f"{letra} -> {MENSAJES[letra]}\n"
            elif letra == " ":
                resultado += "\n"
            else:
                resultado += f"{letra} -> No válido\n"

        self.salida.delete("1.0", tk.END)
        self.salida.insert(tk.END, resultado)

    def limpiar(self):
        self.entrada.delete(0, tk.END)
        self.salida.delete("1.0", tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = TraductorSenas(root)
    root.mainloop()
