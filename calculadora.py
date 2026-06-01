import tkinter as tk # Acceso al modulo principal de la interfaz
from tkinter import * #Importa tosas las clases y herrameintas que tiene la libreria

#VENTANA PRINCIPAL
ventana=tk.Tk()
ventana.title("CALCULADORA BÁSICA") #Nombre a la ventana
ventana.geometry("450x250") #Tamaño ancho x alto


#FUNCIONES 

def sumar():
    #.get() obtiene el valor y int() lo convierte a entero para la suma
    resultado_num=int(numero1.get()) + int(numero2.get())
    lbl_res.config(text=resultado_num)

def restar():
    #.get() obtiene el valor y int() lo convierte a entero para la suma
    resultado_num=int(numero1.get()) - int(numero2.get())
    lbl_res.config(text=resultado_num)

def multiplicar():
    #.get() obtiene el valor y int() lo convierte a entero para la suma
    resultado_num=int(numero1.get()) * int(numero2.get())
    lbl_res.config(text=resultado_num)

def dividir():
        #.get() obtiene el valor y int() lo convierte a entero para la suma
    resultado_num=int(numero1.get()) / int(numero2.get())
    lbl_res.config(text=resultado_num)

#VARIABLES

numero1=tk.IntVar()
numero2=tk.IntVar()

#INTERFAZ
#Titulo
tk.Label(ventana, text=" OPERACIONES BÁSICAS", font=("Arial",15)).place(x=120,y=20)


#Entrada de exto

tk.Entry(ventana,textvariable=numero1).place(width=130, x=160, y=60)
tk.Entry(ventana,textvariable=numero2).place(width=130, x=160, y=90)

#Botones
tk.Button(ventana,text="SUMA",command=sumar).place(width=80, x=30, y=130)
tk.Button(ventana,text="RESTA",command=sumar).place(width=80, x=130, y=130)
tk.Button(ventana,text="PRODUCTO",command=multiplicar).place(width=80, x=230, y=130)
tk.Button(ventana,text="DIVISIÓN",command=dividir).place(width=80, x=330, y=130)

#Etiqueta de resultado
lbl_res=tk.Label(ventana,text="0", font=("Arial",20),fg="blue")
lbl_res.place(width=100,x=175,y=180)


ventana.mainloop()
