######################################################################################
#outputs, variaveis, tipos
nome = 'Gabriel'
idade = 13

print(nome)
print(idade)

print(type(nome))
print(type(idade))

falso_verdadeiro = True
idade = 13.5

print(falso_verdadeiro)
print(idade)

print(type(falso_verdadeiro))
print(type(idade))

numero_1 = 10

#adicionando mais 15
print(numero_1 + 15)

#Retirando 5
print(numero_1 - 5)

#Agora com texto
nome = 'Gabriel'

print('Gabriel ' + 'é meu nome')

#Por fim o Erro
print(numero_1 + "Gabriel")


######################################################################################
#inputs
nome = input("Insira seu nome, por favor: ")
idade = input("Insira sua idade, por favor: ")

print(nome)
print(idade)

print(type(nome))
print(type(idade))

idade_numero = int(idade)

print(type(idade_numero))