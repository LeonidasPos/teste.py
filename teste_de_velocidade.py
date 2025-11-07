cadastros = []

while True:
    print("\n=== Menu ===")
    print("1 - Cadastrar Pessoas")
    print("2 - Buscar pessoas ")
    print("3 - Sair ")
    print("4 - Lista de pessoas cadastradas")
    
    opcao = input("Escolha uma opcao: ")

    if opcao == "1":
        print("\n=== Cadastro de Pessoas ===")
        nome = input("nome: ")
        idade = int(input("Idade: "))
        cidade = input("Cidade: ")

        pessoa = {"nome": nome, "idade": idade, "cidade": cidade}
        cadastros.append(pessoa)
        print("Pessoa cadastrada com sucesso!!")
    
    elif opcao == "2":
        print("\n=== Buscador de Pessoas ===")
        buscar = input("Qual o nome que queres busca? ").lower().strip()
        encontrado = False
        for pessoa in cadastros:
            if pessoa['nome'].lower() == buscar:
                encontrado = True
                print(f"{pessoa['nome']}")
                print(f"tem {pessoa['idade']} anos")
                print(f"e mora em {pessoa['cidade']}")
        if not encontrado:
                print("Pessoa nao encontrada no cadastro.")

    elif opcao == "3":
        print("Saindo do programa...")
        break

    elif opcao == "4":
         print("\n=== Lista de Pessoas ===")
         if len(cadastros) == 0:
              print("Nenhuma pessoa cadastrada!")
         else:
            for pessoa in cadastros:
                print(f"{pessoa['nome']}")
    else:
        print("Opcao invalida. tente novamente")