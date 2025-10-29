from tkinter import Tk, Label, Entry, Button, Frame, messagebox
import tkinter.font as tkFont

def procesar_datos():
    """Funcion que se ejecuta al presionar los botones de accion."""
    datos_recibidos = {
        "Nombre": campo_1.get(),
        "Email": campo_2.get(),
        "Campo 3": campo_3.get(),
        "Campo 4": campo_4.get(),
        "Campo 5": campo_5.get()
    }

    print("-" * 30)
    print("Datos del Formulario Recibidos: ")
    for key, value in datos_recibidos.items():
        print(f"{key}. {value}")
    print("-" * 30)    

    messagebox.showinfo("Proceso completo", "Datos procesados y mostrados en la consola")

def limpiar_campos():
    """Función para limpiar todos los campos del formulario"""
    campo_1.delete(0, "end")
    campo_2.delete(0, "end")
    campo_3.delete(0, "end")
    campo_4.delete(0, "end")
    campo_5.delete(0, "end")
    messagebox.showinfo("Limpieza", "Campos del formulario limpiados.")

root = Tk()   
root.title("Formulario de Registro (Tkinter)")
root.geometry("650x750")
root.config(bg= "#066641")
root.resizable(True, True)

titulo_font = tkFont.Font(family="Helvetica", size=16, weight="bold")
label_font = tkFont.Font(family="Helvetica", size=10)

main_frame = Frame(root, padx=20, pady=20, bg= "#CCE2E4", bd=2, relief="groove")
main_frame.pack(padx=20, pady=20, fill="both", expand=True)

Label(main_frame, text="Registro de Información", font=titulo_font, bg= "#CCE2E4").pack(pady=10)

Label(main_frame, text="Nombre Completo:", font=label_font, bg= "#CCE2E4", ancho='w').pack(fill='x', pady=(10, 0))
campo_1 = Entry(main_frame, width=-0, bd=2, relief="solid")
campo_1.pack(fill='x', pady=5)

Label(main_frame, text="Correo Electrónico:", font=label_font, bg= "#CCE2E4", ancho='w').pack(fill='x', pady=(10, 0))
campo_2 = Entry(main_frame, width=-0, bd=2, relief="solid")
campo_2.pack(fill='x', pady=5)

Label(main_frame, text="Teléfono:", font=label_font, bg= "#CCE2E4", ancho='w').pack(fill='x', pady=(10, 0))
campo_3 = Entry(main_frame, width=-0, bd=2, relief="solid")
campo_3.pack(fill='x', pady=5)

Label(main_frame, text="Dirección:", font=label_font, bg= "#CCE2E4", ancho='w').pack(fill='x', pady=(10, 0))
campo_4 = Entry(main_frame, width=-0, bd=2, relief="solid")
campo_4.pack(fill='x', pady=5)

Label(main_frame, text="Comentarios Adicionales:", font=label_font, bg= "#CCE2E4", ancho='w').pack(fill='x', pady=(10, 0))
campo_5 = Entry(main_frame, width=-0, bd=2, relief="solid")
campo_5.pack(fill='x', pady=5)

button_frame = Frame(main_frame, bg= "#CCE2E4")
button_frame.pack(pady=20)

Button(button_frame, text="Guardar datos", command=procesar_datos, bg= "#007863", fg="white", font=label_font, padx=10, pady=5, relief="raised").pack(side="left", padx=5)

Button(button_frame, text="Limpiar campos", command=procesar_datos, bg= "#008D8C", fg="white", font=label_font, padx=10, pady=5, relief="raised").pack(side="left", padx=5)

Button(button_frame, text="Enviar Formulario", command=procesar_datos, bg= "#007476", fg="white", font=label_font, padx=10, pady=5, relief="raised").pack(side="left", padx=5)

Button(button_frame, text="Cerrar", command=procesar_datos, bg= "#008080", fg="white", font=label_font, padx=10, pady=5, relief="raised").pack(side="left", padx=5)

root.mainloop()