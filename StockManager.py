estoque = []

def menu():
    print("1- Cadastrar produtos | 2 - Listar produtos cadastrados | 3 - Remover produtos | 4 - Sair do programa" "\n")

    opcao = input("Qual opção desejada? \n")
    global estoque
    
##match case aberto para a tratativa da opção informada pelo usuário, onde foi segregado em 4 case de acordo com o menu
    match opcao:
        case "1":            
            produto = input("Qual produto deseja cadastrar? \n")

##adicionando uma validação inicial, para verificar se o produto informado pelo usuário, já não consta em estoque, caso não, a trativa é feita a partir do else.        
            for item in estoque:
                if item[0] == produto:
                    aqtd = int(input("Produto já cadastrado, quantas unidades deseja adicionar? "))
                    item[1] += aqtd
                    print(aqtd, "unidade(s) adicionadas", "\n")
                    break
            else:
                qtd = int(input("Quantas unidades deseja adicionar?\n"))
                estoque.append([produto, qtd])
                print("Produto cadastrado em estoque com sucesso!!! \n")
##case 2 aberto para listar os produtos em estoque, também adicionando uma validação afim de verificar se o estoque existe produtos em estoque, e caso não tenha, informar ao usuário
        case "2":          
                if not estoque:
                    print("Não temos produtos em estoque!!!", "\n")
                else:
                    for item in estoque:
##caso tenha produtos, exibir no formato abaixo                         
                         print(item[0], "-", item[1], "unidades", "\n")
##case 3 aberto, para remover os produtos
        case "3":
            prod_remove = input("Qual produto deseja remover? ").lower()
##checando se o produto informado existe no estoque, usando a função .lower para converter o texto da variavel e lista em minusculo, afim de tratar possiveis erros de digitação do usuário
            for item in estoque:
                if item[0].lower() == prod_remove:
##caso o item digitado para a remoção exista em estoque, pedir quantas unidades serão removidas               
                    while True:
                        qtd_remov = int(input("Quantas unidades a serem removidas? "))
##validar a quantidade digitada para ser removida, tendo 3 possiveis conclusões de acordo com a quantidade em estoque
##CASO MENOR, subtrair a quantidade informada do estoque, exibindo o sucesso da operação para o usuário
                        
                        if qtd_remov < item[1]:
                            item[1] -= qtd_remov
                            print(qtd_remov, "unidade(s) removida")
                            break
##CASO IGUAL, remover o produto 100% da lista
                        elif qtd_remov == item[1]:
                            estoque.remove(item)
                            print("Produto 100% deletado!!!", "\n")
                            break
##CASO MAIOR, informar o erro ao usuário, e voltar ao menu1
                        else:
                            print("Quantidade maior que a disponível em estoque!!!", "\n")
                            print("Temos", item[1], "unidades de", item[0], "disponíveis no sistema!!!")
                            print("Por favor digite um valor menor ou igual para remoção integral do produto!!!")
                            break

                    break  
            else:
                print("Produto não existente no estoque", "\n")
            
        case "4":
            print("Programa encerrado!!!")
            exit()
        case _:
            print("Opção inválida!", "\n")
if __name__ == "__main__":
    while True:
        menu()
