biblioteca = [
    {"titulo": "Dom Casmurro", "autor": "Machado de Assis", "ano": 1899, "status": "lido"},
    {"titulo": "O Alquimista", "autor": "Paulo Coelho", "ano": 1988, "status": "não lido"},
    {"titulo": "1984", "autor": "George Orwell", "ano": 1949, "status": "lido"},
    {"titulo": "O Pequeno Príncipe", "autor": "Antoine de Saint-Exupéry", "ano": 1943, "status": "não lido"},
    {"titulo": "Sapiens", "autor": "Yuval Noah Harari", "ano": 2011, "status": "lido"}
]


def mostrar_livros (biblioteca):
        print("\n--- BIBLIOTECA ---")
        for livro in biblioteca:
            titulo, autor, ano, status = livro.values()
            print(f"{titulo}: {autor} {ano}, {status}")
            print("-----------------------\n")
mostrar_livros(biblioteca)

while True: 
    escolha = int(input('1: Adicionar Livro, 2:Remover, 3: Mostrar Livros, 4: Atualizar Status 5: SAIR\nEscolha uma opção: '))
    if escolha == 1:
        add_livro = input('Digite o nome do livro por titulo, autor, ano e status: ')
        partes = add_livro.split(",")

        titulo = partes[0].strip()
        autor = partes[1].strip()
        ano = int(partes[2].strip())
        status = partes[3].strip()

        adcionado = {"titulo": titulo, "autor": autor, "ano": ano, "status": status}

        biblioteca.append(adcionado)
        print("\n--- Biblioteca ---")
        mostrar_livros(biblioteca)


    if escolha == 2:
        remover = input('Digite o titulo do livro que deseja remover: ').lower()
        encontrado = False
        for procurar in biblioteca:
            if remover in procurar["titulo"].lower():
                encontrado = True
                biblioteca.remove(procurar)
                print(f"O livro {remover} foi removido")
                mostrar_livros(biblioteca)
        if not (encontrado):
             print('Não encontrado tente novamente')

    if escolha == 3:
        mostrar_livros(biblioteca)

    if escolha == 4:
        while True:
            procura = input("Digite o nome do procura: ").lower()
            correto = False
            for i in biblioteca:
                if procura in i["titulo"].lower():
                    i["status"] = "lido"
                    correto = True
                    print(i)
            if not (correto):
                print('Não encontrado')
            break

    if escolha == 5:
        mostrar_livros(biblioteca)
        print("Volte sempre")
        break