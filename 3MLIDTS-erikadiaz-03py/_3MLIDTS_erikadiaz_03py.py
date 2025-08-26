
import tkinter as tk
from tkinter import messagebox
def calcular_temps():
    print("calculando")
    if celcius_entry.get() or farenheit_entry.get() or kelvin_entry.get():
       # print("se cumple la condicional")
        try:
            if celcius_entry.get():
                ce= float(celcius_entry.get())
                fa = (ce * 9/5)+32
                kel = ce +273.15
                farenheit_entry.delete(0,tk.END)
                farenheit_entry.insert(0,str(round(fa,2)))
                kelvin_entry.delete(0,tk.END)
                kelvin_entry.insert(0,str(round(kel,2)))
            elif farenheit_entry.get():
                fa = float(farenheit_entry.get())
                ce = ((fa - 32)*5)/9
                kel = ce - 273.15
                celcius_entry.delete(0,tk.END)
                celcius_entry.insert (0,str(round(ce , 2)))
                kelvin_entry.delete(0,tk.END)
                kelvin_entry.insert (0,str(round(kel , 2)))
            elif kelvin_entry.get():
                kel = float(kelvin_entry.get())
                ce = kel + 273.15
                fa = (ce * 9/5)+32
                farenheit_entry.delete(0,tk.END)
                farenheit_entry.insert(0,str(round(fa,2)))
                celcius_entry.delete(0,tk.END)
                celcius_entry.insert (0,str(round(ce , 2)))


        except ValueError:    
            messagebox.showwarning("error","ingrese valores validas para el calculo")
    else:
         messagebox.showwarning("advertencia, ingrese los valores para el calculon de temperatura")   
    
def limpiar():
    print("limpiar")

    celcius_entry.delete(0,tk.END)
    farenheit_entry.delete(0,tk.END)
    kelvin_entry.delete(0,tk.END)
    messagebox.showinfo("limpiar","se borraron los valores de los campos")
#crear ventana 
ventana = tk.Tk()
ventana.title("conversor basica de termperatura")
#etiquetas 
tk.Label(ventana, text="cesius::").grid(row=0,column=0,padx=10,pady=10)
tk.Label(ventana, text="farenheit:").grid(row=1,column=0,padx=10,pady=10)
tk.Label(ventana, text="kelvin").grid(row=2,column=0,padx=10,pady=10)
#entradas 
celcius_entry = tk.Entry(ventana)
farenheit_entry = tk.Entry(ventana)
kelvin_entry= tk.Entry(ventana)

celcius_entry.grid(row=0,column=1,padx=10,pady=10)
farenheit_entry.grid(row=1,column=1,padx=10,pady=10)
kelvin_entry.grid(row=2,column=1,padx=10,pady=10)
#botones
btn_calcular=tk.Button(ventana,text="calcular",command=calcular_temps)
btn_limpiar=tk.Button(ventana,text="limpiar",command=limpiar)

btn_calcular.grid(row=3,column=0,columnspan=2,pady=10)
btn_limpiar.grid(row=4,column=0,columnspan=2,pady=10)

#ejecucion de ventana
ventana.mainloop()
