prioridade = int(input("Informe a prioridade:"))
match prioridade:
    case 1:
        print("Baixa")
    case 2:
        print("Média")
    case 3:
        print("Alta")
    case _:
        print("Prioridade inválida")