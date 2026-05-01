

def sacar(valor):
    print(f"Sacando R$ {valor},00")    
    global saldo
    saldo -= valor
def depositar(valor):
    print(f"Depositando R$ {valor},00")   
    global saldo 
    saldo += valor
def ver_saldo(): 
    global saldo  
    print(f"Saldo: R$ {saldo},00")

agencia = input("Digite sua agencia: ")
conta = input("Digite sua conta: ")
while True:    
    # menu de opções
    print("0 - Depositar")
    print("1 - Saldo")
    print("2 - Extrato")    
    print("3 - Transferência")
    print("4 - Saque")
    print("5 - Sair")
    opcao = int(input("Digite a opção desejada: "))
    match opcao:
        case 0:
            print("Depositar")
            valor = int(input("Digite o valor a ser depositado: "))
            depositar(valor)
        case 1:
            ver_saldo()
        case 2:
            print("Extrato: R$ 1000,00")
        case 3:
            print("Transferência: R$ 100,00")
        case 4:
            print("Sacar")
            valor = int(input("Digite o valor a ser sacado: "))
            sacar(valor)
        case 5:
            print("Sair")
            break
        case _:
            print("Opção inválida")


    