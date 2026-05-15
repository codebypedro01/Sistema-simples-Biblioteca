from classe.livro import Livro

class Biblioteca:
    def __init__(self):
        # Usa Composição: A biblioteca "tem" uma estante de livros
        self.estante = []

    def adicionar_livro(self, livro):
        self.estante.append(livro)
        print(f"Sucesso: '{livro.titulo}' foi adicionado à biblioteca!")

    def mostrar_acervo(self):
        print("\n--- Acervo da Biblioteca ---")
        if not self.estante:
            print("A biblioteca está vazia.")
        else:
            for livro in self.estante:
                print(livro)