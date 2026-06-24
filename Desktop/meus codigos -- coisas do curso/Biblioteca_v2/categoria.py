import tkinter as tk
import sqlite3
from tkinter import messagebox, ttk

def conectar(): 
    conn = sqlite3.connect("banco_biblioteca.db") 
    return conn

def cadastro_cat(tela_categorias,tela_cadastros):

    # limpa a tela
    for widget in tela_categorias.winfo_children():
        widget.destroy()
# ---------------------------------------------------------------------------------------------------
    # criação de todos os botões da tela
    titulo1 = tk.Label(tela_categorias,text="Cadastro de Categoria",font=("Arial", 14, "bold"), bg="white")
    titulo1.pack(pady=20)

    texto1= tk.Label(tela_categorias, text="Nome da Categoria:", font=("Arial", 12, "bold"), bg="white")
    texto1.pack(pady=10)

    campo1 = tk.Entry(tela_categorias, width=30)
    campo1.pack(pady=20)
# ---------------------------------------------------------------------------------------------------

    def salvar():
        nome_categoria = campo1.get()
        if not nome_categoria:
            messagebox.showwarning("Aviso!", "Preencha Todos os Campos")

        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO categoria (nome_categoria) VALUES (?)", (nome_categoria,))

        messagebox.showinfo("Sucesso", "Categoria Cadastrada com Sucesso")   

        conn.commit()
        conn.close()

        # limpa o campo depois de ter salvado
        campo1.delete(0, tk.END)

    botao_salvar = tk.Button(tela_categorias, text="SALVAR", width=20, command=salvar , font=("Arial",12,"bold"), bg="lightgreen")
    botao_salvar.pack(pady=20)

    botao_voltar = tk.Button(tela_categorias, text="VOLTAR", width=20, font=("Arial",12,"bold"), command=tela_cadastros.tkraise, bg="crimson")
    botao_voltar.pack(pady=20)