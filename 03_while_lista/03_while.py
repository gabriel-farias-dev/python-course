########### Exemplo 1: condição que resulta em loop infinito (intencional no exemplo)
variavel = 'Gabriel'

# se conter qualquer coisa na variavel
while variavel:
	print('seu nome')


######### Exemplo 2: incremento até a condição falhar
variavel = 1

while variavel < 10:
	print(variavel)
	variavel = variavel + 1


###### Exemplo 3: pedir entrada até receber o valor esperado
variavel = input('Coloque o número 10 para receber seu prêmio')

# enquanto a variavel for diferente de '10'
while variavel != '10':
	variavel = input('Esse não é o número 10. Coloque o número novamente')

print('Parabéns! Você recebeu um carro!')

