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

