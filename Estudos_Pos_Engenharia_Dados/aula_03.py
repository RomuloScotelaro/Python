#Exercios prosposto pelo professor aula 3 


#Resolução aplicando condicionais Ternárias
nascimento = int(input("Digite seu ano de nascimento: "))
ano = int(input("Digite o ano atual: "))

idade = ano - nascimento
int(input("Informe seu titulo de eleitor: ")) if idade >= 18 else int(input("Informe o documento de registro do seu responsavel: "))

#Resolução aplicando condicionais comuns 
nascimento = int(input("Digite seu ano de nascimento: "))
ano = int(input("Digite o ano atual: "))

idade = ano - nascimento
if idade >= 18:
    int(input("Informe seu titulo de eleitor: "))
else:
    int(input("Informe o documento de registro do seu responsavel: "))
