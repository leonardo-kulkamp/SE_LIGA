def calcular_idade():
    try:
        ano_nascimento = int(input("Digite o ano em que você nasceu: "))
        ano_atual = int(input("Digite o ano atual: "))
        idade = ano_atual - ano_nascimento
        
        print(f"\nVocê tem {idade} anos ou você vai completar {idade} anos este ano.") 
    except ValueError:
        print("\nErro: Você não digitou um número válido. Tente de novo.")

def calcular_preco_compras():
    total_compra = 0.0
    
    print("\n### Calculadora de preço das compras ###")
    print("(Digite 0 se quiser sair e verificar o valor total das suas compras.)")
    
    while True:
        try:
            preco_str = input("Digite o preço do produto ou '0' a qualquer momento se você quiser sair: R$ ")
            preco_str = preco_str.replace(',', '.')
            preco = float(preco_str)
           
            if preco == 0:
                break
            if preco < 0:
                print("O preço não pode ser negativo. Tente novamente.")
                continue
                
            total_compra += preco
            print(f"Total: R$ {total_compra:.2f}") 
        except ValueError:
            print("Erro: Digite um número.")

    
    print(f"\n O valor total das compras que você fez é: R$ {total_compra:.2f}")

while True:
    print("\n### Oque você deseja fazer? ###")
    print("1 - Calcular Idade")
    print("2 - Calcular o Preço das Compras")
    print("0 - Sair")
    opcao = input("Escolha oque você quer fazer: ")

    if opcao == "1":
        calcular_idade()
        
    elif opcao == "2":
        calcular_preco_compras()
        
    elif opcao == "0":
        print("Você saiu.")
        break 
        
    else:
        print("\nEssa opção nao existe, escolha outra.")