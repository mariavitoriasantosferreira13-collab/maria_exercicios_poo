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


class Professor:
    def __init__(self, nome, disciplina):
        self.nome = nome
        self.disciplina = disciplina

    def lecionar(self):
        return(f"O professor: {self.nome}, ministra a disciplia: {self.disciplina}")
    
professor1 = Professor("Carlos", "Artes")
print(professor1.lecionar())



class Turma:
    def __init__(self):
        self.alunos = []

    def adicionar_alunos(self, nome):
        self.alunos.append(nome)

    def listar_alunos(self):
        print("Lista de alunos:")
        print(self.alunos)

turma1 = Turma()
turma1.adicionar_alunos("Maria")
turma1.adicionar_alunos("Lucas")
turma1.adicionar_alunos("Pedro")
turma1.listar_alunos()
