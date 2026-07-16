import os
import tkinter as tk
from dotenv import load_dotenv

# Leer las variables de entorno
load_dotenv()

print("APP_USER:", os.getenv("APP_USER"))
print("APP_PASSWORD:", os.getenv("APP_PASSWORD"))

APP_USER = os.getenv("APP_USER")
APP_PASSWORD = os.getenv("APP_PASSWORD")



# Capturar credenciales

def capturar_credenciales():
    usuario = entrada_usuario.get()
    password = entrada_password.get()
    validar_credenciales(usuario, password)




# Validar credenciales


def validar_credenciales(usuario, password):

    if usuario == APP_USER and password == APP_PASSWORD:
        mostrar_mensaje("Acceso correcto", "green")
    else:
        mostrar_mensaje("Usuario o contraseña incorrectos", "red")




# Función 3
# Mostrar mensaje


def mostrar_mensaje(texto, color):
    etiqueta_resultado.config(
        text=texto,
        fg=color
    )



# Ventana principal



ventana = tk.Tk()
ventana.title("Validar Credenciales")
ventana.geometry("350x250")


# Usuario
tk.Label(
    ventana,
    text="Usuario:"
).pack(pady=5)

entrada_usuario = tk.Entry(ventana)
entrada_usuario.pack()


# Contraseña
tk.Label(
    ventana,
    text="Contraseña:"
).pack(pady=5)

entrada_password = tk.Entry(
    ventana,
    show="*"
)
entrada_password.pack()


# Botón
tk.Button(
    ventana,
    text="Validar",
    command=capturar_credenciales
).pack(pady=15)


# Mensaje
etiqueta_resultado = tk.Label(
    ventana,
    text="",
    font=("Arial", 12)
)
etiqueta_resultado.pack()

ventana.mainloop()