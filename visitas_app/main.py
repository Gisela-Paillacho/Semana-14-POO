import tkinter as tk
from servicios.visita_servicio import VisitaServicio
from ui.app_tkinter import AppTkinter

def main():
    root = tk.Tk()

    servicio = VisitaServicio()  # SE CREA EL SERVICIO
    app = AppTkinter(root, servicio)  # SE INYECTA EN LA UI

    root.mainloop()

if __name__ == "__main__":
    main()