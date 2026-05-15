from classe.livro import Livro
from classe.biblioteca import Biblioteca

def main():
    print("--- INICIANDO O SISTEMA DA BIBLIOTECA ---\n")

    # 1. Testando a criação da Biblioteca
    minha_biblioteca = Biblioteca()

    livro1 = Livro("Harry Potter e a Pedra Filosofal", "J.K. Rowling", 1997)
    livro2 = Livro("Harry Potter e a Câmara Secreta", "J.K. Rowling", 1998)
    livro3 = Livro("Pai Rico, Pai Pobre", "Robert Kiyosaki", 1997)

    print(">> Adicionando livros na estante...")
    minha_biblioteca.adicionar_livro(livro1)
    minha_biblioteca.adicionar_livro(livro2)
    minha_biblioteca.adicionar_livro(livro3)

    minha_biblioteca.mostrar_acervo()

    print("\n--- TESTANDO EMPRÉSTIMOS ---")
    print(f">> Tentando emprestar: '{livro1.titulo}'")
    sucesso_emprestimo = livro1.emprestar_livro()

    if sucesso_emprestimo:
        print("Empréstimo realizado com sucesso!")
    else:
        print("O livro não está disponível.")

    print(f">> Tentando emprestar '{livro1.titulo}' NOVAMENTE (deve falhar)...")
    sucesso_emprestimo2 = livro1.emprestar_livro()

    if sucesso_emprestimo2:
        print("Empréstimo realizado com sucesso!")
    else:
        print("Falha: O livro já está emprestado e não está disponível.")

    print("\n--- TESTANDO BUSCA POR ANO (Método Estático) ---")
    ano_busca = 1997
    print(f">> Buscando livros disponíveis do ano {ano_busca}...")

    livros_encontrados = Livro.verificar_disponibilidade(ano_busca)

    if livros_encontrados:
        for livro in livros_encontrados:
            print(f"- Encontrado: {livro.titulo}")
    else:
        print("- Nenhum livro disponível encontrado para este ano.")

    print("\n--- TESTANDO DEVOLUÇÃO ---")
    print(f">> Devolvendo o livro: '{livro1.titulo}'...")
    livro1.devolver_livro()
    print("Livro devolvido com sucesso!")

    print("\n>> Buscando livros disponíveis de 1997 APÓS a devolução...")
    livros_encontrados_novamente = Livro.verificar_disponibilidade(ano_busca)

    if livros_encontrados_novamente:
        for livro in livros_encontrados_novamente:
            print(f"- Encontrado: {livro.titulo}")

    print("\n--- FIM DOS TESTES ---")


if __name__ == "__main__":
    main()