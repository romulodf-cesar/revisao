# revisão de estrutura de controle de fluxo
# estrutura de seleção simples
# estrutura de seleção composta
# estrutura de seleção encadeada
# estrutura de seleção múltipla
"""
python 3.10 introduziu o match case, que é uma estrutura de seleção múltipla, semelhante ao switch case de outras linguagens de programação.
"""

"""
 Crie um algoritmo que leia um número inteiro e 
 mostre se o número é positivo, negativo ou nulo utilizando a estrutura de seleção composta encadeada
"""
# operadores de comparação: >, <, >=, <=, ==, !=
# operadores lógicos: and, or, not
# operadores aritméticos: +, -, *, /, //, %, **
numero = int(input('Digite um número inteiro: '))
if numero > 0:
    print(f'O número {numero} é positivo')
elif numero < 0:
    print(f'O número {numero} é negativo')
else:
    print(f'O número {numero} é nulo')

# dias da semana utilizando o match case
dia = int(input('Digite um número de 1 a 7: '))
match dia:
    case 1:
        print('Domingo')
    case 2:
        print('Segunda-feira')
    case 3:
        print('Terça-feira')
    case 4:
        print('Quarta-feira')
    case 5:
        print('Quinta-feira')
    case 6:
        print('Sexta-feira')
    case 7:
        print('Sábado')
    case _:
        print('Número inválido')