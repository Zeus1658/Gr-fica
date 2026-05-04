import customtkinter as ctk
import matplotlib.pyplot as plt
import numpy as np

# Función de la gráfica
def graficar():
    # Pendiente
    m = entry_m.get()
    # Ordenada al origen
    b = entry_b.get()

    try:
        # Convertir a números
        m = float(m)
        b = float(b)

        # Limpiar la figura completa para que no se encimen
        plt.clf()

        # Rango de la gráfica
        x = np.linspace(-100, 100)
        
        # Ecuación de la recta
        y = (m * x) + b
        
        plt.plot(x, y, label=f"f(x) = {m}x + {b}", color='blue')
        
        # Formato del plano
        plt.axhline(0, color='black')
        plt.axvline(0, color='black')
        plt.grid(True, linestyle='--', alpha=0.6)
        
        plt.xlim(-100, 100)
        plt.ylim(-100, 100)
        
        plt.title("Gráfica de la función")
        plt.legend()

        # Mostrar la gráfica
        plt.show()

    except ValueError:
        # Si los datos son incorrectos, no grafica
        print("Error: Ingresa solo números en los campos.")

# Ventana principal
root = ctk.CTk()
root.title("Grafica lineal")
root.geometry("400x350")
root.resizable(False, False)

frame_control = ctk.CTkFrame(root)
frame_control.pack(padx=20, pady=20, fill="both", expand=True)

label_titulo = ctk.CTkLabel(frame_control, text="f(x) = mx + b", font=("Arial", 20, "bold"))
label_titulo.pack(pady=20)

# Pendiente
entry_m = ctk.CTkEntry(frame_control, placeholder_text="Pendiente (m)")
entry_m.pack(pady=10, padx=40, fill="x")

# Ordenada al origen
entry_b = ctk.CTkEntry(frame_control, placeholder_text="Ordenada al origen (b)")
entry_b.pack(pady=10, padx=40, fill="x")

# Botón para graficar
btn_graficar = ctk.CTkButton(frame_control, text="Graficar", command=graficar)
btn_graficar.pack(pady=30, padx=40, fill="x")

root.mainloop()