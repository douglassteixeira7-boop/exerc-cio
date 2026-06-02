# class Conta:
#     def __init__(self, titular, saldo):
#         self.titular = titular
#         self.saldo = saldo

#     def depositar(self, valor):
#         self.saldo += valor

#     def sacar(self, valor):
#         self.saldo -= valor

#     def mostrar_saldo(self):
#         print("Saldo:", self.saldo)


# conta1 = Conta("Douglas", 1000)

# conta1.depositar(500)

# conta1.sacar(200)

# conta1.mostrar_saldo()

# #atv 2

# class Produto:
#     def __init__(self, nome, preco):
#         self.nome = nome
#         self.preco = preco

#     def exibir_dados(self):
#         print("Nome:", self.nome)
#         print("Preço: R$", self.preco)


# produto = Produto("Mouse Gamer", 150)

# produto.exibir_dados()

# #atv 3

# class Aluno:
#     def __init__(self, nome, nota1, nota2):
#         self.nome = nome
#         self.nota1 = nota1
#         self.nota2 = nota2

#     def calcular_media(self):
#         return (self.nota1 + self.nota2) / 2

#     def verificar_situacao(self):
#         if self.calcular_media() >= 7:
#             print("Aprovado")
#         else:
#             print("Reprovado")


# aluno = Aluno("Carlos", 8, 6)

# print("Nome:", aluno.nome)
# print("Média:", aluno.calcular_media())
# aluno.verificar_situacao()
