# sistema_bancario.py
# Sistema Bancário completo em Python
# Autor: Cristian Flues (modelo para portfólio)

class Conta:
    def __init__(self, nome, saldo_inicial=0):
        self.nome = nome
        self.saldo = saldo_inicial
        self.extrato = []

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            self.extrato.append(f"Depósito: +R${valor:.2f}")
            print(f"Depósito de R${valor:.2f} realizado com sucesso!")
        else:
            print("Valor de depósito inválido!")

    def sacar(self, valor):
        if valor <= 0:
            print("Valor de saque inválido!")
        elif self.saldo >= valor:
            self.saldo -= valor
            self.extrato.append(f"Saque: -R${valor:.2f}")
            print(f"Saque de R${valor:.2f} realizado com sucesso!")
        else:
            print("Saldo insuficiente!")

    def consultar_saldo(self):
        print(f"Saldo atual de {self.nome}: R${self.saldo:.2f}")

    def imprimir_extrato(self):
        print(f"Extrato da conta de {self.nome}:")
        if self.extrato:
            for item in self.extrato:
                print(f"  {item}")
        else:
            print("  Nenhuma transação realizada.")

class Banco:
    def __init__(self):
        self.contas = {}

    def criar_conta(self, nome, saldo_inicial=0):
        if nome in self.contas:
            print("Conta já existe!")
        else:
            self.contas[nome] = Conta(nome, saldo_inicial)
            print(f"Conta criada para {nome} com saldo inicial de R${saldo_inicial:.2f}")

    def transferir(self, remetente, destinatario, valor):
        if remetente not in self.contas or destinatario not in self.contas:
            print("Uma das contas não existe!")
        else:
            conta_remetente = self.contas[remetente]
            conta_destinatario = self.contas[destinatario]
            if valor > 0 and conta_remetente.saldo >= valor:
                conta_remetente.sacar(valor)
                conta_destinatario.depositar(valor)
                conta_remetente.extrato.append(f"Transferência para {destinatario}: -R${valor:.2f}")
                conta_destinatario.extrato.append(f"Transferência de {remetente}: +R${valor:.2f}")
                print(f"Transferência de R${valor:.2f} de {remetente} para {destinatario} realizada com sucesso!")
            else:
                print("Saldo insuficiente ou valor inválido para transferência!")

# Função para exibir menu
def menu():
    print("\n=== SISTEMA BANCÁRIO ===")
    print("1 - Criar Conta")
    print("2 - Consultar Saldo")
    print("3 - Depositar")
    print("4 - Sacar")
    print("5 - Transferir")
    print("6 - Extrato")
    print("0 - Sair")

def main():
    banco = Banco()
    
    while True:
        menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome do titular: ")
            saldo_inicial = float(input("Saldo inicial: "))
            banco.criar_conta(nome, saldo_inicial)

        elif opcao == "2":
            nome = input("Nome do titular: ")
            if nome in banco.contas:
                banco.contas[nome].consultar_saldo()
            else:
                print("Conta não encontrada!")

        elif opcao == "3":
            nome = input("Nome do titular: ")
            valor = float(input("Valor a depositar: "))
            if nome in banco.contas:
                banco.contas[nome].depositar(valor)
            else:
                print("Conta não encontrada!")

        elif opcao == "4":
            nome = input("Nome do titular: ")
            valor = float(input("Valor a sacar: "))
            if nome in banco.contas:
                banco.contas[nome].sacar(valor)
            else:
                print("Conta não encontrada!")

        elif opcao == "5":
            remetente = input("Conta remetente: ")
            destinatario = input("Conta destinatário: ")
            valor = float(input("Valor a transferir: "))
            banco.transferir(remetente, destinatario, valor)

        elif opcao == "6":
            nome = input("Nome do titular: ")
            if nome in banco.contas:
                banco.contas[nome].imprimir_extrato()
            else:
                print("Conta não encontrada!")

        elif opcao == "0":
            print("Encerrando o sistema. Obrigado!")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main()
