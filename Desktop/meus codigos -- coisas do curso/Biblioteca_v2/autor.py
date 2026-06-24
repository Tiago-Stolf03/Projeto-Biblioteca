import tkinter as tk
import sqlite3
from tkinter import messagebox, ttk

def conectar(): 
    conn = sqlite3.connect("banco_biblioteca.db") 
    return conn

def cadastro_autor(tela_autores,tela_cadastros):

    # limpa a tela
    for widget in tela_autores.winfo_children():
        widget.destroy()
# ---------------------------------------------------------------------------------------------------
    # criação de todos os botões da tela
    titulo1 = tk.Label(tela_autores,text="Cadastro de Autor",font=("Arial", 14, "bold"), bg="white")
    titulo1.pack(pady=20)

    texto1= tk.Label(tela_autores, text="Nome do Autor:", font=("Arial", 12, "bold"), bg="white")
    texto1.pack(pady=10)

    campo1 = tk.Entry(tela_autores, width=30)
    campo1.pack(pady=20)
# ---------------------------------------------------------------------------------------------------
    def salvar():
        nome_autor = campo1.get()
        if not nome_autor:
            messagebox.showwarning("Aviso!", "Preencha Todos os Campos")

        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO autor (nome_autor) VALUES (?)", (nome_autor,))

        messagebox.showinfo("Sucesso", "Autor Cadastrado com Sucesso")   

        conn.commit()
        conn.close()

        # limpa o campo depois de ter salvado
        campo1.delete(0, tk.END)

    botao_salvar = tk.Button(tela_autores, text="SALVAR", width=20, command=salvar , font=("Arial",12,"bold"), bg="lightgreen")
    botao_salvar.pack(pady=20)

    botao_voltar = tk.Button(tela_autores, text="VOLTAR", width=20, font=("Arial",12,"bold"), command=tela_cadastros.tkraise, bg="crimson")
    botao_voltar.pack(pady=20)