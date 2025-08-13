import tkinter as tk
from tkinter import messagebox

# Simulando a classe Biblioteca com métodos para os livros disponíveis e emprestados
class Biblioteca:
    def __init__(self):
        self.livros_disponiveis = 34
        self.livros_emprestados = 6
        

    def total_livros_disponiveis(self):
        return self.livros_disponiveis

    def total_livros_emprestados(self):
        return self.livros_emprestados

# Função para validar campos e cadastrar livro
def salvar_livro():
    titulo = entry_titulo.get().strip()
    autor = entry_autor.get().strip()
    ano = entry_ano.get().strip()
    quantidade = entry_quantidade.get().strip()

    if not titulo or not autor or not ano or not quantidade:
        messagebox.showerror("Erro", "Por favor, preencha todos os campos.")
        return

    if not ano.isdigit() or not quantidade.isdigit():
        messagebox.showerror("Erro", "Ano e Quantidade devem ser números válidos.")
        return

    # Aqui adicionaria o livro na biblioteca (simulação)
    # Atualizando os totais para teste
    biblioteca.livros_disponiveis += int(quantidade)
    atualizar_status()
    messagebox.showinfo("Sucesso", "Livro cadastrado com sucesso!")

# Função para atualizar o rodapé com os totais
def atualizar_status():
    disponiveis = biblioteca.total_livros_disponiveis()
    emprestados = biblioteca.total_livros_emprestados()
    label_status.config(text=f"Livros disponíveis: {disponiveis} | Livros emprestados: {emprestados}")

# Criando a janela
janela = tk.Tk()
janela.title("Cadastro de Livros")

# Campos do formulário
tk.Label(janela, text="Título:").pack()
entry_titulo = tk.Entry(janela)
entry_titulo.pack()

tk.Label(janela, text="Autor:").pack()
entry_autor = tk.Entry(janela)
entry_autor.pack()

tk.Label(janela, text="Ano:").pack()
entry_ano = tk.Entry(janela)
entry_ano.pack()

tk.Label(janela, text="Quantidade:").pack()
entry_quantidade = tk.Entry(janela)
entry_quantidade.pack()

# Botão salvar
btn_salvar = tk.Button(janela, text="Salvar Livro", command=salvar_livro)
btn_salvar.pack()

# Label rodapé
label_status = tk.Label(janela, text="", bd=1, relief=tk.SUNKEN, anchor=tk.W)
label_status.pack(side=tk.BOTTOM, fill=tk.X)

# Instância da biblioteca
biblioteca = Biblioteca()

# Inicializa o rodapé com os dados
atualizar_status()

janela.mainloop()

