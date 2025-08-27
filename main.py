# Sistema Bancário:

VALORMAXIMOPORSAQUE = 500
LIMITESAQUES = 3
saldo = 0
extrato = ""
numerosaques = 0

menu = """

[1] Depositar
[2] Sacar
[3] Extrato
[4] Sair

=> """

while True:

    opcao = input(menu)

    if opcao == "1":
        valor = float(input("Informe o valor do depósito: "))
        if valor > 0:
            saldo += valor
            extrato += f"Depósito: R$ {valor:.2f}\n"
        else:
            print("ERRO: O valor informado é Inválido!")

    elif opcao == "2":
        valor = float(input("Informe o valor do saque: "))
        excedeusaldo = valor > saldo
        excedeulimite = valor > VALORMAXIMOPORSAQUE
        excedeusaques = numerosaques >= LIMITESAQUES
        if excedeusaldo:
            print("ERRO: Você não tem saldo suficiente.")
        elif excedeulimite:
            print("ERRO: O valor do saque excede o limite.")
        elif excedeusaques:
            print("ERRO: Número máximo de saques excedido.")
        elif valor > 0:
            saldo -= valor
            extrato += f"Saque: R$ {valor:.2f}\n"
            numerosaques += 1
        else:
            print("ERRO: O valor informado é Inválido!")
    
    elif opcao == "3":
        print("\nEXTRATO:\n")
        print("Não foram realizadas movimentações." if not extrato else extrato)
        print(f"\nSaldo: R$ {saldo:.2f}")
            
    elif opcao == "4":
        print("Saindo do sistema...")
        break

    else:
        print("ERRO: Operação inválida, por favor selecione novamente a operação desejada.")