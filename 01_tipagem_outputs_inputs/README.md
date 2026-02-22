# 01 - Tipagens, Outputs e inputs dentro do Python

## OutPuts

A primeira coisa que vamos aprender com o python, é como imprimir qualquer valor na tela. Essa é uma função muito poderosa que pode ajudar-nos a entender diversas outras coisas que veremos.
Para fazer essa impressão (MOstrar na tela), vamos para o cmd, digitar python e entrar dentro do terminal do python. A partir daqui, podemos usar a função print do python ( Uma função sempre é algo complexo, antes de entrarmos nesse assunto, vamos só colocar uma regra de que, quando usarmos uma função, sempre colocar o paretensis logo após).

A função print, vai imprimir qualquer coisa que colocar dentro do paretensis, até mesmo o nada, qu na linguagem é representado como None

```Python
print('Hellow World')
```

Podemos imprimir, numeros, textos longos e todo tipo de coisa dentro do python.

```Python
print('Meu Nome Gabriel')
print(15)
```

## Variveis e tipagens

As variaveis são espaços de armazenamento dentro do Computador que podem ser usadas para guardar numeros, textos, listas e afins. Entenda que guardar não quer dizer que irá ficar para sempre aquela informação declarada, assim que finalizar o programa, aquela variavel não irá existir mais. Declarar uma variavel, é preciso somente de um nome dessa variavel e um "=" na frente, e o que estiver na frente desse igual, é o que vai entrar para essa variavel

```Python
#Uma variavel
nome = 'Gabriel'
```

Para o computador entender quais variaveis ele consegue por exemplo fazer somas, ele vai precisar saber se dentro daquela variavel existe um numerico para realizar a soma. Para isso, o python, automaticamente declara qual o tipo daquela variavel, assim que criamos.

Os tipos de variavel são

- Int (Números, em especial numeros inteiros)
- Float (Números, inteiro e com casas decimais)
- Str (Texto)
- Boolean (Tipo binario de verdadeiro ou falso)

Para numeros, podemos declarar somente colocando o numero na frente do igual, mas para uma string(texto), precisamos de colocar ou aspas simples ou aspas duplas. Para o tipo Float, basta ser um numero com casas decimais, para boolean, é só ser True ou False.

Vamos dar um exemplo de como o python executa isso. Vamos usar outra função que se chama type. Essa função nos retorna a tipagem do dado que colocarmos dentro do parentesis. Podemos colocar essa função dentro do print, que vai nos mostrar qual é a tipagem daquilo que forncemos

```Python
nome = 'Gabriel'
idade = 13

print(nome)
print(idade)

print(type(nome))
print(type(idade))
```

Agora vamos colocar os outros tipos também, menos os de listas, dicionarios e afins.

```Python
falso_verdadeiro = True
idade = 13.5

print(falso_verdadeiro)
print(idade)

print(type(falso_verdadeiro))
print(type(idade))
```

E como ja vimos, podemos somar numeros do que é numero, e adicionar texto ao que é texto. Pórem assim como não adicionamos uma frase ao numero 10 para ele virar 15, aqui também não fazemos, e acontece um erro

```Python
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
```

O erro "TypeError: unsupported operand type(s) for +: 'int' and 'str'" nos mostra exatamente isso, tipos não são operantes por '+'.

## Inputs

Quando falamos input, nada mais é uma informação que vem de forma externa. E para o python, podemos pedir para o usuario colocar dados para dentro do nosso programa.
A função que vamos usar vai ser a "input()" e dentro do parentesis, pode-se colocar um texto que será exibido ao usuario, como um print, a diferença, é que o código irá ficar parado esperando por uma entrada do usuario. Assim que o usuario colocar o que foi pedido, essa informação vai ser retornado para nós e se não for guardado, vai se perder, então sempre declarar uma variavel que vai receber esse retorno do input

```Python
nome = input("Insira seu nome por favor: ")

print(nome)
```

Lembre-se que, no que o input nos retorna, sempre será uma string ( texto), então se pedirmos por um numero, devemos converter o que veio do input para numero. Para isso usamos uma função do proprio tipo como "int()"

```Python
nome = input("Insira seu nome, por favor: ")
idade = input("Insira sua idade, por favor: ")

print(nome)
print(idade)

print(type(nome))
print(type(idade))

idade_numero = int(idade)

print(type(idade_numero))

```
