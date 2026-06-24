import tkinter as tk
import sqlite3
from tkinter import messagebox, ttk

def conectar(): 
    conn = sqlite3.connect("banco_biblioteca.db") 
    return conn

def buscar_categoria():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id_categoria, nome_categoria FROM categoria")
    cat = cursor.fetchall()
    conn.close()
    return cat

def buscar_autor():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id_autor, nome_autor FROM autor")
    aut = cursor.fetchall()
    conn.close()
    return aut

# ---------------------------------------------------------------------------------------------
def cadastro_livro(tela_livros,tela_cadastros):
    # limpa a tela
    for widget in tela_livros.winfo_children():
        widget.destroy()

# ------------------------------------------------------------------------------------------------
    # faz uma lista com os valores obtidos no banco de dados
    lista_categoria = buscar_categoria()
    lista_autor = buscar_autor()

    # pega os valores nas posições [1] -- lembrando que começa a contagem a partir do zero 
    categorias_dict = {c[1]: c[0] for c in lista_categoria}
    autores_dict = {a[1]: a[0] for a in lista_autor}

# -----------------------------------------------------------------------------------------------
    # criação de todos os botões da tela
    titulo1 = tk.Label(tela_livros,text="Cadastro de Livro",font=("Arial", 14, "bold"), bg="white")
    titulo1.pack(pady=20)

    texto1= tk.Label(tela_livros, text="Nome do Livro:", font=("Arial", 12, "bold"), bg="white")
    texto1.pack(pady=10)

    campo1 = tk.Entry(tela_livros, width=30)
    campo1.pack(pady=20)

    texto2= tk.Label(tela_livros, text="Selecione a Categoria", font=("Arial", 12, "bold"), bg="white")
    texto2.pack(pady=10)

    campo2 = ttk.Combobox(tela_livros, state="readonly", width=30, values=list( categorias_dict.keys() ) )
    campo2.pack(pady=20)

    texto2= tk.Label(tela_livros, text="Selecione o Autor", font=("Arial", 12, "bold"), bg="white")
    texto2.pack(pady=10)

    campo3 = ttk.Combobox(tela_livros, state="readonly", width=30, values=list( autores_dict.keys() ) )
    campo3.pack(pady=20)
#----------------------------------------------------------------------------------------------- 
    def salvar():
        nome_livro = campo1.get()
        nome_categoria = campo2.get()
        nome_autor = campo3.get()

        # transforma o nome obtido pelo combobox em um id para guardar no bd
        id_categoria = categorias_dict[nome_categoria]
        id_autor = autores_dict[nome_autor]

        if not nome_livro:
            messagebox.showwarning("Aviso!", "Preencha Todos os Campos")
        if not nome_categoria:
            messagebox.showwarning("Aviso!", "Preencha Todos os Campos")
        if not nome_autor:
            messagebox.showwarning("Aviso!", "Preencha Todos os Campos")

        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO livro (nome_livro, id_categoria, id_autor) VALUES (?, ?, ?)", (nome_livro, id_categoria, id_autor,))

        messagebox.showinfo("Sucesso", "Livro Cadastrado com Sucesso")   

        conn.commit()
        conn.close()

        # limpa o campo depois de ter salvado
        campo1.delete(0, tk.END)

    botao_salvar = tk.Button(tela_livros, text="SALVAR", width=20, command=salvar , font=("Arial",12,"bold"), bg="lightgreen")
    botao_salvar.pack(pady=20)

    botao_voltar = tk.Button(tela_livros, text="VOLTAR", width=20, font=("Arial",12,"bold"), command=tela_cadastros.tkraise, bg="crimson")
    botao_voltar.pack(pady=20)