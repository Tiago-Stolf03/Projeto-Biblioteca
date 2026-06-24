import tkinter as tk
import categoria
import autor
import livro
# -------------------------------------------------------------------------------------------------------
# tela principal
tela_inicial = tk.Tk()
tela_inicial.title("Biblioteca")
tela_inicial.geometry("1200x600")
tela_inicial.state("zoomed")

# cabeçalho (fixo em todas as telas)
cabecalho = tk.Frame(tela_inicial, height=80, bg="lightgreen")
cabecalho.place(x=0, y=0, relwidth=1)

# container ocupando a tela principal
container1 = tk.Frame(tela_inicial)
container1.place(x=0, y=80, relwidth=1, relheight=1, height=-80)

# criação dos frames
tela1 = tk.Frame(container1, bg="white") # tela menu inicial 
tela_cadastros = tk.Frame(container1, bg="white") #tela menu de cadastros
tela_categorias= tk.Frame(container1, bg="white") #tela de cadastro de categoria
tela_autores = tk.Frame(container1, bg="white") #tela de cadastro de autor
tela_livros = tk.Frame(container1, bg="white") #tela de cadastro de livro

# posiciona as telas nas mesmas posições (uma sobrepõe a outra)
for tela in (tela1,tela_cadastros,tela_categorias,tela_autores,tela_livros):
    tela.place(relwidth=1.0, relheight=1.0)

# texto do cabeçalho
titulo1 = tk.Label(cabecalho, text="Sistema de Biblioteca", font=("Arial",16,"bold"), bg="lightgreen", fg="black")
titulo1.pack(pady=20)
# --------------------------------------------------------------------------------------------------------
# TELA 1 - TELA INICIAL

# COMPONENTES TELA 1 
text1 = tk.Label(tela1, text="Menu Principal", font=("Arial",14,"bold"), bg="white", fg="black")
text1.pack(pady=20)

botao_cad= tk.Button(tela1, text="Abrir Cadastros", width=20, font=("Arial",12,"bold"), command=tela_cadastros.tkraise)
botao_cad.pack(pady=20)

botao_sair = tk.Button(tela1, text="SAIR", font=("Arial",12,"bold"), width=20 , bg="crimson", command=tela_inicial.destroy)
botao_sair.pack(pady=20)

# ---------------------------------------------------------------------------------------------------------
# TELA 2 - TELA DE CADASTROS

# COMPONENTES TELA 2
text2 = tk.Label(tela_cadastros, text="Menu de Cadastros", font=("Arial",14,"bold"), bg="white")
text2.pack(pady=20)

botao_cat= tk.Button(tela_cadastros, text="CADASTRAR CATEGORIA", width=25, font=("Arial",12,"bold"), command=lambda: [ categoria.cadastro_cat(tela_categorias, tela_cadastros), tela_categorias.tkraise()  ]  )
botao_cat.pack(pady=20)

botao_autor = tk.Button(tela_cadastros, text="CADASTRAR AUTOR", width=25, font=("Arial",12,"bold"), command=lambda: [autor.cadastro_autor(tela_autores,tela_cadastros), tela_autores.tkraise()  ]  )
botao_autor.pack(pady=20)

botao_livro = tk.Button(tela_cadastros, text="CADASTRAR LIVRO", width=25, font=("Arial",12,"bold"), command=lambda:[livro.cadastro_livro(tela_livros,tela_cadastros), tela_livros.tkraise()  ]  )
botao_livro.pack(pady=20)

botao_voltar_tela1 = tk.Button(tela_cadastros, text="VOLTAR", width=20, font=("Arial",12,"bold"), command=tela1.tkraise, bg="crimson")
botao_voltar_tela1.pack(pady=20)

# ---------------------------------------------------------------------------------------------------------
# começa na tela 1
tela1.tkraise()

# inicia o programa
tela_inicial.mainloop()