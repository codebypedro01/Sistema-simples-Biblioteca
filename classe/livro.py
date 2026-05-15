class Livro:

    todos_os_livros = []

    def __init__(self, titulo, autor, ano_publicacao):
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao
        self.disponivel = True

        Livro.todos_os_livros.append(self)

    def __str__(self):
        status = "Sim" if self.disponivel else "Não"
        return f"Título: {self.titulo} | Autor: {self.autor} | Ano: {self.ano_publicacao} | Disponível: {status}"

    def emprestar_livro(self):
        if self.disponivel:
            self.disponivel = False
            return True
        return False

    def devolver_livro(self):
        self.disponivel = True

    @staticmethod
    def verificar_disponibilidade(ano):
        # Retorna apenas os livros daquele ano específico que estão com disponivel == True
        livros_disponiveis = [livro for livro in Livro.todos_os_livros if
                              livro.ano_publicacao == ano and livro.disponivel]
        return livros_disponiveis