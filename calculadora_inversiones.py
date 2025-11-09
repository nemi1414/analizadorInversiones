import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext

def calcular_inversiones():
    try:
        # Obtener valores de los campos de entrada
        nacion = [
            float(entry_nacion_2022.get()),
            float(entry_nacion_2023.get()),
            float(entry_nacion_2024.get())
        ]
        provincia = [
            float(entry_provincia_2022.get()),
            float(entry_provincia_2023.get()),
            float(entry_provincia_2024.get())
        ]
        hipotecario = [
            float(entry_hipotecario_2022.get()),
            float(entry_hipotecario_2023.get()),
            float(entry_hipotecario_2024.get())
        ]
        
        # Calcular promedios
        promedio_nacion = sum(nacion) / len(nacion)
        promedio_provincia = sum(provincia) / len(provincia)
        promedio_hipotecario = sum(hipotecario) / len(hipotecario)
        
        valor_inicial = 850000
        
        # Limpiar área de resultados
        text_resultados.config(state='normal')
        text_resultados.delete(1.0, tk.END)
        
        # Mostrar promedios
        text_resultados.insert(tk.END, "="*70 + "\n")
        text_resultados.insert(tk.END, "TASAS PROMEDIO\n")
        text_resultados.insert(tk.END, "="*70 + "\n")
        text_resultados.insert(tk.END, f"Tasa promedio Banco Nación: {promedio_nacion:.2f}%\n")
        text_resultados.insert(tk.END, f"Tasa promedio Banco Provincia: {promedio_provincia:.2f}%\n")
        text_resultados.insert(tk.END, f"Tasa promedio Banco Hipotecario: {promedio_hipotecario:.2f}%\n")
        
        # INVERSIÓN ANUAL
        inversion_por_un_anio_nacion = valor_inicial * (1 + promedio_nacion / 100)
        inversion_por_un_anio_provincia = valor_inicial * (1 + promedio_provincia / 100)
        inversion_por_un_anio_hipotecario = valor_inicial * (1 + promedio_hipotecario / 100)
        
        rendimiento_anual_nacion = inversion_por_un_anio_nacion - valor_inicial
        rendimiento_anual_provincia = inversion_por_un_anio_provincia - valor_inicial
        rendimiento_anual_hipotecario = inversion_por_un_anio_hipotecario - valor_inicial
        
        text_resultados.insert(tk.END, "\n" + "="*70 + "\n")
        text_resultados.insert(tk.END, "INVERSIÓN POR UN AÑO COMPLETO\n")
        text_resultados.insert(tk.END, "="*70 + "\n")
        text_resultados.insert(tk.END, f"Banco Nación:\n")
        text_resultados.insert(tk.END, f"  Monto final: ${inversion_por_un_anio_nacion:,.2f}\n")
        text_resultados.insert(tk.END, f"  Rendimiento: ${rendimiento_anual_nacion:,.2f}\n\n")
        text_resultados.insert(tk.END, f"Banco Provincia:\n")
        text_resultados.insert(tk.END, f"  Monto final: ${inversion_por_un_anio_provincia:,.2f}\n")
        text_resultados.insert(tk.END, f"  Rendimiento: ${rendimiento_anual_provincia:,.2f}\n\n")
        text_resultados.insert(tk.END, f"Banco Hipotecario:\n")
        text_resultados.insert(tk.END, f"  Monto final: ${inversion_por_un_anio_hipotecario:,.2f}\n")
        text_resultados.insert(tk.END, f"  Rendimiento: ${rendimiento_anual_hipotecario:,.2f}\n")
        
        inversion_anual_mas_conveniente = max(
            ("Banco Nación", inversion_por_un_anio_nacion, rendimiento_anual_nacion),
            ("Banco Provincia", inversion_por_un_anio_provincia, rendimiento_anual_provincia),
            ("Banco Hipotecario", inversion_por_un_anio_hipotecario, rendimiento_anual_hipotecario),
            key=lambda x: x[1]
        )
        
        text_resultados.insert(tk.END, f"\n>> Más conveniente: {inversion_anual_mas_conveniente[0]} con rendimiento de ${inversion_anual_mas_conveniente[2]:,.2f}\n")
        
        # INVERSIÓN TRIMESTRAL
        inversion_por_trimestres_nacion = valor_inicial * (1 + promedio_nacion / 100 / 4) ** 4
        inversion_por_trimestres_provincia = valor_inicial * (1 + promedio_provincia / 100 / 4) ** 4
        inversion_por_trimestres_hipotecario = valor_inicial * (1 + promedio_hipotecario / 100 / 4) ** 4
        
        rendimiento_trimestral_nacion = inversion_por_trimestres_nacion - valor_inicial
        rendimiento_trimestral_provincia = inversion_por_trimestres_provincia - valor_inicial
        rendimiento_trimestral_hipotecario = inversion_por_trimestres_hipotecario - valor_inicial
        
        text_resultados.insert(tk.END, "\n" + "="*70 + "\n")
        text_resultados.insert(tk.END, "INVERSIÓN POR TRIMESTRES\n")
        text_resultados.insert(tk.END, "="*70 + "\n")
        text_resultados.insert(tk.END, f"Banco Nación:\n")
        text_resultados.insert(tk.END, f"  Monto final: ${inversion_por_trimestres_nacion:,.2f}\n")
        text_resultados.insert(tk.END, f"  Rendimiento: ${rendimiento_trimestral_nacion:,.2f}\n\n")
        text_resultados.insert(tk.END, f"Banco Provincia:\n")
        text_resultados.insert(tk.END, f"  Monto final: ${inversion_por_trimestres_provincia:,.2f}\n")
        text_resultados.insert(tk.END, f"  Rendimiento: ${rendimiento_trimestral_provincia:,.2f}\n\n")
        text_resultados.insert(tk.END, f"Banco Hipotecario:\n")
        text_resultados.insert(tk.END, f"  Monto final: ${inversion_por_trimestres_hipotecario:,.2f}\n")
        text_resultados.insert(tk.END, f"  Rendimiento: ${rendimiento_trimestral_hipotecario:,.2f}\n")
        
        inversion_trimestres_mas_conveniente = max(
            ("Banco Nación", inversion_por_trimestres_nacion, rendimiento_trimestral_nacion),
            ("Banco Provincia", inversion_por_trimestres_provincia, rendimiento_trimestral_provincia),
            ("Banco Hipotecario", inversion_por_trimestres_hipotecario, rendimiento_trimestral_hipotecario),
            key=lambda x: x[1]
        )
        
        text_resultados.insert(tk.END, f"\n>> Más conveniente: {inversion_trimestres_mas_conveniente[0]} con rendimiento de ${inversion_trimestres_mas_conveniente[2]:,.2f}\n")
        
        # INVERSIÓN MENSUAL
        inversion_por_meses_nacion = valor_inicial * (1 + promedio_nacion / 100 / 12) ** 12
        inversion_por_meses_provincia = valor_inicial * (1 + promedio_provincia / 100 / 12) ** 12
        inversion_por_meses_hipotecario = valor_inicial * (1 + promedio_hipotecario / 100 / 12) ** 12
        
        rendimiento_mensual_nacion = inversion_por_meses_nacion - valor_inicial
        rendimiento_mensual_provincia = inversion_por_meses_provincia - valor_inicial
        rendimiento_mensual_hipotecario = inversion_por_meses_hipotecario - valor_inicial
        
        text_resultados.insert(tk.END, "\n" + "="*70 + "\n")
        text_resultados.insert(tk.END, "INVERSIÓN POR MESES\n")
        text_resultados.insert(tk.END, "="*70 + "\n")
        text_resultados.insert(tk.END, f"Banco Nación:\n")
        text_resultados.insert(tk.END, f"  Monto final: ${inversion_por_meses_nacion:,.2f}\n")
        text_resultados.insert(tk.END, f"  Rendimiento: ${rendimiento_mensual_nacion:,.2f}\n\n")
        text_resultados.insert(tk.END, f"Banco Provincia:\n")
        text_resultados.insert(tk.END, f"  Monto final: ${inversion_por_meses_provincia:,.2f}\n")
        text_resultados.insert(tk.END, f"  Rendimiento: ${rendimiento_mensual_provincia:,.2f}\n\n")
        text_resultados.insert(tk.END, f"Banco Hipotecario:\n")
        text_resultados.insert(tk.END, f"  Monto final: ${inversion_por_meses_hipotecario:,.2f}\n")
        text_resultados.insert(tk.END, f"  Rendimiento: ${rendimiento_mensual_hipotecario:,.2f}\n")
        
        inversion_meses_mas_conveniente = max(
            ("Banco Nación", inversion_por_meses_nacion, rendimiento_mensual_nacion),   
            ("Banco Provincia", inversion_por_meses_provincia, rendimiento_mensual_provincia),
            ("Banco Hipotecario", inversion_por_meses_hipotecario, rendimiento_mensual_hipotecario),
            key=lambda x: x[1]
        )
        
        text_resultados.insert(tk.END, f"\n>> Más conveniente: {inversion_meses_mas_conveniente[0]} con rendimiento de ${inversion_meses_mas_conveniente[2]:,.2f}\n")
        
        # RECOMENDACIÓN FINAL
        mejor_opcion_general = max(
            ("Inversión anual", inversion_anual_mas_conveniente[0], inversion_anual_mas_conveniente[1], inversion_anual_mas_conveniente[2]),
            ("Inversión trimestral", inversion_trimestres_mas_conveniente[0], inversion_trimestres_mas_conveniente[1], inversion_trimestres_mas_conveniente[2]),
            ("Inversión mensual", inversion_meses_mas_conveniente[0], inversion_meses_mas_conveniente[1], inversion_meses_mas_conveniente[2]),
            key=lambda x: x[2]
        )
        
        text_resultados.insert(tk.END, "\n" + "="*70 + "\n")
        text_resultados.insert(tk.END, "RECOMENDACIÓN FINAL\n")
        text_resultados.insert(tk.END, "="*70 + "\n")
        text_resultados.insert(tk.END, f"Opción más rentable: {mejor_opcion_general[0]}\n")
        text_resultados.insert(tk.END, f"Banco recomendado: {mejor_opcion_general[1]}\n")
        text_resultados.insert(tk.END, f"Monto final: ${mejor_opcion_general[2]:,.2f}\n")
        text_resultados.insert(tk.END, f"Rendimiento total: ${mejor_opcion_general[3]:,.2f}\n")
        text_resultados.insert(tk.END, "="*70 + "\n")
        
        text_resultados.config(state='disabled')
        
    except ValueError:
        messagebox.showerror("Error", "Por favor, ingrese valores numéricos válidos en todos los campos.")

def limpiar_campos():
    entry_nacion_2022.delete(0, tk.END)
    entry_nacion_2023.delete(0, tk.END)
    entry_nacion_2024.delete(0, tk.END)
    entry_provincia_2022.delete(0, tk.END)
    entry_provincia_2023.delete(0, tk.END)
    entry_provincia_2024.delete(0, tk.END)
    entry_hipotecario_2022.delete(0, tk.END)
    entry_hipotecario_2023.delete(0, tk.END)
    entry_hipotecario_2024.delete(0, tk.END)
    text_resultados.config(state='normal')
    text_resultados.delete(1.0, tk.END)
    text_resultados.config(state='disabled')

# Crear ventana principal
root = tk.Tk()
root.title("Calculadora de Inversiones en Plazos Fijos")
root.geometry("900x700")
root.resizable(False, False)

# Frame principal
main_frame = ttk.Frame(root, padding="10")
main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

# Título
titulo = ttk.Label(main_frame, text="Análisis de Inversión en Plazos Fijos", font=("Arial", 16, "bold"))
titulo.grid(row=0, column=0, columnspan=4, pady=10)

subtitulo = ttk.Label(main_frame, text="Capital inicial: $850,000", font=("Arial", 12))
subtitulo.grid(row=1, column=0, columnspan=4, pady=5)

# Frame para ingresar datos
input_frame = ttk.LabelFrame(main_frame, text="Tasas Anuales Históricas (%)", padding="10")
input_frame.grid(row=2, column=0, columnspan=4, pady=10, sticky=(tk.W, tk.E))

# Headers
ttk.Label(input_frame, text="Banco", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=5, pady=5)
ttk.Label(input_frame, text="2022", font=("Arial", 10, "bold")).grid(row=0, column=1, padx=5, pady=5)
ttk.Label(input_frame, text="2023", font=("Arial", 10, "bold")).grid(row=0, column=2, padx=5, pady=5)
ttk.Label(input_frame, text="2024", font=("Arial", 10, "bold")).grid(row=0, column=3, padx=5, pady=5)

# Banco Nación
ttk.Label(input_frame, text="Banco Nación:").grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)
entry_nacion_2022 = ttk.Entry(input_frame, width=15)
entry_nacion_2022.grid(row=1, column=1, padx=5, pady=5)
entry_nacion_2023 = ttk.Entry(input_frame, width=15)
entry_nacion_2023.grid(row=1, column=2, padx=5, pady=5)
entry_nacion_2024 = ttk.Entry(input_frame, width=15)
entry_nacion_2024.grid(row=1, column=3, padx=5, pady=5)

# Banco Provincia
ttk.Label(input_frame, text="Banco Provincia:").grid(row=2, column=0, padx=5, pady=5, sticky=tk.W)
entry_provincia_2022 = ttk.Entry(input_frame, width=15)
entry_provincia_2022.grid(row=2, column=1, padx=5, pady=5)
entry_provincia_2023 = ttk.Entry(input_frame, width=15)
entry_provincia_2023.grid(row=2, column=2, padx=5, pady=5)
entry_provincia_2024 = ttk.Entry(input_frame, width=15)
entry_provincia_2024.grid(row=2, column=3, padx=5, pady=5)

# Banco Hipotecario
ttk.Label(input_frame, text="Banco Hipotecario:").grid(row=3, column=0, padx=5, pady=5, sticky=tk.W)
entry_hipotecario_2022 = ttk.Entry(input_frame, width=15)
entry_hipotecario_2022.grid(row=3, column=1, padx=5, pady=5)
entry_hipotecario_2023 = ttk.Entry(input_frame, width=15)
entry_hipotecario_2023.grid(row=3, column=2, padx=5, pady=5)
entry_hipotecario_2024 = ttk.Entry(input_frame, width=15)
entry_hipotecario_2024.grid(row=3, column=3, padx=5, pady=5)

# Botones
button_frame = ttk.Frame(main_frame)
button_frame.grid(row=3, column=0, columnspan=4, pady=10)

btn_calcular = ttk.Button(button_frame, text="Calcular Inversiones", command=calcular_inversiones)
btn_calcular.grid(row=0, column=0, padx=5)

btn_limpiar = ttk.Button(button_frame, text="Limpiar", command=limpiar_campos)
btn_limpiar.grid(row=0, column=1, padx=5)

# Área de resultados
result_frame = ttk.LabelFrame(main_frame, text="Resultados", padding="10")
result_frame.grid(row=4, column=0, columnspan=4, pady=10, sticky=(tk.W, tk.E, tk.N, tk.S))

text_resultados = scrolledtext.ScrolledText(result_frame, width=100, height=20, state='disabled', font=("Courier", 9))
text_resultados.pack(fill=tk.BOTH, expand=True)

# Iniciar la aplicación
root.mainloop()