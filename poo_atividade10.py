#exercício 1
def lin():
    print("-" *40)

class pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
    
    def exibir(self):
        print(f"Meu nome é: {self.nome}, e minha idade é: {self.idade} anos.")
    
apresentar = pessoa("Maria", 17)
apresentar.exibir()

lin()

#exercício 1.10
class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depsitar(self, valor):
        self.valor += valor
   
    
    def exibir_saldo(self):
        print(f"Nome: {self.titular}, Saldo: {self.saldo: .2f} ")

pessoa = ContaBancaria("Maria", 300)
pessoa.exibir_saldo()

lin()

#exercício 2.10
media = 0
class Aluno:
    def __init__(self, nome, nota1, nota2):
        self.nome = nome
        self.nota1 = nota1
        self.nota2 = nota2
        self.media = media
    
    def calcular_media(self):
     return (self.nota1 + self.nota2)/2

    def situacao(self):
        if self.calcular_media() >= 7:
            return("Aprovado")
        else:
            return("Reprovado")

    def exibir_nota(self):
        return(f"nome: {self.nome}, nota1: {self.nota1}, nota2: {self.nota2}, media:{self.media}")

aluno1 = Aluno("Maria", 9, 8)
aluno1.calcular_media()
print(aluno1.exibir_nota())

lin()

#exercício 3.10
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco
        

    def aplicar_desconto(self, percentual):
        print(f"preço normal do notbook: R${self.preco}")
        desconto = self.preco * (percentual / 100)
        self.preco -= desconto


    def mostrar(self):
        return(f"nome: {self.nome}, preço com o desconto: R${self.preco }")
    
produto1 = Produto("notbook", 3000.00)
produto1.aplicar_desconto(10)
print(produto1.mostrar())

lin()

#exercício 4.10
class Carro:
    def __init__(self, modelo, velocidade):
        self.modelo = modelo
        self.velocidade = 0

    def acelerar(self, valor):
        self.velocidade += valor 

    def frear(self, valor):
        self.velocidade -= valor

    def exibir(self):
        return(f"modelo: {self.modelo}, velocidade atual: {self.velocidade} Km/h")
    
carro1= Carro ("Fiat", 0)
carro1.acelerar(120)
carro1.frear(40)
print(carro1.exibir())


lin()

#exercício 5.10
class Livro:
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

    def detalhes(self):
        print(f"titulo: {self.titulo}, autor: {self.autor}, paginas: {self.paginas}")

    def longo(self):
        if self.paginas > 300:
            return(True)
        else:
            return(False)
        
livro1 = Livro("O pequeno príncipe", "Pierre", 400)
livro1.detalhes()
print(livro1.longo())

lin()

#exercício 6.10
class Filme:
    def __init__(self, titulo, duracao):
        self.titulo = titulo
        self.duracao = duracao

    def longo(self):
        print(f"Título: {self.titulo}, duracao em minutos: {self.duracao} Minutos")

    def eh_longo(self):
        if self.duracao > 120:
            return(True)
        else:
            return(False)
        

filme1 = Filme("Rei Leão", 300)
filme1.longo()
print(filme1.eh_longo())

lin()

#exercício 7.10
class Produto:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

        print(f"O produto: {self.nome}, preco normal: R${self.preco: .2f}, quantidade: {self.quantidade}")

    def valor_total(self):   
       return self.preco * self.quantidade


produto1 = Produto("controle",100, 20)
produto1.valor_total()
print(f"O valor total em estoque : {produto1.valor_total(): .2f}")

lin()

#exercício 8.10
class Professor:
    def __init__(self, nome, disciplina):
        self.nome = nome
        self.disciplina = disciplina

    def lecionar(self):
        return(f"O professor: {self.nome}, ministra a disciplia: {self.disciplina}")
    
professor1 = Professor("Carlos", "Artes")
print(professor1.lecionar())

lin()
#exercício 9.10
class Jogo:
    def __init__(self, nome):
        self.nome = nome
        self.nivel = 1

    def subir_nivel(self):
        self.nivel += 1
    
    def exibir(self):
        return(f"Nível atual: {self.nivel}")


jogo1 = Jogo("carro")
jogo1.subir_nivel()
print(jogo1.exibir())

lin()

#exercício 10.10
class Carro:
    def __init__(self,marca, ano):
        self.marca = marca
        self.ano = ano

    def mostrar_dados(self):
        return(f"Marca: {self.marca}, ano: {self.ano}")

    def calcular_idade(self):
        ano_atual = 2026
        idade = ano_atual - self.ano
        print(f"a idade do carro é: ", idade )

carro1 = Carro("Kia", 2015)
carro1.calcular_idade()
print(carro1.mostrar_dados())

