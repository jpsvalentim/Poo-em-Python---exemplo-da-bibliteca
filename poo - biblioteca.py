# Classe Livro
class Livro:
    def __init__(self, titulo, autor, ano):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.disponivel = True

    def emprestar(self):
        if self.disponivel:
            self.disponivel = False
            print(f"O livro '{self.titulo}' foi emprestado.")
        else:
            print(f"O livro '{self.titulo}' já está emprestado.")

    def devolver(self):
        if not self.disponivel:
            self.disponivel = True
            print(f"O livro '{self.titulo}' foi devolvido.")
        else:
            print(f"O livro '{self.titulo}' já estava disponível.")

    def __str__(self):
        status = "Disponível" if self.disponivel else "Emprestado"
        return f"{self.titulo} - {self.autor} ({self.ano}) [{status}]"


# Classe Usuário
class Usuario:
    def __init__(self, nome):
        self.nome = nome
        self.livros_emprestados = []

    def pegar_livro(self, livro):
        if livro.disponivel:
            livro.emprestar()
            self.livros_emprestados.append(livro)
        else:
            print(
                f"{self.nome} não pode pegar '{livro.titulo}', pois está emprestado.")

    def devolver_livro(self, livro):
        if livro in self.livros_emprestados:
            livro.devolver()
            self.livros_emprestados.remove(livro)
        else:
            print(f"{self.nome} não tem o livro '{livro.titulo}' emprestado.")

    def listar_livros(self):
        if self.livros_emprestados:
            print(f"📚 {self.nome} pegou:")
            for livro in self.livros_emprestados:
                print(f"   - {livro}")
        else:
            print(f"{self.nome} não tem livros emprestados.")


# Classe Biblioteca
class Biblioteca:
    def __init__(self):
        self.catalogo = []

    def adicionar_livro(self, livro):
        self.catalogo.append(livro)
        print(f"Livro '{livro.titulo}' adicionado à biblioteca.")

    def listar_catalogo(self):
        print("\n📖 Catálogo da Biblioteca:")
        for livro in self.catalogo:
            print(f" - {livro}")


# ==============================
# Testando o sistema
# ==============================

# Criando biblioteca
biblioteca = Biblioteca()

# Criando livros
livro1 = Livro("O Senhor dos Anéis", "J.R.R. Tolkien", 1954)
livro2 = Livro("1984", "George Orwell", 1949)
livro3 = Livro("Python para Iniciantes", "João Pedro", 2025)

# Adicionando livros na biblioteca
biblioteca.adicionar_livro(livro1)
biblioteca.adicionar_livro(livro2)
biblioteca.adicionar_livro(livro3)

biblioteca.listar_catalogo()

# Criando usuários
usuario1 = Usuario("Maria")
usuario2 = Usuario("Carlos")

# Usuários pegando livros
usuario1.pegar_livro(livro1)
usuario2.pegar_livro(livro1)  # já está emprestado

usuario1.listar_livros()
usuario2.listar_livros()

# Devolvendo livro
usuario1.devolver_livro(livro1)
usuario2.pegar_livro(livro1)  # agora Carlos consegue

biblioteca.listar_catalogo()

