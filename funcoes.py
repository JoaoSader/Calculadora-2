print("Bem vindo, calculadora 2.0 ligada!")

while True:
    
    opcao = int(input("\nO que você deseja fazer:\n[1]Adição\n[2]Subtração\n[3]Multiplicação\n[4]Divisão\n[5]Sair\nSua escolha: "))

   
    if opcao == 5:
        print("Calculadora 2.0 Desligada.")
        break

   
    elif opcao < 1 or opcao > 5:
        print("Opção inválida! Por favor, escolha um número de 1 a 5.")
        continue 

    
    num1 = int(input("Digite seu primeiro número: "))
    num2 = int(input("Digite seu segundo número: "))

    
    if opcao == 1:
        print(f"O resultado dessa soma é: {num1 + num2}")

    elif opcao == 2:
        print(f"O resultado dessa subtração é: {num1 - num2}")

    elif opcao == 3:
        print(f"O resultado dessa multiplicação é: {num1 * num2}")

    elif opcao == 4:
        if num2 == 0: 
            print("Erro: A divisão por zero é indefinida.")
        else:
            print(f"O resultado dessa divisão é: {num1 / num2}")