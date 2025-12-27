import tkinter as tk
from tkinter import messagebox

def calcular(operacao):
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())

        if operacao == "soma":
            resultado = int(num1 + num2)
            resultado_label.config(text=f"A soma é: {resultado}")
        elif operacao == "subtracao":
            resultado = int(num1 - num2)
            resultado_label.config(text=f"A subtração é: {resultado}")
        elif operacao == "multiplicacao":
            resultado = int(num1 * num2)
            resultado_label.config(text=f"A multiplicação é: {resultado}")
        elif operacao == "divisao":
            if num2 != 0:
                resultado = int(num1 / num2)
                resultado_label.config(text=f"A divisão é: {resultado}")
            else:
                messagebox.showerror("Erro", "Não é possível dividir por zero.")
                resultado_label.config(text="")
    except ValueError:
        messagebox.showerror("Erro", "Digite apenas números válidos.")
        resultado_label.config(text="")

def limpar():
    entry_num1.delete(0, tk.END)
    entry_num2.delete(0, tk.END)
    resultado_label.config(text="")

# Interface
janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("300x320")
janela.resizable(False, False)

# Título
titulo = tk.Label(janela, text="Calculadora", font=("Helvetica", 16))
titulo.pack(pady=10)

# Entrada dos números
frame_inputs = tk.Frame(janela)
frame_inputs.pack(pady=10)

tk.Label(frame_inputs, text="1º Número:").grid(row=0, column=0, sticky="w")
entry_num1 = tk.Entry(frame_inputs, width=15)
entry_num1.grid(row=0, column=1)

tk.Label(frame_inputs, text="2º Número:").grid(row=1, column=0, sticky="w")
entry_num2 = tk.Entry(frame_inputs, width=15)
entry_num2.grid(row=1, column=1)

# Botões das operações
frame_botoes = tk.Frame(janela)
frame_botoes.pack(pady=15)

tk.Button(frame_botoes, text="Soma", width=12, command=lambda: calcular("soma")).grid(row=0, column=0, padx=5, pady=5)
tk.Button(frame_botoes, text="Subtração", width=12, command=lambda: calcular("subtracao")).grid(row=0, column=1, padx=5, pady=5)
tk.Button(frame_botoes, text="Multiplicação", width=12, command=lambda: calcular("multiplicacao")).grid(row=1, column=0, padx=5, pady=5)
tk.Button(frame_botoes, text="Divisão", width=12, command=lambda: calcular("divisao")).grid(row=1, column=1, padx=5, pady=5)

# Resultado
resultado_label = tk.Label(janela, text="", font=("Helvetica", 12))
resultado_label.pack(pady=10)

# Botão de limpar
tk.Button(janela, text="Limpar", width=15, command=limpar).pack()

# Executar interface
janela.mainloop()