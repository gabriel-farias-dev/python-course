# 01 - Estruturas de repetição (while) e listas

As estruturas de repetição em qualquer linguagem de programação têm como objetivo deixar os códigos mais limpos, menos repetitivos e mais fáceis de ler. Um exemplo de como elas ajudam:

Imagine que você vai viajar para uma cidade que não conhece e, chegando lá, precisa achar um restaurante. Seria mais fácil ir rua por rua para encontrar esse restaurante, ou perguntar a um cidadão daquela cidade que já passou por todas as ruas? Da mesma forma, em vez de fazermos inúmeros "se" no nosso código, as estruturas de repetição serão nosso aliado para fazer tudo de forma mais rápida, mais fácil e mais clara de entender.

## Tipos de estruturas

Há dois tipos principais de estruturas de repetição: o "enquanto" e o "para" (while e for). Vamos falar, por enquanto, somente do while.

### while

Como o próprio nome diz, o `while` repete o código que estiver dentro dele enquanto uma determinada condição for verdadeira. A mesma lógica de condicionais que aprendemos no `if` é aplicada aqui.
É muito importante pensar bem nas condicionais que colocamos no `while`, pois podemos acabar em uma repetição infinita (infinite loop), como por exemplo:

```Python
variavel = 'Gabriel'

# se conter qualquer coisa na variavel
if variavel:
    print('seu nome')
```

No `if`, se colocarmos somente a variável, a pergunta é: essa variável contém algo? Se for sim, é impresso na tela "seu nome". Agora vamos pensar no `while`.

```Python
variavel = 'Gabriel'

# se conter qualquer coisa na variavel
while variavel:
    print('seu nome')
```

Aqui seria: enquanto a variável tiver algo, será impresso "seu nome". Entende que `variavel` sempre estará com algo nesse código? Então não há como sair desse loop.

Vamos pensar em uma condição que não seja infinita:

```Python
variavel = 1

while variavel < 10:
    print(variavel)
    variavel = variavel + 1
```

Aqui definimos uma variável e falamos: enquanto essa variável for menor que 10, faça isso. Dentro da repetição imprimimos a variável e depois somamos 1 a ela. Assim, a variável vai aumentando até atingir 9 e então o `while` termina, seguindo com o restante do código.

Para finalizar, vamos pensar em outro exemplo: pedir ao usuário que digite o número 10 para receber um prêmio.

```Python
variavel = input('Coloque o número 10 para receber seu prêmio')

if variavel == '10':
    print('Parabéns! Você recebeu um carro!')
```

Nesse caso, se o usuário digitar 10, ele recebe o prêmio. E se não digitar? O programa continua e termina normalmente.

Agora vamos usar o `while` para dizer: enquanto o usuário não digitar 10, perguntar novamente.

```Python
variavel = input('Coloque o número 10 para receber seu prêmio')

# enquanto a variavel for diferente de '10'
while variavel != '10':
    variavel = input('Esse não é o número 10. Coloque o número novamente')

print('Parabéns! Você recebeu um carro!')
```

Agora, enquanto o usuário não digitar o número 10, o programa não seguirá adiante.

## Listas

Listas são um assunto bem extenso; vamos dividir em duas partes quando falarmos de estruturas de repetição, pois os dois assuntos são muito relacionados.

Listas nada mais são do que várias variáveis alocadas em um mesmo espaço. Uma palavra, por exemplo, é uma lista de letras ordenadas para que faça sentido; ainda assim, é uma lista de letras.

A palavra "PYTHON" contém 6 letras: a primeira é P, a segunda é Y e assim por diante. Se eu pedisse os três primeiros elementos da palavra "PYTHON", o que seria entregue é "PYT".

Uma lista em uma linguagem de programação funciona da mesma forma, porém os elementos podem ser palavras inteiras, números, outras listas ou qualquer tipo de variável. E o mais importante: a lista pode conter muitos elementos.

Sobre a sintaxe da lista: sabemos que é uma lista quando a variável começa e termina com colchetes (`[]`), e os itens da lista são separados por vírgula, desta forma:

```Python
lista_1 = []

# irá mostrar uma lista vazia
print(lista_1)

# aqui temos o tipo 'list' da variável
print(type(lista_1))
```

Vamos agora colocar elementos nessa lista:

```Python
lista_1 = ["Gabriel", "João", "Rafael"]

# irá mostrar a lista com três elementos
print(lista_1)

# aqui mostramos o tipo do objeto
print(type(lista_1))
```

Para exibir o primeiro item da lista, colocamos o nome da variável seguido de `[]` e dentro do colchete usamos o índice 0 (o índice 0 é o primeiro elemento, o 1 é o segundo e assim por diante):

```Python
lista_1 = ["Gabriel", "João", "Rafael"]

# irá mostrar o primeiro elemento
print(lista_1[0])

# irá mostrar o tipo do segundo elemento
print(type(lista_1[1]))
```
