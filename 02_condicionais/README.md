# 02_Condicionais

## Semantica

Já entendemos como declaramos uma variavel, e recebemos algo do usuario, porém sabemos que nem sempre o usuario irá colocar os dados que queremos. E uma das formas que podemos descobrir se o usuario colocou o que esperavamos, é fazendo uma condição. Por exemplo:

- Se o usuario inserir um numero entao fazer conta
- Se o usuario colocar um texto, então não podemos fazer uma conta

Isso é o que chamamos de condicional, e a semantica é o SE em ingles e logo após a condição que será testada.

```Python
if nome == 'Gabriel':
    print('É MEU NOME')
```

Note que devemos seguir algumas regras, para conseguir executar esse código.

1.Sempre comecamos com "if" e terminamos com ":" no final 2. As comparação que podemos fazer é: igual (==), diferente (!=), maior (>), menor (<), maior ou igual(>=), menor ou igual (<=). Temos outras mais avancadas, mas essas por enquanto ja funcionam muito bem
3.Após os ":" a próxima linha precisa ter um tab, no python chamamos isso de identação, é o que define o que esta dentro ou fora do if.

Quando dizemos dentro ou fora do if, entenda que o código sempre irá "ler" de cima para baixo, e quando chegar no if, vai esperar uma identação para saber o que fazer caso aquela condição for verdedeira.

Temos também uma outra semantica para quando a condição for falsa

```Python
if nome == 'Gabriel':
    print('É MEU NOME')
else:
    print('Meu nome é francisco')
```

O else, significa que a condição não foi verdadeira, como vamos "fechar" o que foi verdadeiro, então voltamos a identação ao comeco da pagina, botamos o else + o ":" e voltamos a outra identação significando que estamos dentro do else agora.

Essas são as condicionais e como se escrevem, porém a melhor forma de aprender ainda é botar em prática. Para isso vou passar o exemplo de um problema e dar mais 3 problemas para a resolução:

- Peça ao usuario que coloque um numero de e descubra se ele esta acima de 10

```Python
#Para isso, vou primeiro dar um input, pedindo ao usuario o numero
numero_1 = input('Insira um número inteiro, irei testar se ele é par: ')

#Vou converter esse numero para inteiro e sobrescrever essa variavel com o novo valor agora em numero
numero_1 = int(numero_1)

#Para descobrir se o numero está acima de 10, é só fazer o if e o else perguntando se ele está acima de 10
if numero_1 > 10:
    print('Está acima de 10')
else:
    print('Não está acima de 10')

#Condicional feita :)
```

- Peça ao usuario que coloque um nome acima de 5 letras e apenas mostre o nome se ele for acima
- Peça ao usuario que coloque um numero e descubra se aquele numero é par
- Peça ao usuario que coloque 3 numeros, e ordene esses numeros e imprima ao usuario

Dicas:

- Para saber quantas letras um nome tem, é só usar a função len()
- Para pegar o resto de uma divisão, é só fazer a divisão ao invés de / usar o %
