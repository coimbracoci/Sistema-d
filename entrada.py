prog = True
while prog:
    print("=== MENU ===")
    print("Digite 1 para cadastrar funcionário.")
    print("Digite 2 para listar funcionários.")
    print("Digite 3 para buscar funcionário.")
    print("Digite 4 para contar funcionários.")
    print("Digite 5 para mostrar funcionários acima da média.")
    print("Digite 6 para mostrar média.")
    print("Digite 7 para remover um funcionário.")
    print("Digite 8 para sair.")
    try:
        op = int(input("Digite a opção desejada: "))
    except:
        print("Opção inválida. Digite um número válido.")
        continue
    if op == 1:
        nom = input("Digite o nome do funcionário: ")
        id = int(input("Digite a idade do funcionário: "))
        sal = float(input("Digite o salário: "))
        with open ("funcionarios.txt", "a", encoding="UTF-8") as arquivo:
            arquivo.write(f"{nom};{id};{sal}\n")
        print("Funcionario cadastrado.")
    if op == 2:
        with open ("funcionarios.txt", "r") as arquivo:
            for lista in arquivo:
                dados = lista.split(";")          
                nom = dados[0]
                id = dados[1]
                sal = dados[2]
                print(f"{nom};{id};{sal}") 
    if op == 3:
        nom_func = input("Digite o nome do funcionário: ")
        encontrou = False
        with open ("funcionarios.txt", "r") as arquivo:
            for pessoa in arquivo:
                dados = pessoa.split(";")
                nom = dados[0]
                id = dados[1]
                sal = dados[2]
                if nom_func == nom:
                    encontrou = True
                    print(f"{nom};{id};{sal}")
        if encontrou == False:
            print("Não encontrado.")
    if op == 4:
        contador = 0
        with open ("funcionarios.txt", "r") as arquivo:
            for pessoa in arquivo:
                contador += 1
        print(f"Quantidade de funcionários: {contador}")
    if op == 5:
        encontrou = False
        with open ("funcionarios.txt", "r") as arquivo:
            for media in arquivo:
                dados = media.split(";")
                nom = dados[0]
                id = dados[1]
                sal = float(dados[2])
                if sal > 3000.00:
                    encontrou = True
                    print(f"{nom} - {sal:.2f}")
        if encontrou == False:
            print("Não há salário acima dessa média.")
    if op == 6:
        cont = 0
        med = 0
        with open ("funcionarios.txt", "r") as arquivo:
            for conta in arquivo:
                dados = conta.split(";")
                nom = dados[0]
                id = dados[1]
                sal = float(dados[2])
                cont += sal
                med += 1
            media = cont/med
            print(f"Média salarial: R${media:.2f}")
    if op == 7:
        nome_remover = input("Digite o nome do funcionário que deseja remover: ")
        encontrou = False
        novas_linhas = []
        with open("funcionarios.txt", "r", encoding="UTF-8") as arquivo:
            for linha in arquivo:
                dados = linha.split(";")

                if dados[0] != nome_remover:
                    novas_linhas.append(linha)
                else:
                    encontrou = True
        with open("funcionarios.txt", "w", encoding="UTF-8") as arquivo:
            arquivo.writelines(novas_linhas)
        if encontrou:
            print("Funcionário removido com sucesso.")
        else:
            print("Funcionário não encontrado.")
    if op == 8:
        prog = False
        print("Sistema encerrado.")
